"""Actualiza el seguimiento local a partir de los registros de cierres y fases."""
import argparse
import csv
import hashlib
import os
import posixpath
import re
from datetime import date, timedelta
from pathlib import Path
from tempfile import NamedTemporaryFile
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, BadZipFile, ZipFile, ZipInfo

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[1]
ORIGINAL = BASE / "Cronograma_AngelPerez.xlsx"
OUTPUT = BASE / "Cronograma_seguimiento.xlsx"
SHA256 = "63225d89bc88ebe70e5f7512089e09f0ea61fb6f06521f556f2499507cb44780"
NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
ND = "No documentada"
EPOCH = date(1899, 12, 30)
TOTAL = 121
INVALID_XML = re.compile(r"[^\x09\x0a\x0d\x20-\ud7ff\ue000-\ufffd\U00010000-\U0010ffff]")
STATES = {"Con revisión pendiente", "Formulada para revisión", "Pendiente de respuesta",
          "Sin iniciar", "Borradores parciales", "En curso", "Completada", "No documentado"}


def records(name):
    with (BASE / name).open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    for number, row in enumerate(rows, 1):
        for field, value in row.items():
            if field is None or value is None:
                raise ValueError(f"{name}, registro {number}: número de campos incorrecto")
            invalid = INVALID_XML.search(value)
            if invalid:
                code = ord(invalid.group())
                raise ValueError(f"{name}, registro {number}, campo {field}: U+{code:04X} prohibido en XML 1.0")
    return rows


def day(value):
    return (date.fromisoformat(value) - EPOCH).days if value else ND


def sheet(rows, widths, date_columns=(), scale=None):
    tab = ET.Element("worksheet", xmlns=NS)
    view = ET.SubElement(ET.SubElement(tab, "sheetViews"), "sheetView", workbookViewId="0")
    ET.SubElement(view, "pane", ySplit="1", topLeftCell="A2", state="frozen")
    cols = ET.SubElement(tab, "cols")
    for i, width in enumerate(widths, 1):
        ET.SubElement(cols, "col", min=str(i), max=str(i), width=str(width), customWidth="1")
    data = ET.SubElement(tab, "sheetData")
    for i, values in enumerate(rows, 1):
        row = ET.SubElement(data, "row", r=str(i), ht="36", customHeight="1")
        for j, value in enumerate(values):
            ref = chr(65 + j) + str(i)
            style = 3 if i == 1 else 32
            formula = isinstance(value, tuple)
            if formula:
                expression, value = value
            if i > 1 and j in date_columns and isinstance(value, int):
                style = 33
            if ref == "B4" and rows[0][0] == "Resumen V3.0":
                style = 34
            cell = ET.SubElement(row, "c", r=ref, s=str(style))
            if formula:
                ET.SubElement(cell, "f").text = expression
            if isinstance(value, str) and not formula:
                cell.set("t", "inlineStr")
                node = ET.SubElement(ET.SubElement(cell, "is"), "t")
                if value != value.strip():
                    node.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
                node.text = value
            else:
                if isinstance(value, str):
                    cell.set("t", "str")
                ET.SubElement(cell, "v").text = str(value)
    if scale:
        cf = ET.SubElement(tab, "conditionalFormatting", sqref=scale)
        rule = ET.SubElement(cf, "cfRule", type="colorScale", priority="1")
        colors = ET.SubElement(rule, "colorScale")
        for kind in ("min", "max"):
            ET.SubElement(colors, "cfvo", type=kind)
        for rgb in ("FFD9EAE2", "FFF2CBAB"):
            ET.SubElement(colors, "color", rgb=rgb)
    return ET.tostring(tab, encoding="utf-8").replace(b"\r", b"&#13;")


def build(parts):
    daily = records("jornadas.csv")
    phases = records("fases.csv")
    count = len(daily)
    if not 1 <= count <= TOTAL:
        raise ValueError("Número de jornadas fuera del calendario nominal")
    days = [["Jornada cerrada", "Fecha nominal", "Efectiva", "Desvío (días)", "Actividad documentada", "Fuente en el repositorio"]]
    for i, record in enumerate(daily, 1):
        week, offset = divmod(i-1, 5)
        planned = date(2026, 11, 23) + timedelta(days=7*week+offset)
        if int(record["jornada"]) != i or record["prevista"] != planned.isoformat():
            raise ValueError(f"Duplicado, salto o fecha nominal incorrecta en jornada {i}")
        if not record["actividad"].strip() or not (ROOT / record["fuente"]).is_file():
            raise ValueError(f"Falta actividad o fuente en jornada {i}")
        actual = day(record["efectiva"])
        expected = day(record["prevista"])
        n = i+1
        delta = (f'IF(ISNUMBER(C{n}),C{n}-B{n},"")', actual-expected if isinstance(actual,int) else "")
        days.append([i, expected, actual, delta, record["actividad"], record["fuente"]])

    original = ET.fromstring(parts["xl/worksheets/sheet1.xml"])
    cells = {c.get("r"): c.findtext(f"{{{NS}}}v") for c in original.iter(f"{{{NS}}}c")}
    strings = ["".join(el.itertext()) for el in ET.fromstring(parts["xl/sharedStrings.xml"])]
    if [int(p["fila_tutor"]) for p in phases] != list(range(3,9)):
        raise ValueError("Las seis fases deben corresponder a las filas 3–8 de Hoja1")
    stages = [["Fase del tutor","Primera semana","Última semana","Inicio efectivo","Fin efectivo","Desvío fin (semanas)","Estado observado","Último hito documentado","Fecha evidencia","Dependencia / bloqueo","Próximo objetivo"]]
    for p in phases:
        r = p["fila_tutor"]
        weeks = [key[:-len(r)] for key,v in cells.items() if key.rstrip("0123456789") not in ("A","B") and key.endswith(r) and v=="1"]
        first,last = weeks[0], weeks[-1]
        name = strings[int(cells["B"+r])]
        i = len(stages)+1
        start, end = day(p["inicio_efectivo"]), day(p["fin_efectivo"])
        if isinstance(start,int) and isinstance(end,int) and end < start:
            raise ValueError("Fin de fase anterior al inicio")
        if p["estado"] not in STATES:
            raise ValueError(f"Fase {r}: estado vacío o no admitido")
        evidence_date = ND
        if p["jornada_evidencia"] or p["hito_documentado"].strip() or p["estado"] != "No documentado":
            if not p["hito_documentado"].strip() or not p["jornada_evidencia"].isdecimal():
                raise ValueError(f"Fase {r}: se requieren hito documentado y jornada de evidencia")
            evidence = int(p["jornada_evidencia"])
            if not 1 <= evidence <= count:
                raise ValueError(f"Fase {r}: hito sin jornada cerrada")
            evidence_date = (f"Jornadas!C{evidence+1}", days[evidence][2])
        if p["estado"] == "Sin iniciar" and (isinstance(start, int) or isinstance(end, int)):
            raise ValueError(f"Fase {r}: estado Sin iniciar incompatible con fechas efectivas")
        last_week = int(cells[last+"2"])
        deviation = (end-last_week)//7 if isinstance(end,int) else ""
        stages.append([(f"Hoja1!B{r}",name),(f"Hoja1!{first}2",int(cells[first+"2"])),
                       (f"Hoja1!{last}2",last_week),start,end,
                       (f'IF(ISNUMBER(E{i}),INT((E{i}-C{i})/7),"")',deviation),
                       p["estado"],p["hito_documentado"] or "No documentado",evidence_date,
                       p["dependencia"],p["proximo_objetivo"]])
    overview = [["Resumen V3.0","Valor","Interpretación"],
                ["Jornadas cerradas",(f"COUNT(Jornadas!A2:A{TOTAL+1})",count),"Cierres documentales verificados"],
                ["Jornadas previstas",TOTAL,"V2.1 hasta la jornada 30 y V3.0 desde la 31"],
                ["Cobertura documental",("B2/B3",count/TOTAL),"Las fases del tutor tienen estados cualitativos en Fases"],
                ["Semanas completas",("INT(B2/5)",count//5),"Semanas completas de cinco jornadas"],
                ["Horas equivalentes",("B2*3",count*3),"Tres horas previstas por jornada. Duración real no documentada en este registro"],
                ["Próxima jornada abierta",('IF(B2<B3,B2+1,"")',count+1 if count<TOTAL else ""),"Fuera del recuento de cierres"],
                ["Hito / propuesta",( "Fases!H4",stages[3][7]),("Fases!G4",stages[3][6])],
                ["Próximo objetivo de propuesta",("Fases!K4",stages[3][10]),("Fases!J4",stages[3][9])],
                ["Fecha límite interna","10/05/2027","El calendario original del tutor se consulta en Hoja1"]]
    sheets = {"Resumen":sheet(overview,[34,46,65]),"Fases":sheet(stages,[43,17,17,17,17,18,24,46,19,43,44],(1,2,3,4,8)),
              "Jornadas":sheet(days,[18,18,18,17,66,59],(1,2),f"D2:D{count+1}")}
    # Añadir partes sin reserializar el original (VML, comentarios, impresión y cachés).
    def insert(part, tag, content):
        marker = f"</{tag}>".encode()
        parts[part] = parts[part].replace(marker, content.encode()+marker, 1)

    for i,(name,xml) in enumerate(sheets.items(),2):
        target = f"worksheets/sheet{i}.xml"
        rid = f"rId{i+4}"
        parts["xl/"+target] = xml
        insert("xl/workbook.xml","sheets",f'<sheet name="{name}" sheetId="{i}" r:id="{rid}"/>')
        insert("xl/_rels/workbook.xml.rels","Relationships",f'<Relationship Id="{rid}" Type="{REL}/worksheet" Target="{target}"/>')
        insert("[Content_Types].xml","Types",f'<Override PartName="/xl/{target}" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>')
    key = "xl/styles.xml"
    parts[key] = parts[key].replace(b'<cellXfs count="33"', b'<cellXfs count="35"')
    insert(key,"cellXfs",''.join(f'<xf numFmtId="{n}" fontId="0" fillId="0" borderId="0" xfId="0" applyNumberFormat="1"/>' for n in (14,10)))
    key = "docProps/app.xml"
    parts[key] = parts[key].replace(b"<vt:i4>1<",b"<vt:i4>4<").replace(b'size="1" baseType="lpstr"',b'size="4" baseType="lpstr"').replace(b"<vt:lpstr>Hoja1</vt:lpstr>",''.join(f"<vt:lpstr>{n}</vt:lpstr>" for n in ("Hoja1",*sheets)).encode())
    parts["xl/workbook.xml"] = parts["xl/workbook.xml"].replace(b"<calcPr ", b'<calcPr fullCalcOnLoad="1" ')


def matches_valid_package(path, expected):
    """Leer todas las partes comprueba sus CRC, incluso si hay alguna diferencia."""
    with ZipFile(path) as archive:
        names = archive.namelist()
        members = set(names)
        if len(names) != len(members):
            raise ValueError("ZIP con partes duplicadas")
        matches = members == expected.keys()
        for name in names:
            data = archive.read(name)
            if name.endswith((".xml", ".rels", ".vml")):
                try:
                    root = ET.fromstring(data)
                except ET.ParseError as exc:
                    raise ValueError(f"XML inválido en {name}: {exc}") from exc
                if name.endswith(".rels"):
                    base = posixpath.dirname(posixpath.dirname(name))
                    ids = set()
                    for rel in root:
                        if not rel.get("Id") or rel.get("Id") in ids:
                            raise ValueError(f"Identificador de relación inválido en {name}")
                        ids.add(rel.get("Id"))
                        if rel.get("TargetMode") != "External":
                            target = posixpath.normpath(posixpath.join(base, rel.get("Target", "")))
                            if target.lstrip("/") not in members:
                                raise ValueError(f"Relación sin destino en {name}: {target}")
            if data != expected.get(name):
                matches = False
        return matches


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verificar sin escribir")
    check = parser.parse_args().check
    if hashlib.sha256(ORIGINAL.read_bytes()).hexdigest() != SHA256:
        raise SystemExit("SHA-256 del original incorrecto")
    with ZipFile(ORIGINAL) as archive:
        parts = {k:archive.read(k) for k in archive.namelist()}
    build(parts)
    if OUTPUT.exists() and matches_valid_package(OUTPUT, parts):
        print("Seguimiento coherente. Sin cambios.")
        return
    if check:
        raise SystemExit("Seguimiento ausente o desactualizado")
    with NamedTemporaryFile(dir=BASE, delete=False) as temp:
        path = Path(temp.name)
    try:
        with ZipFile(path,"w") as archive:
            for name,data in parts.items():
                archive.writestr(ZipInfo(name),data,compress_type=ZIP_DEFLATED)
        if not matches_valid_package(path, parts):
            raise ValueError("El XLSX temporal difiere de las partes previstas")
        os.replace(path,OUTPUT)
    finally:
        path.unlink(missing_ok=True)
    print("Seguimiento actualizado.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, BadZipFile, csv.Error) as exc:
        raise SystemExit(f"Error de seguimiento: {exc}") from exc
