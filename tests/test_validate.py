import copy
import unittest

from helpers import REPO, categorias_validas, diretriz_valida, glossario_valido, schema_valido
from vygolint_catalog.validate import load_definicoes, validate_catalogo, validate_definicoes, validate_diretriz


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
        self._termo(doc, "erro")["em_transicao"] = 1
        self.assertTrue(any("erro" in e and "em_transicao deve ser" in e for e in validate_definicoes(doc)))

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


class ValidateDiretrizTest(unittest.TestCase):
    def setUp(self):
        self.schema = schema_valido()
        self.categorias = categorias_validas()

    def check(self, d):
        return validate_diretriz(d, self.schema, self.categorias)

    def test_valid_diretriz_has_no_errors(self):
        self.assertEqual(self.check(diretriz_valida()), [])

    def test_missing_required_field(self):
        d = diretriz_valida()
        del d["fonte"]
        errors = self.check(d)
        self.assertEqual(len(errors), 1)
        self.assertIn("D17", errors[0])
        self.assertIn("fonte", errors[0])

    def test_bad_diretriz_id(self):
        d = diretriz_valida()
        d["id"] = "D7"
        self.assertTrue(any("id" in e for e in self.check(d)))

    def test_unknown_categoria(self):
        d = diretriz_valida()
        d["categoria"] = "magia"
        self.assertTrue(any("categoria" in e for e in self.check(d)))

    def test_unknown_criterio_field_is_rejected(self):
        d = diretriz_valida()
        d["criterios"][0]["definicao"] = {}
        self.assertTrue(any("desconhecido" in e and "definicao" in e for e in self.check(d)))

    def test_non_string_categoria_is_error_not_crash(self):
        d = diretriz_valida()
        d["categoria"] = ["x"]
        self.assertTrue(any("categoria" in e for e in self.check(d)))

    def test_unknown_evidencia_key(self):
        d = diretriz_valida()
        d["criterios"][0]["evidencia"]["audio"] = None
        self.assertTrue(any("desconhecidas" in e for e in self.check(d)))

    def test_bad_modalidade(self):
        d = diretriz_valida()
        d["modalidade"] = "talvez"
        self.assertTrue(any("modalidade" in e for e in self.check(d)))

    def test_aplicabilidade_must_be_null_or_text(self):
        d = diretriz_valida()
        d["aplicabilidade"] = ""
        self.assertTrue(any("aplicabilidade" in e for e in self.check(d)))
        d["aplicabilidade"] = "Somente quando aplicado em sala de aula"
        self.assertEqual(self.check(d), [])

    def test_criterios_must_be_non_empty_list(self):
        d = diretriz_valida()
        d["criterios"] = []
        self.assertTrue(any("criterios" in e for e in self.check(d)))

    def test_criterio_missing_field(self):
        d = diretriz_valida()
        del d["criterios"][0]["escala"]
        errors = self.check(d)
        self.assertTrue(any("D17.1" in e and "escala" in e for e in errors))

    def test_criterio_id_must_match_diretriz(self):
        d = diretriz_valida()
        d["criterios"][0]["id"] = "D18.1"
        self.assertTrue(any("D18.1" in e and "não pertence" in e for e in self.check(d)))

    def test_criterio_bad_nivel(self):
        d = diretriz_valida()
        d["criterios"][0]["nivel"] = "B"
        self.assertTrue(any("nivel" in e for e in self.check(d)))

    def test_justificativa_enums_and_text(self):
        d = diretriz_valida()
        d["criterios"][0]["nivel_justificativa"]["essencialidade"] = "enorme"
        self.assertTrue(any("essencialidade" in e for e in self.check(d)))
        d = diretriz_valida()
        d["criterios"][0]["nivel_justificativa"]["texto"] = ""
        self.assertTrue(any("texto" in e for e in self.check(d)))

    def test_evidencia_requires_all_three_keys(self):
        d = diretriz_valida()
        del d["criterios"][0]["evidencia"]["documentacao"]
        self.assertTrue(any("documentacao" in e for e in self.check(d)))

    def test_evidencia_at_least_one_source(self):
        d = diretriz_valida()
        for k in ("codigo", "documentacao", "video"):
            d["criterios"][0]["evidencia"][k] = None
        self.assertTrue(any("evidencia" in e for e in self.check(d)))

    def test_evidencia_source_shape(self):
        d = diretriz_valida()
        d["criterios"][0]["evidencia"]["codigo"] = {"procedimento": "x", "indicadores": []}
        self.assertTrue(any("indicadores" in e for e in self.check(d)))
        d = diretriz_valida()
        d["criterios"][0]["evidencia"]["codigo"] = {"indicadores": ["a"]}
        self.assertTrue(any("procedimento" in e for e in self.check(d)))

    def test_escala_requires_three_non_empty_descriptors(self):
        d = diretriz_valida()
        d["criterios"][0]["escala"]["parcial"] = ""
        self.assertTrue(any("parcial" in e for e in self.check(d)))
        d = diretriz_valida()
        del d["criterios"][0]["escala"]["nao_atendido"]
        self.assertTrue(any("nao_atendido" in e for e in self.check(d)))

    def test_depende_de_must_be_list_of_lists_of_ids(self):
        d = diretriz_valida()
        d["criterios"][0]["depende_de"] = ["D06.1"]
        self.assertTrue(any("depende_de" in e for e in self.check(d)))
        d = diretriz_valida()
        d["criterios"][0]["depende_de"] = [["D06.1", "D07.1"]]
        self.assertEqual(self.check(d), [])


def _segunda_diretriz():
    d = diretriz_valida()
    d["id"] = "D06"
    d["categoria"] = "interacao"
    d["diretriz"] = "O jogador deve trocar informações com outros jogadores por comunicação síncrona"
    c = d["criterios"][0]
    c["id"] = "D06.1"
    c["nivel"] = "AAA"
    c["nivel_justificativa"]["essencialidade"] = "media"
    c["nivel_justificativa"]["viabilidade"] = "baixa"
    return d


class ValidateCatalogoTest(unittest.TestCase):
    def test_valid_catalog_has_no_errors(self):
        self.assertEqual(validate_catalogo([diretriz_valida(), _segunda_diretriz()]), [])

    def test_duplicate_diretriz_id(self):
        errors = validate_catalogo([diretriz_valida(), diretriz_valida()])
        self.assertTrue(any("duplicado" in e and "D17" in e for e in errors))

    def test_duplicate_criterio_id_across_files(self):
        a = diretriz_valida()
        b = _segunda_diretriz()
        b["criterios"][0]["id"] = "D06.1"
        b["criterios"].append(dict(b["criterios"][0]))
        errors = validate_catalogo([a, b])
        self.assertTrue(any("duplicado" in e and "D06.1" in e for e in errors))

    def test_depende_de_unknown_target(self):
        a = diretriz_valida()
        a["criterios"][0]["depende_de"] = [["D99.1"]]
        errors = validate_catalogo([a])
        self.assertTrue(any("D99.1" in e for e in errors))

    def test_depende_de_self_reference(self):
        a = diretriz_valida()
        a["criterios"][0]["depende_de"] = [["D17.1"]]
        errors = validate_catalogo([a])
        self.assertTrue(any("si mesmo" in e for e in errors))

    def test_depende_de_cycle_between_guidelines(self):
        a = diretriz_valida()
        b = _segunda_diretriz()
        a["criterios"][0]["depende_de"] = [["D06.1"]]
        b["criterios"][0]["depende_de"] = [["D17.1"]]
        errors = validate_catalogo([a, b])
        ciclos = [e for e in errors if "ciclo" in e]
        self.assertEqual(len(ciclos), 1)
        self.assertIn("D17.1", ciclos[0])
        self.assertIn("D06.1", ciclos[0])

    def test_self_reference_is_not_reported_as_cycle(self):
        a = diretriz_valida()
        a["criterios"][0]["depende_de"] = [["D17.1"]]
        errors = validate_catalogo([a])
        self.assertFalse(any("ciclo" in e for e in errors))

    def test_depende_de_resolves_across_files(self):
        a = diretriz_valida()
        a["criterios"][0]["depende_de"] = [["D06.1"]]
        self.assertEqual(validate_catalogo([a, _segunda_diretriz()]), [])

    def test_declared_level_must_match_table(self):
        a = diretriz_valida()
        a["criterios"][0]["nivel"] = "AAA"
        errors = validate_catalogo([a])
        self.assertTrue(any("nivel" in e and "esperado A (" in e for e in errors))

    def test_pode_rule_applied_in_coherence_check(self):
        a = diretriz_valida()
        a["modalidade"] = "pode"
        errors = validate_catalogo([a])
        self.assertTrue(any("esperado AA" in e for e in errors))
        a["criterios"][0]["nivel"] = "AA"
        self.assertEqual(validate_catalogo([a]), [])


def _glossario():
    return load_definicoes(REPO / "catalog" / "definicoes.yaml")


class DefinicoesCriterioTest(unittest.TestCase):
    def setUp(self):
        self.schema = schema_valido()
        self.categorias = categorias_validas()
        self.g = _glossario()

    def check(self, d):
        return validate_diretriz(d, self.schema, self.categorias, self.g)

    def _com_missao(self):
        d = diretriz_valida()
        c = d["criterios"][0]
        c["enunciado"] = "Toda ação incorreta do jogador em uma missão recebe mensagem que indica o que fazer"
        c["definicoes"] = {"glossario": ["missao"]}
        return d

    def test_valid_reference_passes(self):
        self.assertEqual(self.check(self._com_missao()), [])

    def test_transitional_term_is_not_enforced_nor_referenceable(self):
        # helpers' D17 criterion says "erro"; the glossary term `erro` is marked em_transicao.
        self.assertTrue(self.g["erro"]["em_transicao"])
        d = self._com_missao()
        self.assertIn("erro", " ".join(d["criterios"][0]["evidencia"]["codigo"]["indicadores"]).lower()
                      + d["criterios"][0]["evidencia"]["codigo"]["procedimento"].lower())
        self.assertEqual(self.check(d), [])
        d["criterios"][0]["definicoes"]["glossario"].append("erro")
        self.assertTrue(any("chave inexistente: erro" in e for e in self.check(d)))
        g = {k: dict(e) for k, e in self.g.items()}
        del g["erro"]["em_transicao"]
        errors = validate_diretriz(self._com_missao(), self.schema, self.categorias, g)
        self.assertTrue(any('não lista "erro"' in e for e in errors), errors)

    def test_without_glossary_param_nothing_is_checked(self):
        d = self._com_missao()
        d["criterios"][0]["definicoes"] = {"glossario": ["nao_existe"]}
        self.assertEqual(validate_diretriz(d, self.schema, self.categorias), [])

    def test_unknown_key(self):
        d = self._com_missao()
        d["criterios"][0]["definicoes"]["glossario"] = ["missao", "nao_existe"]
        self.assertTrue(any("nao_existe" in e for e in self.check(d)))

    def test_gatilho_without_key_is_error(self):
        d = self._com_missao()
        d["criterios"][0]["definicoes"] = {}
        errors = self.check(d)
        self.assertTrue(any('"missão"' in e and "missao" in e for e in errors), errors)

    def test_gatilho_in_indicator_and_scale_is_linted(self):
        d = diretriz_valida()
        c = d["criterios"][0]
        c["evidencia"]["codigo"]["indicadores"].append("mensagem cita o desafio")
        self.assertTrue(any("desafio" in e for e in self.check(d)))
        d = diretriz_valida()
        d["criterios"][0]["escala"]["parcial"] = "Alguns cenários orientam"
        self.assertTrue(any("cenario_jogavel" in e for e in self.check(d)))

    def test_justificativa_is_not_linted(self):
        d = diretriz_valida()
        d["criterios"][0]["nivel_justificativa"]["texto"] = "A missão é o centro da ZDP."
        self.assertEqual(self.check(d), [])

    def test_key_listed_but_unused_is_error(self):
        d = diretriz_valida()
        d["criterios"][0]["definicoes"] = {"glossario": ["missao"]}
        self.assertTrue(any("missao" in e and "nenhum gatilho" in e for e in self.check(d)))

    def test_glossary_text_cascades(self):
        # cenario_jogavel's text mentions "missão" and "caminho obrigatório": both keys are required.
        d = diretriz_valida()
        c = d["criterios"][0]
        c["enunciado"] = "Em todo cenário jogável o feedback orienta"
        c["definicoes"] = {"glossario": ["cenario_jogavel"]}
        errors = self.check(d)
        self.assertTrue(any("missao" in e for e in errors), errors)
        self.assertTrue(any("caminho_obrigatorio" in e for e in errors), errors)
        c["definicoes"]["glossario"] += ["missao", "caminho_obrigatorio"]
        self.assertEqual(self.check(d), [])

    def test_locais_shape_and_count_as_usage(self):
        d = diretriz_valida()
        c = d["criterios"][0]
        c["definicoes"] = {"locais": {"dispositivo": "um elemento presente na abertura da missão"}, "glossario": ["missao"]}
        self.assertEqual(self.check(d), [])
        c["definicoes"]["locais"] = {"dispositivo": ""}
        self.assertTrue(any("locais" in e for e in self.check(d)))
        c["definicoes"]["locais"] = ["dispositivo"]
        self.assertTrue(any("locais" in e for e in self.check(d)))

    def test_termos_comuns_silences_lint_with_justification(self):
        d = diretriz_valida()
        c = d["criterios"][0]
        c["escala"]["parcial"] = "O cenário de erro orienta em parte"
        c["definicoes"] = {"termos_comuns": {"cenário": "sentido corrente de situação, não o cenário jogável"}}
        self.assertEqual(self.check(d), [])
        c["definicoes"]["termos_comuns"] = {"cenário": ""}
        self.assertTrue(any("termos_comuns" in e for e in self.check(d)))
        c["definicoes"]["termos_comuns"] = {"foguete": "x"}
        self.assertTrue(any("foguete" in e for e in self.check(d)))
        c["definicoes"] = {"termos_comuns": {"cenário": "x"}, "glossario": ["cenario_jogavel", "missao", "caminho_obrigatorio"]}
        self.assertTrue(any("termos_comuns" in e and "glossario" in e for e in self.check(d)))

    def test_termos_comuns_may_justify_trigger_that_appears_only_in_locais(self):
        d = diretriz_valida()
        c = d["criterios"][0]
        c["definicoes"] = {
            "locais": {"dispositivo": "uma pergunta que faz parte do desafio"},
            "termos_comuns": {"desafio": "sentido corrente"},
        }
        self.assertEqual(self.check(d), [])
        del c["definicoes"]["termos_comuns"]
        errors = self.check(d)
        self.assertTrue(any('"desafio"' in e and "definicoes.glossario" in e for e in errors), errors)

    def test_termos_comuns_is_case_insensitive(self):
        d = diretriz_valida()
        c = d["criterios"][0]
        c["escala"]["parcial"] = "O GDD descreve o conteúdo em parte"
        for chave in ("gdd", "GDD"):
            c["definicoes"] = {"termos_comuns": {chave: "sigla corrente, não o documento do glossário"}}
            self.assertEqual(self.check(d), [], chave)

    def test_malformed_indicadores_reports_error_without_raising(self):
        d = diretriz_valida()
        d["criterios"][0]["evidencia"]["codigo"]["indicadores"] = 5
        errors = self.check(d)
        self.assertIsInstance(errors, list)
        self.assertTrue(any("indicadores" in e for e in errors), errors)

    def test_inline_definitions_are_forbidden(self):
        d = self._com_missao()
        c = d["criterios"][0]
        c["escala"]["parcial"] += ". Definição: missão é uma unidade do jogo"
        self.assertTrue(any("Definição" in e for e in self.check(d)))
        d = self._com_missao()
        d["criterios"][0]["enunciado"] += "; missão é " + self.g["missao"]["texto"]
        self.assertTrue(any("glossário" in e and "missao" in e for e in self.check(d)))

    def test_unknown_definicoes_key_and_shape(self):
        d = self._com_missao()
        d["criterios"][0]["definicoes"]["extra"] = 1
        self.assertTrue(any("extra" in e for e in self.check(d)))
        d["criterios"][0]["definicoes"] = "missao"
        self.assertTrue(any("definicoes" in e for e in self.check(d)))

    def test_bare_glossary_text_in_ordinary_sentence_is_not_a_definition(self):
        # desafio's glossary text ("cada missão ou minijogo") is an ordinary phrase; only "desafio é <texto>" repeats it.
        d = diretriz_valida()
        c = d["criterios"][0]
        c["enunciado"] = "Cada missão ou minijogo apresenta uma situação-problema"
        c["definicoes"] = {"glossario": ["missao", "minijogo", "situacao_problema"]}
        self.assertEqual(self.check(d), [])
        # Lowercase mid-sentence form matches the bare glossary text exactly (the old substring check rejected it).
        c["enunciado"] = "Na diretriz, cada missão ou minijogo apresenta uma situação-problema"
        self.assertEqual(self.check(d), [])

    def test_repeated_definition_by_termo_is_detected(self):
        d = diretriz_valida()
        c = d["criterios"][0]
        c["enunciado"] = "O desafio é cada missão ou minijogo"
        c["definicoes"] = {"glossario": ["desafio", "missao", "minijogo"]}
        errors = self.check(d)
        self.assertTrue(any("glossário" in e and "desafio" in e for e in errors), errors)

    def test_repeated_definition_by_gatilho_is_detected_case_insensitive(self):
        d = diretriz_valida()
        c = d["criterios"][0]
        c["enunciado"] = "Caminho da missão é " + self.g["caminho_obrigatorio"]["texto"]
        c["definicoes"] = {"glossario": ["caminho_obrigatorio", "missao"]}
        errors = self.check(d)
        self.assertTrue(any("glossário" in e and "caminho_obrigatorio" in e for e in errors), errors)


class RecomendacaoTest(unittest.TestCase):
    def setUp(self):
        self.schema = schema_valido()
        self.categorias = categorias_validas()
        self.g = _glossario()

    def check(self, d):
        return validate_diretriz(d, self.schema, self.categorias, self.g)

    def test_schema_lists_vias(self):
        self.assertEqual(self.schema["criterio"]["recomendacao"]["vias"], ["documentacao", "design", "codigo"])
        self.assertIn("recomendacao.*", self.schema["criterio"]["definicoes"]["campos_lint"])

    def test_field_is_required(self):
        d = diretriz_valida()
        del d["criterios"][0]["recomendacao"]
        self.assertTrue(any("D17.1" in e and "campo obrigatório ausente: recomendacao" in e for e in self.check(d)))
        self.assertIn("recomendacao", self.schema["criterio"]["obrigatorios"])
        self.assertNotIn("recomendacao", self.schema["criterio"].get("opcionais", []))

    def test_valid_fixture_passes(self):
        self.assertEqual(self.check(diretriz_valida()), [])

    def test_must_be_map(self):
        d = diretriz_valida()
        d["criterios"][0]["recomendacao"] = "texto"
        self.assertTrue(any("D17.1" in e and "recomendacao deve ser mapa" in e for e in self.check(d)))

    def test_each_via_required_null_allowed(self):
        d = diretriz_valida()
        del d["criterios"][0]["recomendacao"]["design"]
        self.assertTrue(any("recomendacao.design ausente" in e for e in self.check(d)))
        d = diretriz_valida()
        d["criterios"][0]["recomendacao"]["design"] = None
        self.assertEqual(self.check(d), [])

    def test_via_must_be_text_or_null(self):
        d = diretriz_valida()
        d["criterios"][0]["recomendacao"]["codigo"] = ""
        self.assertTrue(any("recomendacao.codigo" in e and "texto não vazio ou null" in e for e in self.check(d)))
        d = diretriz_valida()
        d["criterios"][0]["recomendacao"]["codigo"] = ["x"]
        self.assertTrue(any("recomendacao.codigo" in e for e in self.check(d)))

    def test_unknown_via(self):
        d = diretriz_valida()
        d["criterios"][0]["recomendacao"]["video"] = "x"
        self.assertTrue(any("recomendacao" in e and "desconhecidas" in e and "video" in e for e in self.check(d)))

    def test_at_least_one_via(self):
        d = diretriz_valida()
        for via in ("documentacao", "design", "codigo"):
            d["criterios"][0]["recomendacao"][via] = None
        self.assertTrue(any("recomendacao precisa de ao menos uma via não nula" in e for e in self.check(d)))

    def test_textos_do_criterio_includes_vias_in_order(self):
        from vygolint_catalog.validate import textos_do_criterio
        c = diretriz_valida()["criterios"][0]
        c["recomendacao"]["design"] = None
        campos = [campo for campo, _ in textos_do_criterio(c)]
        self.assertEqual(
            [x for x in campos if x.startswith("recomendacao.")],
            ["recomendacao.documentacao", "recomendacao.codigo"],
        )
        self.assertLess(campos.index("escala.nao_atendido"), campos.index("recomendacao.documentacao"))

    def test_gatilho_in_recomendacao_requires_key(self):
        d = diretriz_valida()
        d["criterios"][0]["recomendacao"]["design"] = "Acrescentar a cada missão uma mensagem orientadora"
        errors = self.check(d)
        self.assertTrue(any('"missão"' in e and "missao" in e for e in errors), errors)
        d["criterios"][0]["definicoes"] = {"glossario": ["missao"]}
        self.assertEqual(self.check(d), [])

    def test_inline_definition_in_recomendacao_is_error(self):
        d = diretriz_valida()
        d["criterios"][0]["recomendacao"]["codigo"] += ". Definição: manipulador é a função chamada no erro"
        self.assertTrue(any("recomendacao.codigo" in e and "Definição" in e for e in self.check(d)))
