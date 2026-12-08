import unittest

from helpers import avaliacao_de_indicadores, catalogo_de_indicadores, fontes_do_item, total_de
from vygolint_catalog.avaliacao import indicadores_por_id, validate_avaliacao
from vygolint_catalog.calculo import (
    calcular,
    calcular_indicador,
    descrever_cobertura,
    descrever_contagem,
    itens_que_nao_atendem,
    leitura,
    pct,
    resolver,
    vias_para,
)

TODAS = ("codigo", "documentacao", "video")


def _prova(fonte):
    return {"codigo": "src/a.py:1 — x", "documentacao": "docs/gdd.md p. 1 — x", "video": "gameplay/sessao1.mp4 00:00:01 — x"}[fonte]


def item(nome, campo="atende", **fontes):
    """Item with one result per source: item("Missão 1", video=True, documentacao=False)."""
    return {"nome": nome, "fontes": {f: {campo: v, "provas": [_prova(f)]} for f, v in fontes.items()}}


def comp(**fontes):
    return {"fontes": {f: {"presente": v, "provas": [_prova(f)]} for f, v in fontes.items()}}


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cat = catalogo_de_indicadores()
        cls.por_id = indicadores_por_id(cls.cat)

    def av(self, fontes=TODAS, sala=True):
        return avaliacao_de_indicadores(fontes, sala)

    def calc(self, av):
        self.assertEqual(validate_avaliacao(av, self.cat), [])
        return calcular(av, self.cat)

    def um(self, iid, entrada, fontes=TODAS, sala=True):
        """Result of one indicator after replacing its entry in a full evaluation."""
        av = self.av(fontes, sala)
        av["indicadores"][iid] = entrada
        return self.calc(av)["indicadores"][iid]


class ApresentacaoTest(unittest.TestCase):
    def test_percentual_arredonda_meio_para_cima(self):
        self.assertEqual(pct(0.72), "72%")
        self.assertEqual(pct(0.125), "13%")
        self.assertEqual(pct(1 / 3), "33%")
        self.assertEqual(pct(0), "0%")
        self.assertEqual(pct(1), "100%")

    def test_leitura_em_quadrante_com_meio_contando_como_alto(self):
        self.assertEqual(leitura(0.5, 0.5), "faz")
        self.assertEqual(leitura(0.9, 0.49), "faz_no_que_vimos")
        self.assertEqual(leitura(0.49, 0.5), "nao_faz")
        self.assertEqual(leitura(0.0, 0.0), "quase_nao_vimos")


class ResolverTest(unittest.TestCase):
    def test_sem_fonte_nao_ha_resultado(self):
        self.assertEqual(resolver({"nome": "a"}, "atende"), (None, None))

    def test_fontes_iguais_nao_geram_conflito(self):
        self.assertEqual(resolver(item("a", video=True, codigo=True), "atende"), (True, None))

    def test_codigo_vale_contra_as_outras(self):
        res, conflito = resolver(item("a", codigo=False, video=True, documentacao=True), "atende")
        self.assertIs(res, False)
        self.assertEqual(conflito["decidido_por"], "codigo")
        self.assertEqual(conflito["fontes"], {"codigo": False, "documentacao": True, "video": True})

    def test_video_contra_documentacao_vale_o_adotado(self):
        it = dict(item("a", video=True, documentacao=False), justificativa_conflito="GDD antigo", resultado_adotado=True)
        res, conflito = resolver(it, "atende")
        self.assertIs(res, True)
        self.assertEqual(conflito["decidido_por"], "justificativa")
        self.assertEqual(conflito["justificativa"], "GDD antigo")


class UnidadesTest(Base):
    def test_valor_divide_pelos_observados_e_cobertura_pelos_existentes(self):
        # Exemplo da spec (5.11, item 1): 10 existentes, 2 vistas, 1 atende.
        r = self.um("D04", {
            "total": total_de(10, ["codigo"]),
            "unidades": [item("Cena 1", codigo=True), item("Cena 2", codigo=False)],
        })
        self.assertEqual((r["estado"], r["valor"], r["cobertura"]), ("calculado", 0.5, 0.2))
        self.assertEqual((r["numerador"], r["denominador"], r["observados"], r["existentes"]), (1, 2, 2, 10))
        self.assertEqual(r["nao_listados"], 8)
        self.assertEqual(r["leitura"], "faz_no_que_vimos")
        self.assertEqual(descrever_contagem(r), "1 de 2")
        self.assertEqual(descrever_cobertura(r), "20% (2 de 10)")

    def test_unidade_listada_sem_fonte_reduz_a_cobertura_e_nao_o_valor(self):
        r = self.um("D04", {
            "total": total_de(2, ["codigo"]),
            "unidades": [item("Cena 1", codigo=True), {"nome": "Cena 2", "fontes": {}}],
        })
        self.assertEqual((r["valor"], r["cobertura"]), (1.0, 0.5))

    def test_total_desconhecido_conta_cobertura_zero(self):
        r = self.um("D04", {"total": "desconhecido", "unidades": [item("Cena 1", video=True), item("Cena 2", video=False)]})
        self.assertEqual((r["estado"], r["valor"], r["cobertura"]), ("calculado", 0.5, 0.0))
        self.assertTrue(r["total_desconhecido"])
        self.assertEqual(descrever_cobertura(r), "0% (2 unidades vistas, total desconhecido)")

    def test_nenhum_item_observado_vale_zero_sem_evidencia(self):
        r = self.um("D04", {"total": total_de(3, ["codigo"]), "unidades": [], "observacao": "nenhuma cena aberta"})
        self.assertEqual((r["estado"], r["valor"], r["cobertura"]), ("sem_evidencia", 0.0, 0.0))
        self.assertEqual(r["leitura"], "quase_nao_vimos")
        self.assertEqual(descrever_contagem(r), "nenhum item observado")

    def test_denominador_zero_vale_zero_com_o_motivo_do_catalogo(self):
        r = self.um("D40", {"total": total_de(0, ["codigo"]), "unidades": []})
        # Decisão do autor (2026-12-02): a fonte que prova o total zero mostrou o denominador inteiro.
        self.assertEqual((r["estado"], r["valor"], r["cobertura"]), ("denominador_zero", 0.0, 1.0))
        self.assertEqual(r["motivo"], self.por_id["D40"]["indicador"]["denominador_zero"])
        self.assertEqual(r["leitura"], "nao_faz")
        self.assertEqual(descrever_cobertura(r), "100% (nenhuma unidade existe)")

    def test_conflito_entre_video_e_documentacao_segue_o_adotado(self):
        base = dict(item("Missão 1", video=True, documentacao=False), justificativa_conflito="GDD antigo")
        for adotado, valor in ((False, 0.0), (True, 1.0)):
            r = self.um("D01", {"total": total_de(1, ["video"]), "unidades": [dict(base, resultado_adotado=adotado)]})
            self.assertEqual(r["valor"], valor)
            self.assertEqual(len(r["conflitos"]), 1)
            self.assertEqual(r["conflitos"][0]["item"], "Missão 1")
            self.assertEqual(r["conflitos"][0]["indicador"], "D01")


class ComponentesTest(Base):
    def test_valor_divide_pelos_decididos(self):
        # Spec 5.11, item 1: em D07, só com vídeo que mostra o jogador lendo, 100% com cobertura 50%.
        r = self.um("D07", {"componentes": {"le": comp(video=True), "deixa": {"fontes": {}}}}, fontes=("video",))
        self.assertEqual((r["valor"], r["cobertura"]), (1.0, 0.5))
        self.assertEqual(r["leitura"], "faz")
        self.assertEqual(descrever_cobertura(r), "50% (1 de 2)")

    def test_ausencia_decidida_por_codigo_conta(self):
        r = self.um("D06", {"componentes": {"canal": comp(codigo=True), "conteudo_livre": comp(codigo=False)}})
        self.assertEqual((r["valor"], r["cobertura"]), (0.5, 1.0))
        self.assertEqual(itens_que_nao_atendem(r)[0].split(":")[0], "conteudo_livre")

    def test_nenhum_componente_decidido(self):
        r = self.um("D06", {
            "componentes": {"canal": {"fontes": {}}, "conteudo_livre": {"fontes": {}}}, "observacao": "sem rede no vídeo",
        })
        self.assertEqual((r["estado"], r["valor"], r["cobertura"]), ("sem_evidencia", 0.0, 0.0))


class MediaPorUnidadeTest(Base):
    def ponto(self, nome, total, **mensagens):
        return {
            "nome": nome, "total": total_de(total, ["codigo"]),
            "itens": [item(m, codigo=v) for m, v in mensagens.items()],
        }

    def test_d17_exemplo_da_spec(self):
        # Spec 5.9, item 7: perguntas 0,5; quebra-cabeça 1; coleta 0. D17 = 50%.
        r = self.um("D17", {
            "total": total_de(3, ["codigo"]),
            "unidades": [
                self.ponto("Perguntas", 2, **{"Correto!": False, "Releia a placa da entrada": True}),
                self.ponto("Quebra-cabeça", 2, **{"Agora gire a peça azul": True, "Tente a peça ao lado": True}),
                self.ponto("Coleta", 1, **{"Muito bem!": False}),
            ],
        })
        self.assertAlmostEqual(r["valor"], 0.5)
        self.assertEqual(r["cobertura"], 1.0)
        self.assertEqual((r["observados"], r["existentes"]), (5, 5))
        self.assertEqual(descrever_contagem(r), "média de 3 unidades")
        self.assertEqual([i["valor"] for i in r["itens"]], [0.5, 1.0, 0.0])

    def test_d17_cobertura_conta_mensagens(self):
        r = self.um("D17", {
            "total": total_de(2, ["codigo"]),
            "unidades": [
                self.ponto("Perguntas", 4, **{"Releia a placa": True}),
                {"nome": "Coleta", "total": total_de(1, ["codigo"]), "itens": []},
            ],
        })
        self.assertEqual(r["valor"], 1.0)
        self.assertAlmostEqual(r["cobertura"], 1 / 5)

    def test_d17_ponto_nao_listado_deixa_o_total_desconhecido(self):
        r = self.um("D17", {"total": total_de(3, ["codigo"]), "unidades": [self.ponto("Perguntas", 1, **{"Releia": True})]})
        self.assertTrue(r["total_desconhecido"])
        self.assertEqual(r["cobertura"], 0.0)
        self.assertEqual(descrever_cobertura(r), "0% (1 item visto, total desconhecido)")

    def unidade(self, nome, presentes, lista, condicao=None):
        u = {"nome": nome, "componentes": {c: comp(video=c in presentes) for c in lista}}
        if condicao is not None:
            u["condicao"] = {"fontes": {"video": {"atende": condicao, "provas": [_prova("video")]}}}
        return u

    def test_d19_funcoes_do_jogo_inteiro_sobre_as_decididas(self):
        # Two functions required by some challenge, one that no challenge requires, two undecided.
        r = self.um("D19", {"componentes": {
            "memoria": comp(video=True),
            "atencao_voluntaria": comp(documentacao=True),
            "planejamento": comp(video=False),
            "linguagem": {"fontes": {}},
            "formacao_de_conceitos": {"fontes": {}},
        }})
        self.assertEqual(r["forma"], "componentes")
        self.assertAlmostEqual(r["valor"], 2 / 3)
        self.assertAlmostEqual(r["cobertura"], 3 / 5)

    def test_d40_modalidades_vezes_condicao(self):
        lista = ["texto", "som", "animacao"]
        r = self.um("D40", {
            "total": total_de(3, ["video"]),
            "unidades": [
                self.unidade("Só texto que informa", ["texto"], lista, True),
                self.unidade("Três modalidades que só sinalizam", lista, lista, False),
                {"nome": "Erro não visto"},
            ],
        })
        self.assertAlmostEqual(r["itens"][0]["valor"], 1 / 3)
        self.assertEqual(r["itens"][1]["valor"], 0)
        self.assertFalse(r["itens"][2]["observado"])
        self.assertAlmostEqual(r["valor"], 1 / 6)
        self.assertAlmostEqual(r["cobertura"], 2 / 3)
        textos = itens_que_nao_atendem(r)
        self.assertIn("condição não satisfeita", textos[1])


class PartesTest(Base):
    def test_d03_de_missao_unica_nao_passa_de_um_terco(self):
        # Decisão do autor (2026-12-02): a parte sem unidade vale 0 e fica na média.
        r = self.um("D03", {"partes": {
            "escolha": {"total": total_de(0, ["codigo"]), "unidades": []},
            "passagem": {"total": total_de(0, ["codigo"]), "unidades": []},
            "ritmo": {"total": total_de(1, ["codigo"]), "unidades": [item("Missão única", codigo=True)]},
        }})
        self.assertEqual(r["estado"], "calculado")
        self.assertAlmostEqual(r["valor"], 1 / 3)
        self.assertEqual(r["cobertura"], 1.0)
        self.assertEqual(r["leitura"], "nao_faz")
        self.assertEqual([p["estado"] for p in r["partes"]], ["denominador_zero", "denominador_zero", "calculado"])
        self.assertEqual(descrever_contagem(r), "média de 3 partes")

    def test_d22_media_de_unidades_e_componentes(self):
        r = self.um("D22", {"partes": {
            "momentos": {"total": total_de(4, ["documentacao"]), "unidades": [item("Fase 1", documentacao=True)]},
            "painel": {"componentes": {"resultado_por_desafio": comp(codigo=True), "dado_de_dificuldade": comp(codigo=False)}},
        }})
        self.assertAlmostEqual(r["valor"], (1.0 + 0.5) / 2)
        self.assertAlmostEqual(r["cobertura"], (0.25 + 1.0) / 2)

    def test_parte_com_denominador_zero_e_parte_sem_evidencia(self):
        vazio = {"total": "desconhecido", "unidades": []}
        zero = {"total": total_de(0, ["codigo"]), "unidades": []}
        r = self.um("D03", {"partes": {"escolha": zero, "passagem": zero, "ritmo": vazio}})
        self.assertEqual(r["estado"], "calculado")
        self.assertEqual(r["valor"], 0.0)
        self.assertAlmostEqual(r["cobertura"], 2 / 3)
        r = self.um("D03", {"partes": {"escolha": zero, "passagem": zero, "ritmo": {"total": total_de(1, ["codigo"]), "unidades": []}}})
        self.assertAlmostEqual(r["cobertura"], 2 / 3)

    def test_partes_sem_nada_observado(self):
        vazio = {"total": "desconhecido", "unidades": []}
        r = self.um("D03", {"partes": {"escolha": vazio, "passagem": vazio, "ritmo": vazio}, "observacao": "nada visto"})
        self.assertEqual((r["estado"], r["valor"], r["cobertura"]), ("sem_evidencia", 0.0, 0.0))

    def test_conflito_de_parte_traz_o_nome_da_parte(self):
        av = self.av()
        av["indicadores"]["D03"]["partes"]["ritmo"]["unidades"][0]["fontes"]["video"]["atende"] = False
        res = self.calc(av)
        conflito = res["indicadores"]["D03"]["conflitos"][0]
        self.assertEqual(conflito["parte"], "Ritmo sem limite de tempo obrigatório")
        self.assertEqual(conflito["decidido_por"], "codigo")
        self.assertIn(conflito, res["conflitos"])


class TempoTest(Base):
    def trecho(self, nome, **segundos):
        return {"nome": nome, "fontes": {f: {"segundos": s, "provas": [_prova(f)]} for f, s in segundos.items()}}

    def test_com_video_o_total_e_o_tempo_fora_mais_os_trechos(self):
        r = self.um("D10", {"tempo": {
            "fora_dos_trechos": {"segundos": 540, "prova": _prova("video")},
            "total_do_jogo": "desconhecido",
            "trechos": [self.trecho("Abertura", video=60)],
        }})
        self.assertAlmostEqual(r["valor"], 0.9)
        self.assertEqual((r["numerador"], r["denominador"]), (540.0, 600.0))
        self.assertEqual(r["cobertura"], 0.0)
        self.assertTrue(r["total_desconhecido"])
        self.assertEqual(descrever_contagem(r), "00:09:00 de 00:10:00")

    def test_desempate_de_duracao_codigo_documentacao_video(self):
        r = self.um("D10", {"tempo": {
            "fora_dos_trechos": {"segundos": 500, "prova": _prova("video")},
            "total_do_jogo": "desconhecido",
            "trechos": [
                self.trecho("Abertura", video=95, codigo=100, documentacao=120),
                self.trecho("Final", video=40, documentacao=50),
            ],
        }})
        self.assertEqual([i["segundos"] for i in r["itens"]], [100, 50])
        self.assertEqual([i["fonte"] for i in r["itens"]], ["codigo", "documentacao"])
        self.assertAlmostEqual(r["valor"], 500 / 650)
        self.assertEqual([c["decidido_por"] for c in r["conflitos"]], ["desempate_de_duracao"] * 2)

    def test_trecho_de_comprimento_nao_determinado_fica_fora(self):
        r = self.um("D10", {"tempo": {
            "fora_dos_trechos": {"segundos": 100, "prova": _prova("video")},
            "total_do_jogo": "desconhecido",
            "trechos": [{"nome": "Cena pulada"}],
        }})
        self.assertEqual(r["valor"], 1.0)
        self.assertFalse(r["itens"][0]["observado"])

    def test_sem_video_vale_a_duracao_declarada(self):
        r = self.um("D10", {"tempo": {
            "declarado": {"segundos": 1200, "prova": _prova("documentacao")},
            "total_do_jogo": {"segundos": 3600, "fonte": "documentacao", "prova": _prova("documentacao")},
            "trechos": [self.trecho("Abertura", documentacao=300)],
        }}, fontes=("documentacao",))
        self.assertAlmostEqual(r["valor"], 0.75)
        self.assertAlmostEqual(r["cobertura"], 1 / 3)
        self.assertEqual(descrever_cobertura(r), "33% (00:20:00 de 01:00:00)")

    def test_so_com_codigo_nenhum_tempo_e_observado(self):
        r = self.um("D10", {"tempo": {"total_do_jogo": "desconhecido", "trechos": [self.trecho("Abertura", codigo=90)]}},
                    fontes=("codigo",))
        self.assertEqual((r["estado"], r["valor"], r["cobertura"]), ("sem_evidencia", 0.0, 0.0))


class IndiceTest(Base):
    def test_avaliacao_cheia_da_perfil_de_cem_por_cento(self):
        av = self.av()
        av["indicadores"]["D10"]["tempo"]["trechos"] = []
        av["indicadores"]["D10"]["tempo"]["total_do_jogo"] = {"segundos": 540, "fonte": "video", "prova": _prova("video")}
        res = self.calc(av)
        self.assertEqual(len(res["categorias"]), 12)
        for c in res["categorias"].values():
            self.assertEqual((c["indice"], c["cobertura"], c["leitura"]), (1.0, 1.0, "faz"))
        self.assertEqual(res["o_que_mudar"], [])
        self.assertEqual(res["para_avaliar"], [])

    def test_indice_e_media_aritmetica_com_zero_imputado(self):
        av = self.av()
        av["indicadores"]["D26"] = {"total": "desconhecido", "unidades": [], "observacao": "sem ranking nas fontes"}
        res = self.calc(av)
        soc = res["categorias"]["socializacao"]
        self.assertEqual(soc["indicadores"], ["D26", "D27"])
        self.assertEqual((soc["indice"], soc["cobertura"]), (0.5, 0.5))

    def test_indicador_fora_do_contexto_nao_entra_no_indice(self):
        res = self.calc(self.av(sala=False))
        med = res["categorias"]["mediacao"]
        self.assertIn("D22", med["indicadores"])
        self.assertEqual(med["calculados"], len(med["indicadores"]) - 1)
        self.assertEqual(med["indice"], 1.0)
        self.assertEqual(res["fora_do_contexto"], ["D22"])
        r = res["indicadores"]["D22"]
        self.assertEqual((r["estado"], r["valor"], r["cobertura"]), ("fora_do_contexto", None, None))

    def test_d20_e_d21_contam_como_os_demais(self):
        av = self.av()
        for iid in ("D20", "D21"):
            av["indicadores"][iid]["unidades"] = [item("Fase 1", codigo=False), item("Fase 2", codigo=False)]
        res = self.calc(av)
        self.assertEqual(res["indicadores"]["D20"]["valor"], 0.0)
        self.assertLess(res["categorias"]["mediacao"]["indice"], 1.0)


class AvisoDeConsistenciaTest(Base):
    def test_dependente_positivo_com_o_grupo_inteiro_em_zero(self):
        av = self.av()
        for iid in ("D06", "D07"):
            chaves = list(av["indicadores"][iid]["componentes"])
            av["indicadores"][iid] = {"componentes": {c: comp(codigo=False) for c in chaves}}
        res = self.calc(av)
        avisos = {a["id"]: a["grupo"] for a in res["avisos"]}
        self.assertEqual(avisos, {"D13": ["D06", "D07"], "D15": ["D06", "D07"], "D16": ["D06", "D07"], "D35": ["D07"]})
        self.assertEqual(res["indicadores"]["D13"]["valor"], 1.0)

    def test_um_do_grupo_acima_de_zero_basta(self):
        av = self.av()
        chaves = list(av["indicadores"]["D06"]["componentes"])
        av["indicadores"]["D06"] = {"componentes": {c: comp(codigo=False) for c in chaves}}
        self.assertEqual(self.calc(av)["avisos"], [])


class OQueMudarTest(Base):
    def test_ordem_comeca_por_valor_baixo_e_cobertura_alta(self):
        av = self.av()
        ind = av["indicadores"]
        ind["D04"] = {"total": total_de(2, ["codigo"]), "unidades": [item("a", codigo=False), item("b", codigo=False)]}
        ind["D05"] = {"total": "desconhecido", "unidades": [item("a", codigo=False)]}
        ind["D29"] = {"total": total_de(2, ["codigo"]), "unidades": [item("a", codigo=True), item("b", codigo=False)]}
        ind["D32"] = {"total": "desconhecido", "unidades": [item("a", codigo=True), item("b", codigo=True), item("c", codigo=False)]}
        ind["D36"] = {"total": "desconhecido", "unidades": [], "observacao": "nada visto"}
        res = self.calc(av)
        ordem = [m["id"] for m in res["o_que_mudar"] if m["id"] != "D10"]
        self.assertEqual(ordem, ["D04", "D05", "D29", "D32"])
        d04 = res["o_que_mudar"][0]
        self.assertEqual(d04["nao_atendem"], ["a", "b"])
        self.assertEqual([v for v, _ in d04["vias"]], ["codigo"])
        self.assertNotIn("D36", [m["id"] for m in res["o_que_mudar"]])

    def test_vias_seguem_a_evidencia_disponivel(self):
        rec = {"documentacao": "doc", "design": "des", "codigo": "cod"}
        self.assertEqual([v for v, _ in vias_para(["codigo", "video"], rec)], ["codigo"])
        self.assertEqual([v for v, _ in vias_para(["documentacao"], rec)], ["documentacao", "design"])
        self.assertEqual([v for v, _ in vias_para(["video"], rec)], ["design", "codigo"])
        self.assertEqual([v for v, _ in vias_para(["documentacao", "video"], rec)], ["documentacao", "design", "codigo"])
        self.assertEqual([v for v, _ in vias_para(["codigo"], {"documentacao": "doc", "design": None, "codigo": None})], ["documentacao"])


class ParaAvaliarTest(Base):
    def bloco(self, res, iid):
        return next(p for p in res["para_avaliar"] if p["id"] == iid)

    def test_cobertura_zero_traz_a_fonte_que_falta_com_o_procedimento(self):
        av = self.av(("video",))
        res = self.calc(av)
        p = self.bloco(res, "D15")
        self.assertEqual(p["blocos"][0]["caso"], "cobertura_zero")
        faltam = {f["fonte"]: f["procedimento"] for f in p["fontes_que_faltam"]}
        ev = self.por_id["D15"]["indicador"]["evidencia"]
        self.assertEqual(faltam, {f: ev[f]["procedimento"] for f in ("codigo", "documentacao") if ev[f]})

    def test_cobertura_parcial_lista_os_nao_vistos(self):
        av = self.av()
        av["indicadores"]["D04"] = {
            "total": total_de(5, ["codigo"]), "unidades": [item("Cena 1", codigo=True), {"nome": "Cena 2"}],
        }
        b = self.bloco(self.calc(av), "D04")["blocos"][0]
        self.assertEqual((b["caso"], b["nao_vistos"], b["nao_listados"], b["vistos"]), ("parcial", ["Cena 2"], 3, 1))

    def test_total_desconhecido(self):
        av = self.av()
        av["indicadores"]["D04"]["total"] = "desconhecido"
        b = self.bloco(self.calc(av), "D04")["blocos"][0]
        self.assertEqual((b["caso"], b["vistos"], b["contado"]), ("total_desconhecido", 2, "unidades"))

    def test_denominador_zero_nao_entra_e_vai_para_o_que_mudar(self):
        av = self.av()
        av["indicadores"]["D02"] = {"total": total_de(0, ["documentacao"]), "unidades": []}
        res = self.calc(av)
        self.assertNotIn("D02", [p["id"] for p in res["para_avaliar"]])
        mudar = next(m for m in res["o_que_mudar"] if m["id"] == "D02")
        motivo = self.por_id["D02"]["indicador"]["denominador_zero"]
        self.assertEqual(mudar["nao_atendem"], [f"Denominador zero. {motivo}"])
        self.assertTrue(mudar["vias"])

    def test_indicador_de_partes_traz_um_bloco_por_parte_incompleta(self):
        av = self.av()
        av["indicadores"]["D03"]["partes"]["escolha"] = {"total": total_de(0, ["codigo"]), "unidades": []}
        av["indicadores"]["D03"]["partes"]["passagem"]["total"] = "desconhecido"
        res = self.calc(av)
        blocos = self.bloco(res, "D03")["blocos"]
        self.assertEqual([(b["parte"], b["caso"]) for b in blocos], [("Passagem por ação do jogador", "total_desconhecido")])
        mudar = next(m for m in res["o_que_mudar"] if m["id"] == "D03")
        motivo = self.por_id["D03"]["indicador"]["partes"][0]["denominador_zero"]
        self.assertEqual(mudar["nao_atendem"], [f"Escolha do que jogar: Denominador zero. {motivo}"])

    def test_fora_do_contexto_nao_entra(self):
        res = self.calc(self.av(sala=False))
        self.assertNotIn("D22", [p["id"] for p in res["para_avaliar"]])


class CalcularIndicadorTest(Base):
    def test_resultado_tem_as_chaves_que_os_relatorios_leem(self):
        d = self.por_id["D01"]
        fontes = fontes_do_item(d["indicador"], ["video"])
        r = calcular_indicador(d, {"total": "desconhecido", "unidades": [{"nome": "Missão 1", "fontes": fontes}]})
        for chave in (
            "id", "nome", "categoria", "calculo", "forma", "estado", "valor", "cobertura", "numerador", "denominador",
            "observados", "existentes", "total_desconhecido", "leitura", "itens", "partes", "conflitos", "observacao",
        ):
            self.assertIn(chave, r)


if __name__ == "__main__":
    unittest.main()
