# Contribuir a ALPHA Skills LATAM

Gracias por considerar contribuir. Reglas cortas:

## Qué aceptamos

- Skills nuevos en español neutral aplicables a marketing/sales/growth para founders LATAM.
- Mejoras a skills existentes con razón documentada (ej: "Hormozi actualizó esto", "el ejemplo X no funcionaba con Meta Ads desde 2025").
- Casos de uso, ejemplos reales (anonimizados), anti-patterns observados en el campo.

## Qué NO aceptamos

- Skills genéricos copiados de blogs sin valor agregado.
- Skills en inglés (este repo es LATAM-first).
- Skills que recomiendan tácticas que rompen ToS de plataformas.
- "Growth hacks" sin sustento.

## Formato de un skill

```markdown
---
name: kebab-case-name
description: Una frase clara en tercera persona explicando qué hace + "Use cuando..." con triggers concretos. Max 1024 chars.
---

# Nombre del Skill

## Cuándo activarte

Lista bullet de triggers explícitos.

## Framework

El método/proceso destilado. Numerado o por fases.

## Ejemplos

Antes/después. Reales o representativos. Nunca inventados sin marcarlos.

## Anti-patterns

Qué NO hacer. Por qué falla.

## Output esperado

Qué debe entregar el agente al final.
```

## Reglas técnicas

- `name`: kebab-case, ≤64 chars, sin palabras reservadas (`anthropic`, `claude`, `openai`).
- `description`: tercera persona, ≤1024 chars, incluye triggers concretos.
- Body: <500 líneas. Si crece, split en archivos referenciados.
- Paths con forward slashes (`scripts/x.py`, no `scripts\x.py`).
- Sin emojis salvo en ejemplos donde sean parte del copy.

## Proceso

1. Fork del repo
2. Branch nueva: `feat/skill-<nombre>` o `fix/skill-<nombre>`
3. Agrega tu skill en `skills/<name>/SKILL.md`
4. Agrega línea a la tabla de skills en `README.md`
5. PR con descripción: qué problema resuelve, por qué este framework, ejemplo de uso

## Review

Reviso PRs cuando puedo. Si pasan 7 días sin respuesta, pingéame en X: [@luis_eu](https://x.com/luis_eu).

Criterios de merge:
- ¿Es realmente SOTA o es nivel blog 2020?
- ¿Funciona para un founder LATAM, no solo gringo?
- ¿El agente puede ejecutarlo sin manos humanas?
- ¿Tiene CTA claro al final? (output específico)
