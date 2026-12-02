#!/usr/bin/env python3
"""Recalculate the profile of an avaliacao.yaml under alternative rules and write the comparison in Markdown.

The alternatives are the ones a pilot has to test (docs/regras.md fixes the first of each pair): indicator
with no evidence counting 0 or left out of the mean; arithmetic or geometric mean; equal weight per
category or per indicator. Nothing here changes the report: it only measures how much the profile
depends on each choice.
"""

import argparse
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

from vygolint_catalog.avaliacao import load_avaliacao, validate_avaliacao  # noqa: E402
from vygolint_catalog.calculo import calcular  # noqa: E402
from vygolint_catalog.indicadores import load_indicadores  # noqa: E402
from vygolint_catalog.sensibilidade import analisar, render_sensibilidade  # noqa: E402

REPO = Path(__file__).resolve().parent.parent


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("avaliacao", help="caminho de avaliacao.yaml")
    parser.add_argument("--catalog", default=str(REPO / "catalog"))
    parser.add_argument("--out", default=None, help="grava a análise em Markdown neste arquivo (padrão: imprime)")
    args = parser.parse_args(argv)

    catalog, errors = load_indicadores(args.catalog)
    if not errors:
        try:
            av = load_avaliacao(args.avaliacao)
        except OSError as exc:
            errors = [f"{args.avaliacao}: não foi possível ler o arquivo: {exc}"]
        except (yaml.YAMLError, ValueError) as exc:
            errors = [f"{args.avaliacao}: YAML inválido: {exc}"]
        else:
            errors = validate_avaliacao(av, catalog)
    if errors:
        for e in errors:
            print(e, file=sys.stderr)
        print(f"{len(errors)} erro(s). Nada foi gerado.", file=sys.stderr)
        return 1
    texto = render_sensibilidade(analisar(calcular(av, catalog)), av["jogo"])
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(texto, encoding="utf-8")
        print(f"OK: análise de sensibilidade em {out}")
    else:
        print(texto, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
