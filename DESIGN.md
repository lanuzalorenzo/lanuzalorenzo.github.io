---
name: lanuzalorenzo.github.io
description: Perfil profesional de arquitectura de software, DevSecOps y Cloud Security
colors:
  paper: "#07131e"
  paper-deep: "#0e2a47"
  surface: "color-mix(in srgb, #0e2a47 72%, #07131e)"
  surface-deep: "color-mix(in srgb, #07131e 82%, #000)"
  ink: "#f8fafc"
  muted: "#a3b8c9"
  accent: "#38bdf8"
  accent-hover: "#7dd3fc"
  accent-dark: "#0369a1"
  line: "color-mix(in srgb, #38bdf8 16%, #0e2a47)"
  line-strong: "color-mix(in srgb, #38bdf8 60%, #0e2a47)"
  state-valid: "#6ee7b7"
  state-partial: "#fde68a"
  state-design: "#93c5fd"
  state-pending: "#cbd5e1"
typography:
  display:
    fontFamily: "Avenir Next, Avenir, Segoe UI, sans-serif"
    fontSize: "clamp(72px, 9.1vw, 122px)"
    fontWeight: 760
    lineHeight: 0.82
    letterSpacing: "-0.09em"
  section:
    fontFamily: "Avenir Next, Avenir, Segoe UI, sans-serif"
    fontSize: "clamp(36px, 4.6vw, 56px)"
    fontWeight: 680
    lineHeight: 1.02
    letterSpacing: "-0.07em"
  quote:
    fontFamily: "Georgia, Times New Roman, serif"
    fontStyle: italic
    fontWeight: 400
  lead:
    fontFamily: "Avenir Next, Avenir, Segoe UI, sans-serif"
    fontSize: "22px"
    fontWeight: 600
    lineHeight: 1.5
    letterSpacing: "-0.04em"
  body:
    fontFamily: "Avenir Next, Avenir, Segoe UI, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.65
  small:
    fontFamily: "Avenir Next, Avenir, Segoe UI, sans-serif"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: 1.65
  label:
    fontFamily: "Avenir Next, Avenir, Segoe UI, sans-serif"
    fontSize: "11px"
    fontWeight: 750
    letterSpacing: "0.15em"
  nav:
    fontFamily: "Avenir Next, Avenir, Segoe UI, sans-serif"
    fontSize: "12px"
    fontWeight: 650
    letterSpacing: "0em"
rounded:
  none: "0"
  tag: "4px"
  full: "50%"
  pill: "999px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "12px"
  lg: "16px"
  xl: "24px"
  "2xl": "32px"
  "3xl": "48px"
  "4xl": "64px"
components:
  button-primary:
    backgroundColor: "{colors.paper-deep}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "0 19px"
    height: "48px"
  button-primary-hover:
    backgroundColor: "{colors.surface-selected}"
  button-quiet:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "0 19px"
    height: "48px"
  card:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.none}"
    padding: "22px"
  nav-link:
    textColor: "{colors.muted}"
    typography: "{typography.nav}"
---

# Sistema visual: lanuzalorenzo.github.io

## Overview

**Idea rectora: "el plano de una instalación".**

La web se lee como la documentación de un sistema: fondo navy profundo, superficies planas para agrupar, una sola tinta clara, un cian que señala lo activo y nada más, y líneas finas que ordenan sin decorar. No hay tarjetas flotantes, sombras difusas ni radios de tarjeta: hay superficies (`surface`, `surface-deep`), bandas, separadores y una retícula que se ve. La densidad es alta y la jerarquía se construye con tamaño, contraste y espacio, no con color.

La marca aparece poco y siempre como firma: el retrato, el punto cian del estado, el monograma. El protagonismo lo lleva el contenido.

**Características clave:**
- Un solo tema, oscuro. No hay variante clara; la impresión es otra superficie y tiene su hoja.
- Un solo acento. El cian ilumina, no compite.
- El contenedor es recto; el radio se queda en etiquetas, píldoras y controles.
- Titular en sans. El remate en serif itálica es una firma única: solo el titular del perfil.

## Colors

Paleta fría de dos profundidades y un acento cian. Todo lo demás se deriva con `color-mix`.

### Primary
- **Cian de señal** (`#38bdf8`): el único acento. Enlaces, bordes de control, enlace activo y el punto de la marca. Sobre el fondo da 8,75:1.
- **Cian claro** (`#7dd3fc`): hover y enlaces sobre superficie. No es un segundo acento: es el mismo, iluminado.
- **Cian profundo** (`#0369a1`): bordes y degradados. Nunca texto pequeño: 3,16:1.

### Neutral
- **Navy de fondo** (`#07131e`): el plano. Toda la página.
- **Navy elevado** (`#0e2a47`): superficie de tarjetas y visuales.
- **Tinta** (`#f8fafc`): texto principal, 17,91:1 sobre el fondo.
- **Gris azulado** (`#a3b8c9`): texto secundario, 9,15:1 sobre el fondo.

### Estados (no son paleta)
- **Validado** (`#6ee7b7`), **Parcial** (`#fde68a`), **Diseño** (`#93c5fd`), **Pendiente** (`#cbd5e1`): tiñen la insignia de una fila de resultado —texto y fondo al 18 % (`--state-*-bg`)— y nada más. Nunca en fondos de página, sección o tarjeta, bordes, títulos ni controles. Las guías de `ia.html` no llevan insignia. «Runbook preparado» se muestra como «Diseño · runbook listo» y usa el color de Diseño.

### Reglas con nombre
**La regla del acento único.** El cian no se usa dos veces en el mismo bloque con dos funciones distintas. Si hay que distinguir algo más, se distingue con tamaño, peso o espacio.

**La regla del hex prestado.** Un color nuevo no se escribe: se deriva con `color-mix` de los tokens. Un hex suelto en el CSS es una fuga de la identidad.

## Typography

**Display y cuerpo:** Avenir Next, con Avenir y Segoe UI de reserva.
**Remate:** Georgia, con Times New Roman de reserva, siempre en itálica y solo en la firma del perfil.

**Carácter:** la sans sostiene la lectura y da la voz técnica; la serif itálica marca una sola vez la firma de la sección de perfil y no se repite en el resto de titulares.

### Hierarchy
- **Display** (760, `clamp(72px, 9.1vw, 122px)`, 0.82, -0.09em): titular de portada. Máximo dos líneas.
- **Section** (680, `clamp(36px, 4.6vw, 56px)`, 1.02, -0.07em): titular de sección.
- **Lead** (600, 22px, 1.5, -0.04em): primer párrafo, el que resume.
- **Body** (400, 15px, 1.65): prosa. Medida de 45–75 caracteres.
- **Small** (400, 12–14px): apoyo, notas, detalles de una fila.
- **Label** (750, 11px, 0.15em, caja alta): antetítulo, botón, índice, banda, rótulo de familia y rótulos del gráfico.

### Reglas con nombre
**La regla del suelo de 11 px.** Un texto que hay que leer no baja de 11 px; en móvil, de 12. Por debajo solo hay textura, y la textura se puede borrar sin perder nada.

**La regla del remate.** El titular del perfil empieza en sans y termina en serif itálica; el resto de titulares van enteros en sans. La serif no se repite sección a sección.

## Layout

Marco de contenido del paquete de identidad (`.frame`): hasta 1440 px de ancho, con 40 px de margen por lado en escritorio, 24 px a 850 y 20 px a 620; por encima de 1520 px de ventana mide 1440 y por debajo, la ventana menos 80 px. Las secciones alternan tres tonos: `paper` en el plano, `paper-deep` en experiencia y `surface-deep` en proyectos. Separan bloques sin añadir cajas.

- El margen lateral mínimo es 24 px a 850 y 20 en móvil.
- A 900, el índice de proyectos pasa a una sola columna.
- A 850 el encabezado se estrecha y la portada mantiene dos columnas, con el gráfico más pequeño.
- A 620 la portada pasa a bloque y las rejillas de dos y tres columnas caen a una, salvo la de métricas, que se queda en tres.
- La fila de trayectoria pasa de tres columnas a dos a 620.
- El aire entre secciones va de 64 a 96 px; en móvil baja a 64–70.
- La proximidad agrupa antes que el borde: si dos cosas van juntas, se acercan.

## Elevation & Depth

No hay sombras difusas de color. La profundidad se construye por tono —`paper`, `paper-deep`, `surface` y `surface-deep`—, por anillos de 0 desenfoque en el retrato y el núcleo del gráfico, y por un halo radial de acento que aparece una vez por vista.

### Shadow Vocabulary
- **Anillo de retrato** (`0 0 0 7px paper, 0 0 0 8px color-mix(line 75%, transparent)`): separa la foto del fondo sin elevarla.
- **Anillo del núcleo** (`0 0 0 13px color-mix(accent 16%, transparent)`): marca el centro del gráfico.
- **Sombra de apoyo** (`0 22px 60px #020a12aa`): solo bajo el núcleo del gráfico, para despegarlo del halo.

### Regla con nombre
**La regla del halo único.** El halo radial de acento es la firma de profundidad y aparece una vez por vista. Sobre una tarjeta, es decoración.

## Shapes

El contenedor es recto: las bandas, las filas destacadas del índice y las superficies de tarjeta no llevan radio. Las tarjetas usan `surface` y un borde de 1 px con `line`. El radio queda para lo pequeño:

- Etiqueta de módulo: `4px`.
- Píldora de estado o de capa: `999px`.
- Círculo: `50%` en retrato, punto de estado y control redondo.

Ninguna tarjeta lleva radio. Bordes de 1 px con `line` para separar; `line-strong` solo sobre superficies estáticas cuando el borde delimita un control y necesita 3:1; en hover y selección el borde es `accent`. Sin tarjeta dentro de tarjeta. Los rótulos del gráfico son textura: no llevan un dato que no esté en la placa y no bajan de 11 px; si no caben, se acortan o se quitan.

## Components

### Buttons
- **Forma:** recta, sin radio; 48 px de alto y 19 px de relleno lateral.
- **Primary (`button-dark`):** `paper-deep`, borde `line-strong` y tinta clara; en hover pasa a `surface-selected` con borde `accent`. Se eleva 2 px al pasar el ratón.
- **Accent (`button-light`):** relleno `accent` con texto `paper`; un solo CTA de este tipo por página.
- **Quiet:** transparente con borde `line-strong`; al pasar el ratón, `surface-hover` con borde `accent`.
- **Hover / Focus:** el foco es un contorno de 2 px en `accent` con 4 px de separación. Nunca se quita.

### Chips
- **Insignias:** píldora de `999px`, fondo teñido al 18 % (`--state-*-bg`) y texto en el color de estado. Detalle en «El estado».

### Cards / Containers
- **Corner Style:** ninguna.
- **Background:** `surface` sobre `paper`; en interacción, `surface-hover`; en selección, `surface-selected`. `paper-deep` y `surface-deep` hacen de banda.
- **Shadow Strategy:** sin sombra. La profundidad la da el tono y el borde.
- **Border:** 1 px con `line` en tarjetas estáticas; `accent` en hover, foco y selección. La tarjeta de módulo se retiró al aplicar la fila tipo; la fila de proyecto de la portada es una superficie interactiva con nombre, descriptor y flecha.
- **Internal Padding:** 16–24 px según la tarjeta.
- **Sobre la banda:** las filas de proyecto se apoyan sobre `surface-deep`.

### Índice de proyectos
- **Forma:** la portada no escala con el catálogo. Un índice de filas en superficies planas: la aplicación principal ocupa una fila completa, con antetítulo en cian, nombre a 28–40 px y una línea; debajo, los laboratorios en tres columnas con nombre, descriptor de tres palabras y flecha. Cada fila lleva `ui-card` y `ui-card-interactive`, con borde `line` que pasa a `accent` en hover.
- **Sin adornos:** ni filtros, ni píldoras de tecnologías, ni tarjeta dentro de tarjeta. Cada fila tiene un solo destino; el detalle y el diagrama viven en su página.
- **Crecimiento:** un proyecto nuevo es una fila más, no un bloque nuevo.
- **Diagramas:** cada uno vive en la cabecera de su página, en `.page-diagram`, con 560 px de ancho máximo; en la portada solo queda el del hero. El SVG no lleva texto: los rótulos son HTML posicionado sobre él, a 11 px, y por debajo de 620 se quedan solo los títulos.
- **Medida:** a 900 el índice pasa a una sola columna.

### Navigation
- **Global:** la cabecera enlaza los destinos con URL propia —Portfolio de seguridad, Comicteca, EcommerceApi, eventos-api, IA aplicada y Biblioteca— y «Contacto». La marca es el enlace al inicio: `/` desde una página de detalle y `#inicio` en la portada; no hay un enlace «Inicio» aparte. En la portada, «Contacto» es `#contacto`; desde una página de detalle, `/#contacto`. El resto de secciones de la portada no se enlazan desde la cabecera.
- **Local:** la portada lleva tras el hero un índice «En esta página» con Perfil, Experiencia, Proyectos y Contacto, numerados como los antetítulos; es la vía para saltar entre las secciones de la portada. La sección visible se marca en tinta clara con línea cian, como el destino activo de la cabecera.
- **Style:** enlaces de 12 px y peso 650 en gris azulado. El activo va en tinta clara con una línea cian de 2 px sobre el borde del encabezado; sin subrayado de texto.
- **Llegada:** al abrir una URL con ancla, el salto inicial es instantáneo y el bloque destino queda alineado bajo la cabecera y como punto de partida de la navegación por teclado. Los clics posteriores sí usan el desplazamiento suave.
- **Mobile:** botón redondo de 44×44 que abre el menú; el foco se mantiene visible.

### Fila de trayectoria
- **Forma:** tres columnas —fecha, puesto, control— separadas por una línea de 1 px; a 620 quedan dos.
- **Estado:** el control redondo cambia de borde y el contenido se abre debajo sin mover la fila.
- **Uso:** solo la trayectoria de la portada. Las páginas de artefacto usan la fila tipo descrita en «Fila tipo».

## Gramática de página

**Alcance.** Esta gramática es la de las cinco páginas de detalle: `portfolio.html`, `comicteca.html`, `api.html`, `eventos.html` e `ia.html`. Las cinco usan ya la fila de artefacto. La portada (`index.html`) conserva su secuencia propia —hero, índice, ticker, perfil, experiencia, proyectos y contacto— y no adopta esa fila: su índice de proyectos no declara estado.

**Secuencia de bloques.** Las cinco páginas se leen en el mismo orden:

1. **Cabecera de página.** `section-heading`: antetítulo, `h1` en sans, sin remate forzado, y `portfolio-intro` con medida de 62ch —unos 75 caracteres a 15 px—, que es ya el techo de la regla de cuerpo: `ch` mide el cero, no la letra media, y 75ch llevarían la línea a 90 caracteres. El remate serif se reserva a la firma del perfil. El intro dice qué contiene la página y qué significa ahí el estado; si hay página hermana, la enlaza. Si la página tiene diagrama propio, va justo después del intro en `.page-diagram`, con 560 px de ancho máximo.
2. **Barra de control.** `portfolio-controls`: a la izquierda el total en prosa; a la derecha «Desplegar todos». El total cuenta grupos y filas, nunca estados.
3. **Familia.** `lab-label` solo cuando la página mezcla dos naturalezas de artefacto. `ia.html` lo usa para separar «Guías» de «Resultados y límites». El rótulo lleva el token Label y la regla de 1 px va debajo, a 8 px del texto; entre familias quedan 64 px de aire. Sin fondo ni línea encima: la lista la abre la regla del rótulo.
4. **Grupo.** `details.module-group` por tipo, familia, capa o tema, en superficie `surface` con borde `line` (que pasa a `accent` al abrir o al pasar el ratón por la cabecera). El `summary` lleva punto de apertura, título del grupo, número de filas y control `+ / −`. El título nombra el tipo, familia, capa o tema, nunca un estado.
5. **Filas.** `spec-table` con una `spec-row` por artefacto. La fila es la unidad de lectura y la única que declara estado.
6. **Cierre.** `portfolio-cta` con dos enlaces: el repositorio y la fuente completa de la página —guía de lectura, tabla de estado o hoja de ruta.

**Lo que se repite.** La cabecera, la barra de control, el `summary` de grupo, la fila, la insignia y el cierre; el marco `.frame` del paquete, el paso vertical entre secciones y los cortes de 850, 620 y 480 px. Cambia el contenido —títulos, nombres, enlaces y estados—, no la forma.

**Lo que no se repite.** Ni una tarjeta por artefacto, ni un contador por estado, ni una insignia en el título del grupo, ni una insignia de más en la fila, ni un color de estado fuera de su insignia.

**Orden dentro del grupo.** Por número de módulo, por fecha del experimento o por el orden del control en su fuente. Nunca por estado: el estado no ordena ni filtra.

**Tipo y estado pueden coincidir.** Que hoy todos los resultados estén validados o parciales, y todos los límites en diseño o pendiente, no convierte «Resultados» en un grupo por estado. El criterio es la naturaleza del artefacto o el tema; si un grupo solo se puede nombrar con un estado, no es un grupo.

**El tono no forma parte de la gramática.** `portfolio.html` puede mantener `surface-deep` y `comicteca.html`, `api.html`, `eventos.html` e `ia.html` el fondo `paper`; lo común es la estructura, no la banda de color.

### Estado actual

| Página | Agrupa por | Fila | Estado | Contenido |
|---|---|---|---|---|
| `portfolio.html` | capa del modelo (5 grupos) | `spec-row` | insignia, una vez | 12 módulos |
| `comicteca.html` | familia de control (6 grupos) | `spec-row` | insignia, una vez | 23 controles y límites |
| `api.html` | familia de control (5 grupos) | `spec-row` | insignia, una vez | 29 controles y límites |
| `eventos.html` | familia de control (2 grupos) | `spec-row` | insignia, una vez | 16 controles |
| `ia.html` | guías por trabajo y resultados o límites por tema (7 grupos) | `spec-row` | insignia solo en resultados y límites | 9 guías y 14 resultados y límites |

## El estado

**Cada fila de artefacto, una insignia.** El estado se declara una vez y en un solo sitio: la insignia de la fila de artefacto. No aparece en el antetítulo, en el `h1`, en el título del grupo, en el contador, en la barra de control, en el cierre ni en una segunda insignia. Las guías no llevan estado: cuentan el procedimiento, no una validación.

**Los cinco estados.** Validado · Parcial · Runbook preparado · Diseño · Pendiente. «Runbook preparado» se muestra como «Diseño · runbook listo» y nunca como validado. Los matices —«en CI», «en local», «en plantilla», «documental», «+ IaC»— van en el texto de la insignia y no crean un estado nuevo. En `ia.html`, el estado aparece solo en los resultados y límites.

| Estado | Clase | Token | Etiquetas |
|---|---|---|---|
| Validado | `status-validated` | `--state-valid` | `Validado`, `Validado en CI`, `Validado en local`, `Validado en local y CI`, `Validado · documental`, `Validado · uso` |
| Parcial | `status-partial` | `--state-partial` | `Parcial`, `Parcial · local`, `Parcial · PIM`, `Parcial · plantilla` |
| Runbook preparado | `status-design` | `--state-design` | `Diseño · runbook listo` |
| Diseño | `status-design` | `--state-design` | `Diseño`, `Diseño + IaC`, `Diseño · validación estática` |
| Pendiente | `status-pending` | `--state-pending` | `Pendiente`, `Fuera de alcance` |

**La clase fija el estado; la etiqueta no lo deduce.** `Validado en local` se queda en Validado; la clase Parcial usa `Parcial · local`. No se promueve ni degrada ningún estado por la etiqueta. «Fuera de alcance» es la forma de Pendiente cuando el límite es de alcance, no trabajo que falte. La insignia no promete más que la fila.

**El color, en la insignia.** El color de estado tiñe el texto y el fondo de la insignia al 18 % (`--state-*-bg`), con borde transparente. No hay estado en el fondo de una página, sección o tarjeta, en el borde de una fila, en el punto de un grupo, en un título ni en una barra. El color es refuerzo: el texto es el dato y el que lee un lector de pantalla.

**La insignia.** Píldora de `999px`, fondo teñido al 18 % y borde transparente, `4px 10px`, etiqueta de 11 px en escritorio y 12 px a 620, en caja alta y peso 750, `white-space: nowrap` salvo a 480 px o menos, que envuelve si no cabe. El contraste se mide sobre la superficie tintada real, 4,5:1 mínimo. No lleva icono propio ni cambia de forma entre páginas.

**Estados compuestos.** Un texto que une dos estados —una validación con PIM parcial, por ejemplo— no lleva dos insignias ni el color del estado más alto. Se parte en dos filas si cada estado tiene evidencia propia, o se queda con el estado más bajo y el matiz en el texto.

## Fila tipo

La misma fila sirve a `portfolio.html`, `comicteca.html`, `api.html`, `eventos.html` e `ia.html`. No hay tarjeta por módulo, caja por control ni rejilla de resultados: la página es una lista de grupos en superficie plana y cada grupo, una lista de filas.

| Campo | Obligatorio | Qué lleva | Dónde |
|---|---|---|---|
| Nombre | Sí | El artefacto en una frase, con el número de módulo delante en portfolio (`01 · Seguridad en Azure`). | En portfolio, `h2.spec-name`; en API, eventos e IA, `span.spec-name`. |
| Detalle | No | Una línea de contexto, una o dos, sin estado. | `.spec-detail` |
| Estado | Sí, salvo en las guías de `ia.html` | Una insignia, la única de la fila. Las guías de `ia.html` no lo llevan. | `.module-status` + `.status-*` |
| Evidencia | Sí | Enlace al artefacto con su nombre corto y `↗`; si no hay, `Sin evidencia` visible. | `.module-link`; si falta, `.spec-none` |

```html
<div class="spec-row" role="listitem">
  <div class="spec-copy">
    <h2 class="spec-name">01 · Seguridad en Azure</h2>
    <span class="spec-detail">OAuth 2.0 con PKCE, JWT y JWKS.</span>
  </div>
  <span class="module-status status-partial">Parcial</span>
  <a class="module-link" href="…">Ver módulo ↗</a>
</div>
```

En API, eventos e IA, el nombre es `span.spec-name` y no lleva detalle; la fila conserva las mismas columnas. En `ia.html`, las filas de guía usan `.spec-row--guide` y no llevan `.module-status`: nombre y enlace ocupan dos columnas.

- **Escritorio:** tres columnas `minmax(0, 1fr) auto minmax(0, 13rem)`, 16 px de hueco, 8 px arriba y abajo, línea inferior de 1 px con `line`. Las filas de guía de `ia.html` usan dos columnas: nombre y enlace. La primera fila no lleva borde superior.
- **A 850 px:** dos columnas; el nombre ocupa las dos, la insignia queda a la izquierda y la evidencia a la derecha en la segunda línea.
- **A 620 px:** igual, con el contador de grupo oculto.
- **A 480 px:** la fila pasa a una columna; insignia y enlace se alinean a la izquierda y la insignia no desborda. Medido el 2026-12-28 en Chromium a 320, 375, 768, 1024 y 1440 px en las seis páginas: sin desbordamiento horizontal de página ni recorte de insignias.
- **La fila no se mueve al abrir o cerrar el grupo:** el `details` abre debajo y la fila conserva su sitio.
- **El grupo** lleva el tipo en el título, el número de filas en el contador y el punto de apertura en cian cuando está abierto. El punto no es un estado.
- **La evidencia ausente** se escribe, no se esconde: `Sin evidencia` con el mismo tamaño que el enlace y sin `aria-hidden`.

## La regla de `ia.html`

`ia.html` tiene dos familias y siete grupos. Arriba, bajo `lab-label` «Guías», cuatro grupos por trabajo: Montar el entorno (3), Trabajar con el agente (3), Decidir qué sale de la red (2) y Cuando algo falla (1). Debajo, bajo «Resultados y límites», tres grupos por tema: Entorno y uso (4), Instrumento y robustez (4) y Límites y alcance (6). Los grupos se definen por tema, no por estado; unos mezclan estados y otros no. El estado aparece solo en las filas de resultados y límites, una vez por fila; las guías no llevan insignia. La barra de control cuenta 9 guías y 14 resultados y límites, sin nombrar estados. La página sigue siendo una página menor, no un tercer pilar.

## Do's and Don'ts

### Do:
- **Do** derivar cada tono nuevo con `color-mix` de los tokens y declararlo en `:root`.
- **Do** medir el contraste sobre el fondo real: 4,5:1 en texto, 3:1 en texto grande y bordes de control.
- **Do** dejar el antetítulo: numera la sección en la portada y nombra la página en las páginas de detalle.
- **Do** reservar el remate Georgia itálica para la firma del perfil; el resto de titulares van en sans.
- **Do** separar bloques con tono y línea antes que con una caja.
- **Do** declarar el estado una vez, en la insignia de la fila.
- **Do** agrupar por tipo, familia, capa o tema, y ordenar por número, fecha o fuente.
- **Do** usar la misma fila en portfolio, API, eventos e IA.

### Don't:
- **Don't** introducir un segundo acento ni un hex suelto.
- **Don't** poner el estado en títulos, contadores, fondos de página, sección o tarjeta, o bordes.
- **Don't** convertir el estado en criterio de agrupación u orden.
- **Don't** añadir una segunda insignia ni una tarjeta por artefacto.
- **Don't** redondear una tarjeta ni poner un borde lateral de color.
- **Don't** bajar de 11 px un texto que informa.
- **Don't** quitar el contorno de foco.
- **Don't** poner texto con degradado, sombra de color difusa ni un halo por bloque.
- **Don't** usar el color de estado como superficie.
