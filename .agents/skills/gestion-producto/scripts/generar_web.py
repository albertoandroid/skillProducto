#!/usr/bin/env python3
"""Genera el cuaderno HTML autónomo a partir de las fases de un producto."""

import argparse
import json
import re
from dataclasses import dataclass
from html import escape
from pathlib import Path
from string import Template
from tempfile import NamedTemporaryFile

PLANTILLA = Path(__file__).resolve().parents[1] / "assets" / "plantilla.html"
FASES = {
    "P1": "Visión",
    "P2": "Descubrimiento",
    "P3": "PRD",
    "P4": "Backlog candidato",
    "P5": "Priorización",
    "P6": "MVP",
    "P7": "Plan de ejecución",
}
ESTADOS = {
    "en elaboración": "borrador",
    "en revisión": "revision",
    "bloqueada": "bloqueada",
    "aprobada": "aprobada",
    "requiere revalidación": "revalidar",
}
MARCA = "<!-- gestion-producto: web generada -->"


@dataclass
class Fase:
    codigo: str
    version: int
    estado: str
    resumen: str
    base: str
    aprobacion: str
    cuerpo: str


def leer_fase(ruta):
    nombre = re.fullmatch(r"(P[1-7])-v([1-9]\d*)\.md", ruta.name)
    if not nombre:
        raise ValueError(f"{ruta.name}: usa el formato P1-v1.md.")
    cabecera, _, cuerpo = ruta.read_text(encoding="utf-8").strip().partition("\n\n")
    campos = {}
    for linea in cabecera.splitlines():
        clave, _, valor = linea.partition(":")
        if clave not in {"Estado", "Resumen", "Base", "Aprobación"} or clave in campos:
            raise ValueError(f"{ruta.name}: campo desconocido o duplicado «{clave}».")
        campos[clave] = valor.strip()
    if not all(campos.get(campo) for campo in ("Estado", "Resumen", "Base")):
        raise ValueError(f"{ruta.name}: completa Estado, Resumen y Base.")
    estado = campos["Estado"]
    aprobacion = campos.get("Aprobación", "")
    if estado not in ESTADOS:
        raise ValueError(f"{ruta.name}: estado desconocido «{estado}».")
    if estado == "aprobada" and aprobacion.casefold().rstrip(".") in {"", "pendiente", "por confirmar"}:
        raise ValueError(f"{ruta.name}: falta la referencia de la aprobación explícita.")
    if estado != "aprobada" and aprobacion:
        raise ValueError(f"{ruta.name}: reserva Aprobación para las versiones aprobadas.")
    contenido, _, revision = cuerpo.partition("\n## Revisión\n")
    if not contenido.strip() or not revision.strip() or re.search(r"^## ", revision, re.M):
        raise ValueError(f"{ruta.name}: falta el contenido o la sección final «## Revisión».")
    return Fase(nombre[1], int(nombre[2]), estado, campos["Resumen"],
                campos["Base"], aprobacion, cuerpo)


# Subconjunto de Markdown usado por las plantillas. El texto nunca se inserta como HTML.
EN_LINEA = re.compile(r"\*\*(.+?)\*\*|`([^`]+)`|\[([^\]]+)\]\(([^)\s]+)\)")


def formato(texto, disponibles):
    partes = []
    inicio = 0
    for marca in EN_LINEA.finditer(texto):
        partes.append(escape(texto[inicio:marca.start()]))
        negrita, codigo, etiqueta, destino = marca.groups()
        if negrita:
            partes.append(f"<strong>{escape(negrita)}</strong>")
        elif codigo:
            partes.append(f"<code>{escape(codigo)}</code>")
        else:
            if destino not in disponibles and not re.fullmatch(r"https?://[^/\s]+[^\s]*", destino):
                raise ValueError(f"Enlace no admitido o fase ausente: {destino}")
            partes.append(f'<a href="{escape(destino)}">{escape(etiqueta)}</a>')
        inicio = marca.end()
    partes.append(escape(texto[inicio:]))
    return "".join(partes)


def tabla(lineas, disponibles):
    filas = [[celda.strip() for celda in fila[1:-1].split("|")] for fila in lineas]
    if (len(filas) < 3 or not all(fila.startswith("|") and fila.endswith("|") for fila in lineas)
            or any(len(fila) != len(filas[0]) for fila in filas)
            or not all(re.fullmatch(r":?-{3,}:?", celda) for celda in filas[1])):
        raise ValueError(f"Revisa las columnas y el separador de la tabla «{lineas[0]}».")
    cabecera = "".join(f'<th scope="col">{formato(c, disponibles)}</th>' for c in filas[0])
    cuerpo = []
    for fila in filas[2:]:
        celdas = "".join(
            f'<td data-campo="{escape(campo)}">{formato(valor, disponibles)}</td>'
            for campo, valor in zip(filas[0], fila)
        )
        cuerpo.append(f"<tr>{celdas}</tr>")
    return (f'<div class="tabla" tabindex="0"><table><thead><tr>{cabecera}</tr></thead>'
            f'<tbody>{"".join(cuerpo)}</tbody></table></div>')


def secciones(fase, disponibles):
    """Convierte bloques separados por líneas en blanco y crea su índice local."""
    bloques = []
    indice = []
    for bloque in re.split(r"\n\s*\n|\n(?=#{2,4} )", fase.cuerpo.strip()):
        lineas = [linea.strip() for linea in bloque.splitlines()]
        titulo = re.fullmatch(r"(#{2,4}) (.+)", lineas[0])
        if titulo:
            nivel = len(titulo[1])
            ancla = f"{fase.codigo.lower()}-v{fase.version}-s{len(bloques) + 1}"
            bloques.append(f'<h{nivel} id="{ancla}">{formato(titulo[2], disponibles)}</h{nivel}>')
            if nivel == 2:
                indice.append(f'<a href="#{ancla}">{escape(titulo[2])}</a>')
            lineas.pop(0)
        if not lineas:
            continue
        if lineas[0].startswith("|"):
            bloques.append(tabla(lineas, disponibles))
        elif re.match(r"(-|\d+\.) ", lineas[0]):
            tipo = "ul" if lineas[0].startswith("- ") else "ol"
            elementos = re.split(r"\n(?=(?:-|\d+\.) )", "\n".join(lineas))
            items = []
            for elemento in elementos:
                texto = re.sub(r"^(?:-|\d+\.) ", "", elemento)
                items.append(f"<li>{formato(texto, disponibles)}</li>")
            bloques.append(f'<{tipo}>{"".join(items)}</{tipo}>')
        else:
            bloques.append(f'<p>{formato(" ".join(lineas), disponibles)}</p>')
    return "\n".join(bloques), "".join(indice)


def ficha(fase, motivo, anteriores, disponibles):
    codigo = fase.codigo
    estado = "requiere revalidación" if motivo else fase.estado
    contenido, indice = secciones(fase, disponibles)
    aviso = f'<p class="aviso"><strong>Revalidación pendiente.</strong> {escape(motivo)}</p>' if motivo else ""
    aprobacion = ""
    if fase.aprobacion:
        aprobacion = f"<h3>Aprobación de v{fase.version}</h3><p>{escape(fase.aprobacion)}</p>"
    historial = []
    for previa in reversed(anteriores):
        if previa.estado == "aprobada":
            anterior, _ = secciones(previa, disponibles)
            historial.append(f"""
            <details><summary>Versión aprobada anterior · v{previa.version}</summary>
              <p>{escape(previa.resumen)}</p><p>Base · {escape(previa.base)}</p>
              <p>Aprobación · {escape(previa.aprobacion)}</p>{anterior}
            </details>""")
    return f"""
    <article id="{codigo.lower()}" aria-labelledby="titulo-{codigo}">
      <header class="portada">
        <div class="meta">{codigo} <span>/</span> v{fase.version}
          <span class="estado {ESTADOS[estado]}">{estado.capitalize()}</span>
        </div>
        <h1 id="titulo-{codigo}" tabindex="-1">{FASES[codigo]}</h1>
        <p>{escape(fase.resumen)}</p>
        <div class="arte" aria-hidden="true"><i></i><i></i><i></i><b></b></div>
      </header>
      {aviso}
      <div class="lectura">
        <aside>
          <nav aria-label="Secciones de {FASES[codigo]}"><h2>En esta fase</h2>{indice}</nav>
          <div class="base"><h3>Base de trabajo</h3><p>{escape(fase.base)}</p>{aprobacion}</div>
        </aside>
        <div class="texto">{contenido}{"".join(historial)}</div>
      </div>
    </article>"""


def renderizar(carpeta):
    datos = json.loads((carpeta / "producto.json").read_text(encoding="utf-8"))
    if not isinstance(datos, dict) or not all(
        isinstance(datos.get(k), str) and datos[k].strip() for k in ("nombre", "descripcion", "actual")
    ):
        raise ValueError("Completa nombre, descripcion y actual en producto.json.")
    fases = {}
    for ruta in carpeta.glob("P[0-9]*.md"):
        fase = leer_fase(ruta)
        fases.setdefault(fase.codigo, []).append(fase)
    actual = datos["actual"]
    if actual not in fases:
        raise ValueError(f"No hay documento para la fase actual «{actual}».")
    revalidar = datos.get("revalidar", {})
    if not isinstance(revalidar, dict) or not all(
        k in fases and isinstance(v, str) and v.strip() for k, v in revalidar.items()
    ):
        raise ValueError("Indica fases existentes y sus motivos en revalidar.")
    disponibles = {"#" + codigo.lower() for codigo in fases}
    menu = []
    paginas = []
    for codigo, titulo in FASES.items():
        numero = f'<span class="numero">{codigo[1]}</span>'
        if codigo not in fases:
            menu.append(f'<li><span class="pendiente" title="Sin entregar">{numero}{titulo}</span></li>')
            continue
        versiones = sorted(fases[codigo], key=lambda v: v.version)
        ultima = versiones[-1]
        motivo = revalidar.get(codigo)
        estado = "requiere revalidación" if motivo else ultima.estado
        menu.append(f'<li><a href="#{codigo.lower()}" class="{ESTADOS[estado]}" '
                    f'title="{estado.capitalize()}">{numero}{titulo}'
                    f'<span class="sr">, {estado}</span></a></li>')
        try:
            paginas.append(ficha(ultima, motivo, versiones[:-1], disponibles))
        except ValueError as error:
            raise ValueError(f"{codigo}: {error}") from error
    plantilla = Template(PLANTILLA.read_text(encoding="utf-8"))
    return plantilla.substitute(
        marca=MARCA, nombre=escape(datos["nombre"]), descripcion=escape(datos["descripcion"]),
        actual=actual.lower(), total=len(fases), menu="\n".join(menu), paginas="\n".join(paginas)
    )


def generar(carpeta):
    destino = carpeta / "index.html"
    if destino.exists():
        with destino.open(encoding="utf-8") as anterior:
            if MARCA not in anterior.read(120):
                raise ValueError(f"{destino} contiene otra web. Elige otra carpeta para el producto.")
    html = renderizar(carpeta)
    archivo = NamedTemporaryFile(dir=carpeta, mode="w", encoding="utf-8", delete=False)
    temporal = Path(archivo.name)
    try:
        with archivo:
            archivo.write(html)
        temporal.replace(destino)
    finally:
        temporal.unlink(missing_ok=True)
    return destino


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("carpeta", type=Path, help="Carpeta que contiene producto.json y las fases")
    args = parser.parse_args()
    try:
        print(generar(args.carpeta).resolve())
    except (OSError, ValueError) as error:
        parser.error(str(error))
