import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

from helpers import REPO, avaliacao_de_indicadores, catalogo_de_indicadores, fontes_do_item, total_de
from vygolint_catalog.calculo import calcular
from vygolint_catalog.sensibilidade import analisar, render_sensibilidade, resumo


def _res(*estados_e_valores, fora=()):
    """Result with one category `a` holding the given (estado, valor) indicators and one category `b` with one at 1."""
    indicadores = {f"A{n}": {"estado": e, "valor": v} for n, (e, v) in enumerate(estados_e_valores)}
    indicadores["B0"] = {"estado": "calculado", "valor": 1.0}
    for iid in fora:
        indicadores[iid] = {"estado": "fora_do_contexto"}
    return {
        "indicadores": indicadores,
        "categorias": {
            "a": {"nome": "A", "indicadores": [i for i in indicadores if i.startswith("A")] + list(fora)},
            "b": {"nome": "B", "indicadores": ["B0"]},
        },
    }


class AnalisarTest(unittest.TestCase):
    def test_base_is_the_arithmetic_mean_with_no_evidence_counting_zero(self):
        a = analisar(_res(("calculado", 1.0), ("calculado", 0.5), ("sem_evidencia", 0.0)))["categorias"]["a"]
        self.assertAlmostEqual(a["base"], 0.5)
        self.assertEqual((a["n"], a["sem_evidencia"]), (3, 1))

    def test_no_evidence_leaves_the_mean_and_can_only_raise_it(self):
        a = analisar(_res(("calculado", 1.0), ("calculado", 0.5), ("sem_evidencia", 0.0)))["categorias"]["a"]
        self.assertAlmostEqual(a["sem_evidencia_fora"], 0.75)
        self.assertGreaterEqual(a["sem_evidencia_fora"], a["base"])

    def test_zero_denominator_stays_in_the_mean(self):
        a = analisar(_res(("calculado", 1.0), ("denominador_zero", 0.0)))["categorias"]["a"]
        self.assertAlmostEqual(a["sem_evidencia_fora"], 0.5)

    def test_category_with_only_unseen_indicators_has_no_index_under_the_alternative(self):
        an = analisar(_res(("sem_evidencia", 0.0), ("sem_evidencia", 0.0)))
        self.assertEqual(an["categorias"]["a"]["base"], 0.0)
        self.assertIsNone(an["categorias"]["a"]["sem_evidencia_fora"])
        self.assertEqual(resumo(an, "sem_evidencia_fora")["ficam_sem_indice"], ["a"])

    def test_geometric_mean_punishes_imbalance_and_collapses_on_zero(self):
        a = analisar(_res(("calculado", 1.0), ("calculado", 0.25)))["categorias"]["a"]
        self.assertAlmostEqual(a["base"], 0.625)
        self.assertAlmostEqual(a["geometrica"], 0.5)
        a = analisar(_res(("calculado", 1.0), ("calculado", 0.0)))["categorias"]["a"]
        self.assertEqual(a["geometrica"], 0.0)

    def test_out_of_context_never_enters(self):
        a = analisar(_res(("calculado", 0.5), fora=("A9",)))["categorias"]["a"]
        self.assertEqual(a["n"], 1)
        self.assertAlmostEqual(a["base"], 0.5)
        self.assertAlmostEqual(a["geometrica"], 0.5)

    def test_weight_per_category_and_per_indicator(self):
        g = analisar(_res(("calculado", 0.0), ("calculado", 0.0), ("calculado", 0.0)))["geral"]
        self.assertAlmostEqual(g["peso_por_categoria"], 0.5)   # (0 + 1) / 2
        self.assertAlmostEqual(g["peso_por_indicador"], 0.25)  # (0 + 0 + 0 + 1) / 4
        self.assertEqual((g["categorias"], g["indicadores"]), (2, 4))

    def test_summary_counts_changes_and_cutoff_crossings(self):
        an = analisar(_res(("calculado", 1.0), ("sem_evidencia", 0.0), ("sem_evidencia", 0.0)))
        r = resumo(an, "sem_evidencia_fora")
        self.assertEqual(r["mudam"], 1)
        self.assertAlmostEqual(r["maior"], 2 / 3)
        self.assertEqual(r["categoria_da_maior"], "a")
        self.assertEqual(r["cruzam_o_corte"], ["a"])
        r = resumo(an, "geometrica")
        self.assertAlmostEqual(r["maior"], 1 / 3)
        self.assertEqual(r["cruzam_o_corte"], [])

    def test_base_matches_the_profile_of_the_report(self):
        cat = catalogo_de_indicadores()
        av = avaliacao_de_indicadores(fontes=["video"], sala=False)
        d04 = next(d for d in cat["diretrizes"] if d["id"] == "D04")["indicador"]
        av["indicadores"]["D04"] = {
            "total": total_de(2, ["video"]),
            "unidades": [
                {"nome": "U1", "fontes": fontes_do_item(d04, ["video"], valor=False)},
                {"nome": "U2", "fontes": fontes_do_item(d04, ["video"])},
            ],
        }
        res = calcular(av, cat)
        an = analisar(res)
        for chave, c in res["categorias"].items():
            with self.subTest(chave=chave):
                self.assertAlmostEqual(an["categorias"][chave]["base"], c["indice"])
                self.assertEqual(an["categorias"][chave]["n"], c["calculados"])


class RenderTest(unittest.TestCase):
    def test_table_and_reading(self):
        out = render_sensibilidade(analisar(_res(("calculado", 1.0), ("calculado", 0.25), ("sem_evidencia", 0.0))), "Jogo")
        self.assertIn("# Análise de sensibilidade — Jogo", out)
        self.assertIn("| A | 3 | 1 | 42% | 63% | +21 p.p. | 0% | −42 p.p. |", out)
        self.assertIn("| B | 1 | 0 | 100% | 100% | 0 p.p. | 100% | 0 p.p. |", out)
        self.assertIn("Cruzam o corte de 50%: A.", out)
        self.assertIn("Nenhum dos dois números é resultado do vygolint.", out)
        for sai in ("nível", "grau", "conformidade"):
            self.assertNotIn(sai, out)

    def test_cli_writes_the_file_and_refuses_an_invalid_evaluation(self):
        with tempfile.TemporaryDirectory() as tmp:
            caminho = Path(tmp) / "avaliacao.yaml"
            av = avaliacao_de_indicadores()
            caminho.write_text(yaml.safe_dump(av, allow_unicode=True, sort_keys=False), encoding="utf-8")
            cmd = [sys.executable, str(REPO / "scripts" / "vygolint_sensibilidade.py"), str(caminho)]
            ok = subprocess.run(cmd + ["--out", str(Path(tmp) / "s.md")], capture_output=True, text=True)
            self.assertEqual(ok.returncode, 0, ok.stderr)
            self.assertIn("Análise de sensibilidade", (Path(tmp) / "s.md").read_text(encoding="utf-8"))
            del av["indicadores"]["D05"]
            caminho.write_text(yaml.safe_dump(av, allow_unicode=True, sort_keys=False), encoding="utf-8")
            bad = subprocess.run(cmd, capture_output=True, text=True)
            self.assertEqual(bad.returncode, 1)
            self.assertIn("D05", bad.stderr)


if __name__ == "__main__":
    unittest.main()
