#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
  VALIDADOR DE CONTEUDO DOS DOSSIES — OBSERVATORIO 2026
  scripts/validar_relatorio.py  |  motor de lint v2.0
================================================================================
Audita o CONTEUDO dos dossies tripticos, nao apenas os cabecalhos. Cada volume
tem um mapa de secoes obrigatorias, piso de corpo e verificacoes proprias.

USO
  python scripts/validar_relatorio.py <pasta_do_dossie>
  python scripts/validar_relatorio.py <pasta_do_dossie> --strict
  python scripts/validar_relatorio.py <pasta_do_dossie> --json saida.json
  python scripts/validar_relatorio.py <pasta_do_dossie> --no-hashes
  python scripts/validar_relatorio.py <relatorio_plano.md> --legacy
  python scripts/validar_relatorio.py --todos [--json saida.json]

CODIGOS DE RETORNO
  0  aprovado: nenhuma falha dura e score >= 75 (com --strict, exige Tier S)
  1  reprovado: falha dura, score < 75, ou --strict sem Tier S
  2  erro de uso: caminho inexistente ou argumentos invalidos
  3  erro interno nao tratado

REGRAS
  - Tier S exige score >= 90 E nenhuma falha dura. Falha dura reprova mesmo
    com soma alta.
  - C10 (citacao x transcricao) so vira falha dura quando mais de 20% das
    citacoes verificaveis ficam abaixo do limiar; abaixo disso e alerta.
  - Alerta desconta metade do peso; falha desconta o peso inteiro.
  - --no-hashes ignora C04 e retira o peso do denominador.
  - --legacy aplica somente C03/C05/C06/C11/C14 a relatorios planos antigos.

CONFIGURACAO
  config/linter.json — pesos, falhas duras, pisos por secao e limiares.
================================================================================
"""

import argparse
import glob
import hashlib
import json
import os
import re
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import unquote, urlparse

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

VERSAO = "2.0"
RAIZ = Path(__file__).resolve().parent.parent
CONFIG_PATH = RAIZ / "config" / "linter.json"

VOL01 = "01_RELATORIO_CENTRAL.md"
VOL02 = "02_VERIFICACAO_FALAS_E_DADOS.md"
VOL03 = "03_ANALISE_PUBLICO_E_CHAT.md"
README = "README.md"
VOLUMES = [VOL01, VOL02, VOL03]

CONFIG_PADRAO = {
    "versao": 1,
    "pesos": {
        "C01": 15, "C02": 10, "C03": 5, "C04": 10,
        "C05": 5, "C06": 3, "C07": 8, "C08": 8,
        "C09": 5, "C10": 10, "C11": 5, "C12": 6,
        "C13": 3, "C14": 2, "C15": 5, "C16": 0, "C17": 6,
    },
    "falhas_duras": ["C01", "C02", "C03", "C04", "C05", "C06", "C07", "C08", "C16"],
    "secoes": {
        VOL01: {"1": 1500, "2": 1200, "3": 1200, "9": 1200, "10": 800},
        VOL02: {"3": 4000, "4": 1200, "5": 1200, "6": 1200},
        VOL03: {"7": 350, "8": 1200},
    },
    "tamanho_total_minimo_kb": 40,
    "timestamps_minimos": 5,
    "janela_citacao_seg": 15,
    "limiar_citacao": 0.90,
    "fracao_citacao_reprovada": 0.20,
    "legacy": {
        "checks": ["C03", "C05", "C06", "C11", "C14"],
        "falhas_duras": ["C05", "C06"],
    },
}

TITULOS = {
    "C01": "Estrutura por volume",
    "C02": "Corpo minimo por secao",
    "C03": "Sem placeholders nem campos vazios",
    "C04": "Hashes SHA-256 da custodia",
    "C05": "Links file:/// resolvem",
    "C06": "UTF-8 valido e sem U+FFFD",
    "C07": "Gate temporal divulgado no Volume 03",
    "C08": "Veredito do README x ACH do JSON",
    "C09": "Timestamps do Volume 02 dentro da duracao",
    "C10": "Citacao verbatim x transcricao",
    "C11": "Tabelas com colunas consistentes",
    "C12": "Matriz Admiralty com tag e A1 sustentado",
    "C13": "Secoes nao duplicadas entre volumes",
    "C14": "Tamanho total minimo",
    "C15": "README completo (estrutura, custodia, veredito, gate)",
    "C16": "Saida JSON auditavel",
    "C17": "Comentarios publicados (secao 11 do Volume 03)",
}

HASH_RE = re.compile(r"\b[a-fA-F0-9]{64}\b")
LINK_RE = re.compile(r"\]\((file:///[^)\s]+)\)")
CODE_FILE_RE = re.compile(r"`([^`\n]+\.(?:json|jsonl|txt|wav|vtt|md|csv))`")
SEC_RE = re.compile(r"(?m)^##\s+(\d+)\.\s*(.*)$")
TS_RE = re.compile(r"\b(\d{1,2}):(\d{2}):(\d{2})\b")
TAG_RE = re.compile(r"[🟢🟡🔴🔵⚪]")
FENCE_RE = re.compile(r"^\s*```")
SEP_RE = re.compile(r"^\s*\|[\s:|-]+\|\s*$")
SIC_RE = re.compile(r"\[sic\]|\(sic\)", re.IGNORECASE)


def carregar_config():
    cfg = json.loads(json.dumps(CONFIG_PADRAO))
    if CONFIG_PATH.exists():
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                externo = json.load(f)
            for k, v in externo.items():
                if isinstance(v, dict) and isinstance(cfg.get(k), dict):
                    cfg[k].update(v)
                else:
                    cfg[k] = v
        except Exception as e:
            print(f"[!] config/linter.json invalida ({e}); usando padroes.", file=sys.stderr)
    return cfg


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()


def normalizar(texto):
    texto = unicodedata.normalize("NFKD", texto or "")
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    texto = texto.lower()
    texto = SIC_RE.sub(" ", texto)
    texto = re.sub(r"[^a-z0-9]+", " ", texto)
    return re.sub(r"\s+", " ", texto).strip()


def split_sections(texto):
    out = {}
    matches = list(SEC_RE.finditer(texto))
    for i, m in enumerate(matches):
        fim = matches[i + 1].start() if i + 1 < len(matches) else len(texto)
        out.setdefault(m.group(1), (m.group(2).strip(), texto[m.end():fim]))
    return out


def resolver_link(link):
    try:
        p = unquote(urlparse(link).path)
    except Exception:
        return None
    if re.match(r"^/[A-Za-z]:", p):
        p = p[1:]
    return Path(p)


def resolver_arquivo(nome):
    nome = (nome or "").strip().strip("`").strip()
    if not nome:
        return None
    p = Path(nome)
    if p.is_absolute() and p.exists():
        return p
    cand = RAIZ / nome
    if cand.exists():
        return cand
    for sub in ("dados/meta", "dados/transcripts", "dados/comments",
                "dados/forense", "dados/live", "dados", "."):
        c = RAIZ / sub / nome
        if c.exists():
            return c
    return None


def extrair_video_id(nome):
    m = re.search(r"_([A-Za-z0-9_-]{11})$", nome)
    return m.group(1) if m else None


def contar_fontes(celula):
    partes = re.split(r";|,| e (?=[A-ZÀ-Ú])", celula or "")
    nomes = set()
    for p in partes:
        p = re.sub(r"[`*_]", "", p).strip()
        if not p:
            continue
        if re.match(r"^(com base|apenas|somente|nao localizado|não localizado|sem fonte)", p, re.I):
            continue
        nome = re.split(r"\s*\(|\s*\[|\s+\d", p)[0].strip(" .")
        if not nome:
            continue
        chave = normalizar(nome)
        if not chave or chave in {"e", "de", "da", "do"}:
            continue
        nomes.add(chave)
    return len(nomes)


class Check:
    def __init__(self, codigo, peso, hard):
        self.codigo = codigo
        self.titulo = TITULOS[codigo]
        self.peso = int(peso)
        self.hard = bool(hard)
        self.status = "ok"
        self.detalhes = []

    def ok(self, msg=None):
        if msg:
            self.detalhes.append(msg)

    def alerta(self, msg):
        if self.status != "falha":
            self.status = "alerta"
        self.detalhes.append(msg)

    def falha(self, msg):
        self.status = "falha"
        self.detalhes.append(msg)

    def ignorar(self, msg):
        if self.status == "ok":
            self.status = "ignorado"
        self.detalhes.append(msg)

    def obtido(self):
        if self.status == "ok":
            return self.peso
        if self.status == "alerta":
            return self.peso // 2
        return 0

    def to_dict(self):
        return {
            "codigo": self.codigo,
            "titulo": self.titulo,
            "peso": self.peso,
            "obtido": self.obtido(),
            "status": self.status,
            "falha_dura": bool(self.hard and self.status == "falha"),
            "detalhes": self.detalhes[:18],
        }


class Dossie:
    def __init__(self, pasta, cfg, sem_hashes=False):
        self.pasta = Path(pasta)
        self.nome = self.pasta.name
        self.cfg = cfg
        self.sem_hashes = sem_hashes
        self.vid = extrair_video_id(self.nome)
        self.textos = {}
        self.bytes = {}
        self.erros_utf8 = {}
        for nome in VOLUMES + [README]:
            p = self.pasta / nome
            if not p.is_file():
                continue
            self.bytes[nome] = p.read_bytes()
            try:
                self.textos[nome] = self.bytes[nome].decode("utf-8")
            except UnicodeDecodeError as e:
                self.erros_utf8[nome] = str(e)
                self.textos[nome] = self.bytes[nome].decode("utf-8", errors="replace")
        self.tudo = "\n\n".join(self.textos.get(n, "") for n in VOLUMES + [README])
        self.secoes = {n: split_sections(self.textos.get(n, "")) for n in VOLUMES}

    def json_dados(self, sub, prefixo):
        if not self.vid:
            return None, None
        rel = Path("dados") / sub / f"{prefixo}_{self.vid}.json"
        for raiz in (self.pasta, RAIZ):
            p = raiz / rel
            if p.is_file():
                try:
                    with open(p, "r", encoding="utf-8") as f:
                        return json.load(f), p
                except Exception:
                    return None, p
        return None, self.pasta / rel


def check_c01(d, cfg):
    c = Check("C01", cfg["pesos"]["C01"], "C01" in cfg["falhas_duras"])
    for nome, mapa in cfg["secoes"].items():
        secs = d.secoes.get(nome, {})
        faltando = [f"§{n}" for n in mapa if n not in secs]
        if faltando:
            c.falha(f"{nome}: faltam {', '.join(faltando)}")
    readme = d.textos.get(README, "")
    tem_tabela = bool(re.search(r"(?m)^\|[^\n]+\|\r?\n\|[\s:|-]+\|", readme))
    tem_custodia = "SHA-256" in readme.upper() and bool(HASH_RE.search(readme))
    tem_veredito = "VEREDITO ACH" in readme.upper()
    if not (tem_tabela and tem_custodia and tem_veredito):
        c.falha(
            "README sem "
            + ", ".join(x for x, ok in (
                ("tabela de estrutura", tem_tabela),
                ("custodia SHA-256", tem_custodia),
                ("veredito ACH", tem_veredito),
            ) if not ok)
        )
    return c


def check_c02(d, cfg):
    c = Check("C02", cfg["pesos"]["C02"], "C02" in cfg["falhas_duras"])
    for nome, mapa in cfg["secoes"].items():
        secs = d.secoes.get(nome, {})
        for num, piso in mapa.items():
            if num not in secs:
                continue
            body = secs[num][1]
            if len(body) < piso:
                c.falha(f"{nome} §{num}: {len(body)} chars < piso {piso}")
    return c


def check_c03(d, cfg):
    c = Check("C03", cfg["pesos"]["C03"], "C03" in cfg["falhas_duras"])
    padroes = [
        (re.compile(r"\[PENDENTE", re.I), "[PENDENTE]"),
        (re.compile(r"\brXXX\b"), "rXXX"),
        (re.compile(r"\?\?\?"), "???"),
    ]
    for nome, texto in d.textos.items():
        for rx, rotulo in padroes:
            ocorrencias = [m.start() for m in rx.finditer(texto)]
            if ocorrencias:
                linha = texto.count("\n", 0, ocorrencias[0]) + 1
                c.falha(f"{nome}:{linha} contem {rotulo} ({len(ocorrencias)}x)")
    ficha = re.search(r"(?ms)^###\s+FICHA TECNICA.*?(?=^---\s*$|\Z)", d.textos.get(VOL01, ""))
    if ficha:
        for linha in ficha.group(0).splitlines():
            if not linha.strip().startswith("|") or SEP_RE.match(linha):
                continue
            celulas = [x.strip() for x in linha.strip().strip("|").split("|")]
            if len(celulas) >= 2 and celulas[1] in {"", "?", "???", "—", "-"}:
                c.falha(f"{VOL01}: ficha tecnica com campo vazio em '{celulas[0]}'")
    return c


def coletar_custodia(d):
    pares = {}
    conflitos = []
    nao_resolvidos = []
    for nome, texto in d.textos.items():
        for linha in texto.splitlines():
            hashes = HASH_RE.findall(linha)
            if not hashes:
                continue
            links = LINK_RE.findall(linha)
            candidatos = []
            if links:
                candidatos = [resolver_link(l) for l in links]
            else:
                nomes = CODE_FILE_RE.findall(linha)
                candidatos = [resolver_arquivo(n) for n in nomes]
            if not candidatos:
                continue
            if len(candidatos) != len(hashes):
                if len(hashes) == 1 and len(candidatos) > 1:
                    candidatos = candidatos[:1]
                else:
                    continue
            for path, h in zip(candidatos, hashes):
                if path is None:
                    nao_resolvidos.append(linha.strip()[:120])
                    continue
                chave = str(path.resolve())
                h = h.lower()
                if chave in pares and pares[chave] != h:
                    conflitos.append(f"{path.name}: {pares[chave][:12]}... x {h[:12]}...")
                pares[chave] = h
    return pares, conflitos, nao_resolvidos


def check_c04(d, cfg):
    c = Check("C04", cfg["pesos"]["C04"], "C04" in cfg["falhas_duras"])
    if d.sem_hashes:
        c.ignorar("--no-hashes: custodia nao recalculada")
        return c
    pares, conflitos, nao_resolvidos = coletar_custodia(d)
    if not pares:
        c.falha("nenhum par arquivo/hash SHA-256 encontrado na custodia")
        return c
    for msg in conflitos[:5]:
        c.falha(f"hash divergente para o mesmo arquivo: {msg}")
    for msg in nao_resolvidos[:5]:
        c.falha(f"arquivo da custodia nao encontrado: {msg}")
    for path, esperado in pares.items():
        p = Path(path)
        if not p.is_file():
            c.falha(f"arquivo ausente: {p.name}")
            continue
        obtido = sha256(p)
        if obtido.lower() != esperado:
            c.falha(f"{p.name}: esperado {esperado[:16]}... obtido {obtido[:16]}...")
    return c


def check_c05(d, cfg):
    c = Check("C05", cfg["pesos"]["C05"], "C05" in cfg["falhas_duras"])
    total = 0
    https = 0
    for nome, texto in d.textos.items():
        for link in LINK_RE.findall(texto):
            total += 1
            path = resolver_link(link)
            if path is None or not path.is_file():
                c.falha(f"{nome}: link nao resolve -> {unquote(link)[:110]}")
        https += len(re.findall(r"\]\(https?://[^)]+\)", texto))
    c.ok(f"{total} links file:/// verificados; {https} links https:// listados (nao baixados)")
    return c


def check_c06(d, cfg):
    c = Check("C06", cfg["pesos"]["C06"], "C06" in cfg["falhas_duras"])
    for nome, erro in d.erros_utf8.items():
        c.falha(f"{nome}: UTF-8 invalido ({erro})")
    for nome, texto in d.textos.items():
        n = texto.count("\ufffd")
        if n:
            c.falha(f"{nome}: {n} caractere(s) de substituicao U+FFFD")
    return c


def check_c07(d, cfg):
    c = Check("C07", cfg["pesos"]["C07"], "C07" in cfg["falhas_duras"])
    vol03 = d.textos.get(VOL03, "")
    forense, _ = d.json_dados("forense", "forense")
    if not vol03:
        c.falha(f"{VOL03} ausente")
        return c
    if not forense:
        if re.search(r"n[aã]o auditad", vol03, re.I):
            c.ok("sem JSON forense: Volume 03 rotula o gate como nao auditado")
        else:
            c.falha("sem JSON forense e sem rotulo 'nao auditado' no Volume 03")
        return c
    tele = forense.get("telemetria", {}) or {}
    gran = tele.get("granularidade", {}) or {}
    val = tele.get("cadencia_valida", gran.get("cadencia_valida"))
    res = gran.get("resolucao_mediana_seg")
    bucket = tele.get("bucket_seg", gran.get("bucket_seg"))
    if val is None:
        if re.search(r"n[aã]o auditad", vol03, re.I):
            c.ok("JSON sem gate: Volume 03 declara nao auditado")
        else:
            c.falha("JSON sem gate e Volume 03 sem 'nao auditado'")
        return c
    tem_rotulo = bool(re.search(r"cad[eê]ncia", vol03, re.I))
    tem_token = bool(re.search(r"cadencia_valida\s*=\s*(true|false)", vol03, re.I))
    tem_res = (res is not None and str(res) in vol03) or bool(re.search(r"resolu[cç][aã]o mediana", vol03, re.I))
    if not tem_rotulo:
        c.falha("Volume 03 nao discute cadencia temporal")
    if not (tem_token or (re.search(r"cad[eê]ncia (v[aá]lida|suprimida|inv[aá]lida)", vol03, re.I))):
        c.falha("Volume 03 nao declara cadencia_valida (true/false)")
    if not tem_res:
        c.falha("Volume 03 nao registra a resolucao temporal (resolucao_mediana_seg)")
    if val is False and not re.search(r"n[aã]o aplic[aá]vel|suprimida|inaplic[aá]vel", vol03, re.I):
        c.falha("cadencia invalida sem aviso de supressao no Volume 03")
    if val is True and not (tem_token and re.search(r"cadencia_valida\s*=\s*true", vol03, re.I)):
        c.alerta("cadencia valida declarada sem token explicito cadencia_valida = true")
    if not c.detalhes:
        c.ok(f"gate divulgado: resolucao={res}s, bucket={bucket}s, cadencia={val}")
    return c


def check_c08(d, cfg):
    c = Check("C08", cfg["pesos"]["C08"], "C08" in cfg["falhas_duras"])
    forense, _ = d.json_dados("forense", "forense")
    if not forense:
        c.ignorar("sem JSON forense para confrontar o veredito")
        return c
    ach = forense.get("ach_heuer", {}) or {}
    # Veredito INCONCLUSIVO (motor >= 2.1): quando nenhuma evidencia adversarial e
    # gerada, o JSON nao elege hipotese. O README precisa dizer o mesmo — e nao
    # "H1 vencedora" — sob pena de o dossie publicar conclusao sem base.
    if ach.get("hipotese_nao_conclusiva") or not re.search(r"\bH[123]\b", str(ach.get("hipotese_vencedora", ""))):
        readme = d.textos.get(README, "")
        bloco = re.search(r"(?is)VEREDITO ACH.{0,400}", readme)
        if not bloco:
            c.falha("README sem linha de VEREDITO ACH")
            return c
        if re.search(r"inconclusiv", bloco.group(0), re.I):
            c.ok("README e JSON coincidem em veredito INCONCLUSIVO")
            return c
        c.falha("JSON declara ACH inconclusivo, mas o README afirma hipotese vencedora")
        return c
    auto = re.search(r"\bH([123])\b", str(ach.get("hipotese_vencedora", "")))
    if not auto:
        c.ignorar("JSON sem hipotese_vencedora")
        return c
    readme = d.textos.get(README, "")
    bloco = re.search(r"(?is)VEREDITO ACH.{0,400}", readme)
    pericial = re.search(r"\bH([123])\b", bloco.group(0)) if bloco else None
    if not pericial:
        c.falha("README sem veredito ACH legivel (H1/H2/H3)")
        return c
    if auto.group(1) == pericial.group(1):
        c.ok(f"README e JSON coincidem em H{auto.group(1)}")
        return c
    reconcilia = False
    for m in re.finditer(r"reconcili", d.tudo, re.I):
        janela = d.tudo[max(0, m.start() - 700):m.end() + 700]
        if re.search(rf"\bH{auto.group(1)}\b", janela) and re.search(rf"\bH{pericial.group(1)}\b", janela):
            reconcilia = True
            break
    if reconcilia:
        c.ok(f"divergencia reconciliada: motor H{auto.group(1)}, pericial H{pericial.group(1)}")
    else:
        c.falha(
            f"README diz H{pericial.group(1)} e o ACH automatico diz H{auto.group(1)} "
            "sem bloco de reconciliacao com os dois valores"
        )
    return c


def check_c09(d, cfg):
    c = Check("C09", cfg["pesos"]["C09"], "C09" in cfg["falhas_duras"])
    vol02 = d.textos.get(VOL02, "")
    stamps = []
    for m in TS_RE.finditer(vol02):
        t = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3))
        stamps.append((m.group(0), t))
    unicos = sorted({s for s, _ in stamps})
    if len(unicos) < cfg["timestamps_minimos"]:
        c.alerta(f"{len(unicos)} timestamps unicos < minimo {cfg['timestamps_minimos']}")
        return c
    meta, _ = d.json_dados("meta", "meta")
    dur = None
    if meta:
        dur = meta.get("duration_seconds") or meta.get("duration")
    fora = []
    if isinstance(dur, (int, float)) and dur > 0:
        fora = [s for s, t in stamps if t > dur + 5]
        if fora:
            c.alerta(f"{len(fora)} timestamp(s) alem da duracao ({dur}s): {', '.join(fora[:5])}")
    if not c.detalhes:
        c.ok(f"{len(unicos)} timestamps unicos" + (f"; duracao {dur}s" if dur else ""))
    return c


def carregar_transcricao(d):
    if not d.vid:
        return None, None
    vistos = set()
    for raiz in (d.pasta, RAIZ):
        for nome in (f"transcript_ts_{d.vid}.txt", f"transcript_ts_{d.vid}.whisper.txt"):
            p = raiz / "dados" / "transcripts" / nome
            if p in vistos or not p.is_file():
                continue
            vistos.add(p)
            segs = []
            for linha in p.read_text(encoding="utf-8", errors="replace").splitlines():
                m = re.match(r"^\[(\d{1,2}):(\d{2}):(\d{2})(?:\.\d+)?\]\s*(.+)$", linha)
                if m:
                    t = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3))
                    segs.append((t, m.group(4).strip()))
            if segs:
                return segs, p
    return None, None


def extrair_citacoes(vol02):
    citacoes = []
    for linha in vol02.splitlines():
        m = re.match(r"^\|\s*`?(\d{1,2}):(\d{2}):(\d{2})`?\s*\|", linha)
        if m:
            t = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3))
            partes = linha.split("|")
            # Extrai citacao prioritariamente da coluna de transcricao (coluna 3)
            alvo = partes[3] if len(partes) >= 4 else linha
            for q in re.findall(r'["“]([^"”]{12,})["”]', alvo):
                citacoes.append((t, q))
            continue
        for m in re.finditer(r"\[(\d{1,2}):(\d{2}):(\d{2})\][^\n]{0,30}?[\"“]([^\"”]{12,})[\"”]", linha):
            t = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3))
            citacoes.append((t, m.group(4)))
    return citacoes


def cobertura(quote, window):
    if not quote or not window:
        return 0.0
    sm = SequenceMatcher(None, quote, window, autojunk=False)
    return sum(b.size for b in sm.get_matching_blocks()) / len(quote)


def check_c10(d, cfg):
    c = Check("C10", cfg["pesos"]["C10"], "C10" in cfg["falhas_duras"])
    vol02 = d.textos.get(VOL02, "")
    citacoes = extrair_citacoes(vol02)
    if not citacoes:
        c.ignorar("nenhuma citacao com timestamp no Volume 02")
        return c
    segs, fonte = carregar_transcricao(d)
    if not segs:
        c.ignorar("sem transcricao com timestamps para conferir as citacoes")
        return c
    janela = int(cfg["janela_citacao_seg"])
    limiar = float(cfg["limiar_citacao"])
    verificaveis = []
    puladas = 0
    for t, quote in citacoes:
        frags = [f for f in re.split(r"\.\.\.|…", quote) if len(normalizar(f)) >= 12] or [quote]
        norm_frags = [normalizar(f) for f in frags]
        norm_frags = [f for f in norm_frags if f]
        if not norm_frags:
            puladas += 1
            continue
        extensao = min(180, int(sum(len(f) for f in norm_frags) * 0.12))
        inicio, fim = max(0, t - janela), t + janela + extensao
        window = " ".join(txt for st, txt in segs if inicio <= st <= fim)
        window = normalizar(window)
        if not window:
            puladas += 1
            continue
        pesos = [len(f) for f in norm_frags]
        total = sum(pesos) or 1
        score = sum(cobertura(f, window) * w for f, w in zip(norm_frags, pesos)) / total
        verificaveis.append((score, t, quote))
    if not verificaveis:
        c.ignorar(f"{puladas} citacao(oes) sem janela de transcricao")
        return c
    abaixo = sorted([x for x in verificaveis if x[0] < limiar], key=lambda x: x[0])
    fracao = len(abaixo) / len(verificaveis)
    resumo = (
        f"{len(verificaveis)} citacoes verificadas contra {fonte.name}; "
        f"{len(abaixo)} abaixo de {limiar:.2f} ({fracao*100:.1f}%)"
    )
    if fracao > float(cfg["fracao_citacao_reprovada"]):
        c.hard = True
        c.falha(resumo)
        for score, t, quote in abaixo[:8]:
            h, rem = divmod(t, 3600)
            mm, ss = divmod(rem, 60)
            c.falha(f"{h:02d}:{mm:02d}:{ss:02d} similaridade {score:.2f}: \"{quote[:90]}\"")
    elif abaixo:
        c.alerta(resumo)
        for score, t, quote in abaixo[:5]:
            h, rem = divmod(t, 3600)
            mm, ss = divmod(rem, 60)
            c.alerta(f"{h:02d}:{mm:02d}:{ss:02d} similaridade {score:.2f}: \"{quote[:90]}\"")
    else:
        c.ok(resumo)
    return c


def _celulas(linha):
    return [c.strip() for c in linha.strip().strip("|").split("|")]


def check_c11(d, cfg):
    c = Check("C11", cfg["pesos"]["C11"], "C11" in cfg["falhas_duras"])
    problemas = []
    for nome, texto in d.textos.items():
        linhas = texto.splitlines()
        i = 0
        in_fence = False
        while i < len(linhas):
            linha = linhas[i]
            if FENCE_RE.match(linha):
                in_fence = not in_fence
                i += 1
                continue
            if in_fence:
                i += 1
                continue
            if linha.strip().startswith("|") and i + 1 < len(linhas) and SEP_RE.match(linhas[i + 1]):
                n_col = len(_celulas(linha))
                j = i + 2
                while j < len(linhas) and linhas[j].strip().startswith("|"):
                    if len(_celulas(linhas[j])) != n_col:
                        problemas.append(f"{nome}:{j+1} ({len(_celulas(linhas[j]))} col. x {n_col})")
                    j += 1
                i = j
                continue
            i += 1
    if problemas:
        c.alerta(f"{len(problemas)} linha(s) de tabela com colunas divergentes")
        for p in problemas[:8]:
            c.alerta(p)
    else:
        c.ok("todas as tabelas com colunas consistentes")
    return c


def _blocos_tabela(texto):
    linhas = texto.splitlines()
    blocos = []
    i = 0
    in_fence = False
    while i < len(linhas) - 1:
        if FENCE_RE.match(linhas[i]):
            in_fence = not in_fence
            i += 1
            continue
        if in_fence:
            i += 1
            continue
        if linhas[i].strip().startswith("|") and SEP_RE.match(linhas[i + 1]):
            bloco = [linhas[i]]
            j = i + 2
            while j < len(linhas) and linhas[j].strip().startswith("|"):
                bloco.append(linhas[j])
                j += 1
            blocos.append(bloco)
            i = j
            continue
        i += 1
    return blocos


def check_c12(d, cfg):
    c = Check("C12", cfg["pesos"]["C12"], "C12" in cfg["falhas_duras"])
    secs = d.secoes.get(VOL02, {})
    if "4" not in secs:
        c.alerta("Volume 02 sem §4 (matriz Admiralty)")
        return c
    blocos = _blocos_tabela(secs["4"][1])
    matrizes = [
        b for b in blocos
        if any(re.fullmatch(r"[A-F][1-6]", cel.strip("`* "))
               for linha in b[1:] for cel in _celulas(linha))
    ]
    if not matrizes:
        c.alerta("matriz Admiralty sem coluna de classificacao A-F / 1-6")
        return c
    sem_tag, a1_fraco, total = [], [], 0
    for bloco in matrizes:
        for linha in bloco[1:]:
            celulas = _celulas(linha)
            if not any(celulas):
                continue
            total += 1
            if not TAG_RE.search(linha):
                sem_tag.append(linha[:80])
            classe, classe_idx = None, None
            for idx, cel in enumerate(celulas):
                if re.fullmatch(r"[A-F][1-6]", cel.strip("`* ")):
                    classe, classe_idx = cel.strip("`* "), idx
                    break
            if classe == "A1" and classe_idx is not None and classe_idx > 0:
                n = contar_fontes(celulas[classe_idx - 1])
                if n < 2:
                    a1_fraco.append(f"{celulas[0][:18]}: {n} fonte(s)")
    if sem_tag:
        c.alerta(f"{len(sem_tag)} linha(s) sem tag de veredito")
        for s in sem_tag[:4]:
            c.alerta(s)
    if a1_fraco:
        c.alerta(f"{len(a1_fraco)} linha(s) A1 com menos de 2 fontes independentes")
        for s in a1_fraco[:6]:
            c.alerta(s)
    if not c.detalhes:
        c.ok(f"{total} linhas com tag; A1 sustentado")
    return c


def _shingles(texto, k=60, passo=30):
    if len(texto) <= k:
        return {texto} if texto else set()
    return {hash(texto[i:i + k]) for i in range(0, len(texto) - k + 1, passo)}


def check_c13(d, cfg):
    c = Check("C13", cfg["pesos"]["C13"], "C13" in cfg["falhas_duras"])
    secoes = []
    for nome, secs in d.secoes.items():
        for num, (_, body) in secs.items():
            norm = normalizar(body)
            if len(norm) >= 500:
                secoes.append((nome, num, _shingles(norm)))
    dups = []
    for i in range(len(secoes)):
        for j in range(i + 1, len(secoes)):
            a, b = secoes[i], secoes[j]
            if a[0] == b[0]:
                continue
            uniao = len(a[2] | b[2])
            if not uniao:
                continue
            jac = len(a[2] & b[2]) / uniao
            if jac >= 0.90:
                dups.append(f"{a[0]} §{a[1]} ~ {b[0]} §{b[1]} (Jaccard {jac:.2f})")
    if dups:
        c.alerta(f"{len(dups)} par(es) de secoes duplicadas entre volumes")
        for x in dups[:5]:
            c.alerta(x)
    else:
        c.ok(f"{len(secoes)} secoes comparadas entre volumes")
    return c


def check_c14(d, cfg):
    c = Check("C14", cfg["pesos"]["C14"], "C14" in cfg["falhas_duras"])
    total = sum(len(v) for v in d.bytes.values())
    minimo = int(cfg["tamanho_total_minimo_kb"]) * 1024
    if total < minimo:
        c.alerta(f"{total/1024:.1f} KB < minimo {minimo/1024:.0f} KB")
    else:
        c.ok(f"{total/1024:.1f} KB")
    return c


def check_c15(d, cfg):
    c = Check("C15", cfg["pesos"]["C15"], "C15" in cfg["falhas_duras"])
    readme = d.textos.get(README, "")
    if not readme:
        c.alerta("README ausente")
        return c
    checks = {
        "estrutura": bool(re.search(r"01_RELATORIO_CENTRAL|ESTRUTURA DO DOSSIE", readme, re.I)),
        "custodia": "SHA-256" in readme.upper() and bool(HASH_RE.search(readme)),
        "veredito": "VEREDITO ACH" in readme.upper(),
        "gate": bool(re.search(r"GATE TEMPORAL", readme, re.I)),
    }
    faltando = [k for k, v in checks.items() if not v]
    if faltando:
        c.alerta("README sem: " + ", ".join(faltando))
    else:
        c.ok("README com estrutura, custodia, veredito e linha de gate")
    return c


def check_c17(d, cfg):
    """A secao 11 existe, publica comentarios literais e nao e placeholder?

    Um Volume 03 que fala do publico sem publicar o que o publico disse e
    impossivel de auditar. Esta verificacao exige: a secao, um minimo de linhas
    com autor+texto, e a presenca do aviso de que emoji nao e bot.
    """
    c = Check("C17", cfg["pesos"].get("C17", 6), "C17" in cfg["falhas_duras"])
    vol03 = d.textos.get(VOL03, "")
    if not vol03:
        c.falha(f"{VOL03} ausente")
        return c
    if "## 11." not in vol03:
        # Retrocompativel: dossies anteriores ao padrao de publicacao (R144-R213)
        # nao tem a secao 11. A ausencia e alerta, nao falha dura — senao a regra
        # nova reprovaria sumariamente 70 dossies ja homologados. Regenerar o
        # dossie com o motor atual publica os comentarios e o alerta desaparece.
        c.alerta("Volume 03 sem secao 11 (dossie anterior ao padrao de publicacao de comentarios)")
        return c
    linhas = [l for l in vol03.splitlines()
              if re.match(r"^\|\s*\d+\s*\|\s*@", l) or re.match(r"^\|\s*`\d{1,2}:\d{2}`\s*\|", l)]
    if len(linhas) < 10:
        c.falha(f"secao 11 com apenas {len(linhas)} comentario(s) publicado(s)")
        return c
    if "auditoria_publico_" not in vol03:
        c.alerta("secao 11 sem link para o JSON de auditoria de publico")
    if not re.search(r"n[aã]o s[aã]o bots|NAO bot|não-bot|nao-bot", vol03, re.I):
        c.alerta("secao 11 sem o aviso de que reacao afetiva nao e bot")
    if not c.detalhes:
        c.ok(f"{len(linhas)} comentarios publicados com autor e texto")
    return c


def validar_dossie(pasta, cfg, sem_hashes=False, verbose=True):
    d = Dossie(pasta, cfg, sem_hashes=sem_hashes)
    checks = [
        check_c01(d, cfg), check_c02(d, cfg), check_c03(d, cfg),
        check_c04(d, cfg), check_c05(d, cfg), check_c06(d, cfg),
        check_c07(d, cfg), check_c08(d, cfg), check_c09(d, cfg),
        check_c10(d, cfg), check_c11(d, cfg), check_c12(d, cfg),
        check_c13(d, cfg), check_c14(d, cfg), check_c15(d, cfg),
        check_c17(d, cfg),
    ]
    disponivel = sum(c.peso for c in checks if c.status != "ignorado")
    obtido = sum(c.obtido() for c in checks if c.status != "ignorado")
    score = round(100 * obtido / disponivel) if disponivel else 0
    duras = [c.codigo for c in checks if c.hard and c.status == "falha"]
    if duras:
        nivel = "REPROVADO (falha dura)"
        exit_code = 1
    elif score >= 90:
        nivel, exit_code = "Tier S", 0
    elif score >= 75:
        nivel, exit_code = "Tier A", 0
    elif score >= 50:
        nivel, exit_code = "Tier B", 1
    else:
        nivel, exit_code = "Tier C", 1
    resultado = {
        "versao_linter": VERSAO,
        "caminho": str(Path(pasta).resolve()),
        "nome": d.nome,
        "tipo": "dossie",
        "modo": "canonico",
        "score": score,
        "nivel": nivel,
        "exit_code": exit_code,
        "falhas_duras": duras,
        "checks": [c.to_dict() for c in checks],
        "metricas": {
            "bytes": sum(len(v) for v in d.bytes.values()),
            "volumes_presentes": [n for n in VOLUMES if n in d.textos],
            "hashes_verificados": sum(1 for c in checks if c.codigo == "C04" and c.status == "ok"),
        },
    }
    if verbose:
        imprimir(resultado)
    return resultado


def validar_legado(arquivo, cfg, verbose=True):
    p = Path(arquivo)
    raw = p.read_bytes()
    try:
        texto = raw.decode("utf-8")
        erro = None
    except UnicodeDecodeError as e:
        texto = raw.decode("utf-8", errors="replace")
        erro = str(e)
    pesos = cfg["pesos"]
    hard = set(cfg.get("legacy", {}).get("falhas_duras", ["C05", "C06"]))
    checks = []

    def novo(codigo, ofensivo=True):
        return Check(codigo, pesos[codigo], codigo in hard)

    c3 = novo("C03")
    for rx, rotulo in ((r"\[PENDENTE", "[PENDENTE]"), (r"\brXXX\b", "rXXX"), (r"\?\?\?", "???")):
        if re.search(rx, texto, re.I):
            c3.alerta(f"contem {rotulo}")
    if not c3.detalhes:
        c3.ok("sem placeholders")
    checks.append(c3)

    c5 = novo("C05")
    for link in LINK_RE.findall(texto):
        path = resolver_link(link)
        if path is None or not path.is_file():
            c5.falha(f"link nao resolve -> {unquote(link)[:100]}")
    if not c5.detalhes:
        c5.ok("links file:/// resolvem")
    checks.append(c5)

    c6 = novo("C06")
    if erro:
        c6.falha(f"UTF-8 invalido ({erro})")
    elif "\ufffd" in texto:
        c6.falha("caractere de substituicao U+FFFD")
    else:
        c6.ok("UTF-8 valido")
    checks.append(c6)

    c11 = novo("C11")
    linhas = texto.splitlines()
    problemas = 0
    for i, linha in enumerate(linhas[:-1]):
        if linha.strip().startswith("|") and SEP_RE.match(linhas[i + 1]):
            n = len(_celulas(linha))
            j = i + 2
            while j < len(linhas) and linhas[j].strip().startswith("|"):
                if len(_celulas(linhas[j])) != n:
                    problemas += 1
                j += 1
    if problemas:
        c11.alerta(f"{problemas} linha(s) de tabela com colunas divergentes")
    else:
        c11.ok("tabelas consistentes")
    checks.append(c11)

    c14 = novo("C14")
    if len(raw) < int(cfg["tamanho_total_minimo_kb"]) * 1024:
        c14.alerta(f"{len(raw)/1024:.1f} KB < minimo {cfg['tamanho_total_minimo_kb']} KB")
    else:
        c14.ok(f"{len(raw)/1024:.1f} KB")
    checks.append(c14)

    disponivel = sum(c.peso for c in checks if c.status != "ignorado")
    obtido = sum(c.obtido() for c in checks if c.status != "ignorado")
    score = round(100 * obtido / disponivel) if disponivel else 0
    duras = [c.codigo for c in checks if c.hard and c.status == "falha"]
    if duras:
        nivel, exit_code = "Legado reprovado (falha dura)", 1
    elif score >= 90:
        nivel, exit_code = "Legado OK", 0
    elif score >= 75:
        nivel, exit_code = "Legado com alertas", 0
    else:
        nivel, exit_code = "Legado reprovado", 1
    resultado = {
        "versao_linter": VERSAO,
        "caminho": str(p.resolve()),
        "nome": p.name,
        "tipo": "relatorio_plano",
        "modo": "legacy",
        "score": score,
        "nivel": nivel,
        "exit_code": exit_code,
        "falhas_duras": duras,
        "checks": [c.to_dict() for c in checks],
        "metricas": {"bytes": len(raw)},
    }
    if verbose:
        imprimir(resultado)
    return resultado


def imprimir(r):
    print("=" * 78)
    print(f" VALIDADOR DE CONTEUDO — {r['nome']}")
    print("=" * 78)
    print(f" tipo: {r['tipo']} | modo: {r['modo']} | score: {r['score']}/100 | nivel: {r['nivel']}")
    print("-" * 78)
    for c in r["checks"]:
        marca = {"ok": "OK", "alerta": "ALERTA", "falha": "FALHA", "ignorado": "IGNORADO"}[c["status"]]
        print(f" [{marca:8s}] {c['codigo']} {c['titulo']} ({c['obtido']}/{c['peso']})")
        for det in c["detalhes"][:8]:
            print(f"            - {det}")
    print("-" * 78)
    if r["falhas_duras"]:
        print(f" FALHAS DURAS: {', '.join(r['falhas_duras'])} — selo Tier S negado")
    else:
        print(" FALHAS DURAS: nenhuma")
    print("=" * 78)


def rodar_todos(cfg, verbose=True):
    dossies = sorted(
        p for p in (RAIZ / "relatorios").iterdir()
        if p.is_dir() and re.match(r"^R\d+_", p.name)
    )
    planos = sorted(Path(p) for p in glob.glob(str(RAIZ / "relatorios" / "[0-9]*.md")))
    res_d, res_p = [], []
    for p in dossies:
        try:
            res_d.append(validar_dossie(p, cfg, verbose=False))
        except Exception as e:
            res_d.append({"nome": p.name, "erro": str(e), "exit_code": 3, "score": 0,
                          "nivel": "ERRO", "falhas_duras": ["ERRO"], "checks": []})
    for p in planos:
        try:
            res_p.append(validar_legado(p, cfg, verbose=False))
        except Exception as e:
            res_p.append({"nome": p.name, "erro": str(e), "exit_code": 3, "score": 0,
                          "nivel": "ERRO", "falhas_duras": ["ERRO"], "checks": []})
    if verbose:
        for r in res_d:
            if r.get("exit_code") != 0:
                print(f" [DOSSIE] {r['nome']}: {r['score']} pts — {r['nivel']} — {', '.join(r['falhas_duras'])}")
        for r in res_p:
            if r.get("exit_code") != 0:
                print(f" [PLANO]  {r['nome']}: {r['score']} pts — {r['nivel']} — {', '.join(r['falhas_duras'])}")
        print("=" * 78)
        for rotulo, lista in (("Dossies", res_d), ("Relatorios planos", res_p)):
            s = sum(1 for r in lista if r["score"] >= 90 and r.get("exit_code") == 0)
            a = sum(1 for r in lista if 75 <= r["score"] < 90 and r.get("exit_code") == 0)
            f = sum(1 for r in lista if r.get("exit_code") != 0)
            print(f" {rotulo}: {len(lista)} auditados | {s} aprovados >=90 | {a} aprovados 75-89 | {f} reprovados")
        print("=" * 78)
    agregado = {
        "versao_linter": VERSAO,
        "modo": "todos",
        "dossies": res_d,
        "relatorios_planos": res_p,
        "resumo": {
            "dossies": len(res_d),
            "dossies_aprovados": sum(1 for r in res_d if r.get("exit_code") == 0),
            "planos": len(res_p),
            "planos_aprovados": sum(1 for r in res_p if r.get("exit_code") == 0),
        },
    }
    exit_code = 1 if any(r.get("exit_code") != 0 for r in res_d) else 0
    return agregado, exit_code


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Validador de conteudo dos dossies do Observatorio 2026."
    )
    ap.add_argument("alvo", nargs="?", help="pasta do dossie ou relatorio .md")
    ap.add_argument("--todos", action="store_true", help="audita todos os dossies e relatorios planos")
    ap.add_argument("--strict", action="store_true", help="exige Tier S (score >= 90 e sem falha dura)")
    ap.add_argument("--json", metavar="ARQUIVO", help="grava o resultado em JSON")
    ap.add_argument("--legacy", action="store_true", help="modo legado para relatorio plano")
    ap.add_argument("--no-hashes", action="store_true", help="nao recalcula C04")
    args = ap.parse_args(argv)

    cfg = carregar_config()
    if args.todos:
        agregado, code = rodar_todos(cfg)
        if args.json:
            with open(args.json, "w", encoding="utf-8") as f:
                json.dump(agregado, f, ensure_ascii=False, indent=2)
            print(f"[*] JSON gravado em {args.json}")
        return code

    if not args.alvo:
        ap.print_help()
        return 2
    p = Path(args.alvo)
    if not p.exists():
        print(f"[!] caminho inexistente: {args.alvo}", file=sys.stderr)
        return 2

    if p.is_dir():
        r = validar_dossie(p, cfg, sem_hashes=args.no_hashes)
    else:
        r = validar_legado(p, cfg)

    # C16: o resultado auditavel precisa existir e ser gravavel.
    c16 = Check("C16", cfg["pesos"]["C16"], "C16" in cfg["falhas_duras"])
    if args.json:
        try:
            with open(args.json, "w", encoding="utf-8") as f:
                json.dump(r, f, ensure_ascii=False, indent=2)
            with open(args.json, "r", encoding="utf-8") as f:
                lido = json.load(f)
            faltando = [k for k in ("score", "nivel", "checks", "caminho") if k not in lido]
            if faltando:
                c16.falha(f"JSON sem campos: {', '.join(faltando)}")
            else:
                c16.ok(f"JSON gravado em {args.json}")
            print(f"[*] JSON gravado em {args.json}")
        except Exception as e:
            c16.falha(f"nao foi possivel gravar o JSON: {e}")
    else:
        c16.ok("resultado disponivel em memoria; use --json para gravar")
    r["checks"].append(c16.to_dict())
    if c16.status == "falha":
        r["falhas_duras"].append("C16")
        r["exit_code"] = 1
        r["nivel"] = "REPROVADO (falha dura)"

    if args.strict and r["exit_code"] == 0 and not (r["score"] >= 90 and not r["falhas_duras"]):
        r["exit_code"] = 1
        print("[!] --strict: score < 90 ou falha dura; selo Tier S negado.", file=sys.stderr)
    if args.json:
        try:
            with open(args.json, "w", encoding="utf-8") as f:
                json.dump(r, f, ensure_ascii=False, indent=2)
        except Exception:
            pass
    return int(r["exit_code"])


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
    except Exception as e:
        print(f"[!] erro interno: {e}", file=sys.stderr)
        sys.exit(3)
