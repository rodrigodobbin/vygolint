import itertools
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

from helpers import REPO, catalogo_de_indicadores
from vygolint_catalog.avaliacao import FONTES, PLACEHOLDER, fontes_aceitas, validate_avaliacao
from vygolint_catalog.calculo import calcular
from vygolint_catalog.esqueleto import (
    MODELO,
    emitir,
    entrada_vazia,
    modelo_de_entrada,
    render_esqueleto,
    render_inventario,
    unidades_do_catalogo,
)
from vygolint_catalog.render_indicadores import formula

_ARTEFATO = {"codigo": "src", "documentacao": "docs/gdd.md", "video": "gameplay/s.mp4"}
COMBINACOES = [list(c) for n in (1, 2, 3) for c in itertools.combinations(FONTES, n)]


def _modelo_comentado(texto, iid):
    """The commented example above the entry of `iid`, parsed; None when the entry has no example."""
    linhas = texto.split("\n")
    i = linhas.index(f"  {iid}:") - 1
    corpo = []
    while linhas[i].startswith("  #     "):
        corpo.append(linhas[i][4:])
        i -= 1
    if not corpo:
        return None
    assert MODELO in linhas[i], linhas[i]
    return yaml.safe_load("\n".join(reversed(corpo)))


class RenderEsqueletoTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cat = catalogo_de_indicadores()
        cls.por_id = {d["id"]: d for d in cls.cat["diretrizes"]}

    def _render(self, **kw):
        base = dict(
            jogo="Jogo: de \"teste\"", sala_de_aula=False, fontes=["video"],
            artefatos={"video": ["gameplay/s.mp4"]}, avaliador="teste", data="2026-12-02",
        )
        base.update(kw)
        return render_esqueleto(self.cat, **base)

    def _render_com(self, fontes, sala):
        return self._render(sala_de_aula=sala, fontes=fontes, artefatos={f: [_ARTEFATO[f]] for f in fontes})

    def test_is_valid_avaliacao_with_every_indicator(self):
        av = yaml.safe_load(self._render())
        self.assertEqual(validate_avaliacao(av, self.cat), [])
        self.assertEqual(list(av["indicadores"]), [d["id"] for d in self.cat["diretrizes"]])
        self.assertEqual(len(av["indicadores"]), 40)
        self.assertEqual(av["jogo"], "Jogo: de \"teste\"")
        self.assertEqual(av["contexto"], {"sala_de_aula": False, "fontes": ["video"], "artefatos": {"video": ["gameplay/s.mp4"]}})
        self.assertEqual(av["data"], "2026-12-02")
        self.assertNotIn("criterios", av)

    def test_valid_for_every_combination_of_sources_and_classroom(self):
        for fontes in COMBINACOES:
            for sala in (True, False):
                with self.subTest(fontes=fontes, sala=sala):
                    av = yaml.safe_load(self._render_com(fontes, sala))
                    self.assertEqual(validate_avaliacao(av, self.cat), [])
                    self.assertEqual(av["contexto"]["fontes"], fontes)

    def test_nothing_is_observed_in_a_fresh_skeleton(self):
        for sala in (True, False):
            av = yaml.safe_load(self._render_com(list(FONTES), sala))
            res = calcular(av, self.cat)
            for iid, r in res["indicadores"].items():
                esperado = "fora_do_contexto" if self.por_id[iid]["aplicabilidade"] and not sala else "sem_evidencia"
                self.assertEqual(r["estado"], esperado, iid)
            if sala:
                self.assertEqual(res["fora_do_contexto"], [])

    def test_d22_out_of_context_only_without_classroom(self):
        av = yaml.safe_load(self._render())
        for iid, d in self.por_id.items():
            self.assertEqual("fora_do_contexto" in av["indicadores"][iid], bool(d["aplicabilidade"]), iid)
        self.assertEqual(set(av["indicadores"]["D22"]), {"fora_do_contexto", "razao"})
        self.assertNotIn(PLACEHOLDER, av["indicadores"]["D22"]["razao"])
        av = yaml.safe_load(self._render_com(["documentacao"], True))
        self.assertTrue(all("fora_do_contexto" not in e for e in av["indicadores"].values()))

    def test_placeholder_only_where_a_source_can_decide(self):
        av = yaml.safe_load(self._render())
        sem_video = 0
        for iid, d in self.por_id.items():
            e = av["indicadores"][iid]
            if "fora_do_contexto" in e:
                continue
            if "video" in fontes_aceitas(d["indicador"]):
                self.assertEqual(e["observacao"], PLACEHOLDER, iid)
            else:
                sem_video += 1
                self.assertNotIn(PLACEHOLDER, e["observacao"], iid)
                self.assertIn("video", e["observacao"])
                self.assertIn(fontes_aceitas(d["indicador"])[0], e["observacao"])
        self.assertGreater(sem_video, 0)

    def test_entries_have_the_shape_of_the_indicator(self):
        av = yaml.safe_load(self._render_com(list(FONTES), True))["indicadores"]
        self.assertEqual(av["D01"], {"total": "desconhecido", "unidades": [], "observacao": PLACEHOLDER})
        self.assertEqual(av["D17"], av["D01"])
        self.assertEqual(av["D40"], av["D01"])
        self.assertEqual(
            av["D06"],
            {"componentes": {"canal": {"fontes": {}}, "conteudo_livre": {"fontes": {}}}, "observacao": PLACEHOLDER},
        )
        self.assertEqual(av["D10"], {"tempo": {"total_do_jogo": "desconhecido", "trechos": []}, "observacao": PLACEHOLDER})
        self.assertEqual(list(av["D03"]["partes"]), ["escolha", "passagem", "ritmo"])
        self.assertEqual(av["D03"]["partes"]["ritmo"], {"total": "desconhecido", "unidades": []})
        self.assertEqual(list(av["D22"]["partes"]["painel"]["componentes"]), ["resultado_por_desafio", "dado_de_dificuldade"])
        self.assertEqual(av["D22"]["observacao"], PLACEHOLDER)
        self.assertEqual(av["D15"], entrada_vazia(self.por_id["D15"]["indicador"]))

    def test_comments_come_from_the_catalog(self):
        texto = self._render_com(["codigo", "video"], False)
        self.assertTrue(texto.startswith("# "))
        self.assertIn("vygolint_report.py", texto.split("jogo:")[0])
        g = self.cat["glossario"]
        for iid in ("D01", "D17", "D40"):
            ind = self.por_id[iid]["indicador"]
            self.assertIn(f"  # {iid} — {ind['nome']}", texto)
            self.assertIn(f"  # O que mede: {ind['enunciado']}", texto)
            self.assertIn(f"  # Cálculo: {formula(ind, g, ind['calculo'])}", texto)
        self.assertIn("  # Unidade: resposta a erro (catalog/definicoes.yaml)", texto)
        self.assertIn("  # Unidades: ponto de feedback, mensagem de feedback (catalog/definicoes.yaml)", texto)
        self.assertIn("  # Fontes deste contexto que o indicador aceita: codigo, video", texto)
        d40 = self.por_id["D40"]["indicador"]
        self.assertIn(f"  # condição: {d40['condicao']}", texto)
        self.assertIn(f"  # denominador zero (total.valor 0, com prova): {d40['denominador_zero']}", texto)
        for c in d40["componentes"]:
            self.assertIn(f"  # componente {c['chave']}: {c['texto']}", texto)
        d03 = self.por_id["D03"]["indicador"]
        self.assertIn("  # Cálculo: média de 3 razões", texto)
        for p in d03["partes"]:
            self.assertIn(f"  #   parte {p['chave']} ({p['nome']}): {formula(p, g)}", texto)
        self.assertIn("  # aplicabilidade: " + self.por_id["D22"]["aplicabilidade"], texto)
        self.assertNotIn("  # Nenhuma fonte deste contexto é aceita pelo indicador", texto)
        self.assertIn("  # Nenhuma fonte deste contexto é aceita pelo indicador", self._render())

    def test_every_commented_example_is_a_valid_entry(self):
        for fontes in COMBINACOES:
            texto = self._render_com(fontes, True)
            av = yaml.safe_load(texto)
            com_modelo = 0
            for iid, d in self.por_id.items():
                modelo = _modelo_comentado(texto, iid)
                usaveis = [f for f in fontes_aceitas(d["indicador"]) if f in fontes]
                self.assertEqual(modelo is not None, bool(usaveis), (iid, fontes))
                if modelo is None:
                    continue
                com_modelo += 1
                self.assertEqual(modelo, modelo_de_entrada(d, fontes, self.cat["glossario"]), (iid, fontes))
                av["indicadores"][iid] = modelo
            with self.subTest(fontes=fontes):
                self.assertGreater(com_modelo, 20)
                self.assertEqual(validate_avaliacao(av, self.cat), [])
                res = calcular(av, self.cat)
                for iid in ("D01", "D06", "D17", "D19", "D40", "D03", "D22"):
                    if _modelo_comentado(texto, iid) is not None:
                        self.assertEqual(res["indicadores"][iid]["estado"], "calculado", (iid, fontes))

    def test_examples_show_each_shape(self):
        texto = self._render_com(["documentacao", "video"], True)
        d01 = _modelo_comentado(texto, "D01")
        self.assertEqual(set(d01["total"]), {"valor", "fonte", "prova"})
        self.assertEqual(d01["total"]["valor"], len(d01["unidades"]))
        conflito = [u for u in d01["unidades"] if "justificativa_conflito" in u]
        self.assertEqual(len(conflito), 1)
        self.assertEqual(set(conflito[0]["fontes"]), {"documentacao", "video"})
        self.assertIs(conflito[0]["resultado_adotado"], False)
        self.assertEqual(d01["unidades"][-1]["fontes"], {})
        d06 = _modelo_comentado(texto, "D06")
        self.assertIs(d06["componentes"]["canal"]["fontes"]["documentacao"]["presente"], True)
        d17 = _modelo_comentado(texto, "D17")
        self.assertIn("itens", d17["unidades"][0])
        self.assertEqual(d17["unidades"][0]["total"]["valor"], len(d17["unidades"][0]["itens"]))
        self.assertEqual(d17["unidades"][1]["total"], "desconhecido")
        d19 = _modelo_comentado(texto, "D19")
        self.assertEqual(len(d19["componentes"]), 5)
        so_video = _modelo_comentado(self._render_com(["video"], True), "D19")
        self.assertIn(False, [f["presente"] for c in so_video["componentes"].values() for f in c["fontes"].values()])
        self.assertIn("neste indicador o vídeo pode registrar `presente: false`", texto)
        d40 = _modelo_comentado(texto, "D40")
        self.assertIn("condicao", d40["unidades"][0])
        self.assertEqual(d40["unidades"][1], {"nome": "resposta a erro 2"})
        d10 = _modelo_comentado(texto, "D10")["tempo"]
        self.assertIn("fora_dos_trechos", d10)
        self.assertNotIn("declarado", d10)
        self.assertEqual(d10["trechos"][1]["fontes"], {})
        d10 = _modelo_comentado(self._render_com(["documentacao"], True), "D10")["tempo"]
        self.assertIn("declarado", d10)
        self.assertEqual(d10["total_do_jogo"]["fonte"], "documentacao")
        d22 = _modelo_comentado(texto, "D22")["partes"]
        self.assertIn("unidades", d22["momentos"])
        self.assertIn("componentes", d22["painel"])
        # Video alone never records the absence of a component of the whole game.
        so_video = _modelo_comentado(self._render_com(["video"], True), "D06")["componentes"]
        self.assertEqual(so_video["conteudo_livre"], {"fontes": {}})

    def test_example_total_of_learning_objectives_never_comes_from_video(self):
        g = self.cat["glossario"]
        d02 = next(d for d in self.cat["diretrizes"] if d["id"] == "D02")
        self.assertEqual(modelo_de_entrada(d02, ["video"], g)["total"], "desconhecido")
        self.assertEqual(modelo_de_entrada(d02, ["documentacao", "video"], g)["total"]["fonte"], "documentacao")
        d01 = next(d for d in self.cat["diretrizes"] if d["id"] == "D01")
        self.assertEqual(modelo_de_entrada(d01, ["video"], g)["total"]["fonte"], "video")

    def test_header_explains_the_unobserved_unit_with_components_and_the_item_note(self):
        texto = self._render_com(["video"], False)
        cabecalho = texto[: texto.index("jogo:")]
        self.assertIn("a que não foi observada fica só com o `nome`", cabecalho)
        self.assertIn("`observacao` (opcional) diz por que ele não foi observado", cabecalho)

    def test_indicator_without_accepted_source_still_shows_the_zero_denominator_form(self):
        texto = self._render_com(["video"], False)
        d33 = texto[texto.index("  # D33 — "): texto.index("  # D34 — ")]
        self.assertIn("# Nenhuma fonte deste contexto é aceita pelo indicador", d33)
        self.assertIn('troque a entrada por: total: {valor: 0, fonte: video, prova: "..."} e unidades: [].', d33)
        # D15 has no accepted source here and no zero-denominator case: no such note
        d15 = texto[texto.index("  # D15 — "): texto.index("  # D16 — ")]
        self.assertIn("# Nenhuma fonte deste contexto é aceita pelo indicador", d15)
        self.assertNotIn("troque a entrada por", d15)

    def test_time_indicator_shows_the_form_of_the_total_and_of_the_proofs(self):
        texto = self._render_com(["video"], False)
        d10 = texto[texto.index("  # D10 — "): texto.index("  # D11 — ")]
        self.assertIn('# total_do_jogo: "desconhecido", ou {segundos, fonte, prova}', d10)
        self.assertIn("levam `prova` (um texto), e cada fonte de um trecho, `provas` (lista)", d10)

    def test_emitir_round_trips(self):
        doc = {
            "total": {"valor": 2, "fonte": "video", "prova": "v.mp4 00:00:01 — texto: com \"aspas\" e # cerquilha"},
            "unidades": [{"nome": "A", "fontes": {"video": {"atende": True, "provas": ["p — q"]}}}, {"nome": "B", "fontes": {}}],
            "vazia": [],
            "observacao": "desconhecido",
        }
        self.assertEqual(yaml.safe_load("\n".join(emitir(doc))), doc)


class EsqueletoCliTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        for rel in ("gameplay/s1.mp4", "gameplay/s2.mp4", "docs/gdd.md"):
            p = self.tmp / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("x", encoding="utf-8")
        self.cmd = [
            sys.executable, str(REPO / "scripts" / "vygolint_scaffold.py"), "--jogo", "Jogo X",
            "--sala-de-aula", "false", "--fontes", "video,documentacao",
            "--artefato", "video=gameplay", "--artefato", "documentacao=docs", "--out", "vygolint-out",
        ]

    def tearDown(self):
        import shutil
        shutil.rmtree(self.tmp)

    def _run(self, *extra):
        return subprocess.run(self.cmd + list(extra), capture_output=True, text=True, cwd=self.tmp)

    def test_writes_the_indicator_skeleton_and_refuses_overwrite(self):
        ok = self._run()
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertIn("40 indicadores", ok.stdout)
        self.assertIn("3 arquivo(s)", ok.stdout)
        alvo = self.tmp / "vygolint-out" / "avaliacao.yaml"
        texto = alvo.read_text(encoding="utf-8")
        for linha in ("    #   gameplay/s1.mp4", "    #   gameplay/s2.mp4", "    #   docs/gdd.md"):
            self.assertIn(linha, texto)
        av = yaml.safe_load(texto)
        self.assertEqual(av["contexto"]["fontes"], ["documentacao", "video"])
        self.assertIn("com vygolint", av["avaliador"])
        self.assertEqual(validate_avaliacao(av, catalogo_de_indicadores()), [])
        inventario = (self.tmp / "vygolint-out" / "inventario.md").read_text(encoding="utf-8")
        self.assertIn("## Ponto de feedback", inventario)
        self.assertIn("| `docs/gdd.md` | PREENCHER | |", inventario)
        alvo.write_text("preenchido", encoding="utf-8")
        again = self._run()
        self.assertEqual(again.returncode, 1)
        self.assertIn("--force", again.stderr)
        self.assertEqual(alvo.read_text(encoding="utf-8"), "preenchido")
        forced = self._run("--force")
        self.assertEqual(forced.returncode, 0, forced.stderr)
        self.assertIn("indicadores:", alvo.read_text(encoding="utf-8"))

    def test_the_transition_option_is_gone(self):
        r = self._run("--indicadores")
        self.assertEqual(r.returncode, 2)
        self.assertFalse((self.tmp / "vygolint-out").exists())


class InventarioTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cat = catalogo_de_indicadores()

    def test_one_table_per_unit_used_as_denominator(self):
        usos = unidades_do_catalogo(self.cat)
        g = self.cat["glossario"]
        self.assertTrue(all(g[k].get("unidade") for k in usos))
        usadas = {k for k, e in g.items() if e.get("unidade")} & set(usos)
        self.assertEqual(set(usos), usadas)
        self.assertEqual(usos["ponto_de_feedback"], ["D17", "D18"])
        self.assertEqual(usos["mensagem_de_feedback"], ["D17"])
        self.assertIn("D03", usos["ponto_de_selecao"])
        self.assertIn("D22", usos["desafio"])
        texto = render_inventario(self.cat, "J", ["video"], {"video": ["gameplay"]}, arquivos={"video": ["gameplay/s.mp4"]})
        self.assertEqual(texto.count("| Descrição ou texto literal | Onde aparece |"), len(usos))
        for chave, ids in usos.items():
            termo = g[chave]["termo"]
            titulo = termo[:1].upper() + termo[1:]
            self.assertIn(f"## {titulo}\n", texto)
            self.assertIn(f"| # | {titulo} | Descrição ou texto literal | Onde aparece |", texto)
            self.assertIn(f"Denominador de: {', '.join(ids)}.", texto)
        self.assertIn("Definição: " + " ".join(g["transicao"]["texto"].split()), texto)

    def test_warns_where_the_denominator_restricts_the_unit(self):
        texto = render_inventario(self.cat, "J", ["video"], {"video": ["gameplay"]})
        avisos = [l for l in texto.splitlines() if l.startswith("Atenção: ")]
        self.assertEqual(len(avisos), 1)
        self.assertIn("em D33 e D34 o denominador é «desafios, sem contar o primeiro»", avisos[0])
        self.assertLess(texto.index("## Desafio"), texto.index(avisos[0]))
        self.assertLess(texto.index(avisos[0]), texto.index("## Cenário jogável"))

    def test_header_says_the_second_column_is_the_name_used_in_the_entries(self):
        texto = render_inventario(self.cat, "J", ["video"], {"video": ["gameplay"]})
        self.assertIn("A segunda coluna é o nome curto do item", texto)
        self.assertIn("no campo `nome` das entradas de avaliacao.yaml", texto)
        self.assertIn("| 1 | PREENCHER | PREENCHER | PREENCHER |", texto)

    def test_lists_scope_files_with_placeholders(self):
        texto = render_inventario(
            self.cat, "J", ["documentacao", "video", "codigo"],
            {"documentacao": ["docs"], "video": ["gameplay"], "codigo": ["src"]},
            externas={"codigo": ["repositório X"]},
            arquivos={"documentacao": ["docs/gdd.md", "docs/guia.pdf"], "video": ["gameplay/s.mp4"]},
        )
        self.assertTrue(texto.startswith("# Inventário — J\n"))
        self.assertIn("| Arquivo | Classificação | Motivo ou conteúdo |", texto)
        self.assertIn("| `docs/gdd.md` | PREENCHER | |", texto)
        self.assertIn("| `docs/guia.pdf` | PREENCHER | |", texto)
        self.assertIn("| Arquivo | Registro |", texto)
        self.assertIn("| `gameplay/s.mp4` | PREENCHER |", texto)
        self.assertIn("- `src`: PREENCHER", texto)
        self.assertIn("- codigo: repositório X — PREENCHER", texto)
        self.assertIn("## Fontes que não foi possível abrir", texto)
        comentario = texto[texto.index("<!--"):texto.index("-->")]
        self.assertNotIn(PLACEHOLDER, comentario)

    def test_the_lint_reads_the_documentation_table(self):
        from vygolint_catalog.lint import _ler_inventario

        with tempfile.TemporaryDirectory() as tmp:
            texto = render_inventario(
                self.cat, "J", ["documentacao"], {"documentacao": ["docs"]}, arquivos={"documentacao": ["docs/gdd.md"]},
            )
            (Path(tmp) / "inventario.md").write_text(
                texto.replace("| `docs/gdd.md` | PREENCHER |", "| `docs/gdd.md` | documento equivalente |"), encoding="utf-8"
            )
            _, classificados = _ler_inventario(tmp)
        self.assertEqual(classificados, {"docs/gdd.md": "documento equivalente"})

    def test_omits_sources_out_of_context(self):
        texto = render_inventario(self.cat, "J", ["video"], {"video": ["gameplay"]}, arquivos={})
        self.assertNotIn("### Documentação", texto)
        self.assertNotIn("### Código", texto)
        self.assertIn("_nenhum arquivo de vídeo encontrado em `gameplay`_", texto)


if __name__ == "__main__":
    unittest.main()
