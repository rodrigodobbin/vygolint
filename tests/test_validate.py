import copy
import unittest

from helpers import REPO, glossario_valido
from vygolint_catalog.validate import load_definicoes, validate_definicoes, validate_definicoes_do_indicador


class GlossarioTest(unittest.TestCase):
    def test_repo_glossary_is_valid(self):
        self.assertEqual(validate_definicoes(glossario_valido()), [])

    def test_load_returns_map_by_key(self):
        g = load_definicoes(REPO / "catalog" / "definicoes.yaml")
        self.assertIn("missao", g)
        self.assertEqual(g["missao"]["termo"], "missão")
        self.assertIn("missões", g["missao"]["gatilhos"])
        self.assertTrue(g["missao"]["texto"].startswith("uma unidade do jogo"))

    def test_required_fields_and_shapes(self):
        doc = glossario_valido()
        del doc["termos"][0]["texto"]
        self.assertTrue(any("missao" in e and "texto" in e for e in validate_definicoes(doc)))
        doc = glossario_valido()
        doc["termos"][0]["gatilhos"] = []
        self.assertTrue(any("gatilhos" in e for e in validate_definicoes(doc)))
        doc = glossario_valido()
        doc["termos"][0]["chave"] = "Missão"
        self.assertTrue(any("chave" in e for e in validate_definicoes(doc)))
        doc = glossario_valido()
        doc["termos"][0]["chave"] = ["x"]
        self.assertTrue(any("chave" in e for e in validate_definicoes(doc)))

    def test_duplicate_key_and_duplicate_gatilho(self):
        doc = glossario_valido()
        doc["termos"].append(copy.deepcopy(doc["termos"][0]))
        errors = validate_definicoes(doc)
        self.assertTrue(any("duplicad" in e and "missao" in e for e in errors))
        doc = glossario_valido()
        doc["termos"][1]["gatilhos"].append("missão")
        self.assertTrue(any("gatilho" in e and "missão" in e for e in validate_definicoes(doc)))

    def test_gatilho_collision_is_case_insensitive(self):
        doc = glossario_valido()
        doc["termos"][1]["gatilhos"].append("Missão")  # "missão" belongs to missao
        self.assertTrue(any("gatilho" in e and "Missão" in e for e in validate_definicoes(doc)))

    def test_non_map_document(self):
        self.assertTrue(validate_definicoes(["x"]))
        self.assertTrue(validate_definicoes({"termos": "x"}))

    def _termo(self, doc, chave):
        return next(e for e in doc["termos"] if e["chave"] == chave)

    def test_unit_term_requires_examples_and_counterexamples(self):
        doc = glossario_valido()
        del self._termo(doc, "missao")["contraexemplos"]
        errors = validate_definicoes(doc)
        self.assertTrue(any("missao" in e and "vêm juntos" in e for e in errors), errors)
        self.assertTrue(any("missao" in e and "unidade exige" in e for e in errors), errors)
        doc = glossario_valido()
        self._termo(doc, "caminho_obrigatorio")["unidade"] = True
        self.assertTrue(any("caminho_obrigatorio" in e and "unidade exige" in e for e in validate_definicoes(doc)))

    def test_examples_shape_and_flags(self):
        doc = glossario_valido()
        self._termo(doc, "missao")["exemplos"] = []
        self.assertTrue(any("missao" in e and "exemplos" in e for e in validate_definicoes(doc)))
        doc = glossario_valido()
        self._termo(doc, "missao")["contraexemplos"] = ["ok", ""]
        self.assertTrue(any("missao" in e and "contraexemplos" in e for e in validate_definicoes(doc)))
        doc = glossario_valido()
        self._termo(doc, "missao")["unidade"] = "sim"
        self.assertTrue(any("missao" in e and "unidade deve ser" in e for e in validate_definicoes(doc)))
        doc = glossario_valido()
        self._termo(doc, "erro")["em_transicao"] = True
        self.assertTrue(any("erro" in e and "campos desconhecidos" in e for e in validate_definicoes(doc)))

    def test_unknown_fields_are_errors(self):
        doc = glossario_valido()
        self._termo(doc, "missao")["contra_exemplos"] = ["x"]
        self.assertTrue(any("missao" in e and "contra_exemplos" in e for e in validate_definicoes(doc)))
        doc = glossario_valido()
        doc["vocabulário"] = []
        self.assertTrue(any("chaves desconhecidas" in e for e in validate_definicoes(doc)))

    def test_every_unit_of_the_repo_glossary_has_examples(self):
        doc = glossario_valido()
        unidades = [e for e in doc["termos"] if e.get("unidade")]
        self.assertGreaterEqual(len(unidades), 14)
        for e in unidades:
            with self.subTest(chave=e["chave"]):
                self.assertTrue(e["exemplos"])
                self.assertTrue(e["contraexemplos"])

    def test_vocabulary_shape(self):
        doc = glossario_valido()
        doc["vocabulario"] = []
        self.assertTrue(any("vocabulario" in e for e in validate_definicoes(doc)))
        doc = glossario_valido()
        doc["vocabulario"][0]["gatilhos"] = ["diretriz"]
        self.assertTrue(any("vocabulario[0]" in e for e in validate_definicoes(doc)))
        doc = glossario_valido()
        doc["vocabulario"][1]["texto"] = " "
        self.assertTrue(any("vocabulario[1]" in e and "texto" in e for e in validate_definicoes(doc)))
        doc = glossario_valido()
        doc["vocabulario"].append(dict(doc["vocabulario"][0]))
        self.assertTrue(any("duplicado" in e for e in validate_definicoes(doc)))
        doc = glossario_valido()
        del doc["vocabulario"]
        self.assertEqual(validate_definicoes(doc), [])

    def test_vocabulary_matches_the_rules_document(self):
        linhas = (REPO / "docs" / "regras.md").read_text(encoding="utf-8").splitlines()
        inicio = linhas.index("## 1. Vocabulário")
        tabela = []
        for linha in linhas[inicio + 1:]:
            if linha.startswith("## "):
                break
            if linha.startswith("|") and not linha.startswith("|---") and not linha.startswith("| Termo |"):
                termo, texto = [c.strip() for c in linha.strip("|").split("|")]
                tabela.append({"termo": termo, "texto": texto})
        self.assertEqual(glossario_valido()["vocabulario"], tabela)


class DefinicoesDoIndicadorTest(unittest.TestCase):
    """The glossary lint, on a small set of text fields (the indicator catalog feeds it textos_do_indicador)."""

    PERMITIDAS = ("glossario", "locais", "termos_comuns")

    def setUp(self):
        self.g = load_definicoes(REPO / "catalog" / "definicoes.yaml")

    def check(self, definicoes, enunciado="A mensagem indica o que fazer", **outros):
        campos = [("enunciado", enunciado)] + list(outros.items())
        errors = []
        validate_definicoes_do_indicador({"definicoes": definicoes}, "D17", self.g, errors, campos, self.PERMITIDAS)
        return errors

    def test_valid_reference_passes(self):
        self.assertEqual(self.check({"glossario": ["missao"]}, "Em cada missão a mensagem indica o que fazer"), [])
        self.assertEqual(self.check({}), [])
        self.assertEqual(self.check(None), [])

    def test_errors_carry_the_prefix_and_the_field(self):
        errors = self.check({}, sinal="mensagem cita o desafio")
        self.assertTrue(errors and all(e.startswith("D17: ") for e in errors), errors)
        errors = self.check({}, sinal="Definição: x é y")
        self.assertTrue(any(e.startswith("D17: sinal contém definição inline") for e in errors), errors)

    def test_unknown_key(self):
        errors = self.check({"glossario": ["missao", "nao_existe"]}, "Em cada missão a mensagem indica o que fazer")
        self.assertTrue(any("chave inexistente: nao_existe" in e for e in errors), errors)
        self.assertTrue(any("repetida" in e for e in self.check({"glossario": ["missao", "missao"]}, "Na missão")))

    def test_gatilho_without_key_is_error(self):
        errors = self.check({}, "Em cada missão a mensagem indica o que fazer")
        self.assertTrue(any('"missão"' in e and "missao" in e for e in errors), errors)

    def test_gatilho_in_any_field_is_linted(self):
        self.assertTrue(any("desafio" in e for e in self.check({}, sinal="mensagem cita o desafio")))
        self.assertTrue(any("cenario_jogavel" in e for e in self.check({}, recomendacao="Rever os cenários")))

    def test_gatilho_matches_only_at_word_start(self):
        self.assertEqual(self.check({}, "O jogador não é interrompido"), [])
        self.assertTrue(any('não lista "erro"' in e for e in self.check({}, "O jogador comete dois erros")))

    def test_key_listed_but_unused_is_error(self):
        self.assertTrue(any("missao" in e and "nenhum gatilho" in e for e in self.check({"glossario": ["missao"]})))

    def test_glossary_text_cascades(self):
        # cenario_jogavel's text mentions "missão" and "caminho obrigatório": both keys are required.
        enunciado = "Em todo cenário a mensagem orienta"
        errors = self.check({"glossario": ["cenario_jogavel"]}, enunciado)
        self.assertTrue(any("missao" in e for e in errors), errors)
        self.assertTrue(any("caminho_obrigatorio" in e for e in errors), errors)
        self.assertEqual(self.check({"glossario": ["cenario_jogavel", "missao", "caminho_obrigatorio"]}, enunciado), [])

    def test_locais_shape_and_count_as_usage(self):
        locais = {"dispositivo": "um elemento presente na abertura da missão"}
        self.assertEqual(self.check({"locais": locais, "glossario": ["missao"]}), [])
        self.assertTrue(any("locais" in e for e in self.check({"locais": {"dispositivo": ""}})))
        self.assertTrue(any("locais" in e for e in self.check({"locais": ["dispositivo"]})))

    def test_termos_comuns_silences_lint_with_justification(self):
        enunciado = "O cenário de erro orienta em parte"
        comuns = {"cenário": "sentido corrente de situação", "erro": "sentido corrente"}
        self.assertEqual(self.check({"termos_comuns": comuns}, enunciado), [])
        self.assertTrue(any("termos_comuns" in e for e in self.check({"termos_comuns": dict(comuns, erro="")}, enunciado)))
        self.assertTrue(any("foguete" in e for e in self.check({"termos_comuns": dict(comuns, foguete="x")}, enunciado)))
        errors = self.check(
            {"termos_comuns": comuns, "glossario": ["cenario_jogavel", "missao", "caminho_obrigatorio"]}, enunciado
        )
        self.assertTrue(any("termos_comuns" in e and "glossario" in e for e in errors), errors)

    def test_termos_comuns_must_appear_in_the_text(self):
        errors = self.check({"termos_comuns": {"desafio": "sentido corrente"}})
        self.assertTrue(any("desafio" in e and "não aparece no texto" in e for e in errors), errors)

    def test_termos_comuns_may_justify_trigger_that_appears_only_in_locais(self):
        locais = {"dispositivo": "uma pergunta que faz parte do desafio"}
        self.assertEqual(self.check({"locais": locais, "termos_comuns": {"desafio": "sentido corrente"}}), [])
        errors = self.check({"locais": locais})
        self.assertTrue(any('"desafio"' in e and "definicoes.glossario" in e for e in errors), errors)

    def test_termos_comuns_is_case_insensitive(self):
        for chave in ("gdd", "GDD"):
            definicoes = {"termos_comuns": {chave: "sigla corrente, não o documento do glossário"}}
            self.assertEqual(self.check(definicoes, "O GDD descreve o conteúdo em parte"), [], chave)

    def test_inline_definitions_are_forbidden(self):
        definicoes = {"glossario": ["missao"]}
        errors = self.check(definicoes, "Em cada missão. Definição: missão é uma unidade do jogo")
        self.assertTrue(any("Definição" in e for e in errors), errors)
        errors = self.check(definicoes, "Na missão; missão é " + self.g["missao"]["texto"])
        self.assertTrue(any("glossário" in e and "missao" in e for e in errors), errors)

    def test_unknown_definicoes_key_and_shape(self):
        self.assertTrue(any("extra" in e for e in self.check({"extra": 1})))
        self.assertTrue(any("definicoes deve ser mapa" in e for e in self.check("missao")))
        self.assertTrue(any("lista de chaves" in e for e in self.check({"glossario": "missao"})))

    def test_bare_glossary_text_in_ordinary_sentence_is_not_a_definition(self):
        # desafio's glossary text ("cada missão ou minijogo") is an ordinary phrase; only "desafio é <texto>" repeats it.
        definicoes = {"glossario": ["missao", "minijogo", "situacao_problema"]}
        self.assertEqual(self.check(definicoes, "Cada missão ou minijogo apresenta uma situação-problema"), [])
        self.assertEqual(self.check(definicoes, "Na diretriz, cada missão ou minijogo apresenta uma situação-problema"), [])

    def test_repeated_definition_by_termo_is_detected(self):
        errors = self.check({"glossario": ["desafio", "missao", "minijogo"]}, "O desafio é cada missão ou minijogo")
        self.assertTrue(any("glossário" in e and "desafio" in e for e in errors), errors)

    def test_repeated_definition_by_gatilho_is_detected_case_insensitive(self):
        enunciado = "Caminho da missão é " + self.g["caminho_obrigatorio"]["texto"]
        errors = self.check({"glossario": ["caminho_obrigatorio", "missao"]}, enunciado)
        self.assertTrue(any("glossário" in e and "caminho_obrigatorio" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
