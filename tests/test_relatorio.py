import contextlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path

import yaml

from helpers import REPO, avaliacao_de_indicadores, catalogo_de_indicadores, total_de
from vygolint_catalog.avaliacao import indicadores_por_id, validate_avaliacao
from vygolint_catalog.calculo import calcular
from vygolint_catalog.relatorio import (
    build_relatorio,
    descrever_conflito,
    linhas_do_caso,
    render_relatorio,
    render_resultado,
    resumo_do_perfil,
    rotulo_leitura,
)
from vygolint_catalog.render_indicadores import CLAUSULA

_spec = importlib.util.spec_from_file_location("vygolint_report", REPO / "scripts" / "vygolint_report.py")
vygolint_report = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vygolint_report)


def _avaliacao_com_casos():
    """Documentation and video, no classroom: conflict, unknown total, zero denominator, unseen unit, no evidence."""
    av = avaliacao_de_indicadores(("documentacao", "video"), sala=False)
    ind = av["indicadores"]
    ind["D01"]["total"]["valor"] = 10
    ind["D01"]["unidades"][1]["fontes"]["video"]["atende"] = False
    ind["D01"]["unidades"][1]["justificativa_conflito"] = "GDD descreve versão anterior da missão"
    ind["D01"]["unidades"][1]["resultado_adotado"] = False
    ind["D01"]["unidades"].append({
        "nome": "Missão 3", "fontes": {}, "observacao": "a gravação termina antes da missão 3, e o GDD não a descreve",
    })
    ind["D13"]["total"] = "desconhecido"
    ind["D02"] = {"total": total_de(0, ["documentacao"]), "unidades": []}
    ind["D26"] = {"total": "desconhecido", "unidades": [], "observacao": "o vídeo não mostra ranking"}
    return av


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cat = catalogo_de_indicadores()
        cls.por_id = indicadores_por_id(cls.cat)
        cls.av = _avaliacao_com_casos()
        assert validate_avaliacao(cls.av, cls.cat) == []
        cls.res = calcular(cls.av, cls.cat)
        cls.md = render_relatorio(cls.res, cls.av, cls.cat)

    def secao(self, numero):
        inicio = self.md.index(f"\n## {numero}. ")
        fim = self.md.find("\n## ", inicio + 1)
        return self.md[inicio: fim if fim != -1 else len(self.md)]


class RelatorioTest(Base):
    def test_secoes_na_ordem_das_regras(self):
        titulos = [linha for linha in self.md.splitlines() if linha.startswith("## ")]
        self.assertEqual(titulos, [
            "## 1. Cláusula",
            "## 2. Perfil",
            "## 3. Indicadores por categoria",
            "## 4. O que mudar",
            "## 5. Para avaliar",
            "## 6. Fontes em conflito",
            "## 7. Avisos de consistência e indicadores fora do contexto",
            "## 8. Provas por indicador",
        ])

    def test_clausula_e_cabecalho(self):
        self.assertIn(f"> {CLAUSULA}", self.md)
        self.assertIn("- Fontes de evidência: documentação, vídeo", self.md)
        self.assertIn("- Aplicado em sala de aula: não", self.md)

    def test_nao_tem_vocabulario_do_modelo_de_niveis(self):
        baixo = self.md.lower()
        for termo in ("nível alcançado", "bloqueio", "não avaliado", "conformidade", "parcial |", "critério"):
            self.assertNotIn(termo, baixo)

    def test_perfil_traz_as_12_categorias_com_indice_e_cobertura(self):
        perfil = self.secao(2)
        linhas = [l for l in perfil.splitlines() if l.startswith("| ") and not l.startswith("| Categoria")]
        self.assertEqual(len(linhas), 12)
        soc = self.res["categorias"]["socializacao"]
        self.assertEqual((soc["indice"], soc["cobertura"]), (0.5, 0.5))
        self.assertIn("| Socialização | 50% | 50% | 2 | — | o jogo faz |", perfil)
        self.assertIn("Não há índice geral", perfil)

    def test_perfil_marca_itens_vistos_com_total_desconhecido(self):
        perfil = self.secao(2)
        self.assertIn("| Categoria | Índice | Cobertura | Indicadores | Itens vistos, total desconhecido | Leitura |", perfil)
        # D10: time seen and total time of the game unknown; D13: units seen and total unknown
        self.assertEqual(self.res["categorias"]["interacao"]["vistos_sem_total"], ["D10", "D13"])
        linha = next(l for l in perfil.splitlines() if l.startswith("| Interação |"))
        self.assertIn("| D10, D13 |", linha)
        self.assertIn("isso não quer dizer que nada foi visto", perfil)
        # D26 has an unknown total and nothing seen: it is not marked
        self.assertEqual(self.res["categorias"]["socializacao"]["vistos_sem_total"], [])
        self.assertEqual(self.res["indicadores"]["D13"]["cobertura"], 0.0)

    def test_perfil_sem_marca_nao_traz_a_nota(self):
        av = avaliacao_de_indicadores()
        tempo = av["indicadores"]["D10"]["tempo"]
        tempo["total_do_jogo"] = {"segundos": 600, "fonte": "video", "prova": tempo["fora_dos_trechos"]["prova"]}
        res = calcular(av, self.cat)
        self.assertTrue(all(not c["vistos_sem_total"] for c in res["categorias"].values()))
        md = render_relatorio(res, av, self.cat)
        self.assertNotIn("isso não quer dizer que nada foi visto", md)

    def test_denominador_zero_traz_a_frase_antes_da_recomendacao(self):
        s = self.secao(4)
        bloco = s[s.index("#### D02"):]
        bloco = bloco[: bloco.index("\n#### ", 1)] if "\n#### " in bloco[1:] else bloco
        self.assertIn("- Denominador zero: O jogo não tem nenhuma unidade do que este indicador conta.", bloco)
        self.assertIn("só se aplica depois que o jogo tiver ao menos uma", bloco)
        self.assertLess(bloco.index("- Denominador zero: O jogo"), bloco.index("- Documentação:"))
        outro = s[s.index("#### D01"):]
        outro = outro[: outro.index("\n#### ", 1)] if "\n#### " in outro[1:] else outro
        self.assertNotIn("- Denominador zero:", outro)

    def test_observacao_do_item_aparece_nas_provas(self):
        s = self.secao(8)
        self.assertIn(
            "- Missão 3: não observada\n  - Observação do avaliador: a gravação termina antes da missão 3, e o GDD não a descreve", s
        )

    def test_indicador_traz_percentual_contagem_cobertura_e_leitura(self):
        s = self.secao(3)
        self.assertIn("| D01 | Resolução de problemas | 50% | 1 de 2 | 20% (2 de 10) | faz no que vimos: confirmar com mais fontes |", s)
        self.assertIn("| D02 | Transposição de conceitos | 0% | denominador zero | 100% (nenhuma unidade existe) "
            "| denominador zero: o jogo não faz: é o que mudar |", s)
        self.assertIn("| 0% | nenhum item observado | 0% (total desconhecido) | sem evidência |", s)
        self.assertIn("| D22 | Professor como mediador | — | — | — | fora do contexto |", s)
        self.assertIn("|  | ↳ Escolha do que jogar | 100% | 2 de 2 | 100% (2 de 2) | o jogo faz |", s)
        motivo = self.por_id["D02"]["indicador"]["denominador_zero"]
        self.assertIn(f"- D02: denominador zero. {motivo}.", s)

    def test_o_que_mudar_traz_recomendacao_do_catalogo_e_itens(self):
        s = self.secao(4)
        self.assertIn("#### D01 — Resolução de problemas — 50% (1 de 2), cobertura 20% (2 de 10)", s)
        self.assertIn("- Não atendem:\n  - Unidade 2", s)
        rec = self.por_id["D01"]["indicador"]["recomendacao"]
        self.assertIn(f"- Documentação: {rec['documentacao']}", s)
        self.assertIn(f"- Design: {rec['design']}", s)
        self.assertNotIn("#### D26", s)
        motivo = self.por_id["D02"]["indicador"]["denominador_zero"]
        self.assertIn("#### D02 — Transposição de conceitos — 0% (denominador zero), cobertura 100% (nenhuma unidade existe)", s)
        self.assertIn(f"- Não atendem:\n  - Denominador zero. {motivo}", s)
        self.assertLess(s.index("#### D02"), s.index("#### D01"))

    def test_para_avaliar_cobre_os_tres_casos(self):
        s = self.secao(5)
        self.assertIn("- Não vistos: Missão 3.", s)
        self.assertIn("- Existentes e não listados na avaliação: 7.", s)
        self.assertIn("2 unidades com resultado, total desconhecido: entregar código ou documentação", s)
        self.assertNotIn("#### D02", s)
        self.assertIn("- Nenhum item observado: o valor 0% vem da falta de evidência, e não do jogo.", s)
        self.assertIn("- Observação do avaliador: o vídeo não mostra ranking", s)
        proc = self.por_id["D26"]["indicador"]["evidencia"]["codigo"]["procedimento"]
        self.assertIn(f"- Fonte que falta: código. O que ela precisa mostrar: {proc}", s)

    def test_fontes_em_conflito(self):
        s = self.secao(6)
        self.assertIn(
            "- D01, Unidade 2: documentação: atende; vídeo: não atende. Adotado: não atende (justificativa do avaliador). "
            "Justificativa: GDD descreve versão anterior da missão",
            s,
        )

    def test_fora_do_contexto_com_a_razao(self):
        self.assertIn("- D22 — Professor como mediador: fora do contexto", self.secao(7))
        self.assertIn("Razão: o jogo não é aplicado em sala de aula", self.secao(7))

    def test_provas_por_indicador(self):
        s = self.secao(8)
        self.assertEqual(s.count("\n### D"), 40)
        self.assertIn("- Total: 10 (documentação): docs/gdd.md p. 1", s)
        self.assertIn("- Unidade 2: não atende", s)
        self.assertIn('  - Conflito entre vídeo e documentação: adotado "não atende". GDD descreve', s)
        self.assertIn("- Missão 3: não observada", s)
        self.assertIn("- Tempo gravado fora dos trechos passivos: 540 s (vídeo):", s)
        self.assertIn("- Trecho passivo Cena de abertura: 60 s", s)
        self.assertIn("  - Componente `texto`: presente", s)
        self.assertIn("  - Condição: satisfeita", s)
        self.assertIn("  - Itens existentes: 1 (documentação):", s)

    def test_avaliacao_sem_pendencias_diz_isso(self):
        av = avaliacao_de_indicadores()
        av["indicadores"]["D10"]["tempo"]["trechos"] = []
        av["indicadores"]["D10"]["tempo"]["total_do_jogo"] = {
            "segundos": 540, "fonte": "video", "prova": "gameplay/sessao1.mp4 00:00:00-00:09:00 — jogo inteiro",
        }
        md = render_relatorio(calcular(av, self.cat), av, self.cat)
        self.assertIn("Nenhum indicador com evidência ficou abaixo de 100%.", md)
        self.assertIn("Todos os indicadores têm cobertura de 100%.", md)
        self.assertIn("Nenhuma divergência entre as fontes usadas.", md)
        self.assertIn("Nenhum aviso e nenhum indicador fora do contexto.", md)

    def test_aviso_de_consistencia(self):
        av = avaliacao_de_indicadores()
        for iid in ("D06", "D07"):
            for c in av["indicadores"][iid]["componentes"].values():
                c["fontes"] = {"codigo": {"presente": False, "provas": ["src/rede.py:1 — sem rede"]}}
        md = render_relatorio(calcular(av, self.cat), av, self.cat)
        self.assertIn("- Aviso: D13 tem valor 100% e D06 e D07 valem 0%", md)
        self.assertIn("- Aviso: D35 tem valor 100% e D07 vale 0%", md)


class TextosTest(Base):
    def test_rotulo_de_leitura(self):
        ind = self.res["indicadores"]
        self.assertEqual(rotulo_leitura(ind["D22"]), "fora do contexto")
        self.assertEqual(rotulo_leitura(ind["D02"]), "denominador zero: o jogo não faz: é o que mudar")
        self.assertEqual(rotulo_leitura(ind["D26"]), "sem evidência")
        self.assertEqual(rotulo_leitura(ind["D04"]), "o jogo faz")

    def test_conflito_de_duracao(self):
        texto = descrever_conflito({
            "campo": "segundos", "indicador": "D10", "parte": None, "item": "trecho Abertura", "fontes": {"codigo": 100, "video": 95},
            "adotado": 100, "decidido_por": "desempate_de_duracao", "justificativa": None,
        })
        self.assertEqual(
            texto,
            "D10, trecho Abertura: código: 100 s; vídeo: 95 s. Adotado: 100 s (desempate de duração de D10 "
            "(código, depois documentação, depois vídeo)).",
        )

    def test_caso_de_tempo_com_total_desconhecido(self):
        linhas = linhas_do_caso({
            "caso": "total_desconhecido", "parte": None, "contado": "tempo", "vistos": 600, "nao_vistos": [],
            "nao_listados": 0, "motivo": None,
        })
        self.assertEqual(linhas, ["Tempo total do jogo desconhecido: nenhuma fonte usada mostra a duração do jogo inteiro."])

    def test_resumo_do_perfil(self):
        self.assertEqual(
            resumo_do_perfil(self.res),
            "37 indicadores calculados, 1 sem evidência, 1 com denominador zero, 1 fora do contexto",
        )


class ResultadoTest(Base):
    def setUp(self):
        self.doc = yaml.safe_load(render_resultado(self.res, self.av))

    def test_cabecalho_e_modelo(self):
        self.assertEqual(self.doc["jogo"], "Jogo de teste")
        self.assertEqual(self.doc["modelo"], "indicadores")
        self.assertEqual(list(self.doc), [
            "jogo", "data", "avaliador", "modelo", "indicadores", "categorias", "conflitos", "avisos_de_consistencia",
        ])

    def test_indicador_traz_numerador_denominador_valor_e_cobertura(self):
        self.assertEqual(self.doc["indicadores"]["D01"], {
            "categoria": "interacao", "estado": "calculado", "valor": 0.5, "cobertura": 0.2, "numerador": 1,
            "denominador": 2, "observados": 2, "existentes": 10, "total_desconhecido": False,
            "leitura": "faz_no_que_vimos", "decididos_por_justificativa": ["Unidade 2"],
        })
        self.assertEqual(len(self.doc["indicadores"]), 40)

    def test_numeros_de_zero_a_um_sem_percentual(self):
        texto = render_resultado(self.res, self.av)
        self.assertNotIn("%", texto)
        for r in self.doc["indicadores"].values():
            if r["estado"] != "fora_do_contexto":
                self.assertTrue(0 <= r["valor"] <= 1 and 0 <= r["cobertura"] <= 1)

    def test_fora_do_contexto_so_tem_a_razao(self):
        self.assertEqual(self.doc["indicadores"]["D22"], {
            "categoria": "mediacao", "estado": "fora_do_contexto", "razao": "o jogo não é aplicado em sala de aula",
        })

    def test_partes_e_categorias(self):
        d03 = self.doc["indicadores"]["D03"]
        self.assertEqual(list(d03["partes"]), ["escolha", "passagem", "ritmo"])
        self.assertEqual(d03["partes"]["ritmo"]["valor"], 1.0)
        self.assertEqual(len(self.doc["categorias"]), 12)
        self.assertEqual(self.doc["categorias"]["socializacao"], {
            "nome": "Socialização", "indice": 0.5, "cobertura": 0.5, "indicadores": 2,
            "com_itens_vistos_e_total_desconhecido": 0,
        })
        self.assertEqual(self.doc["categorias"]["interacao"]["com_itens_vistos_e_total_desconhecido"], 2)

    def test_conflitos_marcam_quem_decidiu(self):
        self.assertEqual(self.doc["conflitos"], [{
            "indicador": "D01", "parte": None, "item": "Unidade 2", "campo": "atende", "fontes": {"documentacao": True, "video": False},
            "adotado": False, "decidido_por": "justificativa", "justificativa": "GDD descreve versão anterior da missão",
        }])

    def test_valores_arredondados_a_quatro_casas(self):
        av = avaliacao_de_indicadores()
        av["indicadores"]["D04"]["total"]["valor"] = 3
        doc = yaml.safe_load(render_resultado(calcular(av, self.cat), av))
        self.assertEqual(doc["indicadores"]["D04"]["cobertura"], 0.6667)


class BuildTest(unittest.TestCase):
    def escrever(self, pasta, av):
        caminho = Path(pasta) / "avaliacao.yaml"
        caminho.write_text(yaml.safe_dump(av, allow_unicode=True, sort_keys=False), encoding="utf-8")
        return caminho

    def test_gera_os_tres_arquivos(self):
        with tempfile.TemporaryDirectory() as tmp:
            caminho = self.escrever(tmp, _avaliacao_com_casos())
            avisos, resultado = [], {}
            erros = build_relatorio(caminho, REPO / "catalog", tmp, warnings=avisos, resultado=resultado)
            self.assertEqual(erros, [])
            for nome in ("relatorio.md", "relatorio.html", "resultado.yaml"):
                self.assertTrue((Path(tmp) / nome).is_file(), nome)
            self.assertIn("indicadores", resultado["res"])
            # As provas citam arquivos que não existem na pasta temporária: o lint avisa.
            self.assertTrue(any("arquivo citado não encontrado" in a for a in avisos))

    def test_erro_de_validacao_nao_gera_nada(self):
        with tempfile.TemporaryDirectory() as tmp:
            av = _avaliacao_com_casos()
            del av["indicadores"]["D05"]
            erros = build_relatorio(self.escrever(tmp, av), REPO / "catalog", tmp)
            self.assertEqual(erros, ["D05: indicador sem entrada"])
            self.assertFalse((Path(tmp) / "relatorio.md").exists())

    def test_strict_trata_aviso_como_erro(self):
        with tempfile.TemporaryDirectory() as tmp:
            caminho = self.escrever(tmp, _avaliacao_com_casos())
            erros = build_relatorio(caminho, REPO / "catalog", tmp, strict=True)
            self.assertTrue(erros and all(e.startswith("aviso ") for e in erros))
            self.assertFalse((Path(tmp) / "relatorio.md").exists())

    def test_placeholder_do_esqueleto_gera_aviso(self):
        with tempfile.TemporaryDirectory() as tmp:
            av = _avaliacao_com_casos()
            av["indicadores"]["D26"]["observacao"] = "PREENCHER"
            avisos = []
            build_relatorio(self.escrever(tmp, av), REPO / "catalog", tmp, warnings=avisos)
            self.assertTrue(any(a.startswith("aviso D26: a entrada ainda contém PREENCHER") for a in avisos))


class CliTest(unittest.TestCase):
    def rodar(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            codigo = vygolint_report.main([str(a) for a in args])
        return codigo, out.getvalue(), err.getvalue()

    def test_avaliacao_de_indicadores_segue_o_modelo_novo(self):
        with tempfile.TemporaryDirectory() as tmp:
            caminho = Path(tmp) / "avaliacao.yaml"
            caminho.write_text(yaml.safe_dump(_avaliacao_com_casos(), allow_unicode=True, sort_keys=False), encoding="utf-8")
            codigo, out, _ = self.rodar(caminho)
            self.assertEqual(codigo, 0)
            self.assertIn("OK: perfil de 12 categorias, 37 indicadores calculados, 1 sem evidência", out)
            self.assertNotIn("nível", out)
            doc = yaml.safe_load((Path(tmp) / "resultado.yaml").read_text(encoding="utf-8"))
            self.assertEqual(doc["modelo"], "indicadores")

    def test_erros_vao_para_stderr_com_codigo_1(self):
        with tempfile.TemporaryDirectory() as tmp:
            av = _avaliacao_com_casos()
            av["indicadores"]["D01"]["grau"] = "atendido"
            caminho = Path(tmp) / "avaliacao.yaml"
            caminho.write_text(yaml.safe_dump(av, allow_unicode=True, sort_keys=False), encoding="utf-8")
            codigo, _, err = self.rodar(caminho)
            self.assertEqual(codigo, 1)
            self.assertIn("D01: campo desconhecido: grau", err)
            self.assertIn("Nada foi gerado.", err)

    def test_avaliacao_do_modelo_0_4_0_e_recusada(self):
        with tempfile.TemporaryDirectory() as tmp:
            caminho = Path(tmp) / "avaliacao.yaml"
            antiga = {"jogo": "J", "criterios": {"D01.1": {"grau": "atendido"}}}
            caminho.write_text(yaml.safe_dump(antiga, allow_unicode=True, sort_keys=False), encoding="utf-8")
            codigo, out, err = self.rodar(caminho)
            self.assertEqual(codigo, 1)
            self.assertEqual(out, "")
            self.assertIn("arquivo do vygolint 0.4.0", err)
            self.assertIn("vygolint_scaffold.py", err)
            self.assertFalse((Path(tmp) / "relatorio.md").exists())


class ExemploTest(unittest.TestCase):
    """docs/exemplo/ is what the report writes for its avaliacao.yaml: regenerate it when the report changes."""

    PASTA = REPO / "docs" / "exemplo"

    def test_exemplo_esta_em_dia(self):
        with tempfile.TemporaryDirectory() as tmp:
            erros = build_relatorio(self.PASTA / "avaliacao.yaml", REPO / "catalog", tmp)
            self.assertEqual(erros, [])
            for nome in ("relatorio.md", "relatorio.html", "resultado.yaml"):
                self.assertEqual(
                    (Path(tmp) / nome).read_text(encoding="utf-8"),
                    (self.PASTA / nome).read_text(encoding="utf-8"),
                    f"{nome} desatualizado: rode scripts/vygolint_report.py docs/exemplo/avaliacao.yaml",
                )

    def test_exemplo_mostra_os_casos_do_relatorio(self):
        doc = yaml.safe_load((self.PASTA / "resultado.yaml").read_text(encoding="utf-8"))
        estados = {r["estado"] for r in doc["indicadores"].values()}
        self.assertEqual(estados, {"calculado", "sem_evidencia", "denominador_zero", "fora_do_contexto"})
        self.assertTrue(doc["conflitos"])


if __name__ == "__main__":
    unittest.main()
