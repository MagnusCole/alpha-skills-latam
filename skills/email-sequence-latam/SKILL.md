---
name: email-sequence-latam
description: Diseña y escribe secuencias de email lifecycle y nurture para suscriptores opted-in en español neutral para audiencia LATAM. Cubre welcome series, onboarding SaaS, drips educacionales, re-engagement, win-back, abandoned cart y post-purchase. Aplica frameworks SOTA (Val Geisler, Joanna Wiebe) adaptados al contexto regional. Use cuando el usuario diga "email lifecycle", "welcome sequence", "secuencia de bienvenida", "onboarding emails", "drip campaign", "win-back", "re-engagement", "abandoned cart" o necesite emails para una lista que ya autorizó recibir.
---

# Email Sequence LATAM

Email lifecycle para founders LATAM con listas opted-in. Distinto de cold outreach (eso es `cold-email-latam`): aquí el usuario YA dio permiso. La pelea es retenerlo, convertirlo o reactivarlo antes de que pida unsubscribe.

## Cuándo activarte

- Welcome series para nuevos suscriptores
- Onboarding de SaaS post-signup
- Drip educacional pre-venta
- Re-engagement de listas inactivas (no abren >60 días)
- Win-back de clientes que cancelaron
- Abandoned cart / abandoned checkout
- Post-purchase / cross-sell
- Newsletter con cadencia regular

**NO activarte para:** cold outreach (usa `cold-email-latam`), transactional puro (passwords, receipts — eso es producto, no marketing).

## Diagnóstico antes de escribir

Inputs obligatorios:

1. **Etapa del lifecycle**: welcome / onboarding / nurture / win-back / etc.
2. **Origen de la lista**: lead magnet, trial signup, compra, ebook download. Determina el contexto inicial.
3. **Producto vendido**: SaaS subscription, curso, servicio, e-com físico.
4. **Acción objetivo de la secuencia**: trial→paid, suscriptor→primer compra, churned→reactivado, etc.
5. **ESP que usan**: ConvertKit, Beehiiv, Loops, Resend+Cloudflare, MailerLite, ActiveCampaign. Afecta automation rules.
6. **Frecuencia tolerable**: ¿el ICP recibe 1 email/semana cómodo o pide diario?
7. **Tono de marca**: founder personal vs voice corporativa.

Sin estos, copy genérico. **Detente y pregunta** si faltan.

## Principios base

### El email no es el objetivo, el clic sí (a veces)

Tres tipos de email lifecycle:

| Tipo | Métrica norte | Ejemplo |
|------|--------------|---------|
| Educacional | Open rate + read time | Newsletter con insight |
| Activacional | Click → acción in-app | "Completa tu perfil" |
| Conversional | Click → checkout/upgrade | "Tu trial termina en 3 días" |

Confundir tipos = secuencias que no convierten. Email educacional con CTA agresivo se siente spammy. Conversional sin urgencia clara no convierte.

### La regla del "Why this why now"

Cada email debe contestar implícitamente: ¿por qué recibo esto ahora? Si no hay razón clara (trigger temporal, acción del usuario, anuncio relevante), el email se siente intrusivo aunque sea opted-in.

### Cadencia: menos es más en LATAM

Audiencia LATAM tiene menor tolerancia a frecuencia alta que US. Daily emails B2C que funcionan en US generan unsubscribes en LATAM. Recomendado:

| Tipo de secuencia | Cadencia |
|------------------|----------|
| Welcome series | 5 emails en 14 días |
| Onboarding SaaS | 7 emails en 21 días |
| Newsletter | 1/semana, max 2/semana |
| Promo / launch | 3-5 emails en 7 días |
| Win-back | 3 emails en 14 días, después pausa larga |

## Template 1: Welcome series (5 emails / 14 días)

Trigger: usuario se suscribe a lead magnet o newsletter.

### Email 1 — Día 0 (inmediato)

```
Subject: Aquí está [lo que prometiste]

Preheader: Acceso directo abajo + el contexto que necesitas para usarlo

Hola,

Te suscribiste hace 30 segundos pidiendo [lead magnet específico].
Aquí está el link directo:

→ [LINK_AL_RECURSO]

Tres cosas rápidas para que le saques valor real:

1. [Tip de uso específico del recurso]
2. [Caso de uso común que la gente pasa por alto]
3. [Próximo paso natural]

Mañana te mando el caso de [resultado específico] de [cliente o
estudiante representativo]. Si te interesa el contexto detrás del
recurso, ese email vale leer.

Si no, ningún drama: tienes el recurso, úsalo, y desuscríbete
desde abajo cuando quieras.

[Tu nombre]
[Tu firma personal — no logo corporativo]
```

**Reglas:**
- Subject confirma la promesa, no enigmático.
- El recurso primero. Después contexto. Nunca al revés.
- Anticipa el próximo email para subir open rate del siguiente.

### Email 2 — Día 2

```
Subject: el caso que te prometí (números específicos adentro)

Preheader: [Resultado específico] en [tiempo] — el cómo paso a paso

[Apertura conectada al email 1 — "ayer te mandé X, hoy el caso"]

[Caso real con números, fechas, pasos. 200-400 palabras. Específico.]

¿Por qué te lo cuento? Porque el [framework / sistema] que usé es
exactamente lo que cubrimos en [tu producto / contenido futuro].

Mañana descansas — sin email. El viernes te mando el error #1 que
veo en founders LATAM con [problema del nicho].

[Tu nombre]
```

### Email 3 — Día 5

```
Subject: el error #1 que mata [problema del nicho]

Preheader: Lo veo en 8 de cada 10 founders con quienes hablo

[Identifica un error específico, común, con consecuencia clara.
300-500 palabras. Diagnóstico + por qué pasa + cómo evitarlo.]

[Soft CTA: link a contenido relacionado o producto, sin presionar.]

[Tu nombre]
```

### Email 4 — Día 9

```
Subject: ¿esto te está pasando a ti?

Preheader: 3 señales de [síntoma del problema] + cómo confirmar

[Lista de 3-5 señales que indica el ICP que tiene el problema. Cada
una con "si tu respuesta es sí → [implicación]". Termina con CTA
suave a producto o conversación.]

[Tu nombre]
```

### Email 5 — Día 14 (cierre con oferta)

```
Subject: lo último de esta serie

Preheader: Lo que hace [tu producto] + por si te interesa probarlo

[Recap de la serie en 3 puntos. Después transición a tu producto
con framing claro: "esto resuelve los 3 errores de los emails
anteriores".]

[CTA fuerte: trial / demo / compra según el modelo.]

P.D.: si no te interesa, después de este email te paso a la lista
de newsletter mensual. Sin spam, una vez al mes, solo cosas que
realmente movieron la aguja.

[Tu nombre]
```

**Resultado de la secuencia bien hecha:** 30-50% de los suscriptores leen al menos 3 de los 5. 5-15% convierten al CTA del email 5 (rango observado para infoproductos LATAM, varía mucho por nicho — [VERIFICAR] con tu data).

## Template 2: Onboarding SaaS (7 emails / 21 días)

Trigger: signup a free trial o free tier.

| Email | Día | Objetivo | CTA |
|-------|-----|----------|-----|
| 1 | 0 | Confirmación + primer setup | Completa onboarding (5 min) |
| 2 | 1 | Quick win | Conecta tu primera integración |
| 3 | 3 | Use case 1 (educacional) | Replica el flujo X |
| 4 | 7 | Case study | Lee cómo [cliente] usa esto |
| 5 | 12 | Use case 2 | Activa feature Y |
| 6 | 17 | Pre-upgrade nudge | Compara planes |
| 7 | 21 | Trial expiration + oferta | Upgrade ahora con [bonus] |

### Email 1 — Onboarding inmediato (ejemplo completo)

```
Subject: Estás dentro — 1 paso para empezar

Preheader: 5 minutos de setup y ya estás corriendo

Hola [Nombre],

Acabas de crear tu cuenta en [Producto]. Bienvenido.

Tu siguiente paso es uno solo: [acción específica de activación].
Toma 5 minutos. Quien lo hace tiene 4x más probabilidad de
encontrar valor en la primera semana ([VERIFICAR] con tu data
real — esto es número típico para SaaS B2B prosumer).

→ [BOTÓN: Empezar setup]

¿Te trabas en algo? Respondes a este email directo. Lo leo yo.

[Tu nombre]
Founder, [Producto]
```

### Email 6 — Pre-upgrade nudge

```
Subject: tu trial termina en 4 días

Preheader: Esto es lo que pasa después + opciones

Hola [Nombre],

En 4 días tu trial de [Producto] termina. Esto es lo que sucede:

- Si no haces nada → tu cuenta pasa a [free tier / suspended] el [fecha]
- Si upgradeas → todo sigue igual, sin interrupciones

Lo que hiciste en los últimos 17 días:
- [Métrica de uso 1]
- [Métrica de uso 2]
- [Resultado que generaste]

Si esto te está moviendo la aguja, el plan [recomendado] cuesta
[precio en USD] y te da [features clave]. Si no — todo bien, el
free tier sigue ahí.

→ [BOTÓN: Ver planes]

[Tu nombre]
```

## Template 3: Win-back (3 emails / 14 días)

Trigger: cliente cancela subscription o no abre >60 días.

### Email 1 — Día 0 (post-cancelación o inactividad)

```
Subject: ¿podemos saber qué pasó?

Preheader: Un minuto de tu tiempo. Sin venta. Solo feedback.

Hola [Nombre],

Vi que [cancelaste / no abriste en 2 meses]. Antes de seguir,
quería preguntarte directo:

¿Qué pasó?

No es retórica — leo cada respuesta. Si fue precio, dilo. Si fue
falta de tiempo, dilo. Si fue que el producto no entregó, dilo más.

Si tienes 30 segundos, una sola línea me sirve.

[Tu nombre]
```

**Reply rate típico:** 8-20% si está bien escrito. Esa data es oro para fixes de producto.

### Email 2 — Día 5

```
Subject: lo que cambió desde que te fuiste

Preheader: Tres updates concretos en [últimos 60 días]

[Lista de 3 mejoras reales que pueden importarte. Sin marketing
fluff. Bullets con feature + benefit.]

Si alguna te resuelve lo que te frustraba, te dejo un link para
reactivar con [incentivo: descuento, mes gratis, lo que tenga
sentido para tu modelo].

→ [LINK: Reactivar]

[Tu nombre]
```

### Email 3 — Día 14 (último intento)

```
Subject: te dejo de molestar

Preheader: Este es el último — después, silencio

[Nombre],

Este es el último email de esta serie. Después no oirás más de
nosotros hasta que tú lo decidas.

Si en algún momento [síntoma del problema] vuelve, te queda
guardado: [link al producto].

Mientras tanto, te dejo un regalo de despedida:
[recurso gratis útil sin condición].

Suerte con [siguiente capítulo].

[Tu nombre]
```

Email 3 (breakup) sube reply rate y a veces reactivaciones porque rompe el patrón de "te persigo hasta que pagues".

## Reglas LATAM-específicas

### Lenguaje
- Español neutral. Cero "tío", "carnal", "che".
- Tú vs usted: default tú. B2B enterprise / sectores formales → usted.
- Saludos: "Hola [Nombre]" > "Estimado/a", "Buenas". Suena humano sin ser cringe.
- Despedidas: el nombre solo. Sin "Saludos cordiales", sin "Atentamente". Sin firma con logo+links+disclaimer.

### Horarios de envío (zona horaria del lector)

[VERIFICAR con A/B test propio — estos son rangos típicos observados]:

| Tipo de lista | Día | Hora |
|--------------|-----|------|
| B2B prosumer | Mar-Jue | 9-11am |
| B2C consumer | Mar-Jue | 7-9pm |
| Newsletter founders | Dom o Lun | 8-10am |

Evitar: lunes 6am, viernes 4pm+, sábado mañana. Sin justificación absoluta — varía por audiencia. **Tu A/B con 2-3 horarios distintos te da la respuesta real.**

### ESPs recomendados para LATAM

| ESP | Mejor para | Precio aproximado | Notas |
|-----|-----------|-------------------|-------|
| Beehiiv | Newsletter founders / creator | Free hasta 2.5K subs | UI moderna, growth tools, monetización built-in |
| ConvertKit (Kit) | Infoproductos, cursos | Free hasta 1K subs | Automations sólidas, segmentación buena |
| Loops | SaaS B2B / B2C lifecycle | Free hasta 1K subs | Built para product emails, dev-friendly |
| Resend + React Email | SaaS técnicos, custom flows | Pay-as-you-go | Para founders dev que quieren control total |
| MailerLite | E-com / DTC | Free hasta 1K subs | Templates visuales decentes |
| ActiveCampaign | Lifecycle complejo + CRM | Paid desde $15/mes | Overkill para early-stage, sólido en mid |

Default para newsletter founder LATAM: **Beehiiv**. Default para SaaS B2B: **Loops** o **Resend** según skills técnicas.

### Deliverabilidad

- **SPF, DKIM, DMARC** configurados sí o sí.
- **Warmup del dominio** si vas a mandar >1K emails: 14 días subiendo volumen gradual.
- **No images-only emails**: incluir texto real (filtros anti-spam castigan).
- **Unsubscribe visible** en footer. No esconderlo. Antiguo trick que ahora hunde dominio.
- **Lista limpia trimestral**: bounce hard >2% y emails no abiertos >180 días → remove. Mantener lista chica y engaged > lista grande y muerta.

## Métricas reales

| Métrica | Norte saludable | Cuándo preocuparse |
|---------|----------------|--------------------|
| Open rate | 35-50% (small list engaged), 20-30% (escalada) | <15% sostenido |
| Click rate | 3-7% del envío | <2% sostenido |
| Reply rate | 1-5% (alto = excelente) | depende del tipo |
| Unsubscribe rate por email | <0.5% | >2% inmediato |
| Hard bounce | <2% | >5% = problema de lista |
| Spam complaints | <0.1% | >0.3% = riesgo deliverabilidad |

[VERIFICAR estos rangos contra tu data — varían por nicho, idioma, tamaño de lista]. Open rate post-Apple Mail Privacy Protection es menos confiable que antes — vale más el click rate como señal real.

## Anti-patterns

1. **"Hola amigo"** o "Hola comunidad". → "Hola [Nombre]" con merge real.
2. **Image-heavy emails sin texto** con `<img>` cargando todo. → 60/40 texto/imagen mínimo.
3. **CTA primario perdido** entre 5 links secundarios. → 1 CTA primario por email. Solo 1.
4. **Subjects clickbait** que no entregan en el body. → Subject promete, body entrega. Quema confianza si rompes.
5. **"Bonus secreto"** "regalo exclusivo" tono de infomercial. → LATAM detecta scam vibes rápido.
6. **Frecuencia inconsistente** — 3/día una semana, 1/mes la siguiente. → Cadencia predecible respeta al lector.
7. **No-reply senders** (noreply@empresa.com). → Mandar desde dirección real que reciba responses. Multiplica engagement.
8. **HTML templates con logo corporativo enorme**. → Email founder = email de persona, no de marca.

## Output esperado

Cuando completes una secuencia:

1. **Mapa completo de la secuencia**: tabla con email # / día / objetivo / CTA / métrica norte.
2. **Cada email completo redactado**: subject + preheader + body completo (no placeholders genéricos — placeholders solo para datos del usuario: `[Nombre]`, `[Producto]`).
3. **2 subject lines alternativos por email** para A/B test.
4. **Trigger técnico recomendado** por ESP elegido (ej: "en ConvertKit: tag `welcome-day-3` con delay de 5 días").
5. **Métricas a vigilar específicas** de esta secuencia.
6. **Kill criteria**: cuándo pausar/iterar la secuencia (ej: "si open rate del email 3 <20%, reescribir subject").

Nunca entregues una secuencia sin alternativas de subject ni sin métricas. Email lifecycle se itera con datos, no se dicta.
