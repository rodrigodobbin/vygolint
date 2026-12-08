import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

from helpers import REPO
from vygolint_catalog.comparar import classificar_estado, comparar, menos_unidades, pontos, render_diff, resumo


def _ind(valor=1.0, cobertura=1.0, estado="calculado", categoria="interacao"):
    if estado == "fora_do_contexto":
        return {"categoria": categoria, "estado": estado, "razao": "o jogo não é aplicado em sala de aula"}
    return {
        "categoria": categoria, "estado": estado, "valor": valor, "cobertura": cobertura,
        "numerador": 1, "denominador": 1, "observados": 1, "existentes": 1, "total_desconhecido": False,
        "leitura": "faz",
    }


def _resultado(categorias=None, conflitos=(), **indicadores):
    return {
        "jogo": "J", "data": "2026-12-02", "avaliador": "teste", "modelo": "indicadores",
        "indicadores": dict(indicadores),
        "categorias": categorias if categorias is not None else {
            "interacao": {"indice": 0.5, "cobertura": 0.5, "indicadores": 15},
            "mediacao": {"indice": 0.5, "cobertura": 0.5, "indicadores": 9},
        },
        "conflitos": list(conflitos),
        "avisos_de_consistencia": [],
    }


def _antigo(grau="atendido"):
    return {
        "jogo": "J", "data": "2026-11-04", "avaliador": "teste", "nivel": "A",
        "criterios": {"D01.1": {"nivel": "A", "grau": grau, "grau_declarado": grau, "nota": None}},
    }


class CompararTest(unittest.TestCase):
    def test_same_results_have_no_changes(self):
        a = _resultado(D01=_ind(0.5, 0.2), D02=_ind(0.0, 0.0, "sem_evidencia"))
        d = comparar(a, a)
        self.assertEqual(d["mudancas"], [])
        self.assertEqual(d["so_antes"], [])
        self.assertEqual(d["so_depois"], [])
        self.assertEqual(d["conflitos"], (0, 0))
        self.assertEqual(resumo(d), "nenhum indicador mudou")

    def test_value_and_coverage_differences(self):
        antes = _resultado(D01=_ind(0.5, 0.2), D02=_ind(0.8, 1.0))
        depois = _resultado(D01=_ind(0.75, 0.6), D02=_ind(0.6, 1.0))
        por_id = {m["id"]: m for m in comparar(antes, depois)["mudancas"]}
        self.assertEqual(por_id["D01"]["tipo"], "subiu")
        self.assertEqual(por_id["D01"]["valor"], (0.5, 0.75))
        self.assertEqual(por_id["D01"]["delta_valor"], 0.25)
        self.assertEqual(por_id["D01"]["delta_cobertura"], 0.4)
        self.assertIsNone(por_id["D01"]["mudanca_de_estado"])
        self.assertEqual(por_id["D02"]["tipo"], "desceu")
        self.assertEqual(por_id["D02"]["delta_valor"], -0.2)
        self.assertEqual(por_id["D02"]["delta_cobertura"], 0.0)

    def test_coverage_only_change_is_its_own_type(self):
        d = comparar(_resultado(D01=_ind(0.5, 0.2)), _resultado(D01=_ind(0.5, 0.9)))
        self.assertEqual([(m["id"], m["tipo"]) for m in d["mudancas"]], [("D01", "so_cobertura")])
        self.assertEqual(resumo(d), "1 mudou só de cobertura")

    def test_difference_below_four_places_is_not_a_change(self):
        d = comparar(_resultado(D01=_ind(0.5, 0.2)), _resultado(D01=_ind(0.50004, 0.20004)))
        self.assertEqual(d["mudancas"], [])

    def test_state_changes_are_classified(self):
        fora = "fora_do_contexto"
        antes = _resultado(
            D01=_ind(0.0, 0.0, "sem_evidencia"),   # passou a ter evidência
            D02=_ind(0.4, 0.5),                    # deixou de ter evidência
            D03=_ind(0.4, 0.5),                    # passou a denominador zero
            D04=_ind(0.0, 0.0, "denominador_zero"),  # deixou o denominador zero
            D22=_ind(estado=fora, categoria="mediacao"),  # entrou no contexto
            D05=_ind(0.0, 0.0, "sem_evidencia"),   # passou a denominador zero, sem mudar número
            D06=_ind(0.3, 0.3),                    # igual
        )
        depois = _resultado(
            D01=_ind(0.5, 0.5),
            D02=_ind(0.0, 0.0, "sem_evidencia"),
            D03=_ind(0.0, 0.0, "denominador_zero"),
            D04=_ind(1.0, 1.0),
            D22=_ind(0.5, 1.0, categoria="mediacao"),
            D05=_ind(0.0, 0.0, "denominador_zero"),
            D06=_ind(0.3, 0.3),
        )
        d = comparar(antes, depois)
        por_id = {m["id"]: m for m in d["mudancas"]}
        self.assertEqual({i: m["mudanca_de_estado"] for i, m in por_id.items()}, {
            "D01": "passou_a_ter_evidencia",
            "D02": "deixou_de_ter_evidencia",
            "D03": "passou_a_denominador_zero",
            "D04": "deixou_o_denominador_zero",
            "D05": "passou_a_denominador_zero",
            "D22": "entrou_no_contexto",
        })
        self.assertEqual(por_id["D01"]["tipo"], "subiu")
        self.assertEqual(por_id["D02"]["tipo"], "desceu")
        self.assertEqual(por_id["D05"]["tipo"], "so_estado")
        self.assertEqual(por_id["D22"]["tipo"], "so_estado")
        self.assertEqual(por_id["D22"]["valor"], (None, 0.5))
        self.assertIsNone(por_id["D22"]["delta_valor"])
        # ordered by category (order of the file), then id
        self.assertEqual([m["id"] for m in d["mudancas"]], ["D01", "D02", "D03", "D04", "D05", "D22"])
        self.assertEqual(resumo(d), "2 indicadores subiram, 2 indicadores desceram, 6 mudaram de estado")

    def test_leaving_the_context_is_its_own_change(self):
        self.assertEqual(classificar_estado("calculado", "fora_do_contexto"), "saiu_do_contexto")
        self.assertEqual(classificar_estado("sem_evidencia", "fora_do_contexto"), "saiu_do_contexto")
        self.assertIsNone(classificar_estado("calculado", "calculado"))

    def test_categories_bring_index_and_coverage_differences(self):
        antes = _resultado(categorias={
            "interacao": {"indice": 0.61, "cobertura": 0.4, "indicadores": 15},
            "mediacao": {"indice": None, "cobertura": None, "indicadores": 0},
        })
        depois = _resultado(categorias={
            "interacao": {"indice": 0.7, "cobertura": 0.4, "indicadores": 15},
            "mediacao": {"indice": 0.25, "cobertura": 1.0, "indicadores": 9},
        })
        cats = {c["chave"]: c for c in comparar(antes, depois)["categorias"]}
        self.assertEqual(list(cats), ["interacao", "mediacao"])
        self.assertEqual(cats["interacao"]["indice"], (0.61, 0.7))
        self.assertEqual(cats["interacao"]["delta_indice"], 0.09)
        self.assertEqual(cats["interacao"]["delta_cobertura"], 0.0)
        self.assertIsNone(cats["mediacao"]["delta_indice"])
        self.assertEqual(cats["mediacao"]["indicadores"], (0, 9))

    def test_indicators_present_in_only_one_file_are_listed_apart(self):
        d = comparar(_resultado(D01=_ind(), D02=_ind()), _resultado(D01=_ind(), D03=_ind()))
        self.assertEqual(d["so_antes"], ["D02"])
        self.assertEqual(d["so_depois"], ["D03"])
        self.assertEqual(d["mudancas"], [])

    def test_different_games_raise_a_warning(self):
        outro = _resultado(D01=_ind())
        outro["jogo"] = "Outro"
        d = comparar(_resultado(D01=_ind()), outro)
        self.assertEqual(len(d["avisos"]), 1)
        self.assertIn("jogos diferentes", d["avisos"][0])

    def test_conflicts_are_counted(self):
        conflito = {"indicador": "D01", "parte": None, "item": "Missão 2", "fontes": {"documentacao": True, "video": False},
                    "adotado": False, "decidido_por": "justificativa", "justificativa": "GDD desatualizado"}
        d = comparar(_resultado(conflitos=[conflito, conflito], D01=_ind()), _resultado(conflitos=[conflito], D01=_ind()))
        self.assertEqual(d["conflitos"], (2, 1))

    def test_missing_fields_do_not_break_the_comparison(self):
        d = comparar({"indicadores": {"D01": None}}, {"indicadores": {"D01": {}}})
        self.assertEqual(d["mudancas"], [])
        self.assertEqual(d["categorias"], [])
        self.assertIn("Os arquivos não trazem índices", render_diff(d))


def _contado(valor, existentes, observados=None, **extra):
    return dict(_ind(valor), existentes=existentes, observados=existentes if observados is None else observados, **extra)


class MenosUnidadesTest(unittest.TestCase):
    """Removing a unit that does not meet raises the value: the comparison points it out and decides nothing."""

    def test_value_up_with_fewer_existing_units_is_pointed_out(self):
        achados = menos_unidades(_contado(0.5, 4), _contado(1.0, 2))
        self.assertEqual(achados, [{"parte": None, "contagem": "existentes", "valor": (0.5, 1.0), "unidades": (4, 2)}])

    def test_value_up_with_the_same_units_is_an_improvement(self):
        self.assertEqual(menos_unidades(_contado(0.5, 4), _contado(1.0, 4)), [])
        self.assertEqual(menos_unidades(_contado(0.5, 4), _contado(1.0, 5)), [])

    def test_value_down_or_equal_is_not_pointed_out(self):
        self.assertEqual(menos_unidades(_contado(0.5, 4), _contado(0.25, 2)), [])
        self.assertEqual(menos_unidades(_contado(0.5, 4), _contado(0.5, 2)), [])

    def test_known_total_decides_even_when_fewer_units_were_observed(self):
        # Same game, less evidence: the total did not fall, so nothing was removed.
        self.assertEqual(menos_unidades(_contado(0.5, 4, 4), _contado(1.0, 4, 2)), [])

    def test_unknown_total_falls_back_to_the_units_observed(self):
        achados = menos_unidades(_contado(0.5, None, 4), _contado(1.0, None, 2))
        self.assertEqual([(a["contagem"], a["unidades"]) for a in achados], [("observadas", (4, 2))])

    def test_parts_are_compared_one_by_one(self):
        antes = _contado(0.5, None, partes={"escolha": _contado(0.0, 2), "ritmo": _contado(1.0, 3)})
        depois = _contado(0.75, None, partes={"escolha": _contado(0.5, 1), "ritmo": _contado(1.0, 3)})
        self.assertEqual([(a["parte"], a["unidades"]) for a in menos_unidades(antes, depois)], [("escolha", (2, 1))])

    def test_render_has_the_section_only_when_something_was_found(self):
        texto = render_diff(comparar(_resultado(D17=_contado(0.5, 4)), _resultado(D17=_contado(1.0, 2))))
        self.assertIn("## Valor subiu com menos unidades", texto)
        self.assertIn("| D17 |  | 50% → 100% | 4 → 2 | existentes |", texto)
        self.assertIn("foi melhorada, foi removida ou só deixou de ser observada", texto)
        sem = render_diff(comparar(_resultado(D17=_contado(0.5, 4)), _resultado(D17=_contado(1.0, 4))))
        self.assertNotIn("Valor subiu com menos unidades", sem)


class PontosTest(unittest.TestCase):
    def test_percentage_points(self):
        self.assertEqual(pontos(0.12), "+12 p.p.")
        self.assertEqual(pontos(-0.05), "−5 p.p.")
        self.assertEqual(pontos(0.0), "0 p.p.")
        self.assertEqual(pontos(None), "—")
        self.assertEqual(pontos(0.125), "+12,5 p.p.")
        self.assertEqual(pontos(-0.004), "−0,4 p.p.")
        self.assertEqual(pontos(0.0002), "+0,02 p.p.")


class RenderTest(unittest.TestCase):
    def _texto(self):
        antes = _resultado(
            categorias={"interacao": {"indice": 0.61, "cobertura": 0.4, "indicadores": 15}},
            D01=_ind(0.5, 0.2), D02=_ind(0.5, 0.2), D03=_ind(0.0, 0.0, "sem_evidencia"), D04=_ind(0.3, 0.3),
        )
        depois = _resultado(
            categorias={"interacao": {"indice": 0.7, "cobertura": 0.45, "indicadores": 15}},
            D01=_ind(0.75, 0.6), D02=_ind(0.5, 0.9), D03=_ind(0.4, 0.5), D04=_ind(0.3, 0.3),
        )
        depois["data"] = "2026-12-09"
        return render_diff(comparar(antes, depois))

    def test_render_lists_header_profile_and_indicators(self):
        texto = self._texto()
        self.assertIn("2026-12-02 → 2026-12-09", texto)
        self.assertIn("## Perfil", texto)
        self.assertIn("| interacao | 61% → 70% | +9 p.p. | 40% → 45% | +5 p.p. |", texto)
        self.assertIn("| D01 | interacao | 50% → 75% | +25 p.p. | 20% → 60% | +40 p.p. |  |", texto)
        self.assertIn("sem evidência → calculado (passou a ter evidência)", texto)
        self.assertIn("## Indicadores que mudaram só de cobertura", texto)
        self.assertIn("| D02 | interacao | 50% | 20% → 90% | +70 p.p. |", texto)
        self.assertNotIn("| D04", texto)
        self.assertIn("não diz por que um número mudou", texto)
        self.assertIn("não classifica o jogo como sociointeracionista", texto)

    def test_render_does_not_use_the_grade_model_vocabulary(self):
        texto = self._texto().lower()
        for palavra in ("nível", "nivel", "grau", "critério", "conformidade"):
            self.assertNotIn(palavra, texto)

    def test_render_uses_the_category_name_when_the_file_brings_it(self):
        categorias = {"interacao": {"nome": "Interação", "indice": 0.5, "cobertura": 0.5, "indicadores": 15}}
        texto = render_diff(comparar(
            _resultado(categorias=categorias, D01=_ind(0.5, 0.2)), _resultado(categorias=categorias, D01=_ind(0.6, 0.2)),
        ))
        self.assertIn("| Interação | 50% | 0 p.p. | 50% | 0 p.p. |", texto)
        self.assertIn("| D01 | Interação | 50% → 60% | +10 p.p. | 20% | 0 p.p. |  |", texto)

    def test_render_without_changes_says_so(self):
        texto = render_diff(comparar(_resultado(D01=_ind()), _resultado(D01=_ind())))
        self.assertIn("Nenhum indicador mudou de valor nem de estado.", texto)
        self.assertIn("Nenhum indicador mudou só de cobertura.", texto)

    def test_render_shows_an_indicator_out_of_context_without_a_number(self):
        texto = render_diff(comparar(
            _resultado(D22=_ind(0.5, 1.0, categoria="mediacao")),
            _resultado(D22=_ind(estado="fora_do_contexto", categoria="mediacao")),
        ))
        self.assertIn("| D22 | mediacao | 50% → — | — | 100% → — | — | calculado → fora do contexto (saiu do contexto) |", texto)


class CliTest(unittest.TestCase):
    def _run(self, *args):
        return subprocess.run(
            [sys.executable, str(REPO / "scripts" / "vygolint_diff.py"), *args],
            capture_output=True, text=True, encoding="utf-8",
        )

    def _gravar(self, pasta, nome, doc):
        caminho = Path(pasta) / nome
        caminho.write_text(yaml.safe_dump(doc, allow_unicode=True, sort_keys=False), encoding="utf-8")
        return str(caminho)

    def test_cli_compares_two_results_of_the_indicator_model(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = self._gravar(tmp, "a.yaml", _resultado(D01=_ind(0.5, 0.2)))
            b = self._gravar(tmp, "b.yaml", _resultado(D01=_ind(0.75, 0.6)))
            out = Path(tmp) / "diff.md"
            r = self._run(a, b, "--out", str(out))
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("OK: 1 indicador subiu", r.stdout)
            self.assertNotIn("nível", r.stdout)
            self.assertIn("50% → 75%", out.read_text(encoding="utf-8"))
            r = self._run(a, b)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("# Comparação de resultados vygolint", r.stdout)
            self.assertIn("OK: 1 indicador subiu", r.stdout)

    def test_cli_accepts_the_indicator_map_without_the_model_field(self):
        with tempfile.TemporaryDirectory() as tmp:
            antes, depois = _resultado(D01=_ind(0.5, 0.2)), _resultado(D01=_ind(0.5, 0.2))
            del antes["modelo"], depois["modelo"]
            r = self._run(self._gravar(tmp, "a.yaml", antes), self._gravar(tmp, "b.yaml", depois))
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("OK: nenhum indicador mudou", r.stdout)

    def test_cli_refuses_results_of_the_grade_model(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = self._gravar(tmp, "a.yaml", _antigo())
            b = self._gravar(tmp, "b.yaml", _resultado(D01=_ind()))
            for par in ((a, b), (b, a), (a, a)):
                r = self._run(*par)
                self.assertEqual(r.returncode, 1)
                self.assertIn("resultado do vygolint 0.4.0", r.stderr)
                self.assertIn("esta versão não compara", r.stderr)
                self.assertEqual(r.stdout, "")

    def test_cli_warns_about_different_games(self):
        with tempfile.TemporaryDirectory() as tmp:
            outro = _resultado(D01=_ind())
            outro["jogo"] = "Outro"
            r = self._run(self._gravar(tmp, "a.yaml", _resultado(D01=_ind())), self._gravar(tmp, "b.yaml", outro))
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("aviso: os arquivos avaliam jogos diferentes", r.stderr)

    def test_cli_rejects_a_file_that_is_not_a_resultado(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = Path(tmp) / "a.yaml"
            a.write_text("jogo: J\n", encoding="utf-8")
            b = self._gravar(tmp, "b.yaml", _resultado(D01=_ind()))
            r = self._run(str(a), b)
            self.assertEqual(r.returncode, 1)
            self.assertIn("indicadores", r.stderr)


if __name__ == "__main__":
    unittest.main()
