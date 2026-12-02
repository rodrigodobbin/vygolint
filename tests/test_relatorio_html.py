import json
import re
import unittest

from helpers import _prova, avaliacao_de_indicadores, catalogo_de_indicadores
from vygolint_catalog.avaliacao import validate_avaliacao
from vygolint_catalog.calculo import calcular
from vygolint_catalog.relatorio_html import _MARKER, _TEMPLATE, LEITURAS, build_data, render_relatorio_html
from vygolint_catalog.render_indicadores import CLAUSULA

_BLOB = re.compile(r"const DATA = (.*?);\nconst FN", re.S)
_SAIRAM = ("nível", "nivel", "bloqueio", "nao_avaliado", "conformidade", "parciais")


def _provas(fonte):
    return [_prova(fonte, "caso")]


def _com_casos():
    """Evaluation with one indicator in each situation the report must show."""
    av = avaliacao_de_indicadores(("codigo", "documentacao", "video"), sala=False)
    ind = av["indicadores"]
    # D01: 10 units exist, 3 listed, 2 observed, 1 meets; video and documentation disagree about one.
    ind["D01"] = {
        "total": {"valor": 10, "fonte": "documentacao", "prova": _prova("documentacao", "total")},
        "unidades": [
            {"nome": "Missão 1", "fontes": {"video": {"atende": True, "provas": _provas("video")}}},
            {
                "nome": "Missão 2",
                "fontes": {
                    "video": {"atende": True, "provas": _provas("video")},
                    "documentacao": {"atende": False, "provas": _provas("documentacao")},
                },
                "justificativa_conflito": "O GDD descreve a versão antiga da missão.",
                "resultado_adotado": False,
            },
            {"nome": "Missão 3", "fontes": {}, "observacao": "a gravação termina antes da missão 3"},
        ],
    }
    # D02: the documentation shows there is no unit to count.
    ind["D02"] = {"total": {"valor": 0, "fonte": "documentacao", "prova": _prova("documentacao", "total")}, "unidades": []}
    # D04: units observed, total unknown.
    ind["D04"]["total"] = "desconhecido"
    # D05: nothing observed.
    ind["D05"] = {"total": "desconhecido", "unidades": [], "observacao": "nenhuma fonte mostrou </script> cenário jogável"}
    # D06 and D07 at 0 while D13 stays above 0: consistency warning.
    for iid in ("D06", "D07"):
        for comp in ind[iid]["componentes"].values():
            comp["fontes"] = {"codigo": {"presente": False, "provas": _provas("codigo")}}
    # D12: code against video; D10: two sources disagree about the length of a stretch.
    ind["D12"]["unidades"][0]["fontes"]["video"]["atende"] = False
    ind["D10"]["tempo"]["trechos"][0]["fontes"]["codigo"]["segundos"] = 90
    return av


class RelatorioHtmlTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cat = catalogo_de_indicadores()

    def dados(self, av):
        self.assertEqual(validate_avaliacao(av, self.cat), [])
        res = calcular(av, self.cat)
        return res, build_data(res, av, self.cat), render_relatorio_html(res, av, self.cat)

    def test_marcador_some_e_json_e_parseavel(self):
        _, dados, html = self.dados(avaliacao_de_indicadores())
        self.assertNotIn(_MARKER, html)
        blob = _BLOB.search(html).group(1)
        self.assertEqual(json.loads(blob.replace("<\\/", "</")), json.loads(json.dumps(dados)))

    def test_dados_trazem_clausula_perfil_e_os_40_indicadores(self):
        _, dados, html = self.dados(avaliacao_de_indicadores())
        self.assertEqual(dados["clausula"], CLAUSULA)
        self.assertIn(CLAUSULA, html)
        self.assertEqual(len(dados["categorias"]), 12)
        for c in dados["categorias"]:
            self.assertIsInstance(c["indice"], float)
            self.assertIsInstance(c["cobertura"], float)
            self.assertRegex(c["indice_pct"], r"^\d+%$")
            self.assertRegex(c["cobertura_pct"], r"^\d+%$")
            self.assertIn(c["leitura"], LEITURAS)
        self.assertEqual([i["id"] for i in dados["indicadores"]], [d["id"] for d in self.cat["diretrizes"]])
        self.assertEqual(sum(len(c["indicadores"]) for c in dados["categorias"]), 40)
        self.assertNotIn("indice_geral", dados)
        for i in dados["indicadores"]:
            self.assertRegex(i["valor_pct"], r"^\d+%$")
            self.assertTrue(i["contagem"] and i["cobertura_texto"] and i["calculo"] and i["provas"])

    def test_indicador_de_partes_mostra_cada_parte(self):
        _, dados, _ = self.dados(avaliacao_de_indicadores())
        por_id = {i["id"]: i for i in dados["indicadores"]}
        self.assertEqual([p["chave"] for p in por_id["D03"]["partes"]], ["escolha", "passagem", "ritmo"])
        for p in por_id["D03"]["partes"]:
            self.assertTrue(p["nome"] and p["valor_pct"] and p["contagem"] and p["cobertura_texto"] and p["calculo"])
        self.assertEqual(por_id["D01"]["partes"], [])
        self.assertEqual([b["parte"] for b in por_id["D03"]["provas"]], [p["nome"] for p in por_id["D03"]["partes"]])

    def test_pagina_nao_traz_o_modelo_de_graus(self):
        template = _TEMPLATE.read_text(encoding="utf-8").lower()
        _, dados, html = self.dados(_com_casos())
        fora_do_json = _BLOB.sub("const DATA = null;\nconst FN", html).lower()
        for palavra in _SAIRAM:
            self.assertNotIn(palavra, template)
            self.assertNotIn(palavra, fora_do_json)
        for chave in ("nivel", "bloqueios", "parciais", "cobertura_nivel", "criterios", "destravas"):
            self.assertNotIn(chave, dados)
        self.assertNotIn("grau", json.dumps(dados["indicadores"][0]["provas"]))

    def test_pagina_nao_depende_de_rede(self):
        template = _TEMPLATE.read_text(encoding="utf-8")
        self.assertNotIn("<link", template)
        self.assertNotIn("src=", template)
        self.assertNotIn("@import", template)
        self.assertNotIn("fetch(", template)

    def test_radar_tem_duas_series_que_nao_dependem_so_de_cor(self):
        template = _TEMPLATE.read_text(encoding="utf-8")
        self.assertIn('class="s-ind"', template)
        self.assertIn('class="s-cob"', template)
        self.assertRegex(template, r"\.s-cob\{[^}]*stroke-dasharray")
        self.assertIn('<circle class="m-ind"', template)
        self.assertIn('<rect class="m-cob"', template)

    def test_fora_do_contexto(self):
        _, dados, _ = self.dados(_com_casos())
        d22 = next(i for i in dados["indicadores"] if i["id"] == "D22")
        self.assertEqual(d22["estado"], "fora_do_contexto")
        self.assertIsNone(d22["valor"])
        self.assertEqual(d22["provas"], [])
        self.assertEqual(
            dados["fora_do_contexto"],
            [{"id": "D22", "razao": "o jogo não é aplicado em sala de aula", "aplicabilidade": d22["aplicabilidade"]}],
        )
        mediacao = next(c for c in dados["categorias"] if c["chave"] == "mediacao")
        self.assertIn("D22", mediacao["indicadores"])
        self.assertEqual(mediacao["calculados"], len(mediacao["indicadores"]) - 1)
        self.assertNotIn("D22", [p["id"] for p in dados["para_avaliar"]])

    def test_sem_evidencia(self):
        _, dados, _ = self.dados(_com_casos())
        d05 = next(i for i in dados["indicadores"] if i["id"] == "D05")
        self.assertEqual((d05["estado"], d05["valor_pct"], d05["cobertura_pct"]), ("sem_evidencia", "0%", "0%"))
        self.assertIn("</script>", d05["observacao"])
        bloco = next(p for p in dados["para_avaliar"] if p["id"] == "D05")
        self.assertEqual([b["caso"] for b in bloco["blocos"]], ["cobertura_zero"])
        self.assertNotIn("D05", [m["id"] for m in dados["o_que_mudar"]])

    def test_denominador_zero_traz_o_motivo_do_catalogo(self):
        _, dados, _ = self.dados(_com_casos())
        motivo = next(d for d in self.cat["diretrizes"] if d["id"] == "D02")["indicador"]["denominador_zero"]
        d02 = next(i for i in dados["indicadores"] if i["id"] == "D02")
        self.assertEqual((d02["estado"], d02["valor_pct"], d02["motivo"]), ("denominador_zero", "0%", motivo))
        self.assertEqual((d02["cobertura_pct"], d02["leitura"]), ("100%", "nao_faz"))
        self.assertNotIn("D02", [p["id"] for p in dados["para_avaliar"]])
        mudar = next(m for m in dados["o_que_mudar"] if m["id"] == "D02")
        self.assertEqual(mudar["nao_atendem"], [f"Denominador zero. {motivo}"])
        self.assertTrue(mudar["vias"])

    def test_total_desconhecido(self):
        _, dados, _ = self.dados(_com_casos())
        d04 = next(i for i in dados["indicadores"] if i["id"] == "D04")
        self.assertTrue(d04["total_desconhecido"])
        self.assertEqual(d04["valor_pct"], "100%")
        self.assertIn("total desconhecido", d04["cobertura_texto"])
        bloco = next(p for p in dados["para_avaliar"] if p["id"] == "D04")["blocos"][0]
        self.assertEqual(bloco["caso"], "total_desconhecido")
        self.assertEqual(bloco["cobertura_texto"], d04["cobertura_texto"])
        self.assertEqual(d04["provas"][0]["total"], {"texto": "desconhecido", "fonte": None, "prova": None})

    def test_cobertura_parcial_lista_o_que_nao_foi_visto(self):
        _, dados, _ = self.dados(_com_casos())
        d01 = next(i for i in dados["indicadores"] if i["id"] == "D01")
        self.assertEqual((d01["valor_pct"], d01["contagem"], d01["cobertura_texto"]), ("50%", "1 de 2", "20% (2 de 10)"))
        bloco = next(p for p in dados["para_avaliar"] if p["id"] == "D01")["blocos"][0]
        self.assertEqual((bloco["caso"], bloco["nao_vistos"], bloco["nao_listados"]), ("parcial", ["Missão 3"], 7))
        total = d01["provas"][0]["total"]
        self.assertEqual((total["texto"], total["fonte"]), ("10", "documentacao"))
        self.assertEqual(d01["provas"][0]["itens"][2]["fontes"], [])

    def test_para_avaliar_traz_o_procedimento_do_catalogo(self):
        av = avaliacao_de_indicadores(("video",))
        _, dados, html = self.dados(av)
        por_id = {d["id"]: d["indicador"] for d in self.cat["diretrizes"]}
        self.assertTrue(dados["para_avaliar"])
        com_fonte = [p for p in dados["para_avaliar"] if p["fontes_que_faltam"]]
        self.assertTrue(com_fonte)
        for p in com_fonte:
            for f in p["fontes_que_faltam"]:
                self.assertNotIn(f["fonte"], av["contexto"]["fontes"])
                self.assertEqual(f["procedimento"], por_id[p["id"]]["evidencia"][f["fonte"]]["procedimento"])
        self.assertIn("já foram usadas e não mostraram o que falta", html)

    def test_o_que_mudar_traz_vias_do_catalogo_e_itens(self):
        _, dados, _ = self.dados(_com_casos())
        por_id = {d["id"]: d["indicador"] for d in self.cat["diretrizes"]}
        d06 = next(m for m in dados["o_que_mudar"] if m["id"] == "D06")
        # Valor 0% com cobertura alta vem primeiro: D02 (denominador zero) e D06, por id.
        self.assertEqual([m["id"] for m in dados["o_que_mudar"][:2]], ["D02", "D06"])
        self.assertEqual(len(d06["nao_atendem"]), 2)
        self.assertEqual(d06["vias"], [{"via": "codigo", "texto": por_id["D06"]["recomendacao"]["codigo"]}])
        indicador = next(i for i in dados["indicadores"] if i["id"] == "D06")
        self.assertEqual(indicador["nao_atendem"], d06["nao_atendem"])

    def test_conflitos_dizem_fontes_adotado_e_quem_decidiu(self):
        _, dados, _ = self.dados(_com_casos())
        por = {c["indicador"]: c for c in dados["conflitos"]}
        self.assertEqual(sorted(por), ["D01", "D10", "D12"])
        d01 = por["D01"]
        self.assertEqual(d01["item"], "Missão 2")
        self.assertEqual(
            d01["fontes"],
            [{"fonte": "documentacao", "resultado": "não atende"}, {"fonte": "video", "resultado": "atende"}],
        )
        self.assertEqual((d01["adotado"], d01["decidido_por"]), ("não atende", "justificativa"))
        self.assertEqual(d01["justificativa"], "O GDD descreve a versão antiga da missão.")
        self.assertEqual((por["D12"]["adotado"], por["D12"]["decidido_por"], por["D12"]["justificativa"]), ("atende", "codigo", None))
        d10 = por["D10"]
        self.assertEqual((d10["adotado"], d10["decidido_por"]), ("00:01:30", "desempate_de_duracao"))
        self.assertIn({"fonte": "video", "resultado": "00:01:00"}, d10["fontes"])
        no = next(i for i in dados["indicadores"] if i["id"] == "D01")["provas"][0]["itens"][1]
        self.assertEqual((no["resultado_adotado"], no["justificativa_conflito"]), ("não atende", d01["justificativa"]))

    def test_conflito_de_componente_fala_em_presente_e_ausente(self):
        av = avaliacao_de_indicadores(("codigo", "documentacao", "video"))
        comp = av["indicadores"]["D06"]["componentes"]["canal"]
        comp["fontes"]["codigo"]["presente"] = False
        _, dados, _ = self.dados(av)
        (c,) = dados["conflitos"]
        self.assertEqual((c["indicador"], c["adotado"], c["decidido_por"]), ("D06", "ausente", "codigo"))
        self.assertIn({"fonte": "video", "resultado": "presente"}, c["fontes"])

    def test_avisos_de_consistencia(self):
        _, dados, _ = self.dados(_com_casos())
        self.assertIn({"id": "D13", "valor_pct": "100%", "grupo": ["D06", "D07"]}, dados["avisos"])

    def test_provas_seguem_a_forma_do_indicador(self):
        _, dados, _ = self.dados(avaliacao_de_indicadores())
        por_id = {i["id"]: i for i in dados["indicadores"]}
        d06 = por_id["D06"]["provas"][0]
        self.assertEqual([n["rotulo"] for n in d06["itens"]], ["canal", "conteudo_livre"])
        self.assertEqual(d06["itens"][0]["fontes"][0]["resultado"], "presente")
        self.assertTrue(d06["itens"][0]["texto"])
        d17 = por_id["D17"]["provas"][0]["itens"][0]
        self.assertEqual(d17["total"]["texto"], "1")
        self.assertEqual(d17["filhos"][0]["fontes"][0]["resultado"], "atende")
        d40 = por_id["D40"]["provas"][0]["itens"][0]
        self.assertEqual([n["rotulo"] for n in d40["filhos"]], ["texto", "som", "animacao", "condição"])
        d10 = por_id["D10"]["provas"][0]
        self.assertEqual(d10["bases"][0]["fonte"], "video")
        self.assertEqual(d10["bases"][0]["texto"], "00:09:00")
        self.assertEqual(d10["itens"][0]["fontes"][0]["resultado"], "00:01:00")
        self.assertEqual(d10["rotulo_total"], "Tempo total do jogo")
        for i in dados["indicadores"]:
            for bloco in i["provas"]:
                for no in bloco["itens"]:
                    for f in no["fontes"] + [f for filho in no["filhos"] for f in filho["fontes"]]:
                        self.assertTrue(f["provas"], i["id"])

    def test_texto_com_fecha_script_nao_quebra_a_pagina(self):
        av = _com_casos()
        av["jogo"] = "Jogo </script><script>alert(1)</script><!-- fim"
        _, dados, html = self.dados(av)
        self.assertEqual(html.count("</script>"), 1)
        self.assertEqual(html.count("<!--"), _TEMPLATE.read_text(encoding="utf-8").count("<!--"))
        blob = _BLOB.search(html).group(1)
        self.assertEqual(json.loads(blob)["jogo"], av["jogo"])
        self.assertIn("</script>", next(i for i in dados["indicadores"] if i["id"] == "D05")["observacao"])

    def test_template_sem_marcador_e_recusado(self):
        import vygolint_catalog.relatorio_html as rh

        original = rh._MARKER
        rh._MARKER = "/*__NAO_EXISTE__*/"
        try:
            av = avaliacao_de_indicadores()
            with self.assertRaises(RuntimeError):
                render_relatorio_html(calcular(av, self.cat), av, self.cat)
        finally:
            rh._MARKER = original

    def test_marks_items_seen_with_unknown_total_and_the_zero_denominator_sentence(self):
        res, dados, html = self.dados(_com_casos())
        interacao = next(c for c in dados["categorias"] if c["chave"] == "interacao")
        self.assertIn("D04", interacao["vistos_sem_total"])
        self.assertNotIn("D05", interacao["vistos_sem_total"])
        d02 = next(m for m in dados["o_que_mudar"] if m["id"] == "D02")
        self.assertIn("só se aplica depois que o jogo tiver ao menos uma", d02["denominador_zero"])
        self.assertTrue(all(m["denominador_zero"] is None for m in dados["o_que_mudar"] if m["id"] != "D02"))
        no = next(i for i in dados["indicadores"] if i["id"] == "D01")["provas"][0]["itens"][2]
        self.assertEqual(no["observacao"], "a gravação termina antes da missão 3")
        for trecho in ("Itens vistos, total desconhecido", "legenda-sem-total", "m.denominador_zero", "Observação do avaliador: "):
            self.assertIn(trecho, html)


if __name__ == "__main__":
    unittest.main()
