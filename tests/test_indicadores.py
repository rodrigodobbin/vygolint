import copy
import unittest

import yaml

from helpers import REPO, categorias_validas
from vygolint_catalog.indicadores import (
    load_indicadores,
    textos_do_indicador,
    unidades_do_indicador,
    validate_conjunto,
    validate_indicador,
)
from vygolint_catalog.validate import load_definicoes

PASTA = REPO / "catalog"


def _schema():
    return yaml.safe_load((PASTA / "schema.yaml").read_text(encoding="utf-8"))


def _d17():
    return yaml.safe_load((PASTA / "D17.yaml").read_text(encoding="utf-8"))


_COMPONENTES = [
    {"chave": "canal", "texto": "há canal de mensagens entre jogadores"},
    {"chave": "livre", "texto": "o canal aceita conteúdo livre"},
]


class ValidateIndicadorTest(unittest.TestCase):
    def setUp(self):
        self.schema = _schema()
        self.categorias = categorias_validas()
        self.g = load_definicoes(REPO / "catalog" / "definicoes.yaml")

    def check(self, d):
        return validate_indicador(d, self.schema, self.categorias, self.g)

    def _razao_de_unidades(self):
        """D17 turned into a plain ratio over feedback points."""
        d = _d17()
        ind = d["indicador"]
        ind["calculo"] = "razao"
        del ind["item"]
        ind["numerador"] = "pontos de feedback com mensagem de feedback que orienta"
        ind["denominador"] = "pontos de feedback"
        return d

    def _de_componentes(self):
        d = self._razao_de_unidades()
        ind = d["indicador"]
        for campo in ("unidade", "numerador", "denominador", "denominador_zero"):
            del ind[campo]
        ind["forma"] = "componentes"
        ind["componentes"] = copy.deepcopy(_COMPONENTES)
        ind["justificativa_da_forma"] = "o recurso é do jogo inteiro"
        return d

    def test_real_d17_is_valid(self):
        self.assertEqual(self.check(_d17()), [])

    def test_shapes_of_calculation_are_accepted(self):
        self.assertEqual(self.check(self._razao_de_unidades()), [])
        self.assertEqual(self.check(self._de_componentes()), [])
        d = self._razao_de_unidades()
        ind = d["indicador"]
        ind["forma"] = "tempo"
        del ind["unidade"], ind["denominador_zero"]
        self.assertEqual(self.check(d), [])

    def test_mean_per_unit_with_components_and_condition(self):
        d = _d17()
        ind = d["indicador"]
        del ind["item"], ind["numerador"], ind["denominador"]
        ind["componentes"] = copy.deepcopy(_COMPONENTES)
        ind["condicao"] = "a mensagem de feedback cita a ação do jogador"
        self.assertEqual(self.check(d), [])

    def test_mean_of_parts(self):
        base = self._razao_de_unidades()["indicador"]
        d = _d17()
        ind = d["indicador"]
        for campo in ("forma", "unidade", "item", "numerador", "denominador", "denominador_zero"):
            del ind[campo]
        ind["calculo"] = "media_de_partes"
        ind["partes"] = [
            {
                "chave": "pontos", "nome": "pontos que orientam", "forma": "unidades", "unidade": "ponto_de_feedback",
                "numerador": base["numerador"], "denominador": base["denominador"],
                "denominador_zero": base["denominador_zero"],
            },
            {
                "chave": "painel", "nome": "painel", "forma": "componentes",
                "componentes": copy.deepcopy(_COMPONENTES), "justificativa_da_forma": "o recurso é do jogo inteiro",
            },
        ]
        self.assertEqual(self.check(d), [])
        d["indicador"]["partes"][1]["chave"] = "pontos"
        self.assertTrue(any("chave repetida" in e for e in self.check(d)))
        d["indicador"]["partes"] = d["indicador"]["partes"][:1]
        self.assertTrue(any("duas ou mais razões" in e for e in self.check(d)))
        d["indicador"]["forma"] = "unidades"
        self.assertTrue(any("não cabe aqui: forma" in e for e in self.check(d)))

    def test_missing_and_misplaced_calculation_fields(self):
        d = _d17()
        del d["indicador"]["item"]
        self.assertTrue(any("campo de cálculo ausente: item" in e for e in self.check(d)))
        d = self._razao_de_unidades()
        d["indicador"]["item"] = "mensagem_de_feedback"
        self.assertTrue(any("não cabe aqui: item" in e for e in self.check(d)))
        d = self._de_componentes()
        d["indicador"]["numerador"] = "componentes presentes"
        self.assertTrue(any("não cabe aqui: numerador" in e for e in self.check(d)))
        d = self._razao_de_unidades()
        del d["indicador"]["denominador_zero"]
        self.assertTrue(any("ausente: denominador_zero" in e for e in self.check(d)))
        d = self._de_componentes()
        d["indicador"]["video_decide_ausencia"] = True
        self.assertEqual(self.check(d), [])
        d["indicador"]["video_decide_ausencia"] = False
        self.assertTrue(any("video_decide_ausencia só aceita true" in e for e in self.check(d)))
        d = self._razao_de_unidades()
        d["indicador"]["video_decide_ausencia"] = True
        self.assertTrue(any("não cabe aqui: video_decide_ausencia" in e for e in self.check(d)))
        d = _d17()
        d["indicador"]["forma"] = "componentes"
        self.assertTrue(any("exige forma unidades" in e for e in self.check(d)))
        d = _d17()
        d["indicador"]["calculo"] = "soma"
        self.assertTrue(any("calculo inválido" in e for e in self.check(d)))
        d = self._razao_de_unidades()
        d["indicador"]["forma"] = "escala"
        self.assertTrue(any("forma inválida" in e for e in self.check(d)))

    def test_components_shape(self):
        d = self._de_componentes()
        d["indicador"]["componentes"] = d["indicador"]["componentes"][:1]
        self.assertTrue(any("dois ou mais" in e for e in self.check(d)))
        d = self._de_componentes()
        d["indicador"]["componentes"][1]["chave"] = "canal"
        self.assertTrue(any("chave repetida" in e for e in self.check(d)))
        d = self._de_componentes()
        d["indicador"]["componentes"][0] = "há canal"
        self.assertTrue(any("componentes[0]" in e for e in self.check(d)))

    def test_unit_must_be_a_listed_glossary_unit(self):
        d = _d17()
        d["indicador"]["unidade"] = "ponto_de_retorno"
        self.assertTrue(any("fora do glossário: ponto_de_retorno" in e for e in self.check(d)))
        d = _d17()
        d["indicador"]["definicoes"]["glossario"].remove("mensagem_de_feedback")
        errors = self.check(d)
        self.assertTrue(any("não lista a unidade mensagem_de_feedback" in e for e in errors), errors)
        g = copy.deepcopy(self.g)
        del g["ponto_de_feedback"]["unidade"]
        errors = validate_indicador(_d17(), self.schema, self.categorias, g)
        self.assertTrue(any("ponto_de_feedback não está marcado como unidade" in e for e in errors))

    def test_trigger_without_key_is_error(self):
        d = _d17()
        d["indicador"]["evidencia"]["video"]["sinais"].append("o jogador comete um erro")
        errors = self.check(d)
        self.assertTrue(any('não lista "erro"' in e for e in errors), errors)

    def test_trigger_matches_only_at_word_start(self):
        d = _d17()
        d["indicador"]["evidencia"]["video"]["sinais"].append("o jogador não é interrompido pelo jogo")
        self.assertEqual(self.check(d), [])
        d["indicador"]["evidencia"]["video"]["sinais"].append("o jogador comete dois erros")
        self.assertTrue(any('não lista "erro"' in e for e in self.check(d)))

    def test_ficha_has_the_ten_indicator_properties_in_order(self):
        d = _d17()
        self.assertEqual(list(d["indicador"]["ficha"]), self.schema["indicador"]["ficha"]["propriedades"])
        self.assertEqual(len(d["indicador"]["ficha"]), 10)
        del d["indicador"]["ficha"]["validade"]
        self.assertTrue(any("10 propriedades" in e for e in self.check(d)))
        d = _d17()
        d["indicador"]["ficha"]["periodicidade"] = "O indicador é recalculado a cada avaliação."
        self.assertTrue(any("10 propriedades" in e for e in self.check(d)))
        d = _d17()
        d["indicador"]["ficha"]["sensibilidade"] = " "
        self.assertTrue(any("ficha.sensibilidade vazio" in e for e in self.check(d)))
        d = _d17()
        d["indicador"]["ficha"]["cobertura"] = d["indicador"]["ficha"].pop("cobertura_populacional")
        self.assertTrue(any("10 propriedades" in e for e in self.check(d)))

    def test_evidence_recommendation_and_unknown_fields(self):
        d = _d17()
        d["indicador"]["evidencia"]["codigo"]["indicadores"] = d["indicador"]["evidencia"]["codigo"].pop("sinais")
        self.assertTrue(any("evidencia.codigo" in e for e in self.check(d)))
        d = _d17()
        d["indicador"]["evidencia"] = {"codigo": None, "documentacao": None, "video": None}
        self.assertTrue(any("ao menos uma fonte" in e for e in self.check(d)))
        d = _d17()
        d["indicador"]["recomendacao"] = {"documentacao": None, "design": None, "codigo": None}
        self.assertTrue(any("ao menos uma via" in e for e in self.check(d)))
        for campo in ("escala", "nivel", "nivel_justificativa", "id"):
            d = _d17()
            d["indicador"][campo] = "x"
            with self.subTest(campo=campo):
                self.assertTrue(any("campos desconhecidos" in e and campo in e for e in self.check(d)))
        d = _d17()
        d["criterios"] = []
        self.assertTrue(any("campos desconhecidos" in e and "criterios" in e for e in self.check(d)))
        d = _d17()
        del d["indicador"]
        self.assertTrue(any("ausente: indicador" in e for e in self.check(d)))

    def test_text_and_unit_helpers(self):
        ind = _d17()["indicador"]
        self.assertEqual(unidades_do_indicador(ind), ["ponto_de_feedback", "mensagem_de_feedback"])
        campos = dict(textos_do_indicador(ind))
        for campo in ("enunciado", "cobertura", "numerador", "denominador_zero", "video.procedimento",
                      "codigo.sinais[0]", "recomendacao.design"):
            with self.subTest(campo=campo):
                self.assertIn(campo, campos)
        self.assertFalse(any(c.startswith("ficha") for c in campos))


class ValidateConjuntoTest(unittest.TestCase):
    def setUp(self):
        self.schema = _schema()

    def _par(self):
        a, b = _d17(), _d17()
        b["id"] = "D18"
        return a, b

    def test_method_properties_are_declared_once_in_the_schema(self):
        a, b = self._par()
        self.assertEqual(validate_conjunto([a, b], self.schema), [])
        ficha = self.schema["indicador"]["ficha"]
        self.assertEqual(list(ficha["do_metodo"]), ["periodicidade", "comparabilidade"])
        self.assertEqual(len(ficha["propriedades"]) + len(ficha["do_metodo"]), 12)
        schema = copy.deepcopy(self.schema)
        schema["indicador"]["ficha"]["do_metodo"]["periodicidade"] = " "
        self.assertTrue(any("do_metodo.periodicidade vazio" in e for e in validate_conjunto([a, b], schema)))
        schema = copy.deepcopy(self.schema)
        schema["indicador"]["ficha"]["do_metodo"]["validade"] = "Outra."
        self.assertTrue(any("do_metodo.validade também está" in e for e in validate_conjunto([a, b], schema)))
        schema = copy.deepcopy(self.schema)
        del schema["indicador"]["ficha"]["do_metodo"]
        self.assertTrue(any("ficha.do_metodo deve ser mapa" in e for e in validate_conjunto([a, b], schema)))

    def test_depende_de_targets_and_cycles(self):
        a, b = self._par()
        a["indicador"]["depende_de"] = [["D18", "D99"]]
        self.assertTrue(any("inexistente: D99" in e for e in validate_conjunto([a, b], self.schema)))
        a["indicador"]["depende_de"] = [["D17"]]
        self.assertTrue(any("si mesmo" in e for e in validate_conjunto([a, b], self.schema)))
        a["indicador"]["depende_de"] = [["D18"]]
        b["indicador"]["depende_de"] = [["D17"]]
        self.assertTrue(any("ciclo" in e for e in validate_conjunto([a, b], self.schema)))

    def test_duplicate_id(self):
        self.assertTrue(any("duplicado" in e for e in validate_conjunto([_d17(), _d17()], self.schema)))


class LoadIndicadoresTest(unittest.TestCase):
    def test_real_catalog_loads(self):
        cat, errors = load_indicadores(REPO / "catalog")
        self.assertEqual(errors, [])
        ids = [d["id"] for d in cat["diretrizes"]]
        self.assertEqual(ids, sorted(ids))
        self.assertIn("D17", ids)
        self.assertIn("ponto_de_feedback", cat["glossario"])

    def test_catalog_has_the_forty_indicators_in_the_decided_shapes(self):
        cat, errors = load_indicadores(REPO / "catalog")
        self.assertEqual(errors, [])
        por_id = {d["id"]: d["indicador"] for d in cat["diretrizes"]}
        self.assertEqual(sorted(por_id), [f"D{n:02d}" for n in range(1, 41)])
        de_componentes = {i for i, ind in por_id.items() if ind.get("forma") == "componentes"}
        self.assertEqual(de_componentes, {"D06", "D07", "D14", "D15", "D16", "D19", "D30", "D35"})
        self.assertEqual({i for i, ind in por_id.items() if ind.get("video_decide_ausencia")}, {"D19"})
        self.assertEqual({i for i, ind in por_id.items() if ind["calculo"] == "media_de_partes"}, {"D03", "D22"})
        self.assertEqual({i for i, ind in por_id.items() if ind["calculo"] == "media_por_unidade"}, {"D17", "D40"})
        self.assertEqual({i for i, ind in por_id.items() if ind.get("forma") == "tempo"}, {"D10"})
        self.assertEqual(len(por_id["D15"]["componentes"]), 4)
        self.assertEqual(len(por_id["D19"]["componentes"]), 5)
        self.assertEqual(len(por_id["D30"]["componentes"]), 3)
        dependencias = {i: ind["depende_de"] for i, ind in por_id.items() if ind["depende_de"]}
        self.assertEqual(
            dependencias,
            {"D13": [["D06", "D07"]], "D15": [["D06", "D07"]], "D16": [["D06", "D07"]], "D27": [["D13"]], "D35": [["D07"]]},
        )

    def test_no_wording_of_the_grade_model_is_left(self):
        import re

        proibido = re.compile(r"critério|nao_atendido|não atendido|nível A|desempate entre as fontes|grau pelo")
        cat, _ = load_indicadores(REPO / "catalog")
        for d in cat["diretrizes"]:
            for campo, texto in textos_do_indicador(d["indicador"]):
                with self.subTest(id=d["id"], campo=campo):
                    self.assertIsNone(proibido.search(texto))


class RenderIndicadoresTest(unittest.TestCase):
    def setUp(self):
        from vygolint_catalog.render_indicadores import render_markdown

        cat, errors = load_indicadores(REPO / "catalog")
        self.assertEqual(errors, [])
        self.cat = cat
        self.out = render_markdown(
            cat["diretrizes"],
            cat["categorias"],
            cat["glossario"],
            cat["vocabulario"],
            cat["schema"]["indicador"]["ficha"]["do_metodo"],
        )

    def test_generated_file_is_up_to_date(self):
        self.assertEqual((REPO / "docs" / "catalogo.md").read_text(encoding="utf-8"), self.out)

    def test_header_clause_and_sections(self):
        self.assertTrue(self.out.startswith("<!-- ARQUIVO GERADO por scripts/build_catalog.py. Não edite à mão. -->"))
        self.assertIn("mede a aderência do jogo aos indicadores do vygolint", self.out)
        self.assertIn("não classifica o jogo como sociointeracionista", self.out)
        ordem = [self.out.index(t) for t in ("## Vocabulário", "## Glossário", "## Resumo", "## Indicadores")]
        self.assertEqual(ordem, sorted(ordem))
        self.assertNotIn("†", self.out)

    def test_formulas_by_shape(self):
        for trecho in (
            "| D01 | Interação | Resolução de problemas | desafios que apresentam uma situação-problema ÷ desafios |",
            "| D03 | Interação | Autorregulação | média de 3 razões |",
            "| D06 | Interação | Comunicação síncrona | componentes presentes ÷ componentes decididos, em uma lista de 2 |",
            "média, por ponto de feedback, de (mensagens de feedback do ponto que orientam a próxima ação ÷ mensagens de feedback do ponto)",
            "média, por resposta a erro, de (componentes presentes ÷ 3) × (1 se a condição é satisfeita, 0 se não)",
            "- **Passagem por ação do jogador** (`passagem`): transições disparadas por ação do jogador ÷ transições",
            "  - denominador zero: não ocorre (todo jogo tem ao menos uma missão)",
            "- componente `canal`: há canal de mensagens entre jogadores durante a sessão",
        ):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, self.out)

    def test_each_indicator_has_ficha_table_with_quadro_1_wording(self):
        self.assertEqual(self.out.count("| Propriedade | Avaliação |"), 41)
        self.assertEqual(self.out.count("| Validade de representação do conceito | "), 40)
        self.assertEqual(self.out.count("| Periodicidade na sua atualização | "), 1)
        self.assertEqual(self.out.count("| Comparabilidade da série histórica | "), 1)
        self.assertIn("## Propriedades do método", self.out)
        self.assertEqual(self.out.count("| Cobertura populacional | "), 40)
        self.assertIn("**Aviso de consistência.** Valor maior que 0 pressupõe valor maior que 0 em: D06 ou D07.", self.out)
        self.assertIn("- Código: não é fonte deste indicador", self.out)


if __name__ == "__main__":
    unittest.main()
