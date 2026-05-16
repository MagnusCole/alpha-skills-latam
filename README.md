# ALPHA Skills LATAM

**Skills SOTA de marketing digital para emprendedores LATAM — ejecutables por agentes IA.**

La IA ya hace el trabajo. Lo que falta son las instrucciones correctas. Este repo es una librería de **skills** (prompts estructurados estilo Anthropic Skills) que cualquier agente IA — Claude Code, Cursor, Continue, OpenAI Agents, agentes propios — puede cargar para ejecutar marketing como un experto.

Diseñados para el contexto LATAM: español neutral, ICP de founder/operador hispanohablante, casos de uso reales (dolarización, conversión a USD, lenguaje no-gringo, plataformas locales).

---

## ¿Qué es un skill?

Un skill es un archivo `SKILL.md` con frontmatter YAML que le dice a un agente IA *cuándo* activarse y *cómo* ejecutar una tarea específica. Formato compatible con [Anthropic Skills](https://www.anthropic.com/news/skills) y Claude Code.

```markdown
---
name: copywriting-latam
description: Escribe copy de conversión para landing pages, anuncios, emails en español LATAM. Use cuando el usuario diga "escribe copy", "rewrite this page", "mejora el headline", o trabaje en una landing.
---

# Cuerpo del skill con framework, ejemplos, anti-patterns...
```

Cuando el contexto coincide con la `description`, el agente carga el skill automáticamente.

---

## Skills disponibles

| Skill | Para qué |
|-------|----------|
| [copywriting-latam](skills/copywriting-latam/SKILL.md) | Copy de conversión (PAS, AIDA, BAB) en español neutral sin sonar gringo |
| [cold-email-latam](skills/cold-email-latam/SKILL.md) | Outreach B2B/B2C frío que no apesta a SDR de Silicon Valley |
| [landing-page-latam](skills/landing-page-latam/SKILL.md) | Landing pages Next.js + Tailwind optimizadas para conversión en español |
| [ai-seo-latam](skills/ai-seo-latam/SKILL.md) | Optimización para ser citado por ChatGPT, Perplexity, Google AI Overviews en español |
| [offer-design-hormozi](skills/offer-design-hormozi/SKILL.md) | Grand Slam Offer aplicado a contexto LATAM (dolarización, value stack, garantías) |
| [content-strategy-latam](skills/content-strategy-latam/SKILL.md) | Content engine para founders que postean en X, LinkedIn, Threads en español |

---

## Cómo usarlo

### En Claude Code (recomendado)

```bash
# Clona el repo
git clone https://github.com/MagnusCole/alpha-skills-latam.git ~/.claude/skills-latam

# Symlink al directorio de skills de Claude Code
ln -s ~/.claude/skills-latam/skills ~/.claude/skills/latam
```

Claude Code detecta los skills automáticamente. Cuando le pidas "escríbeme una landing page", cargará `landing-page-latam` solo.

### En Cursor, Continue, agentes propios

Cada `SKILL.md` es un prompt standalone. Cópialo al system prompt de tu agente o cárgalo en runtime.

### Como humano

Léelos. Son frameworks destilados. Vale la pena aunque no uses agentes.

---

## Filosofía

1. **Agent-first, no human-first.** Cada skill está escrito para ser ejecutado por un agente, no leído como blog. Cero filler.
2. **LATAM-native.** Español neutral. Sin "rockstar growth hacker". Sin frases que solo funcionan en SF.
3. **SOTA, no genérico.** Cada skill destila lo mejor del campo (Hormozi, Hopkins, Sugarman, Schwartz para copy; Naval, Brunson para offers) aplicado al contexto regional.
4. **Anti-vanity.** Optimizamos para leads, ventas, y conversión real. No para likes ni stars.

---

## Contribuir

PRs bienvenidos. Lee [CONTRIBUTING.md](CONTRIBUTING.md). Reglas: español neutral, frontmatter válido, ejemplos reales (no inventados), <500 líneas por skill.

---

## ¿Quién está detrás?

[ALPHA](https://alpha.bio) — entrenamos Operadores IA. Founder: [Luis Noriega](https://x.com/luis_eu).

Si este repo te ayudó y quieres el sistema completo (no solo skills sueltos, sino la metodología para multiplicar tu capacidad 5-10x con IA), únete a la waitlist:

→ **[alpha.bio/waitlist](https://alpha.bio/waitlist)** ←

---

## License

MIT. Úsalos. Modifícalos. Véndelos si quieres. Si te sirvieron, dale star y compártelo.
