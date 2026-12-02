import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

from helpers import REPO
from vygolint_catalog.build import build
from vygolint_catalog.indicadores import load_indicadores


def _d17():
    return yaml.safe_load((REPO / "catalog" / "D17.yaml").read_text(encoding="utf-8"))


class BuildTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.catalog = self.tmp / "catalog"
        self.docs = self.tmp / "docs"
        self.catalog.mkdir()
        shutil.copy(REPO / "catalog" / "schema.yaml", self.catalog)
        shutil.copy(REPO / "catalog" / "categorias.yaml", self.catalog)
        shutil.copy(REPO / "catalog" / "definicoes.yaml", self.catalog)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write(self, d, name=None):
        (self.catalog / (name or f"{d['id']}.yaml")).write_text(
            yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8"
        )

    def test_missing_files_are_errors(self):
        for nome in ("definicoes.yaml", "schema.yaml", "categorias.yaml"):
            with self.subTest(nome=nome):
                guardado = (self.catalog / nome).read_text(encoding="utf-8")
                (self.catalog / nome).unlink()
                self.write(_d17())
                cat, errors = load_indicadores(self.catalog)
                self.assertIsNone(cat)
                self.assertTrue(any(nome in e for e in errors), errors)
                self.assertTrue(any(nome in e for e in build(self.catalog, self.docs)))
                self.assertFalse(self.docs.exists())
                (self.catalog / nome).write_text(guardado, encoding="utf-8")

    def test_invalid_glossary_is_error(self):
        (self.catalog / "definicoes.yaml").write_text("termos: [{chave: x}]\n", encoding="utf-8")
        self.write(_d17())
        self.assertTrue(any("definicoes.yaml" in e for e in build(self.catalog, self.docs)))
        (self.catalog / "definicoes.yaml").write_text("termos: [unclosed\n", encoding="utf-8")
        errors = build(self.catalog, self.docs)
        self.assertEqual(len(errors), 1)
        self.assertIn("definicoes.yaml: YAML inválido", errors[0])

    def test_lint_runs_in_build(self):
        d = _d17()
        d["indicador"]["enunciado"] += " Vale em todo desafio."
        self.write(d)
        errors = build(self.catalog, self.docs)
        self.assertTrue(any('não lista "desafio"' in e for e in errors), errors)
        self.assertFalse(self.docs.exists())

    def test_valid_catalog_writes_both_docs(self):
        self.write(_d17())
        self.assertEqual(build(self.catalog, self.docs), [])
        md = (self.docs / "catalogo.md").read_text(encoding="utf-8")
        tex = (self.docs / "catalogo.tex").read_text(encoding="utf-8")
        self.assertIn("| D17 |", md)
        self.assertIn("**Definições.**", md)
        self.assertIn("D17 &", tex)

    def test_invalid_catalog_writes_nothing(self):
        d = _d17()
        d["indicador"]["calculo"] = "soma"
        self.write(d)
        errors = build(self.catalog, self.docs)
        self.assertTrue(errors)
        self.assertFalse(self.docs.exists())

    def test_file_of_the_grade_model_is_refused(self):
        d = _d17()
        del d["indicador"]
        d["criterios"] = [{"id": "D17.1", "nivel": "A"}]
        self.write(d)
        errors = build(self.catalog, self.docs)
        self.assertTrue(any("indicador" in e for e in errors), errors)
        self.assertTrue(any("criterios" in e for e in errors), errors)

    def test_yaml_syntax_error_reports_filename_and_writes_nothing(self):
        (self.catalog / "D17.yaml").write_text("id: D17\ncategoria: [unclosed\n", encoding="utf-8")
        errors = build(self.catalog, self.docs)
        self.assertEqual(len(errors), 1)
        self.assertIn("D17.yaml", errors[0])
        self.assertFalse(self.docs.exists())

    def test_non_map_file_reports_filename(self):
        (self.catalog / "D17.yaml").write_text("- a\n- b\n", encoding="utf-8")
        errors = build(self.catalog, self.docs)
        self.assertTrue(errors)
        self.assertTrue(all("D17.yaml" in e for e in errors))
        self.assertFalse(self.docs.exists())

    def test_filename_must_match_id(self):
        self.write(_d17(), name="D18.yaml")
        errors = build(self.catalog, self.docs)
        self.assertTrue(any("D18.yaml" in e and "D17" in e for e in errors))

    def test_build_is_deterministic(self):
        self.write(_d17())
        build(self.catalog, self.docs)
        first = (self.docs / "catalogo.md").read_bytes()
        build(self.catalog, self.docs)
        self.assertEqual(first, (self.docs / "catalogo.md").read_bytes())

    def test_cli_exit_codes(self):
        self.write(_d17())
        cmd = [sys.executable, str(REPO / "scripts" / "build_catalog.py"), "--catalog", str(self.catalog), "--docs", str(self.docs)]
        ok = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertIn("OK: 1 indicadores", ok.stdout)
        d = _d17()
        del d["fonte"]
        self.write(d)
        bad = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(bad.returncode, 1)
        self.assertIn("fonte", bad.stderr)

    def test_repo_docs_are_up_to_date(self):
        self.assertEqual(build(REPO / "catalog", self.docs), [])
        for nome in ("catalogo.md", "catalogo.tex"):
            with self.subTest(nome=nome):
                self.assertEqual(
                    (self.docs / nome).read_text(encoding="utf-8"), (REPO / "docs" / nome).read_text(encoding="utf-8"),
                    f"docs/{nome} desatualizado: rode scripts/build_catalog.py",
                )


if __name__ == "__main__":
    unittest.main()
