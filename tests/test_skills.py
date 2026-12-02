import re
import unittest

import yaml

from helpers import REPO, avaliacao_de_indicadores, catalogo_de_indicadores

SKILLS = ("using-vygolint", "vygolint-avaliar", "vygolint-indicador", "vygolint-video")
CLAUSULA = (
    "O resultado de uma avaliação vygolint mede a aderência do jogo aos indicadores do vygolint, "
    "derivados das diretrizes de Carvalho (2020), "
    "e não classifica o jogo como sociointeracionista."
)
_FM = re.compile(r"^---\n(.*?)\n---\n", re.S)


def _frontmatter(texto):
    m = _FM.match(texto)
    assert m, "sem frontmatter"
    return dict(l.split(":", 1) for l in m.group(1).splitlines() if ":" in l)


class SkillsTest(unittest.TestCase):
    def _ler(self, nome):
        return (REPO / "skills" / nome / "SKILL.md").read_text(encoding="utf-8")

    def test_all_skills_exist_with_frontmatter(self):
        for nome in SKILLS:
            with self.subTest(nome=nome):
                fm = _frontmatter(self._ler(nome))
                self.assertEqual(fm["name"].strip(), nome)
                self.assertTrue(fm["description"].strip())
                self.assertTrue(fm["description"].strip().startswith("Use when"), fm["description"])

    def test_no_other_entries_in_skills_dir(self):
        pastas = sorted(p.name for p in (REPO / "skills").iterdir() if not p.name.startswith("."))
        self.assertEqual(pastas, sorted(SKILLS))
        self.assertFalse((REPO / "skills" / ".gitkeep").exists())

    def test_clause_in_every_skill(self):
        for nome in SKILLS:
            with self.subTest(nome=nome):
                self.assertIn(CLAUSULA, self._ler(nome))

    def test_avaliar_runs_the_script_and_never_computes_values(self):
        t = self._ler("vygolint-avaliar")
        self.assertIn("scripts/vygolint_report.py", t)
        self.assertIn("avaliacao.yaml", t)
        self.assertIn("vygolint-indicador", t)
        self.assertIn("vygolint-video", t)
        self.assertIn("nunca calcula", t)

    def test_avaliar_starts_from_the_scaffold_and_reads_lint_warnings(self):
        t = self._ler("vygolint-avaliar")
        for trecho in ("scripts/vygolint_scaffold.py", "--artefato", "PREENCHER", "--force", "aviso", "--strict"):
            self.assertIn(trecho, t)
        self.assertIn("vygolint_scaffold.py", self._ler("using-vygolint"))
        self.assertIn("vygolint_scaffold.py", self._ler("vygolint-indicador"))

    def test_avaliar_explains_folder_scope(self):
        t = self._ler("vygolint-avaliar")
        for trecho in ("Uma pasta põe no escopo todos os arquivos dentro dela", "--externa", "fontes_externas",
                       "fora dos artefatos", "sem registro_video nem prova", "inventario.md"):
            self.assertIn(trecho, t)
        self.assertIn("contexto.artefatos", self._ler("vygolint-indicador"))

    def test_avaliar_fills_the_inventory_skeleton(self):
        t = self._ler("vygolint-avaliar")
        for trecho in ("Preencha `<pasta>/inventario.md`", "`Classificação`", "documento equivalente", "não conta",
                       "sem classificação no inventario.md", "aviso inventario: ainda contém PREENCHER"):
            self.assertIn(trecho, t)

    def test_indicador_rules(self):
        t = self._ler("vygolint-indicador")
        for trecho in ("justificativa_conflito", "resultado_adotado", "as duas fontes divergiram", "vale o código",
                       "total: desconhecido", "fontes: {}", "fora_do_contexto", "observacao", "provas",
                       "Você não atribui valor", "docs/regras.md"):
            self.assertIn(trecho, t)

    def test_indicador_covers_the_cases_the_pilot_found(self):
        t = self._ler("vygolint-indicador")
        for trecho in (
            "o total é conhecido (o inventário traz a lista e a prova)",
            "o total não é conhecido, mas o inventário lista unidades que existem",
            "Registre na `observacao` da unidade o que a fonte mostrou dos componentes que se decidem",
            "A `observacao` da entrada é opcional aqui",
            "nome curto da segunda coluna da tabela do inventário",
            "`fora_dos_trechos` e `declarado` levam `prova` (um texto)",
            "quando a gravação percorre o jogo do início ao fim",
        ):
            self.assertIn(trecho, t)
        self.assertIn("Cada item tem um nome curto (segunda coluna)", self._ler("vygolint-avaliar"))

    def test_clause_matches_the_one_the_report_prints(self):
        from vygolint_catalog.render_indicadores import CLAUSULA as do_relatorio

        self.assertEqual(CLAUSULA, do_relatorio)

    def test_no_wording_of_the_grade_model_is_left(self):
        proibido = re.compile(
            r"nao_avaliado|nao_atendido|grau:|gradu|Dnn\.k|D\d\d\.\d|43 (critérios|entradas)|níveis A|nível [A]{1,3}\b|"
            r"docs/conformidade\.md|vygolint-criterio|bloqueio|relatório de conformidade|expressa conformidade"
        )
        for nome in SKILLS:
            for n, linha in enumerate(self._ler(nome).splitlines(), start=1):
                with self.subTest(nome=nome, linha=n):
                    self.assertIsNone(proibido.search(linha), linha)

    def test_yaml_examples_of_the_skills_validate(self):
        from vygolint_catalog.avaliacao import validate_avaliacao

        cat = catalogo_de_indicadores()
        vistos = 0
        for nome in ("vygolint-indicador", "vygolint-avaliar"):
            for bloco in re.findall(r"```yaml\n(.*?)```", self._ler(nome), re.S):
                entradas = yaml.safe_load("indicadores:\n" + bloco)["indicadores"]
                av = avaliacao_de_indicadores(sala="D22" not in entradas)
                av["indicadores"].update(entradas)
                with self.subTest(nome=nome, ids=list(entradas)):
                    self.assertEqual(validate_avaliacao(av, cat), [])
                vistos += len(entradas)
        self.assertGreaterEqual(vistos, 8)

    def test_video_example_is_valid_yaml_with_the_time_fields(self):
        t = self._ler("vygolint-video")
        registro = yaml.safe_load(re.search(r"```yaml\n(video: .*?)```", t, re.S).group(1))
        passivos = [e for e in registro["eventos"] if e["tipo"] == "passivo"]
        self.assertTrue(passivos and all("comprimento" in e for e in passivos))

        def seg(ts):
            h, m, s_ = (int(x) for x in ts.split(":"))
            return h * 3600 + m * 60 + s_

        gravado = sum(seg(e["fim"]) - seg(e["t"]) for e in passivos)
        avaliado = seg(registro["fim_do_desfecho"]) - seg(registro["inicio_do_jogo"])
        self.assertLessEqual(seg(registro["fim_do_desfecho"]), seg(registro["duracao"]))
        self.assertEqual(registro["tempo_fora_dos_trechos_passivos"], avaliado - gravado)
        self.assertIn(registro["percorre_o_jogo_inteiro"], ("sim", "nao", True, False))
        for trecho in ("comprimento integral", "tempo_fora_dos_trechos_passivos", "nao_determinado", "transicao", "selecao"):
            self.assertIn(trecho, t)

    def test_video_format(self):
        t = self._ler("vygolint-video")
        for trecho in ("ffmpeg", "ffprobe", "registro_video.yaml", "eventos", "hh:mm:ss"):
            self.assertIn(trecho, t)

    def test_video_reads_contact_sheets(self):
        t = self._ler("vygolint-video")
        for trecho in ("fps=1,scale=640:-2", "tile=4x5", "tile=5x6", "folhas/f%03d.png", "gt(scene,0.4)", "gt(scene,0.2)",
                       "-frames:v 1", "fps=1/5"):
            self.assertIn(trecho, t)
        # recent ffmpeg rejects -vsync: no command in the skill may pass it
        for bloco in re.findall(r"```bash\n(.*?)```", t, re.S) + re.findall(r"`([^`\n]*ffmpeg[^`\n]*)`", t):
            self.assertNotIn("-vsync", bloco)

    def test_video_measures_audio_and_never_installs_a_recognizer(self):
        t = self._ler("vygolint-video")
        for trecho in ("scripts/vygolint_audio.py", "registro_audio_<nome>.yaml", "trechos_com_som", "som: inicia",
                       "nao | inicia | continua", "fala:", "command -v whisper", "não instale nada por conta própria",
                       "--transcricao", "--output_format json", "-ac 1 -ar 16000", "falas_descartadas", "`falas: []`"):
            self.assertIn(trecho, t)
        c = self._ler("vygolint-indicador")
        for trecho in ("`som: nao`", "`som: inicia`", "`som: continua`", "`fala`"):
            self.assertIn(trecho, c)
        self.assertIn("registro_audio_<nome>.yaml", self._ler("vygolint-avaliar"))
        self.assertIn("vygolint_audio.py", self._ler("using-vygolint"))

    def test_avaliar_describes_the_subagent_mode(self):
        t = self._ler("vygolint-avaliar")
        for trecho in ("Passo 3 em partes, com subagentes", "scripts/vygolint_juntar.py", "<pasta>/partes/<nome>.yaml",
                       "achados", "Agrupe as categorias pequenas", "skills/vygolint-indicador/SKILL.md",
                       "docs/experimentos/2026-11-06-subagente-por-categoria.md"):
            self.assertIn(trecho, t)
        self.assertTrue((REPO / "docs" / "experimentos" / "2026-11-06-subagente-por-categoria.md").exists())

    def test_avaliar_resumes_with_status_and_delivers_with_strict(self):
        t = self._ler("vygolint-avaliar")
        for trecho in ("--status", "Próximo: Dnn (categoria)", "A execução final foi", "--strict` e saiu `OK`",
                       "não entregue aviso sem explicação"):
            self.assertIn(trecho, t)
        self.assertIn("--status", self._ler("using-vygolint"))

    def test_avaliar_and_using_point_to_the_diff_script(self):
        t = self._ler("vygolint-avaliar")
        for trecho in ("### Reavaliação", "scripts/vygolint_diff.py", "comparacao.md", "o diff mostra o quê, não o porquê"):
            self.assertIn(trecho, t)
        self.assertIn("scripts/vygolint_diff.py", self._ler("using-vygolint"))

    def test_indicador_separates_not_seen_from_not_met(self):
        t = self._ler("vygolint-indicador")
        for trecho in ("não escreva `false` por falta de evidência", "reduz a cobertura", "reduz o valor",
                       "o vídeo registra presença, e não ausência", "não tudo o que o jogo oferece",
                       "Não invente item para evitar o zero", "só vale com prova"):
            self.assertIn(trecho, t)

    def test_scripts_run_with_the_detected_interpreter(self):
        for nome in SKILLS:
            with self.subTest(nome=nome):
                t = self._ler(nome)
                self.assertNotIn('python3 "${VYGOLINT_ROOT}/scripts/', t)
                self.assertNotIn('python3 -c "import sys, yaml', t)
        self.assertIn('"${VYGOLINT_PYTHON}" "${VYGOLINT_ROOT}/scripts/vygolint_report.py"', self._ler("vygolint-avaliar"))
        u = self._ler("using-vygolint")
        for trecho in ("VYGOLINT_PYTHON", "VYGOLINT_FFMPEG", "VYGOLINT_TRANSCRITOR", "não instale nada por conta própria"):
            self.assertIn(trecho, u)

    def test_using_points_to_everything(self):
        t = self._ler("using-vygolint")
        for trecho in ("vygolint-avaliar", "vygolint-indicador", "vygolint-video", "catalog/", "docs/regras.md", "VYGOLINT_ROOT"):
            self.assertIn(trecho, t)
        self.assertLess(len(t.splitlines()), 60)
