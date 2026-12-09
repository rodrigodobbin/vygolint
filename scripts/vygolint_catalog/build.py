"""Load, validate and render the whole catalog."""

from pathlib import Path

from .indicadores import load_indicadores
from .render_indicadores import render_latex, render_markdown


def build(catalog_dir, docs_dir):
    """Return a list of errors. On success (empty list) writes catalogo.md and catalogo.tex."""
    docs_dir = Path(docs_dir)
    catalog, errors = load_indicadores(catalog_dir)
    if errors:
        return errors
    docs_dir.mkdir(parents=True, exist_ok=True)
    (docs_dir / "catalogo.md").write_text(
        render_markdown(
            catalog["diretrizes"],
            catalog["categorias"],
            catalog["glossario"],
            catalog["vocabulario"],
            catalog["schema"]["indicador"]["ficha"]["do_metodo"],
        ),
        encoding="utf-8",
    )
    (docs_dir / "catalogo.tex").write_text(render_latex(catalog["diretrizes"], catalog["categorias"]), encoding="utf-8")
    return []


def contagem(catalog_dir):
    """Number of guideline files (one indicator each) in a catalog directory, without validating."""
    return len(list(Path(catalog_dir).glob("D*.yaml")))
