import unittest

import yaml

from helpers import catalogo_de_indicadores, entrada_de_indicador
from vygolint_catalog.andamento import render_status, status_avaliacao
from vygolint_catalog.avaliacao import PLACEHOLDER, fontes_aceitas
from vygolint_catalog.esqueleto import render_esqueleto, render_inventario


class AndamentoTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cat = catalogo_de_indicadores()
        cls.por_id = {d["id"]: d for d in cls.cat["diretrizes"]}
        cls.esqueleto = render_esqueleto(
            cls.cat, jogo="J", sala_de_aula=False, fontes=["video"], artefatos={"video": ["gameplay/s.mp4"]},
            avaliador="teste", data="2026-12-02",
        )
        # Entries the skeleton writes complete: out of context, or no source of the context applies.
        cls.prontos = sorted(
            d["id"] for d in cls.cat["diretrizes"]
            if d["aplicabilidade"] or "video" not in fontes_aceitas(d["indicador"])
        )

    def _av(self, **entradas):
        av = yaml.safe_load(self.esqueleto)
        av["indicadores"].update(entradas)
        return av

    def _cheia(self, iid):
        return entrada_de_indicador(self.por_id[iid], ["video"])

    def test_fresh_skeleton_counts_only_the_prefilled_entries_as_done(self):
        s = status_avaliacao(self._av(), self.cat)
        self.assertEqual(s["total"], 40)
        self.assertIn("D22", self.prontos)
        self.assertGreater(len(self.prontos), 1)
        self.assertEqual(s["ids_preenchidos"], self.prontos)
        self.assertEqual(s["preenchidos"], len(self.prontos))
        self.assertEqual(s["pendentes"], 40 - len(self.prontos))
        self.assertEqual(s["proximo"], "D01")
        self.assertEqual(s["proximo_categoria"], self.por_id["D01"]["categoria"])
        self.assertEqual(s["sem_entrada"], [])
        self.assertEqual(s["cabecalho_pendente"], [])
        self.assertIsNone(s["inventario_pendente"])

    def test_filled_entries_and_written_observations_count_as_done(self):
        sem_nada = {"total": "desconhecido", "unidades": [], "observacao": "o vídeo não mostra nenhum desafio inteiro"}
        s = status_avaliacao(self._av(D01=self._cheia("D01"), D12=sem_nada), self.cat)
        self.assertEqual(s["preenchidos"], len(self.prontos) + 2)
        self.assertIn("D01", s["ids_preenchidos"])
        self.assertIn("D12", s["ids_preenchidos"])
        self.assertEqual(s["proximo"], "D02" if "D02" not in self.prontos else s["ids_pendentes"][0])
        cat = self.por_id["D01"]["categoria"]
        self.assertNotIn("D01", s["por_categoria"][cat]["pendentes"])

    def test_placeholder_anywhere_in_the_entry_is_pending(self):
        cheia = self._cheia("D01")
        cheia["unidades"][0]["fontes"]["video"]["provas"] = [f"gameplay/s.mp4 00:00:01 — {PLACEHOLDER}"]
        s = status_avaliacao(self._av(D01=cheia), self.cat)
        self.assertIn("D01", s["ids_pendentes"])
        cheia = self._cheia("D06")
        cheia["observacao"] = PLACEHOLDER
        self.assertIn("D06", status_avaliacao(self._av(D06=cheia), self.cat)["ids_pendentes"])

    def test_missing_entries_are_pending(self):
        av = self._av()
        del av["indicadores"]["D05"]
        av["indicadores"]["D07"] = "texto"
        s = status_avaliacao(av, self.cat)
        self.assertEqual(s["sem_entrada"], ["D05"])
        self.assertIn("D05", s["ids_pendentes"])
        self.assertIn("D07", s["ids_pendentes"])
        vazio = status_avaliacao({}, self.cat)
        self.assertEqual(vazio["pendentes"], 40)
        self.assertEqual(len(vazio["sem_entrada"]), 40)
        self.assertEqual(status_avaliacao(None, self.cat)["pendentes"], 40)

    def test_everything_done_has_no_next(self):
        av = self._av()
        for iid, e in av["indicadores"].items():
            if e.get("observacao") == PLACEHOLDER:
                e["observacao"] = "o vídeo não mostra"
        s = status_avaliacao(av, self.cat)
        self.assertEqual((s["preenchidos"], s["pendentes"], s["proximo"], s["proximo_categoria"]), (40, 0, None, None))
        self.assertIn("nenhum indicador pendente; rode o relatório", render_status(s))

    def test_header_and_inventory_placeholders_are_counted(self):
        av = self._av()
        av["avaliador"] = f"{PLACEHOLDER} (harness e modelo) com vygolint 0.4.0"
        inventario = render_inventario(self.cat, "J", ["video"], {"video": ["gameplay"]}, arquivos={"video": ["gameplay/s.mp4"]})
        s = status_avaliacao(av, self.cat, inventario=inventario)
        self.assertEqual(s["cabecalho_pendente"], ["avaliador"])
        self.assertEqual(s["inventario_pendente"], inventario.count(PLACEHOLDER))
        self.assertGreater(s["inventario_pendente"], 0)

    def test_render_lists_counts_next_and_categories(self):
        av = self._av()
        del av["indicadores"]["D05"]
        av["jogo"] = PLACEHOLDER
        s = status_avaliacao(av, self.cat, inventario=f"| 1 | {PLACEHOLDER} |")
        texto = render_status(s)
        self.assertTrue(texto.startswith(f"Status: {len(self.prontos)} de 40 indicadores preenchidos; {40 - len(self.prontos)} pendente(s).\n"))
        self.assertIn("Sem entrada em avaliacao.yaml: D05", texto)
        self.assertIn(f"Cabeçalho ainda com {PLACEHOLDER}: jogo", texto)
        self.assertIn(f"inventario.md: 1 {PLACEHOLDER}", texto)
        self.assertIn(f"Próximo: D01 ({self.por_id['D01']['categoria']})", texto)
        for categoria, r in s["por_categoria"].items():
            self.assertIn(f"  {categoria}: {r['preenchidos']}/{r['total']}", texto)
        self.assertEqual(sum(r["total"] for r in s["por_categoria"].values()), 40)
        self.assertNotIn("critério", texto)


if __name__ == "__main__":
    unittest.main()
