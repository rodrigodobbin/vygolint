#!/usr/bin/env python3
"""Validate an avaliacao.yaml against the vygolint catalog and write relatorio.md, relatorio.html and resultado.yaml.

With --status, only say how many indicators are filled in and which one comes next; nothing is validated or written.

Values, coverage, category indices and the profile follow docs/regras.md."""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from vygolint_catalog.andamento import render_status, status_avaliacao  # noqa: E402
from vygolint_catalog.indicadores import load_indicadores  # noqa: E402
from vygolint_catalog.relatorio import build_relatorio, resumo_do_perfil  # noqa: E402

REPO = Path(__file__).resolve().parent.parent


def relatorio(args):
    out = Path(args.out) if args.out else Path(args.avaliacao).resolve().parent
    avisos, resultado = [], {}
    errors = build_relatorio(args.avaliacao, args.catalog, out, strict=args.strict, warnings=avisos, resultado=resultado)
    if errors:
        for e in errors:
            print(e, file=sys.stderr)
        motivo = " (--strict: avisos contam como erro)" if args.strict and errors == avisos else ""
        print(f"{len(errors)} erro(s){motivo}. Nada foi gerado.", file=sys.stderr)
        return 1
    for a in avisos:
        print(a, file=sys.stderr)
    sufixo = f" ({len(avisos)} aviso{'s' if len(avisos) != 1 else ''})" if avisos else ""
    print(
        f"OK: perfil de 12 categorias, {resumo_do_perfil(resultado['res'])} -> {out}/relatorio.md, "
        f"{out}/relatorio.html, {out}/resultado.yaml{sufixo}"
    )
    return 0


def status(args):
    import yaml

    caminho = Path(args.avaliacao)
    catalog, errors = load_indicadores(args.catalog)
    if errors:
        for e in errors:
            print(e, file=sys.stderr)
        return 1
    try:
        av = yaml.safe_load(caminho.read_text(encoding="utf-8"))
    except OSError as exc:
        print(f"{caminho.name}: não foi possível ler o arquivo: {exc}", file=sys.stderr)
        return 1
    except yaml.YAMLError as exc:
        print(f"{caminho.name}: YAML inválido: {str(exc).splitlines()[0]}", file=sys.stderr)
        return 1
    inventario = caminho.resolve().parent / "inventario.md"
    texto = inventario.read_text(encoding="utf-8") if inventario.is_file() else None
    print(render_status(status_avaliacao(av, catalog, inventario=texto)), end="")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("avaliacao", help="caminho de avaliacao.yaml")
    parser.add_argument("--catalog", default=str(REPO / "catalog"))
    parser.add_argument("--out", default=None, help="pasta de saída (padrão: pasta do avaliacao.yaml)")
    parser.add_argument("--strict", action="store_true", help="trata avisos do lint de provas como erro")
    parser.add_argument("--status", action="store_true", help="só mostra quantos indicadores estão preenchidos e qual é o próximo; não valida nem gera nada")
    args = parser.parse_args(argv)
    return status(args) if args.status else relatorio(args)


if __name__ == "__main__":
    sys.exit(main())
