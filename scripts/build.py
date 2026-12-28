#!/usr/bin/env python3
"""Ensambla las páginas del sitio con el esqueleto del paquete de identidad.

    python3 scripts/build.py          # escribe los HTML en la raíz del repo
    python3 scripts/build.py --check  # falla si lo versionado no coincide

Solo biblioteca estándar. La cabecera, el pie y el documento salen de la capa
de identidad de `core`, descargada en `_identidad/` con la versión de
`identidad.version`; aquí solo se aportan los datos, la nav y el contenido de
`src/pages/`. Los HTML de la raíz son artefactos: se generan, no se editan a
mano, y el trabajo `sitio` comprueba que están al día.
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
SITE = "https://lanuzalorenzo.github.io"
VERSION_CSS = "20261228a"
VERSION_JS = "20261210a"
OG_IMAGE = f"{SITE}/assets/social/og-image.jpg?v=20261105b"
OG_IMAGE_ALT = "Lorenzo Lanuza — Senior Software Engineer &amp; Architect, .NET y Cloud Security"

# La capa entra antes que la hoja del sitio: sus tokens y la estructura de la
# cabecera y el pie; después, lo propio de esta web.
ESTILOS = ["_identidad/identidad.css", "styles.css"]

# La nav es de esta web: el paquete de identidad no lleva una lista fija.
NAV = [
    {"grupo": "Proyectos, laboratorios y biblioteca"},
    (f"{SITE}/portfolio.html", "Portfolio de seguridad"),
    (f"{SITE}/comicteca.html", "Comicteca"),
    (f"{SITE}/api.html", "EcommerceApi"),
    (f"{SITE}/eventos.html", "eventos-api"),
    (f"{SITE}/ia.html", "IA aplicada"),
    (f"{SITE}/biblioteca-tecnica/", "Biblioteca"),
    {"grupo": "Contacto"},
    (f"{SITE}/#contacto", "Contacto"),
]

sys.path.insert(0, str(ROOT / "_identidad"))
def verificar_capa() -> None:
    """La capa descargada cuadra con su manifiesto: mismo contrato que la acción."""
    paquete = ROOT / "_identidad"
    sumas = paquete / "SHA256SUMS"
    if not sumas.is_file():
        raise SystemExit(
            "falta _identidad/SHA256SUMS: ejecuta `bash scripts/identidad.sh`"
        )
    fijada = (ROOT / "identidad.version").read_text(encoding="utf-8").strip()
    instalada = (paquete / "VERSION").read_text(encoding="utf-8").strip()
    if instalada != fijada:
        raise SystemExit(
            f"la capa es {instalada} y identidad.version fija {fijada}: "
            "ejecuta `bash scripts/identidad.sh`"
        )
    for linea in sumas.read_text(encoding="utf-8").splitlines():
        if not linea.strip():
            continue
        partes = linea.split(maxsplit=1)
        if len(partes) != 2:
            raise SystemExit(f"línea inválida en SHA256SUMS: {linea!r}")
        esperado, nombre = partes
        ruta = paquete / nombre.strip()
        if not ruta.is_file() or hashlib.sha256(ruta.read_bytes()).hexdigest() != esperado:
            raise SystemExit(
                f"la capa de identidad no cuadra en {nombre.strip()}: "
                "ejecuta `bash scripts/identidad.sh`"
            )


verificar_capa()
try:
    from shell import Sitio  # noqa: E402
except ModuleNotFoundError:
    raise SystemExit(
        "falta _identidad/: ejecuta `bash scripts/identidad.sh` antes de construir"
    ) from None

# Lo que no viaja en los campos de `pagina()`: favicons, sitemap y autoría.
HEAD_COMUN = """    <script>if (location.hash) document.documentElement.classList.add("landing-hash");</script>
    <meta property="og:updated_time" content="2026-12-28T00:00:00+01:00">
    <meta name="author" content="Lorenzo Lanuza Arellano">
    <link rel="icon" type="image/png" sizes="16x16" href="assets/marca/favicon-16.png?v=20261105a">
    <link rel="icon" href="favicon.svg?v=20261105a" type="image/svg+xml">
    <link rel="icon" href="favicon.png?v=20261105a" sizes="180x180" type="image/png">
    <link rel="apple-touch-icon" href="assets/marca/apple-touch-icon.png?v=20261105a" sizes="180x180">
    <link rel="sitemap" type="application/xml" title="Sitemap" href="/sitemap.xml">"""
SCRIPTS = f'    <script src="app.js?v={VERSION_JS}" defer></script>'

JSON_LD = """    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "Person",
      "name": "Lorenzo Lanuza Arellano",
      "url": "https://lanuzalorenzo.github.io/",
      "image": "https://lanuzalorenzo.github.io/assets/social/og-image.jpg?v=20261105b",
      "jobTitle": "Senior Software Engineer & Architect · .NET & Azure",
      "alumniOf": {
        "@type": "EducationalOrganization",
        "name": "IES Sierra de Guara"
      },
      "knowsAbout": [
        "Ingeniería de software",
        "Arquitectura de software",
        ".NET",
        "Microsoft Azure",
        "DevSecOps",
        "AppSec",
        "Cloud Security",
        "OAuth 2.0"
      ],
      "sameAs": [
        "https://www.linkedin.com/in/lanuzalorenzo",
        "https://github.com/lanuzalorenzo"
      ]
    }
    </script>
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "WebSite",
      "name": "Lorenzo Lanuza — Web personal",
      "url": "https://lanuzalorenzo.github.io/",
      "description": "Web personal: arquitectura de software, Cloud Security y DevSecOps, con el estado y la evidencia de cada control.",
      "inLanguage": "es"
    }
    </script>
"""

PAGES = [
    {
        "file": "index.html",
        "title": "Lorenzo Lanuza — Senior Software Engineer &amp; Architect · .NET &amp; Azure",
        "description": "Ingeniero de software senior y arquitecto (.NET y Azure) que construye con seguridad aplicada. DevSecOps, AppSec y Cloud Security.",
        "og_title": "Lorenzo Lanuza — Senior Software Engineer &amp; Architect · .NET &amp; Azure",
        "og_description": "Ingeniero de software senior y arquitecto (.NET y Azure) que construye con seguridad aplicada. Portfolio de seguridad con el estado y la evidencia de cada control.",
        "og_type": "profile",
        "canonical": f"{SITE}/",
        "head_extra": JSON_LD,
    },
    {
        "file": "portfolio.html",
        "title": "Portfolio de seguridad — Lorenzo Lanuza",
        "description": "Doce módulos de Cloud Security sobre dos cargas con papeles distintos, con el estado de cada control y su evidencia.",
        "og_title": "Portfolio de seguridad — Lorenzo Lanuza",
        "og_description": "Doce módulos de Cloud Security sobre dos cargas con papeles distintos, con el estado de cada control y su evidencia.",
        "og_type": "website",
        "canonical": f"{SITE}/portfolio.html",
        "head_extra": "",
    },
    {
        "file": "comicteca.html",
        "title": "Comicteca — Lorenzo Lanuza",
        "description": "Aplicación principal del portfolio: colección de cómics con Blazor WebAssembly y API .NET 10 en Docker local, 426 pruebas y modelo de amenaza STRIDE.",
        "og_title": "Comicteca — Lorenzo Lanuza",
        "og_description": "Aplicación principal del portfolio: colección de cómics con Blazor WebAssembly y API .NET 10 en Docker local, 426 pruebas y modelo de amenaza STRIDE.",
        "og_type": "website",
        "canonical": f"{SITE}/comicteca.html",
        "head_extra": "",
    },
    {
        "file": "api.html",
        "title": "EcommerceApi — Lorenzo Lanuza",
        "description": "Banco de pruebas del portfolio: API .NET 10 con OAuth 2.0 y Entra ID, aislamiento BOLA, 166 pruebas, SAST/SCA/IaC y SBOM atestado con cosign.",
        "og_title": "EcommerceApi — Lorenzo Lanuza",
        "og_description": "Banco de pruebas del portfolio: API .NET 10 con OAuth 2.0 y Entra ID, aislamiento BOLA, 166 pruebas, SAST/SCA/IaC y SBOM atestado con cosign.",
        "og_type": "website",
        "canonical": f"{SITE}/api.html",
        "head_extra": "",
    },
    {
        "file": "eventos.html",
        "title": "eventos-api — Lorenzo Lanuza",
        "description": "Servicio .NET 10 de entrega de eventos sobre PostgreSQL: sobre opaco, lease de 300 s, ack con hash e idempotencia.",
        "og_title": "eventos-api — Lorenzo Lanuza",
        "og_description": "Servicio .NET 10 de entrega de eventos sobre PostgreSQL: sobre opaco, lease de 300 s, ack con hash e idempotencia.",
        "og_type": "website",
        "canonical": f"{SITE}/eventos.html",
        "head_extra": "",
    },
    {
        "file": "ia.html",
        "title": "IA aplicada — Lorenzo Lanuza",
        "description": "IA local con Ollama: guías, experimentos medidos y criterios sobre qué sale de la red.",
        "og_title": "IA aplicada — Lorenzo Lanuza",
        "og_description": "IA local con Ollama: guías, experimentos medidos y criterios sobre qué sale de la red.",
        "og_type": "website",
        "canonical": f"{SITE}/ia.html",
        "head_extra": "",
    },
]


def render_page(page: dict) -> str:
    content = (SRC / "pages" / page["file"]).read_text(encoding="utf-8").strip("\n")
    home = page["file"] == "index.html"
    sitio = Sitio(
        perfil="publica",
        estilos=ESTILOS,
        version=VERSION_CSS,
        nota="© 2026 Lorenzo Lanuza",
    )
    return sitio.pagina(
        titulo=page["title"],
        descripcion=page["description"],
        canonical=page["canonical"],
        og_titulo=page["og_title"],
        og_descripcion=page["og_description"],
        og_tipo=page["og_type"],
        imagen=OG_IMAGE,
        imagen_alt=OG_IMAGE_ALT,
        actual=page["file"],
        nav=NAV,
        inicio="/",
        contenido=content,
        arriba="#inicio" if home else "#contenido",
        marca_svg="assets/marca/marca-tile.svg",
        head_extra=HEAD_COMUN + ("\n" + page["head_extra"].rstrip("\n") if page["head_extra"] else ""),
        scripts=SCRIPTS,
    )


def main(argv: list[str]) -> int:
    check = "--check" in argv
    if not check and argv:
        raise SystemExit("uso: python3 scripts/build.py [--check]")

    stale = []
    for page in PAGES:
        target = ROOT / page["file"]
        rendered = render_page(page)
        if check:
            current = target.read_text(encoding="utf-8") if target.exists() else ""
            if current != rendered:
                stale.append(page["file"])
        else:
            target.write_text(rendered, encoding="utf-8")

    if check:
        if stale:
            print("HTML generado desactualizado: " + ", ".join(stale))
            print("Ejecuta `python3 scripts/build.py` y commitea el resultado.")
            return 1
        print(f"OK: {len(PAGES)} páginas generadas y al día")
        return 0

    print(f"OK: {len(PAGES)} páginas generadas")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
