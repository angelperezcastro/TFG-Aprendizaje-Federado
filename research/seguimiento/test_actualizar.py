"""Regresiones de la interfaz de actualización. Cada prueba usa un repositorio temporal."""
import csv
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from xml.etree import ElementTree as ET
from zipfile import ZipFile

SOURCE = Path(__file__).resolve().parent


class SeguimientoTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.base = self.root / "research/seguimiento"
        self.base.mkdir(parents=True)
        for name in ("actualizar.py", "jornadas.csv", "fases.csv",
                     "Cronograma_AngelPerez.xlsx", "Cronograma_seguimiento.xlsx"):
            shutil.copyfile(SOURCE / name, self.base / name)
        self.script = self.base / "actualizar.py"
        self.book = self.base / "Cronograma_seguimiento.xlsx"
        for row in self.rows("jornadas.csv"):
            path = self.root / row["fuente"]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.touch()

    def rows(self, name):
        with (self.base / name).open(encoding="utf-8-sig", newline="") as stream:
            return list(csv.DictReader(stream))

    def edit(self, name, **values):
        rows = self.rows(name)
        rows[-1].update(values)
        with (self.base / name).open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)

    def cli(self, *args, error=None, inject=None):
        cmd = [sys.executable]
        if inject:
            cmd += ["-c", inject + "; import runpy,sys; runpy.run_path(sys.argv.pop(1),run_name='__main__')"]
        proc = subprocess.run(cmd + [str(self.script), *args], cwd=self.root, capture_output=True,
                              encoding="utf-8", env={**os.environ, "PYTHONIOENCODING":"utf-8"})
        if error is None:
            self.assertEqual(proc.returncode, 0, proc.stderr)
        else:
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn(error, proc.stderr)

    def rejected(self, message):
        before = self.book.read_bytes()
        files = set(self.base.iterdir())
        for args in ((), ("--check",)):
            self.cli(*args, error=message)
            self.assertEqual(self.book.read_bytes(), before)
            self.assertEqual(set(self.base.iterdir()), files)

    def test_illegal_xml(self):
        for char in ("\v", "\0", "\x08", "\x1f", "\ufffe", "\uffff"):
            with self.subTest(code=ord(char)):
                self.edit("jornadas.csv", actividad="Actividad"+char)
                self.rejected(f"registro {len(self.rows('jornadas.csv'))}, campo actividad: U+{ord(char):04X}")
        self.edit("jornadas.csv", actividad="Actividad")
        self.edit("fases.csv", dependencia="x\v")
        self.rejected("campo dependencia: U+000B")

    def test_text_round_trip_and_idempotence(self):
        value = " \tÁngel & <datos> \"Δ\" 🧪\r\n=literal\t"
        self.edit("jornadas.csv", actividad=value)
        before = self.book.read_bytes()
        self.cli("--check", error="desactualizado")
        self.assertEqual(self.book.read_bytes(), before)
        self.cli()
        with ZipFile(self.book) as archive:
            xml = ET.fromstring(archive.read("xl/worksheets/sheet4.xml"))
            self.assertIn(value, [node.text for node in xml.findall(".//{*}t")])
        before, stamp = self.book.read_bytes(), self.book.stat().st_mtime_ns
        self.cli()
        self.cli("--check")
        self.assertEqual((self.book.read_bytes(), self.book.stat().st_mtime_ns), (before, stamp))

    def test_invalid_states(self):
        for state in ("", "  ", "Inventado"):
            with self.subTest(state=state):
                self.edit("fases.csv", estado=state)
                self.rejected("estado vacío o no admitido")

    def test_undocumented(self):
        self.edit("fases.csv", estado="No documentado", hito_documentado="", jornada_evidencia="")
        self.cli()
        self.cli("--check")

    def test_evidence(self):
        self.edit("fases.csv", hito_documentado=" ")
        self.rejected("se requieren hito")
        self.edit("fases.csv", hito_documentado="Hito", jornada_evidencia="122")
        self.rejected("sin jornada cerrada")

    def test_xml_and_relationship_corruption(self):
        with ZipFile(self.book) as archive:
            parts = {k:archive.read(k) for k in archive.namelist()}
        for name, data, error in [
            ("xl/worksheets/sheet4.xml", b"<bad>\x0b</bad>", "XML inválido"),
            ("xl/_rels/workbook.xml.rels", parts["xl/_rels/workbook.xml.rels"].replace(
                b"worksheets/sheet4.xml", b"missing.xml"), "Relación sin destino")]:
            with self.subTest(name=name):
                with ZipFile(self.book, "w") as archive:
                    for k,v in parts.items():
                        archive.writestr(k, data if k == name else v)
                self.rejected(error)

    def test_broken_zip(self):
        self.book.write_bytes(b"broken")
        self.rejected("zip file")

    def test_write_failures(self):
        self.edit("jornadas.csv", actividad="Cambio válido")
        before, files = self.book.read_bytes(), set(self.base.iterdir())
        for target in ("zipfile.ZipFile.writestr", "os.replace"):
            self.cli(error="fallo inducido", inject=f"from unittest.mock import patch; patch('{target}',side_effect=OSError('fallo inducido')).start()")
            self.assertEqual(self.book.read_bytes(), before)
            self.assertEqual(set(self.base.iterdir()), files)

    def test_invalid_temporary_xml(self):
        self.edit("jornadas.csv", actividad="Cambio válido")
        before, files = self.book.read_bytes(), set(self.base.iterdir())
        self.cli(error="XML inválido", inject="import xml.etree.ElementTree as ET; ET.tostring=lambda *a,**k: b'<incompleto>'")
        self.assertEqual(self.book.read_bytes(), before)
        self.assertEqual(set(self.base.iterdir()), files)

    def test_duplicate_day(self):
        self.edit("jornadas.csv", jornada="1")
        self.rejected("Duplicado")

    def test_original_digest(self):
        source = self.base / "Cronograma_AngelPerez.xlsx"
        self.assertEqual(hashlib.sha256(source.read_bytes()).hexdigest(),
                         "63225d89bc88ebe70e5f7512089e09f0ea61fb6f06521f556f2499507cb44780")
        source.write_bytes(source.read_bytes()+b"x")
        self.rejected("SHA-256")


if __name__ == "__main__":
    unittest.main()
