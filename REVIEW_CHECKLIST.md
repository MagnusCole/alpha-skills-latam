# Review Checklist — para PRs de skills

Cuando me traigas un PR (Luis copia el link aquí y dice "revisa PR #X"), aplico este checklist en orden. Rechazo (request changes) o approve con cambios menores. No merge sin pasar todo.

## Pase 1: Estructura (rechazo automático si falla)

- [ ] Archivo en `skills/<name>/SKILL.md` (no otra ubicación)
- [ ] Frontmatter YAML válido (`name`, `description`)
- [ ] `name`: kebab-case, ≤64 chars, sin `anthropic`/`claude`/`openai`
- [ ] `description`: tercera persona, ≤1024 chars, **incluye triggers concretos**
- [ ] Cero modificaciones a otros skills (cada PR = un skill)
- [ ] Cero modificaciones a README.md (eso lo hace owner al merge)

Si falla cualquiera: **request changes con comentario inline**, no review más.

## Pase 2: Calidad del contenido

### Voz y tono
- [ ] Tercera persona consistente. Cero "I can", "you can", "let me".
- [ ] Español neutral. Cero modismos regionales fuertes.
- [ ] Tono: experto opinado, no asistente complaciente.
- [ ] Cero filler: "es importante", "vale la pena considerar", "muchas veces".
- [ ] Cero emojis salvo en ejemplos donde sean parte intencional del copy.

### Specificity
- [ ] ICP/audiencia definida explícitamente (no "emprendedores en general").
- [ ] Datos: números concretos cuando hay, `[VERIFICAR]` cuando no. **Cero números inventados.**
- [ ] Ejemplos: reales o claramente etiquetados como representativos.
- [ ] Anti-patterns concretos (mín 5-6), no genéricos.

### Estructura
- [ ] Sección "Cuándo activarte" con bullets explícitos.
- [ ] Sección "Diagnóstico antes de [acción]" con inputs requeridos.
- [ ] Sección "Output esperado" con 5+ entregables específicos.
- [ ] H2/H3 lógicos, no walls of text.
- [ ] <500 líneas total.

## Pase 3: Comparación contra v0.1

Tomar `skills/copywriting-latam/SKILL.md` como vara. El PR debe matchear o superar:

- [ ] Nivel de rigor (¿hay opiniones específicas o solo descripciones?)
- [ ] Densidad de información por línea
- [ ] Anti-patterns concretos
- [ ] Tablas/listas accionables (no muros de texto)

Si el PR se siente "menos sustancia" que v0.1 → **request changes con razón específica**.

## Pase 4: Cross-references

- [ ] Si el skill toca tema que ya cubre otro (ej: pricing menciona métodos de pago), referencia el otro skill en vez de duplicar.
- [ ] Si toca CTA/conversión, menciona `copywriting-latam`.
- [ ] Si toca formato output landing, menciona `landing-page-latam`.

## Pase 5: PR description del agente

El agente debe haber escrito:
- [ ] Checklist de criterios de aceptación del backlog marcados
- [ ] Decisiones tomadas con razón
- [ ] Datos marcados `[VERIFICAR]` listados explícitamente
- [ ] Auto-review confirmando que leyó 2 skills v0.1 antes de escribir

Si el agente no incluyó esto: request changes pidiéndolo.

## Decision matrix

| Pase 1 falla | Reject inmediato. No review más. |
| Pase 2 falla en 3+ ítems | Request changes con lista específica |
| Pase 3 falla (calidad < v0.1) | Request changes con ejemplos de qué reforzar |
| Pase 4 falla | Comentario inline, approve después de fix |
| Pase 5 falla | Comentario pidiendo PR description completa, no bloquea técnicamente |
| Todos pasan | **Approve + merge en main** + actualizar README.md con línea en tabla de skills + git tag si es milestone |

## Comentarios estilo

- Específico: "línea 47: 'transforma tu vida' es vago, propón resultado medible"
- No vago: "esta sección no convence" → mal
- Con propuesta cuando sea posible: "cambiar X por Y porque Z"
- Sin elogios falsos al inicio. Direct.
