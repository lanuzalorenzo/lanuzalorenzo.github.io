#!/usr/bin/env python3
"""Comprueba que los estados de `comicteca.html` y `api.html` siguen a su fuente.

Cada página publica una selección de filas de la matriz de capacidades del
repositorio que describe la aplicación. Este script descarga esa matriz,
empareja cada fila de la página con su fila de la matriz y compara el estado.
Comprueba además que la clase `status-*` de la insignia corresponda a su
etiqueta, que las filas sin fila propia en la matriz no cambien de estado, los
recuentos de pruebas, el contador de grupos y controles y la fecha de la última
comprobación que declara la fuente con la que la página deja en su marca
`<!-- estados: ... -->`.

Sin red no sirve: es una comprobación programada, no forma parte de `build.py`.
Cada fuente es `docs/capacidades.md` del repositorio que describe la aplicación
(https://github.com/lanuzalorenzo/comicteca y
https://github.com/lanuzalorenzo/lab-api-local-azure); se descarga de `main`.
Para probarla con copias locales:

    COMICTECA_DOC=../comicteca/docs/capacidades.md \\
    COMICTECA_PRUEBAS_DOC=../comicteca/docs/pruebas.md \\
    COMICTECA_DESIGN_DOC=../comicteca/DESIGN.md \\
    LAB_API_DOC=../lab-api-local-azure/docs/capacidades.md \\
    python3 scripts/check_estados_web.py

`COMICTECA_DOC` y `LAB_API_DOC` apuntan a la matriz `docs/capacidades.md`;
`COMICTECA_PRUEBAS_DOC` a `docs/pruebas.md` de Comicteca, de donde sale el
recuento de pruebas .NET; y `COMICTECA_DESIGN_DOC` a su `DESIGN.md`, de donde
sale la medición e2e web.

Sale con código 1 si encuentra cualquier diferencia.
"""

from __future__ import annotations

import os
import re
import sys
import urllib.request
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

ESTADOS = ("Validado", "Parcial", "Diseño", "Pendiente", "Runbook preparado")
MESES = {
    "enero": 1,
    "febrero": 2,
    "marzo": 3,
    "abril": 4,
    "mayo": 5,
    "junio": 6,
    "julio": 7,
    "agosto": 8,
    "septiembre": 9,
    "octubre": 10,
    "noviembre": 11,
    "diciembre": 12,
}

# Fila de la página -> fragmento que identifica su fila en la matriz de origen.
COMICTECA_FILAS = {
    "Dominio del Catálogo y de la cuenta": "Dominio del Catálogo y de la cuenta",
    "API de «Mi colección»": "API de «Mi colección»",
    "Estados de cuenta": "Estados de cuenta",
    "Catálogo y mantenimiento": "Catálogo y mantenimiento",
    "Búsqueda por EAN/ISBN": "Búsqueda por EAN/ISBN",
    "Conciliación y cuarentena": "Conciliación y cuarentena",
    "Auditoría": "Auditoría",
    "CORS con denegación por defecto": "Controles compartidos",
    "Cabeceras de seguridad y CSP en la web": "Cabeceras de la web",
    "Límite de 120 peticiones por minuto y por IP": "Controles compartidos",
    "Cuerpo de petición limitado a 16 KB": "Controles compartidos",
    "ProblemDetails ante una excepción no controlada": "Controles compartidos",
    "Salud anónima sin datos de la colección": "Controles compartidos",
    "Autenticación local sin modo abierto": "Autenticación local",
    "Web en Chromium con sesión y cinco anchos": "Web en Chromium",
    "Aviso de privacidad": "Aviso de privacidad",
    "Pila Docker local con API, web y proxy": "Pila Docker local",
    "Copia SQLite restaurable e íntegra": "Copia y restauración",
    "Compilación en Release sin avisos y formato": "Compila en Release sin avisos",
    "Recursos y presupuesto de Azure retirados": "Recursos de Azure",
    "Cliente Android en .NET MAUI": "Cliente Android",
}

API_FILAS = {
    "Validación de JWT: firma, emisor, audiencia, expiración y desfase de reloj": "Validación JWT: firma",
    # La fila de la web nombra la política por defecto; la matriz la cubre con la autorización por propietario.
    "Autorización por endpoint con scope o rol (BFLA)": "Autorización por scope o rol por endpoint (BFLA)",
    "BOLA/IDOR: los pedidos se filtran por UserId": "Autorización por propietario (BOLA/IDOR)",
    "Mass assignment cerrado con DTO de entrada": "DTOs de entrada",
    "CORS restrictivo: sin allowlist se deniega el origen": "CORS con denegación por defecto",
    "Rate limiting de 120 peticiones por minuto y por IP": "Rate limit global de 120 req/min por IP",
    "Cuerpo de petición limitado a 16 KB en escrituras": "Límite de cuerpo de 16 KB",
    "Problem Details: contrato de error único": "Contrato de error único",
    "Cabeceras de seguridad y política de contenido restrictiva": (
        "Cabeceras de seguridad y política de contenido restrictiva"
    ),
    "9 pruebas de arquitectura: regla de dependencias entre capas": "Arquitectura por capas con dependencias en una sola dirección",
    "Persistencia transaccional en SQLite, importes en céntimos": "Persistencia transaccional sobre SQLite",
    "Outbox transaccional con reintentos y dead-letter": "Outbox transaccional",
    "Consumidor idempotente con registro de mensajes procesados": "Consumidor idempotente",
    "Paginación por cursor con plan de índice comprobado": "Paginación por cursor",
    "Modelo de lectura separado para pedidos (CQRS ligero)": "CQRS ligero solo en pedidos",
    "Docker multi-stage con usuario no-root": "Imagen multi-stage con usuario no privilegiado",
    "Gitleaks sobre el historial completo": "Escaneo de secretos sobre historial completo",
    "CodeQL con el conjunto security-extended": "SAST con CodeQL",
    "Trivy SCA bloqueante para CRITICAL y HIGH": "SCA con Trivy",
    "Bicep con análisis Trivy config": "IaC Bicep con VNet",
    "Publicación en Service Bus": "Publicación en Service Bus",
    "Function desplegada en Azure": "Function de Service Bus",
    "Despliegue real en Azure": "Despliegue en Azure",
    "OIDC de GitHub Actions a Azure": "OIDC de GitHub Actions a Azure",
}

# Recuentos por proyecto: fila de la página -> fila de la tabla de pruebas.
API_PROYECTOS = {
    "9 pruebas de arquitectura: regla de dependencias entre capas": "EcommerceApi.Architecture.Tests",
    "54 pruebas de dominio y aplicación": "EcommerceApi.UnitTests",
    "13 pruebas de infraestructura sobre SQLite real": "EcommerceApi.Infrastructure.Tests",
    "90 pruebas de integración HTTP: JWT, BOLA, CORS y contrato": "EcommerceApi.Tests",
}

PAGINAS = {
    "comicteca.html": {
        "url": "https://raw.githubusercontent.com/lanuzalorenzo/comicteca/main/docs/capacidades.md",
        "env": "COMICTECA_DOC",
        "filas": COMICTECA_FILAS,
        "sin_fila": [
            "426 pruebas .NET correctas en la solución",
            "Aviso de novedades por serie",
        ],
        # Filas sin fila propia en la matriz: su estado se fija aquí y no debe moverse.
        "esperadas": {
            "426 pruebas .NET correctas en la solución": "Validado",
            "Aviso de novedades por serie": "Diseño",
        },
        "textos": ["Autenticación local", "SQLite", "recursos de Azure"],
        "fecha": "es",
        "pruebas": r"(\d+) pruebas \.NET",
        # El total .NET es la suma de Comicteca.Tests y Comicteca.Client.Tests.
        "pruebas_suma": r"`Comicteca\.Tests` (\d+) pruebas, `Comicteca\.Client\.Tests` (\d+)",
        "pruebas_url": "https://raw.githubusercontent.com/lanuzalorenzo/comicteca/main/docs/pruebas.md",
        "pruebas_env": "COMICTECA_PRUEBAS_DOC",
        "cifras": [
            {
                "nombre": "pruebas del núcleo Android",
                "pagina": r"(\d+) pruebas del núcleo",
                "fuente": r"(\d+) pruebas del núcleo",
            },
            {
                "nombre": "e2e web",
                "pagina": r"(\d+) comprobaciones en verde y (\d+) observada",
                "fuente": r"(\d+)\s+comprobaciones(?: e2e web)? en verde y (\d+)\s+observada",
                "url": "https://raw.githubusercontent.com/lanuzalorenzo/comicteca/main/DESIGN.md",
                "env": "COMICTECA_DESIGN_DOC",
            },
        ],
    },
    "api.html": {
        "url": "https://raw.githubusercontent.com/lanuzalorenzo/lab-api-local-azure/main/docs/capacidades.md",
        "env": "LAB_API_DOC",
        "filas": API_FILAS,
        "sin_fila": [
            "Scopes y roles granulares de Entra ID",
            "Alta disponibilidad y copias de seguridad",
        ],
        # Filas sin fila propia en la matriz: su estado se fija aquí y no debe moverse.
        "esperadas": {
            "Scopes y roles granulares de Entra ID": "Pendiente",
            "Alta disponibilidad y copias de seguridad": "Pendiente",
        },
        "textos": [],
        "fecha": "iso",
        "proyectos": API_PROYECTOS,
        "total": r"(\d+) pruebas, SAST/SCA/IaC",
    },
}

FILA_PAGINA = re.compile(
    r'<span class="spec-name">(.*?)</span>.*?<span class="module-status (status-[a-z]+)">([^<]+)</span>',
    re.S,
)
ETIQUETA = re.compile(r"<[^>]+>")
MARCA_FECHA = re.compile(r"<!-- estados: (\d{4}-\d{2}-\d{2}) -->")
ESTADO = re.compile(r"\b(" + "|".join(ESTADOS) + r")\b")
# Etiquetas de presentación que no coinciden literalmente con el estado (DESIGN.md §Estados).
EQUIVALENCIAS = {
    "fuera de alcance": "Pendiente",
    "diseño · runbook listo": "Runbook preparado",
}
# Clase con la que se pinta cada estado.
CLASES = {
    "status-validated": ("Validado",),
    "status-partial": ("Parcial",),
    "status-design": ("Diseño", "Runbook preparado"),
    "status-pending": ("Pendiente",),
}


def leer_fuente(cfg: dict) -> str:
    local = os.environ.get(cfg["env"])
    if local:
        return Path(local).read_text(encoding="utf-8")
    with urllib.request.urlopen(cfg["url"], timeout=20) as respuesta:
        return respuesta.read().decode("utf-8")


def filas_matriz(markdown: str) -> list[tuple[str, str]]:
    filas = []
    for linea in markdown.splitlines():
        if not linea.startswith("|"):
            continue
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        if len(celdas) < 3 or set(celdas[0]) <= set("-: ") or celdas[0] in ("Capacidad", "Proyecto de pruebas"):
            continue
        filas.append((celdas[0], celdas[-1]))
    return filas


def filas_pagina(html: str) -> list[tuple[str, str, str]]:
    return [
        (ETIQUETA.sub("", nombre).strip(), clase, insignia.strip())
        for nombre, clase, insignia in FILA_PAGINA.findall(html)
    ]


def estado(texto: str) -> str | None:
    limpio = texto.strip()
    if limpio.lower() in EQUIVALENCIAS:
        return EQUIVALENCIAS[limpio.lower()]
    encontrados = [(m.start(), m.group(1)) for m in ESTADO.finditer(limpio)]
    return encontrados[0][1] if encontrados else None


def claves(valor) -> tuple[str, ...]:
    return tuple(valor) if isinstance(valor, (list, tuple)) else (valor,)


def fecha_fuente(cfg: dict, markdown: str) -> date | None:
    if cfg["fecha"] == "es":
        m = re.search(
            r"La última (?:comprobación(?: en local)?|pasada local) es del (\d{1,2}) de (\w+) de (\d{4})",
            markdown,
        )
        if m and m.group(2) in MESES:
            return date(int(m.group(3)), MESES[m.group(2)], int(m.group(1)))
        return None
    m = re.search(r"> \*\*Estado:\*\* \w+ \((\d{4}-\d{2}-\d{2})\)", markdown)
    return date.fromisoformat(m.group(1)) if m else None


def comprobar(nombre: str, cfg: dict) -> list[str]:
    fallos: list[str] = []
    html = (RAIZ / nombre).read_text(encoding="utf-8")
    markdown = leer_fuente(cfg)
    matriz = filas_matriz(markdown)
    pagina = filas_pagina(html)

    print(f"\n{nombre}")
    print(f"  página: {len(pagina)} filas; matriz: {len(matriz)} filas")

    # Fecha: la fuente no puede ser más reciente que la última revisión de la página.
    marca = MARCA_FECHA.search(html)
    if not marca:
        fallos.append(f"{nombre}: falta la marca <!-- estados: AAAA-MM-DD --> en la página")
    else:
        fecha_pagina = date.fromisoformat(marca.group(1))
        fuente = fecha_fuente(cfg, markdown)
        if not fuente:
            fallos.append(f"{nombre}: no encuentro la fecha de última comprobación en la fuente")
        elif fuente > fecha_pagina:
            fallos.append(
                f"{nombre}: la fuente se comprobó el {fuente} y la página declara {fecha_pagina}"
            )
        else:
            print(f"  ok    última comprobación de la fuente: {fuente} (página: {fecha_pagina})")

    # Recuento declarado en la cabecera frente a la estructura real.
    recuento = re.search(r"(\d+) grupos · (\d+) controles y límites", html)
    if not recuento:
        fallos.append(f"{nombre}: no encuentro la línea «N grupos · M controles y límites»")
    else:
        grupos = len(re.findall(r'<details class="module-group"', html))
        declarado = (int(recuento.group(1)), int(recuento.group(2)))
        if declarado != (grupos, len(pagina)):
            fallos.append(
                f"{nombre}: la cabecera declara {declarado[0]} grupos y {declarado[1]} controles; "
                f"hay {grupos} y {len(pagina)}"
            )
        else:
            print(f"  ok    {grupos} grupos y {len(pagina)} controles")

    # Estado fila a fila.
    conocidas = (
        set(cfg["filas"])
        | set(cfg.get("proyectos", {}))
        | set(cfg.get("sin_fila", []))
        | set(cfg.get("esperadas", {}))
    )
    esperadas = cfg.get("esperadas", {})
    vistas = {}
    for fila, clase, insignia in pagina:
        vistas[fila] = insignia
        en_pagina = estado(insignia)
        if en_pagina is None:
            fallos.append(f"{nombre}: «{fila}» muestra «{insignia}», que no es un estado de la lista")
        elif clase not in CLASES:
            fallos.append(f"{nombre}: «{fila}» usa la clase «{clase}», que no es una de las declaradas")
        elif en_pagina not in CLASES[clase]:
            fallos.append(
                f"{nombre}: «{fila}» dice «{insignia}» con la clase «{clase}», que no le corresponde"
            )

        clave = cfg["filas"].get(fila)
        if clave is None:
            continue
        for una in claves(clave):
            candidatas = [estado_celda for celda, estado_celda in matriz if una in celda]
            if not candidatas:
                fallos.append(f"{nombre}: «{fila}» apunta a «{una}», que ya no está en la matriz")
                continue
            if len(candidatas) > 1:
                fallos.append(f"{nombre}: «{una}» coincide con {len(candidatas)} filas de la matriz")
                continue
            en_fuente = estado(candidatas[0])
            if en_fuente is None:
                fallos.append(f"{nombre}: la fila «{una}» de la matriz no declara estado")
            elif en_pagina is not None and en_fuente != en_pagina:
                mensaje = (
                    f"{nombre}: «{fila}» muestra «{insignia}» y la fuente dice «{en_fuente}»"
                )
                if mensaje not in fallos:
                    fallos.append(mensaje)

    # Filas que la página fija sin fila propia en la matriz: el estado no debe moverse.
    for fila, esperado in esperadas.items():
        en_pagina = estado(vistas.get(fila, ""))
        if en_pagina != esperado:
            fallos.append(
                f"{nombre}: «{fila}» está en «{vistas.get(fila)}» y el script espera «{esperado}»"
            )

    # Filas nuevas en la página que nadie ha emparejado.
    for fila, _, _ in pagina:
        if fila not in conocidas:
            fallos.append(f"{nombre}: «{fila}» no está en la tabla de correspondencias del script")

    # Correspondencias huérfanas: una fila que la página ya no publica con ese nombre.
    for grupo in ("filas", "proyectos", "sin_fila", "esperadas"):
        for fila in cfg.get(grupo, ()):
            if fila not in vistas:
                fallos.append(f"{nombre}: la correspondencia «{fila}» no existe en la página")

    # Recuentos de pruebas.
    if "pruebas" in cfg:
        patron = re.compile(cfg["pruebas"])
        en_pagina = patron.search(html)
        fuente_pruebas = (
            leer_fuente({"url": cfg["pruebas_url"], "env": cfg.get("pruebas_env", "")})
            if cfg.get("pruebas_url")
            else markdown
        )
        if not en_pagina:
            fallos.append(f"{nombre}: no encuentro el recuento de pruebas en la página")
        elif cfg.get("pruebas_suma"):
            partes = re.search(cfg["pruebas_suma"], fuente_pruebas)
            if not partes:
                fallos.append(f"{nombre}: no encuentro los recuentos de pruebas en la fuente")
            else:
                total = sum(int(parte) for parte in partes.groups())
                if int(en_pagina.group(1)) != total:
                    fallos.append(
                        f"{nombre}: la página dice {en_pagina.group(1)} pruebas .NET y la "
                        f"fuente suma {' + '.join(partes.groups())} = {total}"
                    )
                else:
                    print(
                        f"  ok    {en_pagina.group(1)} pruebas .NET "
                        f"({' + '.join(partes.groups())})"
                    )
        else:
            en_fuente = patron.search(fuente_pruebas)
            if not en_fuente:
                fallos.append(f"{nombre}: no encuentro el recuento de pruebas en la fuente")
            elif en_pagina.groups() != en_fuente.groups():
                fallos.append(
                    f"{nombre}: la página dice {' y '.join(en_pagina.groups())} y la fuente "
                    f"{' y '.join(en_fuente.groups())}"
                )
            else:
                print(f"  ok    {' y '.join(en_pagina.groups())} pruebas")

    for cifra in cfg.get("cifras", []):
        en_pagina = re.search(cifra["pagina"], html)
        texto_fuente = markdown
        if cifra.get("url"):
            texto_fuente = leer_fuente({"url": cifra["url"], "env": cifra.get("env", "")})
        en_fuente = re.search(cifra["fuente"], texto_fuente)
        if not en_pagina:
            fallos.append(f"{nombre}: no encuentro en la página la cifra de {cifra['nombre']}")
        elif not en_fuente:
            fallos.append(f"{nombre}: no encuentro en la fuente la cifra de {cifra['nombre']}")
        elif en_pagina.groups() != en_fuente.groups():
            fallos.append(
                f"{nombre}: la página dice {' y '.join(en_pagina.groups())} en {cifra['nombre']} "
                f"y la fuente {' y '.join(en_fuente.groups())}"
            )
        else:
            print(f"  ok    {cifra['nombre']}: {' y '.join(en_pagina.groups())}")

    for fila, proyecto in cfg.get("proyectos", {}).items():
        m = re.match(r"(\d+) pruebas", fila)
        en_fuente = re.search(rf"\| `{re.escape(proyecto)}` \| (\d+) \|", markdown)
        if not m or not en_fuente:
            fallos.append(f"{nombre}: no puedo comparar el recuento de {proyecto}")
        elif m.group(1) != en_fuente.group(1):
            fallos.append(
                f"{nombre}: «{fila}» y la fuente dice {en_fuente.group(1)} pruebas en {proyecto}"
            )
        else:
            print(f"  ok    {proyecto}: {m.group(1)} pruebas")

    if "total" in cfg:
        en_pagina = re.search(cfg["total"], html)
        en_fuente = re.search(r"\| \*\*Total\*\* \| \*\*(\d+)\*\* \|", markdown)
        if not en_pagina or not en_fuente:
            fallos.append(f"{nombre}: no puedo comparar el total de pruebas")
        elif en_pagina.group(1) != en_fuente.group(1):
            fallos.append(
                f"{nombre}: el total de la página es {en_pagina.group(1)} y el de la fuente {en_fuente.group(1)}"
            )
        else:
            print(f"  ok    total: {en_pagina.group(1)} pruebas")

    # Textos que la página afirma y que deben seguir en la fuente.
    for texto in cfg.get("textos", []):
        if texto.lower() in markdown.lower():
            print(f"  ok    «{texto}» sigue en la fuente")
        else:
            fallos.append(f"{nombre}: la fuente ya no menciona «{texto}»")

    return fallos


def main() -> int:
    print("Estados de la web frente a las matrices de capacidades")
    fallos: list[str] = []
    for nombre, cfg in PAGINAS.items():
        try:
            fallos.extend(comprobar(nombre, cfg))
        except (OSError, ValueError, KeyError) as error:
            fallos.append(f"{nombre}: no se pudo comprobar ({error})")

    print()
    if fallos:
        print(f"{len(fallos)} diferencias:")
        for fallo in fallos:
            print(f"  falla {fallo}")
        return 1
    print("Estados al día.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
