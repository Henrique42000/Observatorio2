#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Testes do linter de conteudo (E-01) — matriz do Anexo C da spec.

Executar:
  python tests/test_linter.py
"""

import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

RAIZ = Path(__file__).resolve().parent.parent
LINTER = RAIZ / "scripts" / "validar_relatorio.py"
FIXTURE_VAZIO = Path(__file__).resolve().parent / "fixtures" / "dossie_vazio"
VID = "TESTE000001"

_spec = importlib.util.spec_from_file_location("linter", LINTER)
linter = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(linter)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()


def enchimento(n, semente):
    frase = (
        f"O laudo {semente} descreve o fato com ancoragem documental e cronologica, "
        "sem extrapolar o que os autos sustentam e sem confundir alegacao com prova. "
    )
    return (frase * (n // len(frase) + 1))[:n]


def criar_dossie_ok(base):
    base = Path(base)
    for sub in ("dados/meta", "dados/transcripts", "dados/comments", "dados/forense"):
        (base / sub).mkdir(parents=True, exist_ok=True)

    meta = base / "dados/meta" / f"meta_{VID}.json"
    meta.write_text(json.dumps({
        "video_id": VID, "title": "Video de teste", "channel": "Canal de teste",
        "channel_id": "UC0000000000000000000000", "views": 1000, "likes": 100,
        "comment_count_declared": 10, "engagement_rate_pct": 10.0,
        "upload_date": "20260101", "duration_seconds": 60, "subscribers": 10000,
    }, ensure_ascii=False), encoding="utf-8")

    transcript = base / "dados/transcripts" / f"transcript_ts_{VID}.txt"
    falas = [
        (1, "A primeira fala de teste descreve o contexto da reuniao com precisao documental"),
        (10, "A segunda fala de teste registra a sequencia dos acontecimentos narrados"),
        (20, "A terceira fala de teste confirma o horario e o local do encontro"),
        (30, "A quarta fala de teste menciona os documentos exibidos durante a exposicao"),
        (40, "A quinta fala de teste encerra a cronologia com a conclusao do orador"),
    ]
    transcript.write_text(
        "\n".join(f"[00:00:{s:02d}] {t}" for s, t in falas) + "\n", encoding="utf-8")
    comments = base / "dados/comments" / f"comments_{VID}.json"
    comments.write_text("[]", encoding="utf-8")
    forense = base / "dados/forense" / f"forense_{VID}.json"
    forense.write_text(json.dumps({
        "video_id": VID,
        "telemetria": {
            "granularidade": {"resolucao_mediana_seg": 1, "buckets_distintos": 60,
                              "cadencia_valida": True},
            "cadencia_valida": True, "bucket_seg": 60,
        },
        "ach_heuer": {"hipotese_vencedora": "H1: Reacao Popular Organica e Espontanea",
                      "confianca_pct": 70},
    }, ensure_ascii=False), encoding="utf-8")

    hashes = {
        "meta": sha256(meta), "transcript": sha256(transcript),
        "comments": sha256(comments), "forense": sha256(forense),
    }

    linhas_crono = "\n".join(
        f"| `00:00:{s:02d}` | Bloco {i} | *\"{t}\"* | {enchimento(80, f'analise{i}')} |"
        for i, (s, t) in enumerate(falas, 1)
    )

    vol01 = f"""# DOSSIE R000 | VOLUME 01: RELATORIO CENTRAL DE INTELIGENCIA POLITICA
## Video de teste | Canal: Canal de teste

## 1. Sintese Executiva & Painel Box-Drawing

{enchimento(1800, "sintese")}

## 2. Auditoria de Presenca em Estudio & Dinamica Cenica (Anti-Alucinacao)

{enchimento(5000, "cena")}

## 3. Tríade da Análise de Discurso

{enchimento(5000, "triade")}

## 9. Prognostico em Tres Horizontes (D+7, D+30, Pleito 2026)

{enchimento(5000, "prognostico")}

## 10. Registro Metodologico & Box Final

{enchimento(900, "metodo")}
"""
    vol02 = f"""# DOSSIE R000 | VOLUME 02: VERIFICACAO PERICIAL DE FALAS, DOCUMENTOS E PROVAS
## Video de teste | Canal: Canal de teste

## 3. Cronologia do Video & Falas Verbatim (Transcricoes Literais)

| Timestamp | Marcador Fático | Transcrição Literal (*Verbatim*) | Análise Pericial |
| :---: | :--- | :--- | :--- |
{linhas_crono}

{enchimento(3800, "cronologia")}

## 4. Matriz Probatoria Admiralty System (Triangulacao 3V)

| Vértice Probatório | Fato | Evidência | Classificação | Veredito |
| :---: | :--- | :--- | :--- | :---: |
| **V1** | Fato documentado um | Fonte Alfa (2026); Fonte Beta (2026) | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V2** | Fato documentado dois | Fonte Gama (2026); Fonte Delta (2026) | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V3** | Fato interpretado | Transcricao do video | `C3` | 🔴 **[HIPOTESE NAO COMPROVADA]** |

{enchimento(900, "admiralty")}

## 5. Fundamentacao Juridica & Gabarito Penal

{enchimento(6000, "juridico")}

## 6. O Contraditorio & Versao Formal dos Citados

{enchimento(6000, "contraditorio")}
"""
    vol03 = f"""# DOSSIE R000 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO E ENGAGEMENT
## Video de teste | Canal: Canal de teste

## 7. Auditoria de Engajamento & Superchats

{enchimento(400, "engajamento")}

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)

**Qualidade temporal da base (gate da Regra 4):**

| Grandeza | Valor |
| :--- | :--- |
| Resolucao temporal mediana | 1 s |
| Janela de agregacao | 60 s |
| Buckets distintos | 394 |
| Cadencia apta a evidenciar rajada | **SIM** |
| Fundamento | timestamps de segundos reais |

`cadencia_valida = true`

{enchimento(5000, "forense")}
"""
    readme = f"""# DOSSIE R000 — Video de teste
## Canal: Canal de teste | ID: `{VID}`

### ESTRUTURA DO DOSSIE TRIPTICO

| Volume | Arquivo | Conteudo |
| :--- | :--- | :--- |
| **01 — Central** | [`01_RELATORIO_CENTRAL.md`](file:///{base.as_posix()}/01_RELATORIO_CENTRAL.md) | Sintese |
| **02 — Verificacao** | [`02_VERIFICACAO_FALAS_E_DADOS.md`](file:///{base.as_posix()}/02_VERIFICACAO_FALAS_E_DADOS.md) | Verbatim |
| **03 — Forense** | [`03_ANALISE_PUBLICO_E_CHAT.md`](file:///{base.as_posix()}/03_ANALISE_PUBLICO_E_CHAT.md) | Forense |

### CADEIA DE CUSTODIA (SHA-256)

| Arquivo | Hash |
| :--- | :--- |
| [`meta_{VID}.json`](file:///{meta.as_posix()}) | `{hashes['meta']}` |
| [`transcript_ts_{VID}.txt`](file:///{transcript.as_posix()}) | `{hashes['transcript']}` |
| [`comments_{VID}.json`](file:///{comments.as_posix()}) | `{hashes['comments']}` |
| [`forense_{VID}.json`](file:///{forense.as_posix()}) | `{hashes['forense']}` |

### VEREDITO ACH: **H1: Reacao Popular Organica e Espontanea**

### GATE TEMPORAL (Vol. 03): **cadência válida** — resolução de 1 s, janelas de 60 s.

{enchimento(1200, "readme")}
"""
    (base / "01_RELATORIO_CENTRAL.md").write_text(vol01, encoding="utf-8")
    (base / "02_VERIFICACAO_FALAS_E_DADOS.md").write_text(vol02, encoding="utf-8")
    (base / "03_ANALISE_PUBLICO_E_CHAT.md").write_text(vol03, encoding="utf-8")
    (base / "README.md").write_text(readme, encoding="utf-8")
    return base


def rodar(pasta, *args):
    with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as tmp:
        saida = tmp.name
    cmd = [sys.executable, str(LINTER), str(pasta), "--json", saida, *args]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    try:
        with open(saida, "r", encoding="utf-8") as f:
            dados = json.load(f)
    finally:
        Path(saida).unlink(missing_ok=True)
    return res, dados


def status(dados, codigo):
    for c in dados["checks"]:
        if c["codigo"] == codigo:
            return c["status"]
    return None


class TestLinter(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def novo(self, nome="dossie_ok_" + VID):
        return criar_dossie_ok(self.tmp / nome)

    def test_dossie_vazio(self):
        res, dados = rodar(FIXTURE_VAZIO)
        self.assertEqual(res.returncode, 1)
        self.assertLess(dados["score"], 50)
        for codigo in ("C02", "C03", "C04", "C05", "C07"):
            self.assertEqual(status(dados, codigo), "falha", codigo)

    def test_dossie_ok(self):
        base = self.novo()
        res, dados = rodar(base)
        self.assertEqual(res.returncode, 0, res.stdout)
        self.assertGreaterEqual(dados["score"], 90)
        self.assertEqual(dados["falhas_duras"], [])
        self.assertEqual(status(dados, "C10"), "ok")
        self.assertEqual(status(dados, "C12"), "ok")

    def test_hash_ruim(self):
        base = self.novo()
        meta = base / "dados/meta" / f"meta_{VID}.json"
        meta.write_text(meta.read_text(encoding="utf-8") + " ", encoding="utf-8")
        res, dados = rodar(base)
        self.assertEqual(res.returncode, 1)
        self.assertEqual(status(dados, "C04"), "falha")

    def test_link_quebrado(self):
        base = self.novo()
        readme = base / "README.md"
        readme.write_text(
            readme.read_text(encoding="utf-8")
            + f"\n[quebrado](file:///{base.as_posix()}/nao_existe_xyz.json)\n",
            encoding="utf-8")
        res, dados = rodar(base)
        self.assertEqual(res.returncode, 1)
        self.assertEqual(status(dados, "C05"), "falha")

    def test_sem_gate(self):
        base = self.novo()
        vol03 = base / "03_ANALISE_PUBLICO_E_CHAT.md"
        texto = vol03.read_text(encoding="utf-8")
        texto = re.sub(r"(?ms)^### Camada 1:.*?`cadencia_valida = true`\n", "", texto)
        vol03.write_text(texto, encoding="utf-8")
        res, dados = rodar(base)
        self.assertEqual(res.returncode, 1)
        self.assertEqual(status(dados, "C07"), "falha")

    def test_c07_gate_nao_auditado(self):
        cfg = linter.carregar_config()
        d = SimpleNamespace(
            textos={linter.VOL03: "## 8. Protocolo\n\nGate nao auditado: JSON sem campo de cadencia.\n"},
            json_dados=lambda sub, pref: ({"telemetria": {}}, None),
        )
        self.assertEqual(linter.check_c07(d, cfg).status, "ok")

    def test_c07_gate_nao_auditado_sem_rotulo(self):
        cfg = linter.carregar_config()
        d = SimpleNamespace(
            textos={linter.VOL03: "## 8. Protocolo\n\nSem qualquer mencao temporal.\n"},
            json_dados=lambda sub, pref: ({"telemetria": {}}, None),
        )
        self.assertEqual(linter.check_c07(d, cfg).status, "falha")

    def test_ach_divergente(self):
        base = self.novo()
        readme = base / "README.md"
        readme.write_text(
            readme.read_text(encoding="utf-8").replace(
                "H1: Reacao Popular Organica e Espontanea",
                "H3: Operacao de Influencia Coordenada"),
            encoding="utf-8")
        res, dados = rodar(base)
        self.assertEqual(res.returncode, 1)
        self.assertEqual(status(dados, "C08"), "falha")

    def test_tabela_quebrada(self):
        base = self.novo()
        vol01 = base / "01_RELATORIO_CENTRAL.md"
        vol01.write_text(
            vol01.read_text(encoding="utf-8")
            + "\n| A | B |\n| :--- | :--- |\n| 1 | 2 | 3 |\n",
            encoding="utf-8")
        res, dados = rodar(base)
        self.assertEqual(res.returncode, 0, res.stdout)
        self.assertEqual(status(dados, "C11"), "alerta")
        self.assertGreaterEqual(dados["score"], 90)

    def test_citacao_falsa(self):
        base = self.novo()
        vol02 = base / "02_VERIFICACAO_FALAS_E_DADOS.md"
        texto = vol02.read_text(encoding="utf-8")
        texto = texto.replace(
            "A primeira fala de teste descreve o contexto da reuniao com precisao documental",
            "Uma frase completamente inventada que nao aparece em lugar nenhum da transcricao")
        texto = texto.replace(
            "A segunda fala de teste registra a sequencia dos acontecimentos narrados",
            "Outra invencao sem qualquer correspondencia com o audio original do video")
        vol02.write_text(texto, encoding="utf-8")
        res, dados = rodar(base)
        self.assertEqual(res.returncode, 1)
        self.assertEqual(status(dados, "C10"), "falha")

    def test_legado_valido(self):
        p = self.tmp / "relatorio_antigo.md"
        p.write_text(
            "# Relatorio antigo\n\n"
            "| Metrica | Valor |\n| :--- | :--- |\n| A | 1 |\n| B | 2 |\n\n"
            "Texto suficiente para um relatorio legado.\n"
            f"[repo](file:///{(RAIZ / 'README.md').as_posix()})\n",
            encoding="utf-8")
        res, dados = rodar(p)
        self.assertEqual(res.returncode, 0, res.stdout)
        self.assertEqual(dados["modo"], "legacy")
        self.assertEqual(dados["falhas_duras"], [])

    def _dossie_real(self, prefixo):
        return next((RAIZ / "relatorios").glob(prefixo + "_*"))

    def test_r206_r207_tier_s(self):
        for prefixo in ("R206", "R207"):
            pasta = self._dossie_real(prefixo)
            res, dados = rodar(pasta)
            self.assertEqual(res.returncode, 0, f"{prefixo}: {res.stdout[-1200:]}")
            self.assertGreaterEqual(dados["score"], 90, prefixo)
            self.assertEqual(dados["falhas_duras"], [], prefixo)

    def test_r207_sem_gate(self):
        origem = self._dossie_real("R207")
        destino = self.tmp / origem.name
        shutil.copytree(origem, destino)
        vol03 = destino / "03_ANALISE_PUBLICO_E_CHAT.md"
        texto = vol03.read_text(encoding="utf-8")
        texto = re.sub(r"(?ms)^### Camada 1:.*?`cadencia_valida = false`\n", "", texto)
        texto = re.sub(r"(?ms)^### 10\.7 .*?(?=^### 10\.8|\Z)", "", texto)
        vol03.write_text(texto, encoding="utf-8")
        res, dados = rodar(destino)
        self.assertEqual(res.returncode, 1)
        self.assertEqual(status(dados, "C07"), "falha")


if __name__ == "__main__":
    unittest.main(verbosity=2)
