# Backlog v0.2 — Skills a construir

Cada skill aquí tiene **criterios de aceptación verificables**. El agente debe leer el SKILL.md de v0.1 (ej: `skills/copywriting-latam/SKILL.md`) como referencia de estilo, tono, longitud y rigor antes de escribir.

**Regla de oro:** si el skill que entregas suena a blog post de "10 tips for X", rechazo. Las v0.1 son la barra.

---

## Prioridad 1 (siguientes a construir)

### P1.1 — `email-sequence-latam`

**Qué hace:** secuencias de email lifecycle/nurture para suscriptores **ya opted-in** (NO cold outreach — eso es `cold-email-latam`). Cubre welcome series, onboarding (SaaS), educación, re-engagement, win-back, abandoned cart, post-purchase.

**Triggers en description:** "email lifecycle", "welcome sequence", "secuencia de bienvenida", "onboarding emails", "win-back", "drip campaign", "newsletter".

**Criterios de aceptación:**
- [ ] Frontmatter válido (`name`, `description` ≤1024 chars, tercera persona, triggers concretos)
- [ ] Sección "Cuándo activarte" con bullets explícitos
- [ ] Diagnóstico obligatorio antes de escribir (mínimo 5 inputs requeridos)
- [ ] Mínimo 3 templates de secuencia completos: welcome (5 emails), onboarding SaaS (7 emails), win-back (3 emails)
- [ ] Cada email incluye: subject, preheader, body completo (no placeholders genéricos)
- [ ] Reglas LATAM-específicas: idioma neutral, horarios de envío por país, ESP recomendados (Beehiiv, ConvertKit, Loops, Resend con Cloudflare)
- [ ] Métricas reales a trackear (open rate, click rate, reply rate, churn de lista)
- [ ] Anti-patterns (mín 6)
- [ ] Sección "Output esperado" con 6+ entregables
- [ ] <500 líneas total
- [ ] Cero emojis salvo en ejemplos donde sean parte del copy intencional
- [ ] Cero "I can help with" / "you can" — tercera persona consistente
- [ ] Compara contra `skills/cold-email-latam/SKILL.md` para no duplicar contenido

**Referencias permitidas (no las inventes — destila):** Val Geisler, Joanna Wiebe (Copyhackers), April Dunford, ConvertKit playbooks.

---

### P1.2 — `paid-ads-latam`

**Qué hace:** estrategia y ejecución de Meta Ads + Google Ads para founders LATAM. Cubre estructura de campañas, audiencias, creativo, copy, presupuestos realistas, CPLs LATAM por país/vertical, scaling, kill criteria.

**Triggers:** "paid ads", "Meta Ads", "Google Ads", "Facebook ads", "campaña de anuncios", "ROAS", "CPA", "anuncios pagados".

**Criterios de aceptación:**
- [ ] Frontmatter válido
- [ ] Diferencia clara entre Meta (top-mid funnel) y Google (bottom funnel)
- [ ] Estructura de campañas: CBO vs ABO, AAA (Advantage+) cuándo sí cuándo no
- [ ] Audiencias: lookalike, interest, retargeting, exclusiones críticas
- [ ] Tabla de **CPLs realistas LATAM 2025-2026** por país (México, Argentina, Colombia, Perú, Chile, Brasil) y por vertical (SaaS B2B, infoproducto, e-com, services). Si no tienes el dato, dilo — no inventes.
- [ ] Kill criteria por etapa de campaña (cuándo matar a las 48h, 7 días, 14 días)
- [ ] Pixel + Conversions API (server-side) setup obligatorio
- [ ] iOS14+ realities (post-ATT)
- [ ] Anti-patterns mín 6
- [ ] Output: campaña-tipo lista para implementar con estructura adsets, ad copy en español neutral, hooks de creativo
- [ ] <500 líneas

**Crítico:** si no sabes un dato (ej: CPL exacto Perú 2026 SaaS B2B), escribir "rango observado en mercado" o "consultar benchmark actualizado", **no inventar números específicos**. La credibilidad del repo depende de esto.

---

### P1.3 — `pricing-strategy-latam`

**Qué hace:** diseño y optimización de pricing para SaaS, cursos, servicios LATAM. Cubre value metric, tiers, anchoring, psychological pricing, dolarización, métodos de Van Westendorp y Gabor-Granger para validación.

**Triggers:** "pricing", "cómo cobrar", "tiers", "value metric", "subir precios", "price increase", "freemium vs paid".

**Criterios de aceptación:**
- [ ] Diferenciar: SaaS subscription / curso one-time / servicios high-ticket
- [ ] Value metric framework (per seat, per usage, per outcome) con ejemplos LATAM
- [ ] Tabla de pricing benchmarks LATAM por vertical (sin inventar — rangos observados o "consultar benchmark")
- [ ] Anchoring: cómo construir 3 tiers para vender el del medio
- [ ] Van Westendorp price sensitivity meter (cómo aplicarlo con 30-50 respuestas)
- [ ] Dolarización: cuándo USD primario vs local
- [ ] Métodos de pago LATAM por ticket (referenciar tabla en `landing-page-latam`, no duplicar)
- [ ] Price increase playbook (cómo subir precios a clientes existentes sin churn)
- [ ] Anti-patterns mín 6
- [ ] Output: pricing page draft + script de email de price increase + survey de Van Westendorp listo

---

## Prioridad 2 (después de P1)

### P2.1 — `launch-strategy-latam`
Lanzamiento de producto/feature. Product Hunt + audiencias hispanohablantes, waitlist building, momentum post-launch. Crítico: ProductHunt en LATAM tiene menos peso que en US — Twitter/X founder LATAM + Hacker News + Reddit son canales reales.

### P2.2 — `competitive-intel-latam`
Battlecards, win/loss, posicionamiento contra competidores locales y gringos. Específico para LATAM: el competidor del founder no siempre es Salesforce, es la hoja de cálculo + WhatsApp.

### P2.3 — `marketing-psychology-latam`
Sesgos cognitivos aplicados a marketing en cultura LATAM. Específico: el rol de aval/recomendación personal en LATAM es 3x más fuerte que en US (decisión por confianza > decisión por feature).

---

## Reglas para el agente que construya

1. **Lee 2 skills v0.1 antes de escribir** (mínimo `copywriting-latam` y `landing-page-latam`). Mismo formato, mismo tono, mismo nivel de specificity.
2. **Nunca inventes datos.** Si no sabes un número, marca como `[VERIFICAR]` o usa rangos cualitativos.
3. **Español neutral siempre.** Cero "boludo", "carnal", "joder".
4. **Tercera persona en description.** Cero "I can", "you can".
5. **<500 líneas por skill.** Si crece, split en archivos referenciados.
6. **PR por skill, no batch.** Branch: `feat/skill-<nombre>`. Un skill = un PR.
7. **PR description debe incluir:**
   - Checklist de criterios de aceptación marcados
   - Decisiones tomadas (ej: "decidí cubrir solo SaaS no e-com porque...")
   - Datos que verificaste vs marcaste como `[VERIFICAR]`
   - Skills que linké en relación cruzada
8. **NO actualizar el README.md tú.** Solo agrega tu skill bajo `skills/<name>/SKILL.md`. El owner agrega la línea a la tabla manualmente al merge.
9. **NO agregar dependencias externas.** Skills son markdown puro.
10. **Self-review antes de PR:** lee tu output completo. ¿Suena a blog 2020 o a SOTA destilado? Si dudas, reescribe.

---

## Anti-targets (skills que NO queremos)

- `social-media-101-latam` — genérico, ya hay 1000 blogs
- `content-marketing-basics-latam` — ídem
- `seo-fundamentals-latam` — ídem
- Cualquier skill que empiece con "fundamentos de" o "introducción a"

El repo es **SOTA destilado**, no curso introductorio.
