import copy
import unittest

from helpers import avaliacao_de_indicadores, catalogo_de_indicadores, fontes_do_item, total_de
from vygolint_catalog.avaliacao import (
    blocos_do_indicador,
    fontes_aceitas,
    indicadores_por_id,
    provas_da_avaliacao,
    tem_observacao_de_fonte,
    tipo_do_bloco,
    validate_avaliacao,
)

TODAS = ("codigo", "documentacao", "video")


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cat = catalogo_de_indicadores()
        cls.por_id = indicadores_por_id(cls.cat)

    def av(self, fontes=TODAS, sala=True):
        return avaliacao_de_indicadores(fontes, sala)

    def erros(self, av):
        return validate_avaliacao(av, self.cat)

    def assertErro(self, av, trecho):
        erros = self.erros(av)
        self.assertTrue(any(trecho in e for e in erros), f"{trecho!r} não está em {erros}")

    def ind(self, iid):
        return self.por_id[iid]["indicador"]


class FormasTest(Base):
    def test_tipo_do_bloco_cobre_as_formas_do_catalogo(self):
        tipos = {d["id"]: [t for _, _, t in blocos_do_indicador(d["indicador"])] for d in self.cat["diretrizes"]}
        self.assertEqual(tipos["D01"], ["unidades"])
        self.assertEqual(tipos["D06"], ["componentes"])
        self.assertEqual(tipos["D10"], ["tempo"])
        self.assertEqual(tipos["D17"], ["unidades_com_itens"])
        self.assertEqual(tipos["D19"], ["componentes"])
        self.assertEqual(tipos["D40"], ["unidades_com_componentes"])
        self.assertEqual(tipos["D03"], ["unidades", "unidades", "unidades"])
        self.assertEqual(tipos["D22"], ["unidades", "componentes"])
        self.assertEqual(tipo_do_bloco(self.ind("D17"), "media_por_unidade"), "unidades_com_itens")

    def test_fontes_aceitas_segue_a_evidencia(self):
        self.assertEqual(fontes_aceitas(self.ind("D01")), ["documentacao", "video"])


class AvaliacaoValidaTest(Base):
    def test_avaliacao_cheia_valida_em_toda_combinacao_de_fontes(self):
        for fontes in (TODAS, ("video",), ("documentacao",), ("codigo",), ("documentacao", "video")):
            for sala in (True, False):
                with self.subTest(fontes=fontes, sala=sala):
                    self.assertEqual(self.erros(self.av(fontes, sala)), [])

    def test_documento_que_nao_e_mapa(self):
        self.assertEqual(validate_avaliacao([], self.cat), ["avaliacao: documento deve ser mapa"])

    def test_cabecalho(self):
        av = self.av()
        av["jogo"] = ""
        av["data"] = "02/12/2026"
        av["contexto"]["fontes"] = ["planilha"]
        erros = self.erros(av)
        self.assertIn("avaliacao: jogo ausente ou vazio", erros)
        self.assertIn("avaliacao: data deve ter o formato AAAA-MM-DD", erros)
        self.assertTrue(any("contexto.fontes" in e for e in erros))

    def test_indicadores_deve_ser_mapa(self):
        av = self.av()
        av["indicadores"] = []
        self.assertEqual(self.erros(av), ["avaliacao: indicadores deve ser mapa id -> entrada"])

    def test_indicador_sem_entrada_e_indicador_inexistente(self):
        av = self.av()
        del av["indicadores"]["D05"]
        av["indicadores"]["D99"] = {}
        erros = self.erros(av)
        self.assertIn("D05: indicador sem entrada", erros)
        self.assertIn("D99: indicador inexistente no catálogo", erros)

    def test_campo_do_modelo_de_graus_e_recusado(self):
        av = self.av()
        av["indicadores"]["D01"]["grau"] = "atendido"
        self.assertErro(av, "D01: campo desconhecido: grau")


class UnidadesTest(Base):
    def test_unidade_sem_fonte_existe_e_nao_foi_observada(self):
        av = self.av()
        av["indicadores"]["D01"]["unidades"].append({"nome": "Missão 3"})
        av["indicadores"]["D01"]["total"]["valor"] = 3
        self.assertEqual(self.erros(av), [])

    def test_total_ausente(self):
        av = self.av()
        del av["indicadores"]["D01"]["total"]
        self.assertErro(av, 'D01: total ausente (use "desconhecido"')

    def test_total_desconhecido_vale(self):
        av = self.av()
        av["indicadores"]["D01"]["total"] = "desconhecido"
        self.assertEqual(self.erros(av), [])

    def test_total_precisa_de_fonte_do_contexto_e_prova(self):
        av = self.av(("video",))
        av["indicadores"]["D01"]["total"] = {"valor": 2, "fonte": "codigo", "prova": ""}
        erros = self.erros(av)
        self.assertTrue(any("total.fonte codigo não está em contexto.fontes" in e for e in erros))
        self.assertTrue(any("total.prova ausente" in e for e in erros))

    def test_total_vale_de_fonte_que_o_indicador_nao_aceita(self):
        # D01 não aceita código como evidência, mas o código pode mostrar quantos desafios existem.
        av = self.av()
        av["indicadores"]["D01"]["total"] = total_de(2, ["codigo"])
        self.assertEqual(self.erros(av), [])

    def test_total_menor_que_as_unidades_listadas(self):
        av = self.av()
        av["indicadores"]["D01"]["total"]["valor"] = 1
        self.assertErro(av, "D01: total.valor (1) é menor que o número de unidades listadas (2)")

    def test_total_zero_so_onde_o_catalogo_admite(self):
        av = self.av()
        av["indicadores"]["D01"] = {"total": total_de(0, ["documentacao"]), "unidades": []}
        self.assertErro(av, "D01: total.valor não pode ser 0")
        av = self.av()
        av["indicadores"]["D02"] = {"total": total_de(0, ["documentacao"]), "unidades": []}
        self.assertEqual(self.erros(av), [])

    def test_total_de_objetivos_de_aprendizagem_so_vem_da_documentacao(self):
        # Só a lista do GDD ou documento equivalente define os objetivos: vídeo e código não mostram o total, nem o zero.
        for iid in ("D02", "D23", "D25", "D31"):
            for fonte in ("video", "codigo"):
                for valor in (0, 2):
                    with self.subTest(iid=iid, fonte=fonte, valor=valor):
                        av = self.av()
                        if valor == 0:
                            av["indicadores"][iid] = {"total": total_de(0, [fonte]), "unidades": []}
                        else:
                            av["indicadores"][iid]["total"] = total_de(valor, [fonte])
                        self.assertErro(av, f"{iid}: total.fonte deve ser documentacao (recebido {fonte})")
            with self.subTest(iid=iid, fonte="documentacao"):
                av = self.av()
                av["indicadores"][iid] = {"total": total_de(0, ["documentacao"]), "unidades": []}
                self.assertEqual(self.erros(av), [])

    def test_sem_documentacao_o_total_de_objetivos_fica_desconhecido(self):
        av = self.av(("video",))
        for iid in ("D02", "D23", "D25", "D31"):
            self.assertEqual(av["indicadores"][iid]["total"], "desconhecido")
        self.assertEqual(self.erros(av), [])
        av["indicadores"]["D02"] = {"total": total_de(0, ["video"]), "unidades": []}
        erros = [e for e in self.erros(av) if e.startswith("D02")]
        self.assertEqual(len(erros), 1)
        self.assertIn('use total: "desconhecido"', erros[0])

    def test_a_regra_do_total_so_da_documentacao_nao_alcanca_outras_unidades(self):
        # D11 conta informação coletável, e o código mostra o total dela.
        av = self.av()
        av["indicadores"]["D11"]["total"] = total_de(2, ["codigo"])
        self.assertEqual(self.erros(av), [])

    def test_nome_de_unidade_obrigatorio_e_unico(self):
        av = self.av()
        u = av["indicadores"]["D01"]["unidades"]
        u[1]["nome"] = u[0]["nome"]
        u.append({"fontes": {}})
        erros = self.erros(av)
        self.assertTrue(any("nome repetido" in e for e in erros))
        self.assertTrue(any("unidades[3] deve ser mapa com nome" in e for e in erros))

    def test_fonte_fora_da_evidencia_do_indicador(self):
        av = self.av()
        av["indicadores"]["D01"]["unidades"][0]["fontes"]["codigo"] = {"atende": True, "provas": ["src/a.py:1 — x"]}
        self.assertErro(av, "fonte codigo não existe na evidencia do indicador")

    def test_fonte_fora_do_contexto(self):
        av = self.av(("video",))
        av["indicadores"]["D01"]["unidades"][0]["fontes"]["documentacao"] = {"atende": True, "provas": ["d p. 1 — x"]}
        self.assertErro(av, "fonte documentacao não está em contexto.fontes")

    def test_item_aceita_observacao_propria(self):
        av = self.av()
        ind = av["indicadores"]
        ind["D01"]["unidades"].append({"nome": "Missão 3", "fontes": {}, "observacao": "o vídeo termina antes"})
        ind["D01"]["total"]["valor"] = 3
        ind["D06"]["componentes"]["canal"]["observacao"] = "canal visto só no código"
        ind["D17"]["unidades"][0]["observacao"] = "ponto visto em duas fases"
        ind["D17"]["unidades"][0]["itens"][0]["observacao"] = "texto exibido duas vezes"
        ind["D19"]["componentes"]["formacao_de_conceitos"] = {"fontes": {}, "observacao": "sem lista de objetivos"}
        ind["D40"]["unidades"].append({"nome": "Erro não visto", "observacao": "ramo que a gravação não percorre"})
        ind["D40"]["total"]["valor"] = 3
        ind["D40"]["unidades"][0]["condicao"]["observacao"] = "a mensagem cita o objeto"
        ind["D10"]["tempo"]["trechos"].append({"nome": "Cena pulada", "observacao": "sem barra de progresso"})
        self.assertEqual(self.erros(av), [])
        ind["D01"]["unidades"][-1]["observacao"] = " "
        self.assertTrue(any("Missão 3" in e and "observacao deve ser texto não vazio" in e for e in self.erros(av)))

    def test_fonte_precisa_de_resultado_e_provas(self):
        av = self.av()
        av["indicadores"]["D01"]["unidades"][0]["fontes"]["video"] = {"atende": "sim", "provas": []}
        erros = self.erros(av)
        self.assertTrue(any("atende deve ser true ou false" in e for e in erros))
        self.assertTrue(any("precisa de provas" in e for e in erros))

    def test_unidade_nao_usa_presente(self):
        av = self.av()
        av["indicadores"]["D01"]["unidades"][0]["fontes"]["video"] = {"presente": True, "provas": ["v 00:00:01 — x"]}
        self.assertErro(av, "campo desconhecido: presente")


class ConflitoTest(Base):
    def conflito(self, **extra):
        av = self.av(("documentacao", "video"))
        u = av["indicadores"]["D01"]["unidades"][0]
        u["fontes"]["video"]["atende"] = False
        u.update(extra)
        return av

    def test_video_contra_documentacao_exige_justificativa_e_resultado(self):
        erros = self.erros(self.conflito())
        self.assertTrue(any("escreva justificativa_conflito" in e for e in erros))
        self.assertTrue(any("declare resultado_adotado" in e for e in erros))

    def test_justificativa_pode_sustentar_qualquer_dos_resultados(self):
        for adotado in (True, False):
            av = self.conflito(justificativa_conflito="GDD desatualizado", resultado_adotado=adotado)
            self.assertEqual(self.erros(av), [])

    def test_codigo_decide_sem_justificativa(self):
        av = self.av()
        av["indicadores"]["D04"]["unidades"][0]["fontes"]["video"]["atende"] = False
        self.assertEqual(self.erros(av), [])

    def test_justificativa_sem_conflito_e_recusada(self):
        av = self.av()
        av["indicadores"]["D01"]["unidades"][0]["justificativa_conflito"] = "não há conflito"
        self.assertErro(av, "justificativa_conflito só vale quando vídeo e documentação divergem")


class ComponentesTest(Base):
    def test_todo_componente_do_catalogo_tem_entrada(self):
        av = self.av()
        del av["indicadores"]["D06"]["componentes"]["canal"]
        av["indicadores"]["D06"]["componentes"]["emoji"] = {"fontes": {}}
        erros = self.erros(av)
        self.assertIn("D06: componente sem entrada: canal", erros)
        self.assertIn("D06: componente desconhecido: emoji", erros)

    def test_componente_sem_fonte_fica_nao_decidido(self):
        av = self.av()
        av["indicadores"]["D06"]["componentes"]["conteudo_livre"] = {"fontes": {}}
        self.assertEqual(self.erros(av), [])

    def test_video_nao_decide_ausencia_de_componente(self):
        av = self.av()
        av["indicadores"]["D06"]["componentes"]["canal"]["fontes"] = {
            "video": {"presente": False, "provas": ["gameplay/sessao1.mp4 00:00:10 — sem chat na tela"]}
        }
        self.assertErro(av, "o vídeo sozinho não decide a ausência de um componente")

    def test_video_decide_ausencia_onde_o_catalogo_declara(self):
        # D19: the video that shows every challenge can say that no challenge requires the function.
        self.assertIs(self.ind("D19").get("video_decide_ausencia"), True)
        av = self.av(("video",))
        av["indicadores"]["D19"]["componentes"]["memoria"]["fontes"]["video"]["presente"] = False
        self.assertEqual(self.erros(av), [])
        self.assertNotIn("video_decide_ausencia", self.ind("D06"))

    def test_d19_decide_cada_funcao_em_separado(self):
        # Without the list of learning objectives, concept formation stays undecided and the other four are decided.
        av = self.av(("video",))
        av["indicadores"]["D19"]["componentes"]["formacao_de_conceitos"] = {"fontes": {}}
        self.assertEqual(self.erros(av), [])

    def test_codigo_decide_ausencia_de_componente(self):
        av = self.av()
        av["indicadores"]["D06"]["componentes"]["canal"]["fontes"] = {
            "codigo": {"presente": False, "provas": ["src/rede.py:1 — sem canal"]}
        }
        self.assertEqual(self.erros(av), [])

    def test_componente_nao_usa_atende(self):
        av = self.av()
        av["indicadores"]["D06"]["componentes"]["canal"]["fontes"]["codigo"] = {"atende": True, "provas": ["src/a.py:1 — x"]}
        self.assertErro(av, "campo desconhecido: atende")


class MediaPorUnidadeTest(Base):
    def test_ponto_de_feedback_traz_total_de_mensagens(self):
        av = self.av()
        del av["indicadores"]["D17"]["unidades"][0]["total"]
        self.assertErro(av, "total ausente (itens existentes na unidade")

    def test_total_do_ponto_cobre_os_itens_listados(self):
        av = self.av()
        ponto = av["indicadores"]["D17"]["unidades"][0]
        ponto["itens"].append({"nome": "Tente novamente", "fontes": {}})
        self.assertErro(av, "total.valor (1) é menor que o número de itens listados (2)")
        ponto["total"]["valor"] = 2
        self.assertEqual(self.erros(av), [])

    def test_unidade_de_componentes_decide_tudo_ou_nada(self):
        av = self.av()
        u = av["indicadores"]["D40"]["unidades"][0]
        u["componentes"]["som"] = {"fontes": {}}
        self.assertErro(av, "sem fonte: som; a unidade só é observada com tudo decidido")
        av["indicadores"]["D40"]["unidades"][0] = {"nome": "Erro não visto"}
        self.assertEqual(self.erros(av), [])

    def test_condicao_de_d40_entra_no_tudo_ou_nada(self):
        av = self.av()
        av["indicadores"]["D40"]["unidades"][0]["condicao"] = {"fontes": {}}
        self.assertErro(av, "sem fonte: condicao")

    def test_video_decide_ausencia_dentro_de_unidade_observada(self):
        av = self.av(("video",))
        u = av["indicadores"]["D40"]["unidades"][0]
        u["componentes"]["som"]["fontes"]["video"]["presente"] = False
        self.assertEqual(self.erros(av), [])

    def test_condicao_so_onde_o_catalogo_tem(self):
        # No indicator of the catalog has a list per unit without a condition: take the condition out of a copy of D40.
        cat = copy.deepcopy(self.cat)
        del indicadores_por_id(cat)["D40"]["indicador"]["condicao"]
        erros = validate_avaliacao(self.av(), cat)
        self.assertTrue(any("campo desconhecido: condicao" in e for e in erros), erros)


class PartesTest(Base):
    def test_toda_parte_tem_entrada(self):
        av = self.av()
        del av["indicadores"]["D03"]["partes"]["ritmo"]
        av["indicadores"]["D03"]["partes"]["outra"] = {}
        erros = self.erros(av)
        self.assertIn("D03: parte sem entrada: ritmo", erros)
        self.assertIn("D03: parte desconhecida: outra", erros)

    def test_parte_com_denominador_zero(self):
        av = self.av()
        av["indicadores"]["D03"]["partes"]["passagem"] = {"total": total_de(0, ["codigo"]), "unidades": []}
        self.assertEqual(self.erros(av), [])
        av["indicadores"]["D03"]["partes"]["ritmo"] = {"total": total_de(0, ["codigo"]), "unidades": []}
        self.assertErro(av, "D03: parte ritmo: total.valor não pode ser 0")


class TempoTest(Base):
    def test_base_de_video_e_declarada_nao_convivem(self):
        av = self.av()
        av["indicadores"]["D10"]["tempo"]["declarado"] = {"segundos": 600, "prova": "docs/gdd.md p. 2 — duração"}
        self.assertErro(av, "retire declarado")

    def test_base_precisa_da_fonte_no_contexto(self):
        av = self.av(("codigo",))
        av["indicadores"]["D10"]["tempo"]["fora_dos_trechos"] = {"segundos": 10, "prova": "v.mp4 00:00:01 — x"}
        self.assertErro(av, "é medida de video, que não está em contexto.fontes")

    def test_total_do_jogo_obrigatorio(self):
        av = self.av()
        del av["indicadores"]["D10"]["tempo"]["total_do_jogo"]
        self.assertErro(av, "total_do_jogo ausente")

    def test_trecho_sem_fonte_tem_comprimento_nao_determinado(self):
        av = self.av()
        av["indicadores"]["D10"]["tempo"]["trechos"].append({"nome": "Cena pulada"})
        self.assertEqual(self.erros(av), [])

    def test_trecho_mede_segundos(self):
        av = self.av()
        av["indicadores"]["D10"]["tempo"]["trechos"][0]["fontes"]["video"]["segundos"] = "um minuto"
        self.assertErro(av, "segundos deve ser número de segundos")


class ContextoTest(Base):
    def test_d22_fora_da_sala_de_aula_fica_fora_do_contexto(self):
        av = self.av(sala=False)
        self.assertEqual(av["indicadores"]["D22"]["fora_do_contexto"], True)
        av["indicadores"]["D22"] = self.av()["indicadores"]["D22"]
        self.assertErro(av, "D22: a aplicabilidade não é satisfeita")

    def test_fora_do_contexto_exige_razao(self):
        av = self.av(sala=False)
        del av["indicadores"]["D22"]["razao"]
        self.assertIn("D22: razao obrigatória para fora_do_contexto", self.erros(av))

    def test_fora_do_contexto_so_com_aplicabilidade_e_sala_falsa(self):
        av = self.av(sala=False)
        av["indicadores"]["D01"] = {"fora_do_contexto": True, "razao": "x"}
        self.assertIn("D01: fora_do_contexto só vale para diretriz com aplicabilidade", self.erros(av))
        av = self.av(sala=True)
        av["indicadores"]["D22"] = {"fora_do_contexto": True, "razao": "x"}
        self.assertIn("D22: fora_do_contexto incompatível com contexto.sala_de_aula true", self.erros(av))


class SemEvidenciaTest(Base):
    def test_nada_observado_exige_observacao(self):
        av = self.av()
        av["indicadores"]["D01"] = {"total": "desconhecido", "unidades": []}
        self.assertErro(av, "D01: nenhum item observado; escreva em observacao")
        av["indicadores"]["D01"]["observacao"] = "o vídeo não mostra nenhuma missão inteira"
        self.assertEqual(self.erros(av), [])

    def test_denominador_zero_dispensa_observacao(self):
        av = self.av()
        av["indicadores"]["D40"] = {"total": total_de(0, ["codigo"]), "unidades": []}
        self.assertEqual(self.erros(av), [])

    def test_tem_observacao_de_fonte(self):
        ind = self.ind("D01")
        self.assertFalse(tem_observacao_de_fonte({"total": "desconhecido", "unidades": [{"nome": "a", "fontes": {}}]}))
        self.assertTrue(tem_observacao_de_fonte({"unidades": [{"nome": "a", "fontes": fontes_do_item(ind, ["video"])}]}))


class ProvasTest(Base):
    def test_percorre_itens_totais_e_bases_de_tempo(self):
        av = self.av(("documentacao", "video"))
        provas = list(provas_da_avaliacao(av))
        d01 = [(f, p) for i, f, p in provas if i == "D01"]
        # total (documentação) + 2 unidades × 2 fontes
        self.assertEqual(len(d01), 5)
        d10 = [f for i, f, _ in provas if i == "D10"]
        self.assertEqual(sorted(d10), ["documentacao", "video", "video"])
        d17 = [f for i, f, _ in provas if i == "D17"]
        # total + 2 pontos × (total do ponto + 1 item × 2 fontes)
        self.assertEqual(len(d17), 7)

    def test_documento_invalido_nao_quebra(self):
        self.assertEqual(list(provas_da_avaliacao({"indicadores": {"D01": "texto"}})), [])
        self.assertEqual(list(provas_da_avaliacao(None)), [])


if __name__ == "__main__":
    unittest.main()
