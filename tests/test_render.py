import unittest

import yaml

from helpers import REPO, catalogo_de_indicadores, categorias_validas
from vygolint_catalog.render_indicadores import escape_latex, render_latex, render_markdown
from vygolint_catalog.validate import load_definicoes


def _d17():
    return yaml.safe_load((REPO / "catalog" / "D17.yaml").read_text(encoding="utf-8"))


class SecoesTest(unittest.TestCase):
    def setUp(self):
        self.cats = categorias_validas()
        self.g = load_definicoes(REPO / "catalog" / "definicoes.yaml")

    def test_header_marks_generated_file(self):
        out = render_markdown([_d17()], self.cats, self.g)
        self.assertTrue(out.startswith("<!-- ARQUIVO GERADO por scripts/build_catalog.py. Não edite à mão. -->"))
        self.assertIn("> " + self.cats["ressalva"].strip().replace("\n", " "), out)

    def test_glossary_section(self):
        out = render_markdown([_d17()], self.cats, self.g)
        self.assertIn("## Glossário", out)
        self.assertIn("- **missão** (âncora D28; gatilhos: missão, missões): " + self.g["missao"]["texto"], out)
        self.assertLess(out.index("## Glossário"), out.index("## Resumo"))

    def test_glossary_prints_examples_of_unit_terms(self):
        g = dict(self.g)
        g = {
            "ponto_de_feedback": {
                "chave": "ponto_de_feedback", "termo": "ponto de feedback", "gatilhos": ["ponto de feedback"],
                "ancora": "D18", "texto": "cada missão em que o jogo exibe mensagem", "unidade": True,
                "exemplos": ["as perguntas"], "contraexemplos": ["o som: não há mensagem"],
            },
            "missao": {"chave": "missao", "termo": "missão", "gatilhos": ["missão"], "ancora": "D28", "texto": "uma fase"},
            **{k: e for k, e in self.g.items() if k not in ("ponto_de_feedback", "missao")},
        }
        out = render_markdown([_d17()], self.cats, g)
        self.assertIn(
            "- **ponto de feedback** (âncora D18; gatilhos: ponto de feedback): cada missão em que o jogo exibe mensagem\n"
            "  - Conta:\n    - as perguntas\n  - Não conta:\n    - o som: não há mensagem\n"
            "- **missão** (âncora D28; gatilhos: missão): uma fase\n",
            out,
        )
        self.assertNotIn("†", out)

    def test_vocabulary_section_comes_before_glossary(self):
        voc = [{"termo": "Indicador", "texto": "Medida que operacionaliza uma diretriz."}]
        out = render_markdown([_d17()], self.cats, self.g, voc)
        self.assertIn("| Termo | Definição |\n|---|---|\n| Indicador | Medida que operacionaliza uma diretriz. |\n", out)
        self.assertLess(out.index("## Vocabulário"), out.index("## Glossário"))
        self.assertNotIn("## Vocabulário", render_markdown([_d17()], self.cats, self.g))

    def test_indicator_section_has_every_block_in_order(self):
        out = render_markdown([_d17()], self.cats, self.g)
        blocos = (
            "### D17 — ", "**O que mede.**", "**Cálculo.**", "**Cobertura.**", "**Definições.**", "**Evidência.**",
            "**Recomendação**", "**Ficha.**",
        )
        ordem = [out.index(b) for b in blocos]
        self.assertEqual(ordem, sorted(ordem))
        self.assertIn("- Categoria: Mediação", out)
        self.assertIn("- Modalidade: deve", out)
        self.assertIn("- Aplicabilidade: —", out)

    def test_render_is_deterministic(self):
        cat = catalogo_de_indicadores()
        args = (cat["diretrizes"], cat["categorias"], cat["glossario"], cat["vocabulario"])
        self.assertEqual(render_markdown(*args), render_markdown(*args))


class RenderLatexTest(unittest.TestCase):
    def test_escape(self):
        self.assertEqual(escape_latex("a & b % c _ d # e"), r"a \& b \% c \_ d \# e")
        self.assertEqual(escape_latex(r"x\y"), r"x\textbackslash{}y")
        self.assertEqual(escape_latex("{a}"), r"\{a\}")

    def test_longtable_structure(self):
        d = _d17()
        out = render_latex([d], categorias_validas())
        self.assertTrue(out.startswith("% ARQUIVO GERADO por scripts/build_catalog.py. Não edite à mão."))
        self.assertIn(r"\begin{longtable}", out)
        self.assertIn(r"\caption{Diretrizes de Carvalho (2020) e indicadores do vygolint}", out)
        self.assertIn(r"\label{tab:catalogo_vygolint}", out)
        self.assertIn(r"\endfirsthead", out)
        self.assertIn(r"\endhead", out)
        self.assertIn(f"D17 & Mediação & {d['diretriz']} & {d['indicador']['nome']} " + r"\\", out)
        self.assertIn(r"\end{longtable}", out)
        for sai in ("Critérios", "conformidade", "(A)", "(AA)"):
            self.assertNotIn(sai, out)

    def test_rows_are_escaped(self):
        d = _d17()
        d["diretriz"] = "Texto com & e 100%"
        d["indicador"]["nome"] = "Nome_com_sublinhado"
        out = render_latex([d], categorias_validas())
        self.assertIn(r"Texto com \& e 100\%", out)
        self.assertIn(r"Nome\_com\_sublinhado", out)

    def test_generated_table_is_up_to_date_and_has_forty_rows(self):
        cat = catalogo_de_indicadores()
        out = render_latex(cat["diretrizes"], cat["categorias"])
        self.assertEqual((REPO / "docs" / "catalogo.tex").read_text(encoding="utf-8"), out)
        self.assertEqual(sum(1 for linha in out.splitlines() if linha.startswith("D")), 40)


if __name__ == "__main__":
    unittest.main()
