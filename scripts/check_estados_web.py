#!/usr/bin/env python3
"""Comprueba que los estados de `comicteca.html` y `api.html` siguen a su fuente.

Cada página publica una selección de filas de la matriz de capacidades del
repositorio que describe la aplicación. Este script descarga esa matriz,
empareja cada fila de la página con su fila de la matriz y compara el estado.
Contrasta también los recuentos de pruebas y la fecha de la última comprobación
que declara la fuente con la que la página deja en su marca `<!-- estados: ... -->`.

Sin red no sirve: es una comprobación programada, no forma parte de `build.py`.
Cada fuente es `docs/capacidades.md` del repositorio que describe la aplicación
(https://github.com/lanuzalorenzo/comicteca y
https://github.com/lanuzalorenzo/lab-api-local-azure); se descarga de `main`.
Para probarla con copias locales:

    COMICTECA_DOC=../comicteca/docs/capacidades.md \\
    LAB_API_DOC=../lab-api-local-azure/docs/capacidades.md \\
    python3 scripts/check_estados_web.py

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
    "Carga la colección desde el CSV de demostración": "Carga el CSV de demostración",
    "Agrupa por serie y editorial y resume los tomos": "Agrupa por serie y editorial",
    "Busca por título y editorial": "Busca por título y editorial",
    "Alta y baja de series y tomos desde la web": "Alta y baja de series y tomos desde la web",
    "Alta y baja de series y tomos por API": "Alta y baja de series y tomos por API",
    "CORS con denegación por defecto": "CORS con denegación por defecto",
    "Cabeceras de seguridad y CSP en la API y en la web": "Cabeceras de seguridad y CSP en la API y en la web",
    "Límite de 120 peticiones por minuto y por IP": "Límite de 120 peticiones por minuto",
    "Cuerpo de petición limitado a 16 KB": "Cuerpo máximo de 16 KB",
    "ProblemDetails ante una excepción no controlada": "ProblemDetails ante una excepción",
    "Salud anónima sin datos de la colección": "Salud anónima",
    "Entra ID con una sola cuenta permitida, con emisor de prueba y tenant real": "Autenticación con Entra ID y una sola cuenta",
    "La API no arranca sin los valores de autenticación": "La API no arranca sin autenticación",
    "Rastro de cada escritura con la cuenta que la hizo": "Rastro de cada escritura",
    "Alta y baja con la cuenta real desde la web publicada": "Sesión en la web con Entra ID",
    "Dos identidades en la base: migración y aplicación": "Escribe con un usuario sin DDL",
    "Cliente Android en .NET MAUI": "Cliente Android (.NET MAUI)",
    "Copia de la base restaurable e íntegra, en local y en Azure SQL": "Copia restaurable, en local y en Azure",
    "Compilación en Release sin avisos y formato": "Compila en Release sin avisos",
    "Interfaz en Chromium a 375 px con sesión": "CI: interfaz en navegador (375 px)",
    "Gitleaks sobre el historial completo": "CI: Gitleaks sobre el historial",
    "CodeQL con el conjunto security-extended": "CI: análisis estático",
    "Trivy sobre las dos imágenes y web sin root": "CI: imágenes de contenedor",
    "Despliegue en Azure: web, API y Azure SQL": "Despliegue en Azure",
    "Varias personas con su cuenta": "Varias personas con su cuenta",
    "Aviso de novedades por serie": "Aviso de novedades",
}

API_FILAS = {
    "Validación de JWT: firma, emisor, audiencia, expiración y desfase de reloj": "Validación JWT: firma",
    # La fila de la web nombra la política por defecto; la matriz la cubre con la autorización por propietario.
    "Autorización por endpoint con política por defecto": "Autorización por propietario (BOLA/IDOR)",
    "BOLA/IDOR: los pedidos se filtran por UserId": "Autorización por propietario (BOLA/IDOR)",
    "Mass assignment cerrado con DTO de entrada": "DTOs de entrada",
    "CORS restrictivo: sin allowlist se deniega el origen": "CORS con denegación por defecto",
    "Rate limiting de 120 peticiones por minuto y por IP": "Rate limit global de 120 req/min por IP",
    "Cuerpo de petición limitado a 16 KB en escrituras": "Límite de cuerpo de 16 KB",
    "Problem Details y cabeceras de seguridad": "Cabeceras de seguridad y política de contenido restrictiva",
    "7 pruebas de arquitectura: regla de dependencias entre capas": "Arquitectura por capas con dependencias en una sola dirección",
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
    "7 pruebas de arquitectura: regla de dependencias entre capas": "EcommerceApi.Architecture.Tests",
    "45 pruebas de dominio y aplicación": "EcommerceApi.UnitTests",
    "13 pruebas de infraestructura sobre SQLite real": "EcommerceApi.Infrastructure.Tests",
    "29 pruebas de integración HTTP: 401, validación, BOLA y contrato": "EcommerceApi.Tests",
}

PAGINAS = {
    "comicteca.html": {
        "url": "https://raw.githubusercontent.com/lanuzalorenzo/comicteca/main/docs/capacidades.md",
        "env": "COMICTECA_DOC",
        "filas": COMICTECA_FILAS,
        "sin_fila": [
            "99 pruebas .NET y 41 comprobaciones de interfaz",
            "Renovación de MSAL bajo la CSP",
        ],
        "textos": ["renovación de MSAL bajo"],
        "fecha": "es",
        "pruebas": r"(\d+) pruebas \.NET y (\d+) comprobaciones de interfaz",
    },
    "api.html": {
        "url": "https://raw.githubusercontent.com/lanuzalorenzo/lab-api-local-azure/main/docs/capacidades.md",
        "env": "LAB_API_DOC",
        "filas": API_FILAS,
        "sin_fila": [
            "Scopes y roles granulares de Entra ID",
            "Alta disponibilidad y copias de seguridad",
        ],
        "textos": [],
        "fecha": "iso",
        "proyectos": API_PROYECTOS,
        "total": r"(\d+) pruebas que se ejecutan en CI",
    },
}

FILA_PAGINA = re.compile(
    r'<span class="spec-name">(.*?)</span>.*?<span class="module-status [^"]*">([^<]+)</span>',
    re.S,
)
ETIQUETA = re.compile(r"<[^>]+>")
MARCA_FECHA = re.compile(r"<!-- estados: (\d{4}-\d{2}-\d{2}) -->")
ESTADO = re.compile(r"\b(" + "|".join(ESTADOS) + r")\b")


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


def filas_pagina(html: str) -> list[tuple[str, str]]:
    return [
        (ETIQUETA.sub("", nombre).strip(), insignia.strip())
        for nombre, insignia in FILA_PAGINA.findall(html)
    ]


def estado(texto: str) -> str | None:
    # La etiqueta de presentación «Diseño · runbook listo» equivale a «Runbook preparado».
    if "runbook listo" in texto.lower():
        return "Runbook preparado"
    encontrados = [(texto.find(e), e) for e in ESTADOS if e in texto]
    return min(encontrados)[1] if encontrados else None


def fecha_fuente(cfg: dict, markdown: str) -> date | None:
    if cfg["fecha"] == "es":
        m = re.search(r"La última comprobación es del (\d{1,2}) de (\w+) de (\d{4})", markdown)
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
    conocidas = set(cfg["filas"]) | set(cfg.get("proyectos", {})) | set(cfg.get("sin_fila", []))
    for fila, insignia in pagina:
        clave = cfg["filas"].get(fila)
        if clave is None:
            continue
        candidatas = [estado_celda for celda, estado_celda in matriz if clave in celda]
        if not candidatas:
            fallos.append(f"{nombre}: «{fila}» apunta a «{clave}», que ya no está en la matriz")
            continue
        if len(candidatas) > 1:
            fallos.append(f"{nombre}: «{clave}» coincide con {len(candidatas)} filas de la matriz")
            continue
        en_fuente = estado(candidatas[0])
        en_pagina = estado(insignia)
        if en_fuente is None:
            fallos.append(f"{nombre}: la fila «{clave}» de la matriz no declara estado")
        elif en_pagina is None:
            fallos.append(f"{nombre}: «{fila}» muestra «{insignia}», que no es un estado de la lista")
        elif en_fuente != en_pagina:
            fallos.append(
                f"{nombre}: «{fila}» muestra «{insignia}» y la fuente dice «{en_fuente}»"
            )

    # Filas nuevas en la página que nadie ha emparejado.
    vistas = {fila for fila, _ in pagina}
    for fila, _ in pagina:
        if fila not in conocidas:
            fallos.append(f"{nombre}: «{fila}» no está en la tabla de correspondencias del script")

    # Correspondencias huérfanas: una fila que la página ya no publica con ese nombre.
    for grupo in ("filas", "proyectos", "sin_fila"):
        for fila in cfg.get(grupo, ()):
            if fila not in vistas:
                fallos.append(f"{nombre}: la correspondencia «{fila}» no existe en la página")

    # Recuentos de pruebas.
    if "pruebas" in cfg:
        patron = re.compile(cfg["pruebas"])
        en_pagina = patron.search(html)
        en_fuente = patron.search(markdown)
        if not en_pagina:
            fallos.append(f"{nombre}: no encuentro el recuento de pruebas en la página")
        elif not en_fuente:
            fallos.append(f"{nombre}: no encuentro el recuento de pruebas en la fuente")
        elif en_pagina.groups() != en_fuente.groups():
            fallos.append(
                f"{nombre}: la página dice {' y '.join(en_pagina.groups())} y la fuente "
                f"{' y '.join(en_fuente.groups())}"
            )
        else:
            print(f"  ok    {' y '.join(en_pagina.groups())} pruebas")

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
