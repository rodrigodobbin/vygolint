import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

from helpers import REPO, catalogo_de_indicadores, entrada_de_indicador
from vygolint_catalog.avaliacao import validate_avaliacao
from vygolint_catalog.esqueleto import render_esqueleto
from vygolint_catalog.juntar import ids_por_categoria, injetar, ler_partes


def _yaml(doc):
    return yaml.safe_dump(doc, allow_unicode=True, sort_keys=False)


class JuntarTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cat = catalogo_de_indicadores()
        cls.por_id = {d["id"]: d for d in cls.cat["diretrizes"]}
        cls.esqueleto = render_esqueleto(
            cls.cat, jogo="J", sala_de_aula=False, fontes=["video"], artefatos={"video": ["gameplay/s.mp4"]},
            avaliador="teste", data="2026-12-02",
        )

    def _entrada(self, iid):
        return entrada_de_indicador(self.por_id[iid], ["video"])

    def test_categories_cover_the_catalog(self):
        por = ids_por_categoria(self.cat)
        self.assertEqual(sorted(i for ids in por.values() for i in ids), sorted(self.por_id))
        self.assertEqual(set(por), {c["chave"] for c in self.cat["categorias"]["categorias"]})
        self.assertEqual(por["aprendizado"], ["D40"])
        self.assertEqual(len(por["interacao"]), 15)

    def test_entries_replace_the_skeleton_blocks_and_keep_comments(self):
        d38 = self._entrada("D38")
        d38["unidades"][0]["fontes"]["video"]["observacao"] = "texto: com dois-pontos"
        entradas = {"D38": d38, "D40": self._entrada("D40"), "D06": self._entrada("D06"), "D03": self._entrada("D03")}
        texto, fora = injetar(self.esqueleto, entradas)
        self.assertEqual(fora, [])
        av = yaml.safe_load(texto)
        self.assertEqual(validate_avaliacao(av, self.cat), [])
        for iid, entrada in entradas.items():
            self.assertEqual(av["indicadores"][iid], entrada, iid)
        original = yaml.safe_load(self.esqueleto)
        self.assertEqual(av["indicadores"]["D01"], original["indicadores"]["D01"])
        self.assertEqual({k: v for k, v in av.items() if k != "indicadores"}, {k: v for k, v in original.items() if k != "indicadores"})
        comentarios = [linha for linha in self.esqueleto.split("\n") if linha.lstrip().startswith("#")]
        self.assertEqual([linha for linha in texto.split("\n") if linha.lstrip().startswith("#")], comentarios)
        self.assertEqual(list(av["indicadores"]), list(original["indicadores"]))
        # Injecting twice gives the same file.
        self.assertEqual(injetar(texto, entradas)[0], texto)

    def test_id_missing_from_the_file_is_reported(self):
        sem_d40 = "\n".join(self.esqueleto.split("\n")[: self.esqueleto.split("\n").index("  D40:")])
        texto, fora = injetar(sem_d40, {"D40": self._entrada("D40"), "D38": self._entrada("D38")})
        self.assertEqual(fora, ["D40"])
        self.assertEqual(yaml.safe_load(texto)["indicadores"]["D38"], self._entrada("D38"))

    def test_parts_are_checked_against_the_catalog(self):
        partes = {
            "aprendizado": _yaml({"D40": self._entrada("D40")}),
            "interacao": _yaml({"indicadores": {"D01": self._entrada("D01"), "D38": self._entrada("D38")}}),
        }
        entradas, erros, notas = ler_partes(partes, self.cat)
        self.assertEqual(erros, [])
        self.assertEqual(sorted(entradas), ["D01", "D38", "D40"])
        self.assertTrue(any("dentro de `indicadores:`" in n for n in notas))
        self.assertTrue(any(n.startswith("interacao: faltam indicadores da categoria: D02") for n in notas))
        self.assertIn("interacao: traz indicadores de outra categoria: D38", notas)
        self.assertFalse(any(n.startswith("aprendizado") for n in notas))

    def test_bad_parts_are_errors(self):
        partes = {
            "a": _yaml({"D38": self._entrada("D38")}),
            "b": _yaml({"D38": self._entrada("D38"), "D99": {}, "D38.1": {}, "D40": "texto"}),
            "c": "- lista",
            "d": "chave: [sem fechar",
        }
        entradas, erros, _ = ler_partes(partes, self.cat)
        self.assertEqual(list(entradas), ["D38"])
        self.assertIn("b: D38: já veio em a", erros)
        self.assertIn("b: D99: indicador inexistente no catálogo", erros)
        self.assertIn("b: D38.1: indicador inexistente no catálogo", erros)
        self.assertIn("b: D40: entrada deve ser mapa", erros)
        self.assertIn("c: o topo deve ser um mapa id -> entrada", erros)
        self.assertTrue(any(e.startswith("d: YAML inválido") for e in erros))


class JuntarCliTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cat = catalogo_de_indicadores()
        cls.por_id = {d["id"]: d for d in cls.cat["diretrizes"]}

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        r = subprocess.run(
            [sys.executable, str(REPO / "scripts" / "vygolint_scaffold.py"), "--jogo", "J",
             "--sala-de-aula", "false", "--fontes", "video", "--artefato", "video=gameplay/s.mp4", "--out", str(self.tmp / "o")],
            capture_output=True, text=True, cwd=self.tmp,
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        self.alvo = self.tmp / "o" / "avaliacao.yaml"
        self.cmd = [sys.executable, str(REPO / "scripts" / "vygolint_juntar.py"), str(self.alvo)]

    def tearDown(self):
        import shutil
        shutil.rmtree(self.tmp)

    def _parte(self, nome, doc):
        pasta = self.tmp / "o" / "partes"
        pasta.mkdir(exist_ok=True)
        (pasta / f"{nome}.yaml").write_text(_yaml(doc), encoding="utf-8")

    def _entrada(self, iid):
        return entrada_de_indicador(self.por_id[iid], ["video"])

    def test_merges_parts_and_reports_what_is_left(self):
        self._parte("linguagem", {"D38": self._entrada("D38")})
        self._parte("aprendizado", {"D40": self._entrada("D40")})
        r = subprocess.run(self.cmd, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("2 entrada(s) de 2 parte(s)", r.stdout)
        self.assertIn("38 indicador(es) sem parte", r.stdout)
        self.assertIn("ainda PREENCHER", r.stdout)
        av = yaml.safe_load(self.alvo.read_text(encoding="utf-8"))
        self.assertEqual(av["indicadores"]["D38"], self._entrada("D38"))
        self.assertEqual(av["indicadores"]["D40"], self._entrada("D40"))
        self.assertEqual(validate_avaliacao(av, self.cat), [])

    def test_errors_leave_the_file_untouched(self):
        antes = self.alvo.read_text(encoding="utf-8")
        self._parte("linguagem", {"D38": self._entrada("D38")})
        self._parte("outra", {"D38": self._entrada("D38"), "D38.1": {"grau": "atendido"}})
        r = subprocess.run(self.cmd, capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        self.assertIn("já veio em linguagem", r.stderr)
        self.assertIn("D38.1: indicador inexistente", r.stderr)
        self.assertIn("não foi alterado", r.stderr)
        self.assertEqual(self.alvo.read_text(encoding="utf-8"), antes)

    def test_no_parts(self):
        r = subprocess.run(self.cmd, capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        self.assertIn("nenhuma parte", r.stderr)


if __name__ == "__main__":
    unittest.main()
