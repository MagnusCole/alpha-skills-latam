#!/usr/bin/env python3
"""Lint SKILL.md files against alpha-skills-latam quality rules."""

import argparse
import dataclasses
import glob
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

RESERVED_NAMES = frozenset({"anthropic", "claude", "official"})
FIRST_PERSON_RE = re.compile(r"\b(I |me |my |yo |mi |nosotros )", re.IGNORECASE)
VOSEO_RE = re.compile(
    r"\b(vos|tenés|sos|podés|querés|hacés|tomás|vendrás|sabés|necesitás)\b",
    re.IGNORECASE,
)
BACKSLASH_PATH_RE = re.compile(r"\b\w+\\\w+")
# Emoji Unicode ranges commonly used in text
EMOJI_RE = re.compile(
    "[\U0001F600-\U0001F64F"
    "\U0001F300-\U0001F5FF"
    "\U0001F680-\U0001F6FF"
    "\U0001F1E0-\U0001F1FF"
    "\U00002702-\U000027B0"
    "\U0001F900-\U0001F9FF"
    "\U0001FA00-\U0001FA6F"
    "\U0001FA70-\U0001FAFF"
    "\U00002600-\U000027BF"
    "\U00002300-\U000023FF"
    "\U00002B50"
    "\U00002764"
    "\U0001F004"
    "\U0001F0CF"
    "]"
)
VAGUE_STARTS = ("helps with", "ayuda con")


@dataclasses.dataclass
class Issue:
    path: str
    line: int
    severity: str  # ERROR or WARN
    rule_id: str
    message: str


def parse_skill(filepath: str) -> tuple[dict | None, str, int, str | None]:
    """Parse a SKILL.md file, returning (frontmatter_dict, body, frontmatter_end_line, error).

    Returns (None, "", 0, error_msg) on parse failure.
    """
    try:
        raw = Path(filepath).read_text(encoding="utf-8")
    except Exception as e:
        return None, "", 0, f"Cannot read file: {e}"

    if not raw.startswith("---"):
        return None, "", 0, "Missing opening frontmatter delimiter '---'"

    lines = raw.split("\n")
    # Find closing ---
    close_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            close_idx = i
            break

    if close_idx is None:
        return None, "", 0, "Missing closing frontmatter delimiter '---'"

    fm_text = "\n".join(lines[1:close_idx])
    body = "\n".join(lines[close_idx + 1 :])

    if yaml is None:
        return None, "", 0, "pyyaml is not installed; cannot parse YAML frontmatter"

    try:
        fm = yaml.safe_load(fm_text)
    except yaml.YAMLError as e:
        return None, "", 0, f"Invalid YAML in frontmatter: {e}"

    if fm is None or not isinstance(fm, dict):
        return None, "", 0, "Frontmatter is empty or not a mapping"

    return fm, body, close_idx + 1, None


# --- Check functions ---


def check_name_missing(path, fm, body):
    if "name" not in fm or fm["name"] is None:
        yield Issue(path, 1, "ERROR", "name-missing", "Frontmatter is missing 'name'")
        return
    name = fm["name"]
    if not isinstance(name, str) or not re.match(r"^[a-z][a-z0-9-]{0,63}$", name):
        yield Issue(
            path,
            1,
            "ERROR",
            "name-bad-format",
            "name must be kebab-case (lowercase alphanumeric + hyphens), ≤64 chars",
        )
    if isinstance(name, str) and name.lower() in RESERVED_NAMES:
        yield Issue(
            path, 1, "ERROR", "name-reserved", f"name '{name}' is a reserved word"
        )


def _is_inside_quotes(text: str, pos: int) -> bool:
    """Check if position pos in text falls inside a double-quoted span."""
    in_quotes = False
    for i, ch in enumerate(text):
        if ch == '"':
            in_quotes = not in_quotes
        if i == pos:
            return in_quotes
    return False


def check_description(path, fm, body):
    desc = fm.get("description")
    if not desc or not isinstance(desc, str):
        yield Issue(
            path, 1, "ERROR", "description-missing", "Frontmatter is missing 'description'"
        )
        return

    if len(desc) > 1024:
        yield Issue(
            path,
            1,
            "ERROR",
            "description-too-long",
            f"description is {len(desc)} chars (max 1024)",
        )

    fp_match = FIRST_PERSON_RE.search(desc)
    if fp_match:
        inside_quotes = _is_inside_quotes(desc, fp_match.start())
        severity = "WARN" if inside_quotes else "ERROR"
        yield Issue(
            path,
            1,
            severity,
            "description-first-person",
            f"description uses first person ('{fp_match.group(0).strip()}'){' (inside quotes, likely trigger example)' if inside_quotes else '; must be third person'}",
        )

    lower = desc.lower().strip()
    for start in VAGUE_STARTS:
        if lower.startswith(start):
            yield Issue(
                path,
                1,
                "ERROR",
                "description-vague",
                f"description starts with vague phrase '{start}'; be specific about what the skill does",
            )
            break


def check_emoji_in_frontmatter(path, fm, body):
    name = fm.get("name", "")
    desc = fm.get("description", "")
    if isinstance(name, str) and EMOJI_RE.search(name):
        yield Issue(
            path, 1, "ERROR", "emoji-in-frontmatter", "name contains emoji characters"
        )
    if isinstance(desc, str) and EMOJI_RE.search(desc):
        yield Issue(
            path,
            1,
            "ERROR",
            "emoji-in-frontmatter",
            "description contains emoji characters",
        )


def check_body_too_long(path, fm, body):
    line_count = body.count("\n") + (1 if body else 0)
    if line_count > 500:
        yield Issue(
            path,
            1,
            "ERROR",
            "body-too-long",
            f"body is {line_count} lines (max 500)",
        )


def check_body_short(path, fm, body):
    line_count = body.count("\n") + (1 if body else 0)
    if line_count < 20:
        yield Issue(
            path,
            1,
            "WARN",
            "body-short",
            f"body is {line_count} lines; skill may be underspecified",
        )


def check_backslash_in_paths(path, fm, body):
    matches = BACKSLASH_PATH_RE.findall(body)
    for m in matches:
        yield Issue(
            path,
            1,
            "ERROR",
            "backslash-in-paths",
            f"Windows-style path detected: '{m}'; use forward slashes",
        )
        return


def check_voseo_detected(path, fm, body):
    matches = VOSEO_RE.findall(body)
    for m in matches:
        yield Issue(
            path,
            1,
            "ERROR",
            "voseo-detected",
            f"voseo detected: '{m}'; use neutral Spanish",
        )
        return


def check_no_use_cuando(path, fm, body):
    desc = fm.get("description", "")
    if isinstance(desc, str) and not re.search(
        r"Use cuando|Use when", desc, re.IGNORECASE
    ):
        yield Issue(
            path,
            1,
            "WARN",
            "no-use-cuando",
            "description does not contain 'Use cuando' / 'Use when' trigger clause",
        )


CHECK_REGISTRY: list[tuple[str, callable]] = [
    ("name-missing / name-bad-format / name-reserved", check_name_missing),
    ("description-missing / description-too-long / description-first-person / description-vague", check_description),
    ("emoji-in-frontmatter", check_emoji_in_frontmatter),
    ("body-too-long", check_body_too_long),
    ("body-short", check_body_short),
    ("backslash-in-paths", check_backslash_in_paths),
    ("voseo-detected", check_voseo_detected),
    ("no-use-cuando", check_no_use_cuando),
]


def lint_file(filepath: str) -> list[Issue]:
    issues: list[Issue] = []
    fm, body, fm_end_line, err = parse_skill(filepath)

    if err:
        if "Missing opening" in err or "Missing closing" in err:
            issues.append(
                Issue(filepath, 1, "ERROR", "frontmatter-missing", err)
            )
        elif "Invalid YAML" in err:
            issues.append(
                Issue(filepath, 1, "ERROR", "frontmatter-invalid-yaml", err)
            )
        elif "pyyaml is not installed" in err:
            issues.append(
                Issue(filepath, 1, "ERROR", "frontmatter-invalid-yaml", err)
            )
        elif "empty or not a mapping" in err:
            issues.append(
                Issue(filepath, 1, "ERROR", "frontmatter-invalid-yaml", err)
            )
        else:
            issues.append(
                Issue(filepath, 1, "ERROR", "frontmatter-invalid-yaml", err)
            )
        return issues

    for _desc, check_fn in CHECK_REGISTRY:
        try:
            for issue in check_fn(filepath, fm, body):
                issues.append(issue)
        except Exception as e:
            issues.append(
                Issue(
                    filepath,
                    1,
                    "ERROR",
                    "linter-error",
                    f"Linter check failed: {e}",
                )
            )

    return issues


def find_skill_files() -> list[str]:
    return sorted(glob.glob("skills/*/SKILL.md"))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Lint SKILL.md files against alpha-skills-latam quality rules"
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="SKILL.md file(s) to lint. If none, lints all skills/*/SKILL.md",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Run inline tests on the linter itself",
    )
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()

    if yaml is None:
        print("ERROR: pyyaml is required. Install with: pip install pyyaml", file=sys.stderr)
        return 2

    paths = args.paths if args.paths else find_skill_files()

    if not paths:
        print("No SKILL.md files found", file=sys.stderr)
        return 2

    all_issues: list[Issue] = []
    for p in paths:
        all_issues.extend(lint_file(p))

    errors = [i for i in all_issues if i.severity == "ERROR"]
    warns = [i for i in all_issues if i.severity == "WARN"]

    for issue in all_issues:
        print(f"{issue.path}:{issue.line}: {issue.severity} {issue.rule_id}: {issue.message}")

    if errors:
        print(f"\n{len(errors)} error(s), {len(warns)} warning(s)", file=sys.stderr)
        return 1
    if warns:
        print(f"\n{len(warns)} warning(s)", file=sys.stderr)
    return 0


def run_self_test() -> int:
    import tempfile
    import os

    failures = 0

    def _t(name, content, expected_rules, expected_severity="ERROR"):
        nonlocal failures
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".md", delete=False, encoding="utf-8"
        ) as f:
            f.write(content)
            fpath = f.name
        try:
            issues = lint_file(fpath)
            found = {i.rule_id for i in issues if i.severity == expected_severity}
            for rid in expected_rules:
                if rid not in found:
                    print(f"  FAIL {name}: expected {rid} not found. Found: {found}")
                    failures += 1
                else:
                    print(f"  PASS {name}: {rid}")
        finally:
            os.unlink(fpath)

    # Valid skill
    _t(
        "valid-minimal",
        "---\nname: test-skill\ndescription: Makes widgets. Use when user says 'make widget'.\n---\n# Test\n\nHello world.\n",
        [],
    )

    # Missing frontmatter
    _t("no-frontmatter", "# Just a markdown file\n", ["frontmatter-missing"])

    # Missing closing ---
    _t("no-closing", "---\nname: test\n", ["frontmatter-missing"])

    # Invalid YAML
    _t(
        "bad-yaml",
        "---\nname: test\n  bad: [indent\n---\n# Body\n",
        ["frontmatter-invalid-yaml"],
    )

    # Missing name
    _t(
        "missing-name",
        "---\ndescription: Does stuff. Use when user says 'do'.\n---\n# Body\n",
        ["name-missing"],
    )

    # Bad name format (uppercase)
    _t(
        "bad-name-format",
        "---\nname: Test-Skill\ndescription: Does stuff.\n---\n# Body\n",
        ["name-bad-format"],
    )

    # Reserved name
    _t(
        "reserved-name",
        "---\nname: anthropic\ndescription: Does stuff.\n---\n# Body\n",
        ["name-reserved"],
    )

    # Missing description
    _t(
        "missing-desc",
        "---\nname: test-skill\n---\n# Body\n",
        ["description-missing"],
    )

    # Description too long
    _t(
        "long-desc",
        "---\nname: test-skill\ndescription: "
        + "X" * 1025
        + "\n---\n# Body\n",
        ["description-too-long"],
    )

    # First person in description
    _t(
        "first-person-en",
        "---\nname: test-skill\ndescription: I can help you with stuff.\n---\n# Body\n",
        ["description-first-person"],
    )
    _t(
        "first-person-es",
        "---\nname: test-skill\ndescription: Yo te ayudo con esto.\n---\n# Body\n",
        ["description-first-person"],
    )

    # Vague description
    _t(
        "vague-desc",
        "---\nname: test-skill\ndescription: Helps with marketing stuff.\n---\n# Body\n",
        ["description-vague"],
    )
    _t(
        "vague-desc-es",
        "---\nname: test-skill\ndescription: Ayuda con marketing.\n---\n# Body\n",
        ["description-vague"],
    )

    # Emoji in frontmatter
    _t(
        "emoji-name",
        "---\nname: test-\U0001F600-skill\ndescription: Does stuff.\n---\n# Body\n",
        ["emoji-in-frontmatter"],
    )

    # No-use-cuando (WARN)
    _t(
        "no-use-cuando",
        "---\nname: test-skill\ndescription: Makes widgets for everyone.\n---\n# Body content here that is more than twenty lines.\n\n" + "Line\n" * 20,
        ["no-use-cuando"],
        expected_severity="WARN",
    )

    # Body too short (WARN)
    _t(
        "body-short",
        "---\nname: test-skill\ndescription: Does stuff.\n---\n# Title\n",
        ["body-short"],
        expected_severity="WARN",
    )

    if failures:
        print(f"\n{failures} self-test failure(s)", file=sys.stderr)
        return 1
    print("\nAll self-tests passed", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
