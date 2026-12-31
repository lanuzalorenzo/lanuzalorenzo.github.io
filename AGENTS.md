# Guía para agentes: web personal (lanuzalorenzo.github.io)

Sitio estático publicado con GitHub Pages. Presenta el perfil profesional completo —arquitectura de software, .NET, Azure, DevSecOps y Cloud Security—, sitúa Comicteca como aplicación principal del portfolio y enlaza el banco de pruebas y los módulos como proyectos destacados.

## Contenido

- Es la fuente única de trayectoria, stack, formación y certificaciones. El README del [perfil](https://github.com/lanuzalorenzo/lanuzalorenzo) es una tarjeta: si cambia el contenido largo, actualiza la web y deja en el README solo posicionamiento, proyectos y enlaces.
- Al cambiar módulos, prácticas, estados o enlaces del [portfolio](https://github.com/lanuzalorenzo/portfolio-ciberseguridad-lorenzo), revisa `#proyectos` y `portfolio.html` y alinea los estados. «Runbook preparado» se muestra como «Diseño · runbook listo» (= `Runbook preparado`) y nunca como validado.
- `comicteca.html`, `api.html` y `eventos.html` son las páginas de detalle de las cargas, con la misma gramática que `portfolio.html` (grupos desplegables, estado por fila, enlace a la evidencia) y densidad de tabla. `comicteca.html` es la aplicación principal y su fuente es la [matriz de capacidades de Comicteca](https://github.com/lanuzalorenzo/comicteca/blob/main/docs/capacidades.md); `api.html` es el banco de pruebas y su fuente es la [matriz de capacidades de lab-api](https://github.com/lanuzalorenzo/lab-api-local-azure/blob/main/docs/capacidades.md); `eventos.html` es el laboratorio asíncrono y su fuente es la tabla §Línea base de [eventos-api](https://github.com/lanuzalorenzo/eventos-api/blob/main/AGENTS.md). En `comicteca.html` y `api.html` la web lleva una selección de los controles principales y enlaza al resto; `eventos.html` recoge la línea base completa. El contador visible se mantiene en cada página; si cambia el estado en el repo, sincroniza la página en la misma sesión. Para `comicteca.html` y `api.html` la comprobación programada avisa cuando se olvida: `scripts/check_estados_web.py` empareja cada fila con su fila de la matriz y el workflow `estados.yml` abre un issue con las diferencias.
- `ia.html` es una página menor, no un tercer pilar: arriba van las guías agrupadas por trabajo y debajo los resultados y límites, agrupados por tipo o tema —entorno y uso, instrumento y robustez, límites y alcance—, sin agrupar por estado. El estado se declara una sola vez, en la insignia de cada fila de resultados y límites; las guías no llevan insignia. La gramática está en `DESIGN.md` § Gramática de página. Su fuente es el [README de `lab-ia-aprendizaje`](https://github.com/lanuzalorenzo/lab-ia-aprendizaje/blob/main/README.md), sus guías, sus experimentos fechados, su bitácora y los documentos de referencia que enlazan los límites; no se le añaden filas sin respaldo en el repo.
- El estándar editorial completo —español claro, apertura llana, jerga y claridad que no cambia lo que se afirma— está en el [contrato del portfolio](https://github.com/lanuzalorenzo/portfolio-ciberseguridad-lorenzo/blob/main/AGENTS.md). En esta web: estados explícitos en resultados y artefactos (Validado · Parcial · Runbook preparado · Diseño · Pendiente); las guías no llevan estado. Sin secretos, datos personales sensibles, rutas locales del equipo (prefijos de directorio personal o `~`) ni enlaces o menciones a repositorios privados en archivos nuevos, modificados o commits nuevos; la exposición histórica se documenta sin reescribir para ocultar errores.

## Convenciones visuales

- La paleta son las variables de `:root` de la capa de identidad (`_identidad/identidad.css`), fijada en `core`; fuera de la web los valores se escriben a mano.
- La capa de marca —tokens, cabecera, pie, nav, botones e insignias— vive en [`core/identidad`](https://github.com/lanuzalorenzo/core/tree/main/identidad) y no en este repositorio. `identidad.version` fija su etiqueta `X.Y.Z`; `_identidad/` se descarga con la acción compartida o con `scripts/identidad.sh` y está ignorado en Git. No se edita a mano ni se copia: un cambio de la capa se hace en `core`, se etiqueta y se sube la versión aquí.
- Las carpetas `assets/marca/`, `assets/iconos/` y `assets/social/` documentan sus piezas en su `README.md`.
- Nada de dependencias externas para iconos ni diagramas: SVG en línea o archivos del propio repositorio.
- Conserva el diseño adaptable, la accesibilidad, la navegación por teclado y el soporte para movimiento reducido.
- Toda pantalla nueva o cambio de layout se especifica por escrito antes de programar y parte de `DESIGN.md`; se comprueba sobre captura o medición real a 320, 375, 768, 1024 y 1440 px. La lectura del CSS no aprueba un layout; sin medición queda **Parcial**.

## Convenciones técnicas

- Sitio estático compatible con GitHub Pages.
- El workflow `.github/workflows/pages.yml` llama al workflow reutilizable `sitio-estatico.yml` de `core`: escanea secretos, descarga la identidad en `_identidad/`, ejecuta `python3 scripts/build.py --check`, comprueba enlaces, comprueba la cabecera y los estados de la documentación con `check-docs` y publica. La lista de lo publicado está en `scripts/preparar-sitio.sh`: las páginas generadas, `styles.css`, `app.js`, `assets`, faviconos, `.nojekyll`, `robots.txt`, `sitemap.xml` y `_identidad/`. Si añades un archivo público, inclúyelo en el paso de copia.
- El HTML de la raíz se genera con `python3 scripts/build.py` desde `src/pages/`, con el shell y la plantilla de `_identidad/`; no se edita a mano. El trabajo `sitio` lo comprueba con `--check`.
- `.github/CODEOWNERS` apunta a `@lanuzalorenzo`; `main` exige PR, el check de verificación y rama actualizada; solo el propietario fusiona, salvo las PRs de Dependabot de parche y minor, que fusiona el flujo automático si pasan los checks. La línea base pública se aplica sin excepción: Gitleaks sobre el historial completo, Dependabot con auto-merge de parche y minor, política de eventos para `pull_request_target`, permisos mínimos y `main` protegida.
- Al cambiar contenido, actualiza `lastmod` en `sitemap.xml`.

## Verificación

```bash
python3 scripts/build.py --check
gitleaks detect --source . --redact --verbose --exit-code 2
```

Son los checks locales de `sitio`: HTML generado al día y secretos sobre el historial completo. Antes de abrir o publicar, el texto y el historial completo se revisan también contra rutas locales del equipo y menciones a repositorios privados, no solo contra secretos. Antes de construir, `_identidad/` debe existir: `bash scripts/identidad.sh` lo descarga y comprueba sus huellas con la versión de `identidad.version`; en CI lo hace la acción compartida. Los enlaces y anclas los comprueba la acción compartida de [`core`](https://github.com/lanuzalorenzo/core) desde el mismo workflow. El despliegue solo ocurre tras ese trabajo.

Los estados de `comicteca.html` y `api.html` se contrastan con las dos matrices de capacidades con `python3 scripts/check_estados_web.py`, que necesita red y por eso no entra en `sitio`. El workflow `estados.yml` lo ejecuta a diario y abre o actualiza un issue con las diferencias, que se cierra solo cuando la comprobación vuelve a pasar. La fecha de la última revisión de cada página vive en su marca `<!-- estados: AAAA-MM-DD -->`; el script falla si la fuente se comprobó después.

## Commits

Formato: `type(scope): imperative summary in English`. Scopes: `site`, `deps`, `repo`. Tipos: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`. Asunto imperativo, conciso y en inglés. El título de la PR y el commit de squash siguen el mismo formato; Dependabot se normaliza a `chore(deps): bump ...`.
