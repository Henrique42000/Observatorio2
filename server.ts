import express from 'express';
import type { Request, Response } from 'express';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import {
  collectAndAnalyzeVideo,
  extractYoutubeId,
  findTranscriptFile,
  formatTimeLabel,
  parseTranscriptContent,
} from './src/server/forensics.ts';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT_DIR = __dirname;
const DADOS_DIR = path.join(ROOT_DIR, 'dados');
const FORENSE_DIR = path.join(DADOS_DIR, 'forense');
const COMMENTS_DIR = path.join(DADOS_DIR, 'comments');
const META_DIR = path.join(DADOS_DIR, 'meta');
const MEDIA_DIR = path.join(DADOS_DIR, 'media');
const CONFIG_DIR = path.join(ROOT_DIR, 'config');

const PORT = Number(process.env.PORT) || 3000;
const IS_PROD = process.env.NODE_ENV === 'production';
const VIDEO_ID_RE = /^[A-Za-z0-9_-]{3,40}$/;

const TTP_LABELS: Record<string, string> = {
  T0015: 'Astroturfing (Consenso Artificial)',
  T0016: 'Flooding / Narrative Drowning',
  T0019: 'Contas / Bots de Influência',
  T0020: 'Gaslighting / Negação de Fatos',
  T0038: 'Coordenação de Segunda Tela',
  T0042: 'Moderação Armada / Brigading',
};

const DOC_ALLOWLIST: Array<{ slug: string; title: string; file: string; category: string; description: string }> = [
  {
    slug: 'mega-malevola-readme',
    title: 'MEGA-DOSSIÊ: Malévola × RedCast (Índice)',
    file: 'relatorios/MEGA_MALEVOLA_REDCAST/README.md',
    category: 'Mega-Dossiê',
    description: 'Guia do dossiê tríptico de 35 vídeos (24.089 comentários + 1.840 msgs de live chat + 35/35 transcrições Asa A) e cadeia SHA-256.',
  },
  {
    slug: 'mega-malevola-01',
    title: 'Vol. 01 — Relatório Central (Malévola × RedCast)',
    file: 'relatorios/MEGA_MALEVOLA_REDCAST/01_RELATORIO_CENTRAL.md',
    category: 'Mega-Dossiê',
    description: 'Síntese executiva, linha do tempo (21/11–07/12/2026), comparação de 7 eixos, tríade Asa A (310.678 palavras) e prognóstico.',
  },
  {
    slug: 'mega-malevola-02',
    title: 'Vol. 02 — Verificação de Falas e Dados (Malévola × RedCast)',
    file: 'relatorios/MEGA_MALEVOLA_REDCAST/02_VERIFICACAO_FALAS_E_DADOS.md',
    category: 'Mega-Dossiê',
    description: 'Metadados oficiais, trechos literais das 35 transcrições (.vtt), superchats, matriz Admiralty (3V) e quadro jurídico.',
  },
  {
    slug: 'mega-malevola-03',
    title: 'Vol. 03 — Público, Live Chat & Forense 7 Camadas (Malévola × RedCast)',
    file: 'relatorios/MEGA_MALEVOLA_REDCAST/03_ANALISE_PUBLICO_E_CHAT.md',
    category: 'Mega-Dossiê',
    description: 'Protocolo forense 7 camadas (35 vídeos, 24.089 cmts), bursts sincronizados com fala, Watchlist ICD-203, ACH e §11 (126 cmts).',
  },
  {
    slug: 'pendencias-malevola',
    title: 'Status Local — Cluster Malévola × RedCast',
    file: 'PENDENCIAS_COLETA_LOCAL_MALEVOLA.md',
    category: 'Operação',
    description: 'Registro de auditoria local do cluster (35/35 legendas .vtt concluídas, 10 heatmaps e comandos opcionais restantes).',
  },
  {
    slug: 'readme',
    title: 'README — Índice Geral do Ecossistema',
    file: 'README.md',
    category: 'Catálogo',
    description: 'Sumário executivo e índice canônico dos relatórios R01–R225, macro-dossiês, mega-relatórios e personas.',
  },
  {
    slug: 'agents',
    title: 'AGENTS — Diretrizes Permanentes',
    file: 'AGENTS.md',
    category: 'Protocolo',
    description: 'Regra pétrea do Protocolo Forense em 7 camadas, arquitetura tríptica e normas de publicação §11.',
  },
  {
    slug: 'metodologia',
    title: 'Metodologia de Relatórios',
    file: 'METODOLOGIA_RELATORIOS_OBSERVATORIO.md',
    category: 'Protocolo',
    description: 'Manual técnico de duas asas (discursiva + forense), triangulação 3V e sistema Admiralty.',
  },
  {
    slug: 'diario',
    title: 'Diário de Bordo Operacional',
    file: 'DIARIO_DE_BORDO.md',
    category: 'Operação',
    description: 'Registro cronológico append-only de coletas, comandos, erratas e avanços do Observatório.',
  },
  {
    slug: 'spec-2026',
    title: 'Especificação de Melhorias 2026',
    file: 'SPEC_MELHORIA_PROJETO_2026.md',
    category: 'Arquitetura',
    description: 'Roadmap técnico do motor forense V2, linter automatizado e pipeline universal de dossiês.',
  },
  {
    slug: 'contexto-geral',
    title: 'Contexto Geral do Projeto',
    file: 'CONTEXTO_GERAL_PARA_PROXIMA_IA.md',
    category: 'Contexto',
    description: 'Visão consolidada do acervo, convenções de arquivos e frentes de investigação ativas.',
  },
  {
    slug: 'contexto-ia',
    title: 'Contexto Técnico para Análise',
    file: 'CONTEXTO_PROJETO_PARA_IA.md',
    category: 'Contexto',
    description: 'Resumo estrutural das bases JSON, fluxos de verificação e padrões de rigor.',
  },
  {
    slug: 'contexto-antigravity',
    title: 'Contexto Antigravity',
    file: 'CONTEXTO_PROJETO_ANTIGRAVITY.md',
    category: 'Contexto',
    description: 'Documentação histórica de automações, agentes e integrações locais do ambiente.',
  },
  {
    slug: 'fila-coleta',
    title: 'Fila de Coleta',
    file: 'dados/fila_coleta.md',
    category: 'Operação',
    description: 'Vídeos e transmissões priorizados para aquisição de metadados, transcrição e auditoria.',
  },
  {
    slug: 'esquema-twitter',
    title: 'Esquema Banco Twitter C2',
    file: 'dados/ESQUEMA_BANCO_TWITTER_C2.md',
    category: 'Arquitetura',
    description: 'Modelagem relacional prevista para expansão de monitoramento multiplataforma.',
  },
  {
    slug: 'dados-readme',
    title: 'Documentação da Pasta dados/',
    file: 'dados/README.md',
    category: 'Arquitetura',
    description: 'Organização de subpastas (comments, forense, live, media, meta) e convenções de nomenclatura.',
  },
];

interface ReportCatalogItem {
  code: string;
  num: number;
  filename: string;
  title: string;
  videoId: string | null;
}

interface VideoIndexEntry {
  id: string;
  reportCode: string | null;
  reportNum: number | null;
  title: string;
  channel: string;
  durationSec: number | null;
  views: number | null;
  likes: number | null;
  uploadDate: string | null;
  hasForense: boolean;
  hasAuditoria: boolean;
  hasRawComments: boolean;
  hasMeta: boolean;
  hasTranscript: boolean;
  totalComments: number;
  uniqueAuthors: number;
  totalCommentLikes: number;
  gini: number | null;
  pctZeroLikes: number | null;
  shannonChar: number | null;
  shannonWord: number | null;
  herdansC: number | null;
  syntheticCount: number | null;
  organicCount: number | null;
  affectiveCount: number | null;
  scriptsCount: number;
  maxZscore: number | null;
  burstPeaksCount: number;
  ttps: string[];
  achCode: 'H1' | 'H2' | 'H3' | 'INCONCLUSIVO' | null;
  achLabel: string | null;
  achConfidence: number | null;
  sentiment: Record<string, number> | null;
  topActors: Array<{ ator: string; mencoes: number }>;
  auditoriaFile: string | null;
  forenseFile: string | null;
  commentsFile: string | null;
  metaFile: string | null;
}

interface TranscriptSearchCue {
  idx: number;
  startSec: number;
  timeLabel: string;
  text: string;
  folded: string;
}

interface TranscriptSearchVideoIndex {
  id: string;
  title: string;
  channel: string;
  grupo: string | null;
  isCluster: boolean;
  durationSec: number | null;
  views: number | null;
  wordCount: number;
  cues: TranscriptSearchCue[];
}

interface CacheState {
  videos: VideoIndexEntry[];
  videosById: Map<string, VideoIndexEntry>;
  reportsCatalog: ReportCatalogItem[];
  overview: Record<string, unknown>;
  builtAt: string;
}

let catalogCache: CacheState | null = null;
let transcriptSearchCache: TranscriptSearchVideoIndex[] | null = null;
let watchlistCache: Record<string, unknown> | null = null;
let channelsCache: Record<string, unknown> | null = null;
let fatosCache: Record<string, unknown> | null = null;
let evasionCache: Record<string, unknown> | null = null;

function foldAccents(text: string): string {
  return text.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
}

function safeReadJson<T = Record<string, unknown>>(filePath: string): T | null {
  try {
    if (!fs.existsSync(filePath)) return null;
    const raw = fs.readFileSync(filePath, 'utf8');
    return JSON.parse(raw) as T;
  } catch {
    return null;
  }
}

function classifyAch(raw: string | undefined | null): 'H1' | 'H2' | 'H3' | 'INCONCLUSIVO' | null {
  if (!raw) return null;
  const s = raw.toUpperCase();
  if (s.startsWith('H1')) return 'H1';
  if (s.startsWith('H2')) return 'H2';
  if (s.startsWith('H3')) return 'H3';
  if (s.includes('INCONCLUSIVO')) return 'INCONCLUSIVO';
  return null;
}

function cleanVideoIdFromFilename(filename: string, prefix: string): string {
  let base = filename.slice(prefix.length);
  if (base.endsWith('.info.json')) base = base.slice(0, -'.info.json'.length);
  else if (base.endsWith('.json')) base = base.slice(0, -'.json'.length);
  return base;
}

function parseReadmeReports(): { list: ReportCatalogItem[]; byVideoId: Map<string, ReportCatalogItem> } {
  const list: ReportCatalogItem[] = [];
  const byVideoId = new Map<string, ReportCatalogItem>();
  const readmePath = path.join(ROOT_DIR, 'README.md');
  if (!fs.existsSync(readmePath)) return { list, byVideoId };

  const text = fs.readFileSync(readmePath, 'utf8');
  const lineRe = /^\*\s+\[\*\*(R\d+)\*\*\s*-\s*([^\]]+)\]\(([^)]+)\)(?::\s*(.*))?$/;

  for (const line of text.split(/\r?\n/)) {
    const m = line.match(lineRe);
    if (!m) continue;
    const code = m[1];
    const num = parseInt(code.slice(1), 10);
    const label = m[2].trim();
    const target = m[3].trim();
    const desc = (m[4] || label)
      .replace(/^[📊🎥⚖️🏛️🔍🎭📈🛡️📋⚡🔬👤🌐\s]+/, '')
      .trim();

    let videoId: string | null = null;
    const idMatch =
      label.match(/_([A-Za-z0-9_-]{11})(?:\.md|\/|`|$)/) ||
      target.match(/_([A-Za-z0-9_-]{11})(?:\.md|\/README\.md|\/|$)/);
    if (idMatch) {
      videoId = idMatch[1];
    }

    const item: ReportCatalogItem = {
      code,
      num,
      filename: label,
      title: desc || label,
      videoId,
    };
    list.push(item);
    if (videoId && !byVideoId.has(videoId)) {
      byVideoId.set(videoId, item);
    }
  }

  return { list, byVideoId };
}

function buildCatalog(): CacheState {
  if (catalogCache) return catalogCache;

  const mapa = safeReadJson<Record<string, { canal?: string; title?: string }>>(
    path.join(DADOS_DIR, 'mapa_video_canal.json'),
  ) ?? {};
  const { list: reportsCatalog, byVideoId: reportsByVideoId } = parseReadmeReports();

  // Map available files by video ID
  const auditoriaFiles = new Map<string, string>();
  if (fs.existsSync(DADOS_DIR)) {
    for (const f of fs.readdirSync(DADOS_DIR)) {
      if (!f.startsWith('auditoria_publico_') || !f.endsWith('.json') || f.includes('snapshot')) continue;
      const vid = cleanVideoIdFromFilename(f, 'auditoria_publico_');
      if (VIDEO_ID_RE.test(vid)) auditoriaFiles.set(vid, f);
    }
  }

  const forenseFiles = new Map<string, string>();
  if (fs.existsSync(FORENSE_DIR)) {
    for (const f of fs.readdirSync(FORENSE_DIR)) {
      if (!f.startsWith('forense_') || !f.endsWith('.json') || f === 'forense_custom.json') continue;
      const vid = cleanVideoIdFromFilename(f, 'forense_');
      if (VIDEO_ID_RE.test(vid)) forenseFiles.set(vid, f);
    }
  }

  const commentFiles = new Map<string, string>();
  if (fs.existsSync(COMMENTS_DIR)) {
    for (const f of fs.readdirSync(COMMENTS_DIR)) {
      if (!f.endsWith('.json') || f.includes('snapshot') || f.endsWith('.bak')) continue;
      let vid = '';
      if (f.startsWith('comments_')) vid = cleanVideoIdFromFilename(f, 'comments_');
      else if (f.startsWith('comentarios_')) vid = cleanVideoIdFromFilename(f, 'comentarios_');
      else if (f.endsWith('.info.json')) vid = f.slice(0, -'.info.json'.length);
      if (vid && VIDEO_ID_RE.test(vid) && !commentFiles.has(vid)) {
        commentFiles.set(vid, f);
      }
    }
  }

  const metaFiles = new Map<string, string>();
  if (fs.existsSync(META_DIR)) {
    for (const f of fs.readdirSync(META_DIR)) {
      if (!f.endsWith('.json')) continue;
      if (['all_analyzed_meta.json', 'catalog_data_ready.json', 'datas_videos.json', 'discovered_recent_news.json', 'felca_debate_metadata.json', 'fresh_candidates.json', 'gh_results.json', 'hf_clean_results.json', 'busca_engenheiro_leo.json', 'channel_UmEspecialistadeSofa.json'].includes(f)) continue;
      let vid = '';
      if (f.startsWith('info_')) vid = cleanVideoIdFromFilename(f, 'info_');
      else if (f.endsWith('_meta.json')) vid = f.slice(0, -'_meta.json'.length);
      else if (f.endsWith('.info.json')) vid = f.slice(0, -'.info.json'.length);
      else vid = f.slice(0, -'.json'.length);
      if (vid && VIDEO_ID_RE.test(vid)) {
        // Prefer plain <id>.json over info_<id>.json when smaller/cleaner
        if (!metaFiles.has(vid) || f === `${vid}.json`) {
          metaFiles.set(vid, f);
        }
      }
    }
  }

  const allIds = new Set<string>([
    ...auditoriaFiles.keys(),
    ...forenseFiles.keys(),
    ...Object.keys(mapa).filter((k) => VIDEO_ID_RE.test(k)),
  ]);

  const videos: VideoIndexEntry[] = [];
  const videosById = new Map<string, VideoIndexEntry>();

  const achCounts: Record<string, number> = { H1: 0, H2: 0, H3: 0, INCONCLUSIVO: 0 };
  const ttpCounts: Record<string, number> = {};
  const actorTotals = new Map<string, number>();
  const sentimentSums: Record<string, number> = {
    neutro: 0,
    escarnio: 0,
    indignacao: 0,
    elogio: 0,
    tecnico: 0,
  };
  let sentimentCount = 0;
  let totalCommentsAudited = 0;
  let totalCommentLikesSum = 0;
  let videosWithLikes = 0;
  let videosWithBursts = 0;
  let transcriptsCount = 0;

  for (const id of allIds) {
    const aFile = auditoriaFiles.get(id) ?? null;
    const fFile = forenseFiles.get(id) ?? null;
    const cFile = commentFiles.get(id) ?? null;
    const mFile = metaFiles.get(id) ?? null;

    const aud = aFile ? safeReadJson<Record<string, any>>(path.join(DADOS_DIR, aFile)) : null;
    const forData = fFile ? safeReadJson<Record<string, any>>(path.join(FORENSE_DIR, fFile)) : null;
    const meta = mFile ? safeReadJson<Record<string, any>>(path.join(META_DIR, mFile)) : null;
    const mapEntry = mapa[id];
    const rep = reportsByVideoId.get(id) ?? null;

    const title =
      (typeof meta?.title === 'string' && meta.title.trim()) ||
      (typeof mapEntry?.title === 'string' && mapEntry.title.trim()) ||
      (rep?.title) ||
      `Vídeo ${id}`;

    const channel = (
      (typeof meta?.channel === 'string' && meta.channel.trim()) ||
      (typeof meta?.uploader === 'string' && meta.uploader.trim()) ||
      (typeof mapEntry?.canal === 'string' && mapEntry.canal.trim()) ||
      'Canal não mapeado'
    ).trim();

    const totalComments = Number(aud?.total_comentarios ?? forData?.total_messages ?? meta?.comment_count ?? 0) || 0;
    const uniqueAuthors = Number(aud?.autores_unicos ?? forData?.profiling_autores?.total_autores ?? 0) || 0;
    const totalCommentLikes = Number(aud?.curtidas?.total_likes ?? 0) || 0;
    const gini = typeof aud?.curtidas?.gini === 'number' && totalCommentLikes > 0 ? aud.curtidas.gini : null;
    const pctZeroLikes = typeof aud?.curtidas?.pct_zero_likes === 'number' && totalCommentLikes > 0 ? aud.curtidas.pct_zero_likes : null;

    const shannonChar =
      typeof forData?.entropia?.global?.media_shannon_char === 'number'
        ? forData.entropia.global.media_shannon_char
        : typeof aud?.entropia?.h_char_media === 'number'
          ? aud.entropia.h_char_media
          : null;
    const shannonWord =
      typeof forData?.entropia?.global?.media_shannon_palavra === 'number'
        ? forData.entropia.global.media_shannon_palavra
        : null;
    const herdansC =
      typeof forData?.entropia?.global?.media_herdans_c === 'number'
        ? forData.entropia.global.media_herdans_c
        : null;
    const syntheticCount =
      typeof forData?.entropia?.global?.sinteticos_estimados === 'number'
        ? forData.entropia.global.sinteticos_estimados
        : typeof aud?.entropia?.abaixo_limiar_sintetico === 'number'
          ? aud.entropia.abaixo_limiar_sintetico
          : null;
    const organicCount =
      typeof forData?.entropia?.global?.organicos_estimados === 'number'
        ? forData.entropia.global.organicos_estimados
        : null;
    const affectiveCount =
      typeof aud?.entropia?.reacao_afetiva_sem_conteudo === 'number'
        ? aud.entropia.reacao_afetiva_sem_conteudo
        : null;

    const scriptsCount = Array.isArray(forData?.near_duplicates?.scripts_coordenados_multi_autor)
      ? forData.near_duplicates.scripts_coordenados_multi_autor.length
      : 0;

    const peaks: Array<{ zscore?: number; z_score?: number }> = Array.isArray(forData?.telemetria?.picos_anomalos)
      ? forData.telemetria.picos_anomalos
      : [];
    const maxZscore = peaks.length > 0
      ? Math.max(...peaks.map((p) => Number(p.zscore ?? p.z_score) || 0))
      : null;

    const ttps: string[] = Array.isArray(forData?.disarm_ttps?.ttps)
      ? forData.disarm_ttps.ttps.map((t: any) => String(t.ttp_id || t.id || '')).filter(Boolean)
      : [];

    const achLabel: string | null = typeof forData?.ach_heuer?.hipotese_vencedora === 'string'
      ? forData.ach_heuer.hipotese_vencedora
      : null;
    const achCode = classifyAch(achLabel);
    const achConfidence = typeof forData?.ach_heuer?.confianca_pct === 'number'
      ? forData.ach_heuer.confianca_pct
      : typeof forData?.ach_heuer?.confianca === 'number'
        ? (forData.ach_heuer.confianca <= 1 ? Math.round(forData.ach_heuer.confianca * 100) : Math.round(forData.ach_heuer.confianca))
        : null;

    const sentimentPct: Record<string, number> | null = aud?.sentimento?.percentual ?? null;
    const topActors: Array<{ ator: string; mencoes: number }> = Array.isArray(aud?.atores_citados)
      ? aud.atores_citados.slice(0, 6).map((a: any) => ({ ator: String(a.ator), mencoes: Number(a.mencoes) || 0 }))
      : [];

    const hasTranscript = Boolean(findTranscriptFile(ROOT_DIR, id));
    if (hasTranscript) transcriptsCount++;

    if (achCode) achCounts[achCode] = (achCounts[achCode] || 0) + 1;
    for (const t of ttps) ttpCounts[t] = (ttpCounts[t] || 0) + 1;
    if (peaks.length > 0) videosWithBursts++;
    if (totalCommentLikes > 0) {
      videosWithLikes++;
      totalCommentLikesSum += totalCommentLikes;
    }
    if (aud?.total_comentarios) totalCommentsAudited += Number(aud.total_comentarios) || 0;
    else if (forData?.total_messages) totalCommentsAudited += Number(forData.total_messages) || 0;

    if (aud?.sentimento?.distribuicao) {
      const dist = aud.sentimento.distribuicao;
      for (const key of Object.keys(sentimentSums)) {
        sentimentSums[key] += Number(dist[key]) || 0;
      }
      sentimentCount++;
    }
    if (Array.isArray(aud?.atores_citados)) {
      for (const a of aud.atores_citados) {
        const name = String(a.ator || '').trim();
        const cnt = Number(a.mencoes) || 0;
        if (name && cnt > 0) {
          actorTotals.set(name, (actorTotals.get(name) || 0) + cnt);
        }
      }
    }

    const entry: VideoIndexEntry = {
      id,
      reportCode: rep?.code ?? null,
      reportNum: rep?.num ?? null,
      title,
      channel,
      durationSec: typeof meta?.duration === 'number' ? meta.duration : (typeof aud?.duracao_video_seg === 'number' && aud.duracao_video_seg > 0 ? aud.duracao_video_seg : null),
      views: typeof meta?.view_count === 'number' ? meta.view_count : null,
      likes: typeof meta?.like_count === 'number' ? meta.like_count : null,
      uploadDate: typeof meta?.upload_date === 'string' ? meta.upload_date : null,
      hasForense: Boolean(forData),
      hasAuditoria: Boolean(aud),
      hasRawComments: Boolean(cFile),
      hasMeta: Boolean(meta),
      hasTranscript,
      totalComments,
      uniqueAuthors,
      totalCommentLikes,
      gini,
      pctZeroLikes,
      shannonChar,
      shannonWord,
      herdansC,
      syntheticCount,
      organicCount,
      affectiveCount,
      scriptsCount,
      maxZscore,
      burstPeaksCount: peaks.length,
      ttps,
      achCode,
      achLabel,
      achConfidence,
      sentiment: sentimentPct,
      topActors,
      auditoriaFile: aFile,
      forenseFile: fFile,
      commentsFile: cFile,
      metaFile: mFile,
    };

    videos.push(entry);
    videosById.set(id, entry);
  }

  videos.sort((a, b) => b.totalComments - a.totalComments);

  // Pull watchlist & channel summary counts quickly
  const wl = getWatchlistData();
  const ch = getChannelsData();
  const ft = getFatosData();
  const ev = getEvasionData();

  const channelList = Object.entries((ch.canais as Record<string, any>) || {})
    .map(([name, info]) => ({
      name,
      videos: Number(info.total_videos) || 0,
      comments: Number(info.total_comentarios) || 0,
      likes: Number(info.total_curtidas) || 0,
      authors: Number(info.total_autores) || 0,
      monocanalPct: Number(info.taxa_monocanal_pct) || 0,
      watchlistCount: Number(info.contas_watchlist_count) || 0,
    }))
    .filter((c) => c.name !== 'Outros')
    .sort((a, b) => b.comments - a.comments);

  const sentimentTotal = Object.values(sentimentSums).reduce((a, b) => a + b, 0) || 1;
  const sentimentAggregate = [
    { key: 'neutro', label: 'Neutro / Informativo', count: sentimentSums.neutro, pct: Number(((sentimentSums.neutro / sentimentTotal) * 100).toFixed(1)) },
    { key: 'escarnio', label: 'Escárnio / Ironia', count: sentimentSums.escarnio, pct: Number(((sentimentSums.escarnio / sentimentTotal) * 100).toFixed(1)) },
    { key: 'indignacao', label: 'Indignação / Crítica', count: sentimentSums.indignacao, pct: Number(((sentimentSums.indignacao / sentimentTotal) * 100).toFixed(1)) },
    { key: 'elogio', label: 'Elogio / Apoio', count: sentimentSums.elogio, pct: Number(((sentimentSums.elogio / sentimentTotal) * 100).toFixed(1)) },
    { key: 'tecnico', label: 'Técnico / Jurídico', count: sentimentSums.tecnico, pct: Number(((sentimentSums.tecnico / sentimentTotal) * 100).toFixed(1)) },
  ];

  const topCitedActors = [...actorTotals.entries()]
    .map(([ator, mencoes]) => ({ ator, mencoes }))
    .sort((a, b) => b.mencoes - a.mencoes)
    .slice(0, 14);

  const achDistribution = [
    { code: 'H3', label: 'H3 · Coordenada (CIB)', count: achCounts.H3 || 0, color: '#DC2626' },
    { code: 'H2', label: 'H2 · Militância', count: achCounts.H2 || 0, color: '#D97706' },
    { code: 'H1', label: 'H1 · Orgânica', count: achCounts.H1 || 0, color: '#16A34A' },
    { code: 'INCONCLUSIVO', label: 'Inconclusivo', count: achCounts.INCONCLUSIVO || 0, color: '#64748B' },
  ];

  const ttpDistribution = Object.entries(ttpCounts)
    .map(([id, count]) => ({ id, name: TTP_LABELS[id] || id, count }))
    .sort((a, b) => b.count - a.count);

  const topForensicVideos = videos
    .filter((v) => v.hasForense)
    .sort((a, b) => (b.scriptsCount - a.scriptsCount) || (b.totalComments - a.totalComments))
    .slice(0, 10);

  const mediaFrames = fs.existsSync(MEDIA_DIR)
    ? fs.readdirSync(MEDIA_DIR)
        .filter((f) => /\.(jpe?g|png|webp)$/i.test(f))
        .map((f) => ({
          filename: f,
          url: `/media/${encodeURIComponent(f)}`,
          label: f.includes('flow_653')
            ? 'Frame de Estúdio — Flow Podcast #653 (Nando Moura & Igor 3K)'
            : 'Frame de Captura — Transmissão Ao Vivo Monitorada',
        }))
    : [];

  const liveFiles = fs.existsSync(path.join(DADOS_DIR, 'live'))
    ? fs.readdirSync(path.join(DADOS_DIR, 'live')).filter((f) => f.endsWith('.jsonl')).length
    : 0;

  const overview = {
    counts: {
      videosIndexed: videos.length,
      forenseCount: forenseFiles.size,
      auditoriaCount: auditoriaFiles.size,
      commentsFilesCount: commentFiles.size,
      metaFilesCount: metaFiles.size,
      transcriptsCount,
      videosWithLikes,
      videosWithBursts,
      totalCommentsAudited,
      totalCommentLikesSum,
      totalAuthorsEngajados: Number((ch.metadados as any)?.total_autores_unicos) || 0,
      totalChannelsMapped: Object.keys((ch.canais as Record<string, unknown>) || {}).length,
      watchlistTotal: Array.isArray(wl.perfis) ? wl.perfis.length : 0,
      fatosCount: Array.isArray(ft.narrativas) ? ft.narrativas.length : 0,
      evasionPatternsCount: Number(ev.total_padroes) || 34,
      reportsInReadme: reportsCatalog.length,
      docsCount: DOC_ALLOWLIST.filter((d) => fs.existsSync(path.join(ROOT_DIR, d.file))).length,
      liveStreamsCount: liveFiles + (fs.existsSync(path.join(DADOS_DIR, 'live_chat_gfYjmPoLfiw_stream.jsonl')) ? 1 : 0),
    },
    achDistribution,
    ttpDistribution,
    sentimentAggregate,
    sentimentAuditedVideos: sentimentCount,
    topCitedActors,
    topChannels: channelList.slice(0, 12),
    topForensicVideos,
    mediaFrames,
    uniqueChannelsCount: new Set(videos.map((v) => v.channel)).size,
  };

  catalogCache = {
    videos,
    videosById,
    reportsCatalog,
    overview,
    builtAt: new Date().toISOString(),
  };

  return catalogCache;
}

function getWatchlistData(): Record<string, any> {
  if (!watchlistCache) {
    watchlistCache = safeReadJson<Record<string, any>>(
      path.join(DADOS_DIR, 'base_contas_inorganicas_bots.json'),
    ) ?? { metadata: {}, estatisticas: {}, perfis: [] };
  }
  return watchlistCache;
}

function getChannelsData(): Record<string, any> {
  if (!channelsCache) {
    channelsCache = safeReadJson<Record<string, any>>(
      path.join(DADOS_DIR, 'banco_perfis_engajados.json'),
    ) ?? { metadados: {}, canais: {}, interseccao: {}, perfis_destaque: [] };
  }
  return channelsCache;
}

function getFatosData(): Record<string, any> {
  if (!fatosCache) {
    fatosCache = safeReadJson<Record<string, any>>(
      path.join(DADOS_DIR, 'banco_fatos_e_autos.json'),
    ) ?? { _metadados: {}, narrativas: [] };
  }
  return fatosCache;
}

function getEvasionData(): Record<string, any> {
  if (!evasionCache) {
    evasionCache = safeReadJson<Record<string, any>>(
      path.join(DADOS_DIR, 'dicionario_evasao_lexical.json'),
    ) ?? { versao: '1.0', categorias: {} };
  }
  return evasionCache;
}

function computeFileCustody(relPath: string): { file: string; exists: boolean; sizeBytes: number; sha256: string | null } {
  const fullPath = path.join(ROOT_DIR, relPath);
  if (!fs.existsSync(fullPath)) {
    return { file: relPath, exists: false, sizeBytes: 0, sha256: null };
  }
  const stat = fs.statSync(fullPath);
  const hash = crypto.createHash('sha256').update(fs.readFileSync(fullPath)).digest('hex');
  return { file: relPath, exists: true, sizeBytes: stat.size, sha256: hash };
}

function shannonEntropy(items: string[]): number {
  if (items.length === 0) return 0;
  const freq = new Map<string, number>();
  for (const ch of items) freq.set(ch, (freq.get(ch) || 0) + 1);
  let h = 0;
  const n = items.length;
  for (const c of freq.values()) {
    const p = c / n;
    h -= p * Math.log2(p);
  }
  return Number(h.toFixed(3));
}

function herdansC(tokens: string[]): number {
  const n = tokens.length;
  if (n <= 1) return n === 1 ? 1 : 0;
  const v = new Set(tokens).size;
  return Number((Math.log(v) / Math.log(n)).toFixed(3));
}

function isPureAffective(text: string): boolean {
  const stripped = text
    .replace(/[\p{Emoji_Presentation}\p{Extended_Pictographic}\uFE0F\u200D\s.,!?<3❤♥👏🙌🔥😂🤣😭🤡👺💀]+/gu, '')
    .replace(/^(k+|h+a+|r+s+|a+h+|o+h+|e+i+|u+a+u+)$/i, '');
  return stripped.length === 0;
}

function jaccardTokens(a: Set<string>, b: Set<string>): number {
  if (a.size === 0 && b.size === 0) return 0;
  let inter = 0;
  for (const x of a) if (b.has(x)) inter++;
  const union = a.size + b.size - inter;
  return union === 0 ? 0 : inter / union;
}

async function startServer() {
  const app = express();
  app.use(express.json({ limit: '16mb' }));

  app.get('/api/health', (_req: Request, res: Response) => {
    res.json({ ok: true, service: 'observatorio-2026' });
  });

  app.get('/media/:filename', (req: Request, res: Response) => {
    const filename = path.basename(String(req.params.filename || ''));
    if (!/^[A-Za-z0-9_.-]+\.(jpe?g|png|webp)$/i.test(filename)) {
      return res.status(400).json({ error: 'Nome de arquivo inválido' });
    }
    const target = path.join(MEDIA_DIR, filename);
    if (!fs.existsSync(target)) {
      return res.status(404).json({ error: 'Mídia não encontrada' });
    }
    return res.sendFile(target);
  });

  app.get('/api/overview', (_req: Request, res: Response) => {
    const cat = buildCatalog();
    res.json(cat.overview);
  });

  app.get('/api/videos', (req: Request, res: Response) => {
    const cat = buildCatalog();
    const q = String(req.query.q || '').trim().toLowerCase();
    const ach = String(req.query.ach || 'all').toUpperCase();
    const ttp = String(req.query.ttp || '').toUpperCase();
    const channel = String(req.query.channel || '').trim().toLowerCase();
    const hasForense = req.query.hasForense === '1';
    const hasLikes = req.query.hasLikes === '1';
    const hasTranscript = req.query.hasTranscript === '1';
    const sort = String(req.query.sort || 'comments');
    const dir = String(req.query.dir || 'desc') === 'asc' ? 1 : -1;
    const page = Math.max(1, parseInt(String(req.query.page || '1'), 10) || 1);
    const limit = Math.min(100, Math.max(5, parseInt(String(req.query.limit || '25'), 10) || 25));

    let items = cat.videos;

    if (q) {
      items = items.filter(
        (v) =>
          v.title.toLowerCase().includes(q) ||
          v.channel.toLowerCase().includes(q) ||
          v.id.toLowerCase().includes(q) ||
          (v.reportCode && v.reportCode.toLowerCase().includes(q)),
      );
    }
    if (ach && ach !== 'ALL') {
      items = items.filter((v) => v.achCode === ach);
    }
    if (ttp) {
      items = items.filter((v) => v.ttps.includes(ttp));
    }
    if (channel) {
      items = items.filter((v) => v.channel.toLowerCase() === channel);
    }
    if (hasForense) {
      items = items.filter((v) => v.hasForense);
    }
    if (hasLikes) {
      items = items.filter((v) => v.totalCommentLikes > 0);
    }
    if (hasTranscript) {
      items = items.filter((v) => v.hasTranscript);
    }

    const sorted = [...items].sort((a, b) => {
      switch (sort) {
        case 'zscore':
          return ((a.maxZscore ?? -1) - (b.maxZscore ?? -1)) * dir;
        case 'shannon':
          return ((a.shannonChar ?? -1) - (b.shannonChar ?? -1)) * dir;
        case 'scripts':
          return (a.scriptsCount - b.scriptsCount) * dir;
        case 'views':
          return ((a.views ?? -1) - (b.views ?? -1)) * dir;
        case 'gini':
          return ((a.gini ?? -1) - (b.gini ?? -1)) * dir;
        case 'likes':
          return (a.totalCommentLikes - b.totalCommentLikes) * dir;
        case 'report':
          return ((a.reportNum ?? 9999) - (b.reportNum ?? 9999)) * dir;
        case 'comments':
        default:
          return (a.totalComments - b.totalComments) * dir;
      }
    });

    const total = sorted.length;
    const totalPages = Math.max(1, Math.ceil(total / limit));
    const offset = (page - 1) * limit;
    const channelOptions = [...new Set(cat.videos.map((v) => v.channel))].sort((a, b) => a.localeCompare(b, 'pt-BR'));

    res.json({
      total,
      page,
      limit,
      totalPages,
      channels: channelOptions,
      items: sorted.slice(offset, offset + limit),
    });
  });

  app.get('/api/videos/:id', (req: Request, res: Response) => {
    const id = String(req.params.id || '');
    if (!VIDEO_ID_RE.test(id)) {
      return res.status(400).json({ error: 'Identificador de vídeo inválido' });
    }
    const cat = buildCatalog();
    const summary = cat.videosById.get(id);
    if (!summary) {
      return res.status(404).json({ error: 'Vídeo não encontrado no acervo' });
    }

    const forense = summary.forenseFile
      ? safeReadJson<Record<string, unknown>>(path.join(FORENSE_DIR, summary.forenseFile))
      : null;
    const auditoria = summary.auditoriaFile
      ? safeReadJson<Record<string, unknown>>(path.join(DADOS_DIR, summary.auditoriaFile))
      : null;
    const meta = summary.metaFile
      ? safeReadJson<Record<string, unknown>>(path.join(META_DIR, summary.metaFile))
      : null;

    const custody = [
      summary.auditoriaFile ? computeFileCustody(`dados/${summary.auditoriaFile}`) : { file: `dados/auditoria_publico_${id}.json`, exists: false, sizeBytes: 0, sha256: null },
      summary.forenseFile ? computeFileCustody(`dados/forense/${summary.forenseFile}`) : { file: `dados/forense/forense_${id}.json`, exists: false, sizeBytes: 0, sha256: null },
      summary.commentsFile ? computeFileCustody(`dados/comments/${summary.commentsFile}`) : { file: `dados/comments/comments_${id}.json`, exists: false, sizeBytes: 0, sha256: null },
      summary.metaFile ? computeFileCustody(`dados/meta/${summary.metaFile}`) : { file: `dados/meta/${id}.json`, exists: false, sizeBytes: 0, sha256: null },
    ];

    const liveRel = `dados/live/live_chat_${id}_stream.jsonl`;
    if (fs.existsSync(path.join(ROOT_DIR, liveRel))) {
      custody.push(computeFileCustody(liveRel));
    }

    const transcriptLoc = findTranscriptFile(ROOT_DIR, id);
    if (transcriptLoc) {
      custody.push(computeFileCustody(transcriptLoc.relPath));
    }

    const description = typeof meta?.description === 'string' ? meta.description.slice(0, 1800) : null;

    return res.json({
      summary,
      description,
      youtubeUrl: `https://www.youtube.com/watch?v=${encodeURIComponent(id)}`,
      hasTranscript: Boolean(transcriptLoc),
      transcriptFile: transcriptLoc?.relPath || null,
      forense,
      auditoria,
      custody,
    });
  });

  app.get('/api/videos/:id/comments', (req: Request, res: Response) => {
    const id = String(req.params.id || '');
    if (!VIDEO_ID_RE.test(id)) {
      return res.status(400).json({ error: 'Identificador de vídeo inválido' });
    }
    const cat = buildCatalog();
    const summary = cat.videosById.get(id);
    if (!summary || !summary.commentsFile) {
      return res.status(404).json({ error: 'Arquivo bruto de comentários não disponível para este vídeo' });
    }

    const raw = safeReadJson<any>(path.join(COMMENTS_DIR, summary.commentsFile));
    const arr: any[] = Array.isArray(raw) ? raw : Array.isArray(raw?.comments) ? raw.comments : [];

    const q = String(req.query.q || '').trim().toLowerCase();
    const sort = String(req.query.sort || 'likes');
    const onlyReplies = req.query.replies === '1';
    const onlyRoots = req.query.replies === '0';
    const page = Math.max(1, parseInt(String(req.query.page || '1'), 10) || 1);
    const limit = Math.min(100, Math.max(10, parseInt(String(req.query.limit || '30'), 10) || 30));

    const normalized = arr
      .map((c, idx) => {
        const text = String(c.text ?? c.comment ?? c.message ?? '');
        const author = String(c.author ?? c.author_name ?? 'Anônimo');
        const likes = Number(c.like_count ?? c.likes ?? 0) || 0;
        const parent = String(c.parent ?? c.parent_id ?? 'root');
        const isReply = parent !== 'root' && parent !== '' && parent !== 'null' && parent !== 'undefined';
        const timeText = String(c._time_text ?? c.time ?? '');
        const timestamp = Number(c.timestamp ?? 0) || 0;
        return {
          idx,
          id: String(c.id ?? idx),
          author,
          text,
          likes,
          parent,
          isReply,
          timeText,
          timestamp,
          hChar: shannonEntropy(Array.from(text.toLowerCase())),
          affective: isPureAffective(text),
        };
      })
      .filter((c) => c.text.trim().length > 0);

    let filtered = normalized;
    if (q) {
      filtered = filtered.filter(
        (c) => c.text.toLowerCase().includes(q) || c.author.toLowerCase().includes(q),
      );
    }
    if (onlyReplies) filtered = filtered.filter((c) => c.isReply);
    if (onlyRoots) filtered = filtered.filter((c) => !c.isReply);

    filtered.sort((a, b) => {
      switch (sort) {
        case 'entropy_asc':
          return a.hChar - b.hChar;
        case 'entropy_desc':
          return b.hChar - a.hChar;
        case 'recent':
          return b.timestamp - a.timestamp;
        case 'length':
          return b.text.length - a.text.length;
        case 'likes':
        default:
          return b.likes - a.likes || a.idx - b.idx;
      }
    });

    const total = filtered.length;
    const totalPages = Math.max(1, Math.ceil(total / limit));
    const offset = (page - 1) * limit;

    return res.json({
      videoId: id,
      file: `dados/comments/${summary.commentsFile}`,
      rawTotal: normalized.length,
      total,
      page,
      limit,
      totalPages,
      items: filtered.slice(offset, offset + limit),
    });
  });

  app.get('/api/watchlist', (req: Request, res: Response) => {
    const data = getWatchlistData();
    const perfis: any[] = Array.isArray(data.perfis) ? data.perfis : [];

    const q = String(req.query.q || '').trim().toLowerCase();
    const certeza = String(req.query.certeza || '').trim();
    const polo = String(req.query.polo || '').trim();
    const minScore = Number(req.query.minScore || 0) || 0;
    const minVideos = Number(req.query.minVideos || 0) || 0;
    const sort = String(req.query.sort || 'score');
    const dir = String(req.query.dir || 'desc') === 'asc' ? 1 : -1;
    const page = Math.max(1, parseInt(String(req.query.page || '1'), 10) || 1);
    const limit = Math.min(100, Math.max(10, parseInt(String(req.query.limit || '25'), 10) || 25));

    const certezaCounts: Record<string, number> = {};
    const poloCounts: Record<string, number> = {};
    for (const p of perfis) {
      const nc = String(p.nivel_certeza || 'Sem classificação');
      const pl = String(p.polo || 'Sem classificação');
      certezaCounts[nc] = (certezaCounts[nc] || 0) + 1;
      poloCounts[pl] = (poloCounts[pl] || 0) + 1;
    }

    let items = perfis;
    if (q) {
      items = items.filter((p) => {
        const author = String(p.author || '').toLowerCase();
        const sample = String(p.sample_comment || '').toLowerCase();
        const chans = Array.isArray(p.channels) ? p.channels.join(' ').toLowerCase() : '';
        const cat = String(p.categoria_adequada || p.categoria || '').toLowerCase();
        return author.includes(q) || sample.includes(q) || chans.includes(q) || cat.includes(q);
      });
    }
    if (certeza) {
      items = items.filter((p) => String(p.nivel_certeza || 'Sem classificação') === certeza);
    }
    if (polo) {
      items = items.filter((p) => String(p.polo || 'Sem classificação') === polo);
    }
    if (minScore > 0) {
      items = items.filter((p) => (Number(p.score) || 0) >= minScore);
    }
    if (minVideos > 0) {
      items = items.filter((p) => (Number(p.videos_count) || 0) >= minVideos);
    }

    const sorted = [...items].sort((a, b) => {
      switch (sort) {
        case 'imc':
          return ((Number(a.imc) || 0) - (Number(b.imc) || 0)) * dir;
        case 'comments':
          return ((Number(a.comment_count) || 0) - (Number(b.comment_count) || 0)) * dir;
        case 'videos':
          return ((Number(a.videos_count) || 0) - (Number(b.videos_count) || 0)) * dir;
        case 'entropy':
          return ((Number(a.avg_entropy) || 0) - (Number(b.avg_entropy) || 0)) * dir;
        case 'score':
        default:
          return ((Number(a.score) || 0) - (Number(b.score) || 0)) * dir;
      }
    });

    const total = sorted.length;
    const totalPages = Math.max(1, Math.ceil(total / limit));
    const offset = (page - 1) * limit;

    res.json({
      metadata: data.metadata || {},
      estatisticas: data.estatisticas || {},
      facets: {
        certeza: Object.entries(certezaCounts)
          .map(([label, count]) => ({ label, count }))
          .sort((a, b) => b.count - a.count),
        polo: Object.entries(poloCounts)
          .map(([label, count]) => ({ label, count }))
          .sort((a, b) => b.count - a.count),
      },
      totalAll: perfis.length,
      total,
      page,
      limit,
      totalPages,
      items: sorted.slice(offset, offset + limit).map((p) => ({
        author: p.author || '',
        author_id: p.author_id || '',
        score: Number(p.score) || 0,
        imc: typeof p.imc === 'number' ? p.imc : null,
        imc_breakdown: p.imc_breakdown || null,
        comment_count: Number(p.comment_count) || 0,
        videos_count: Number(p.videos_count) || 0,
        channels: Array.isArray(p.channels) ? p.channels : [],
        avg_entropy: typeof p.avg_entropy === 'number' ? p.avg_entropy : null,
        repetition_ratio: typeof p.repetition_ratio === 'number' ? p.repetition_ratio : null,
        shared_scripts: Number(p.shared_scripts) || 0,
        suspicious_handle: Boolean(p.suspicious_handle),
        sample_comment: p.sample_comment || '',
        joined_date: p.joined_date || null,
        subscribers: p.subscribers || null,
        categoria_adequada: p.categoria_adequada || p.categoria || 'Sem classificação',
        nivel_certeza: p.nivel_certeza || 'Sem classificação',
        confianca_certeza: p.confianca_certeza ?? null,
        polo: p.polo || 'Sem classificação',
        polo_original: p.polo_original || null,
        errata: p.errata || null,
        evento_origem: p.evento_origem || null,
        evidencias_inorganicas: Array.isArray(p.evidencias_inorganicas) ? p.evidencias_inorganicas : [],
        evidencias_humanidade: Array.isArray(p.evidencias_humanidade) ? p.evidencias_humanidade : [],
        comentarios_auditados: Array.isArray(p.comentarios_auditados) ? p.comentarios_auditados.slice(0, 12) : [],
      })),
    });
  });

  app.get('/api/fatos', (_req: Request, res: Response) => {
    const fatos = getFatosData();
    const evasion = getEvasionData();
    res.json({
      fatos,
      evasion,
    });
  });

  app.post('/api/analyze-text', (req: Request, res: Response) => {
    const rawText: string = typeof req.body?.text === 'string' ? req.body.text : '';
    if (!rawText.trim()) {
      return res.status(400).json({ error: 'Informe ao menos uma mensagem ou linha de comentário para análise.' });
    }
    if (rawText.length > 200000) {
      return res.status(400).json({ error: 'Limite de 200.000 caracteres por execução.' });
    }

    const evasion = getEvasionData();
    const fatos = getFatosData();
    const lines = rawText
      .split(/\r?\n/)
      .map((l) => l.trim())
      .filter(Boolean);

    const compiledEvasion: Array<{ category: string; regex: RegExp; termo_base: string; pattern: string }> = [];
    for (const [catKey, catVal] of Object.entries((evasion.categorias as Record<string, any>) || {})) {
      for (const t of catVal.termos || []) {
        try {
          compiledEvasion.push({
            category: catKey,
            regex: new RegExp(t.regex, 'gi'),
            termo_base: t.termo_base,
            pattern: t.regex,
          });
        } catch {
          // Ignore malformed regex
        }
      }
    }

    const lineResults = lines.slice(0, 500).map((line, idx) => {
      const lower = line.toLowerCase();
      const chars = Array.from(lower);
      const tokens = lower.match(/[\p{L}\p{N}]+/gu) || [];
      const hChar = shannonEntropy(chars);
      const hWord = shannonEntropy(tokens);
      const hC = herdansC(tokens);
      const affective = isPureAffective(line);

      let classification: 'reacao_afetiva' | 'sintetico' | 'intermediario' | 'organico' = 'organico';
      if (affective) classification = 'reacao_afetiva';
      else if (hChar < 2.2) classification = 'sintetico';
      else if (hChar < 3.2) classification = 'intermediario';

      const evasionHits: Array<{ match: string; termo_base: string; category: string }> = [];
      for (const rule of compiledEvasion) {
        rule.regex.lastIndex = 0;
        const m = line.match(rule.regex);
        if (m) {
          for (const hit of m) {
            evasionHits.push({ match: hit, termo_base: rule.termo_base, category: rule.category });
          }
        }
      }

      const narrativeHits: Array<{ id: string; tema: string; veredito: string; gatilho: string }> = [];
      for (const nar of fatos.narrativas || []) {
        for (const g of nar.gatilhos_lexicos || []) {
          if (lower.includes(String(g).toLowerCase())) {
            narrativeHits.push({
              id: nar.id,
              tema: nar.tema,
              veredito: nar.veredito_pericial,
              gatilho: g,
            });
            break;
          }
        }
      }

      return {
        index: idx + 1,
        text: line,
        chars: chars.length,
        tokens: tokens.length,
        hChar,
        hWord,
        herdansC: hC,
        classification,
        evasionHits,
        narrativeHits,
        tokenSet: new Set(tokens),
      };
    });

    // Near-duplicate pairs (Jaccard >= 0.75) for batch inputs (up to 250 lines)
    const pairs: Array<{ i: number; j: number; jaccard: number; sampleA: string; sampleB: string }> = [];
    const cap = Math.min(lineResults.length, 250);
    for (let i = 0; i < cap; i++) {
      if (lineResults[i].tokens < 2) continue;
      for (let j = i + 1; j < cap; j++) {
        if (lineResults[j].tokens < 2) continue;
        const sim = jaccardTokens(lineResults[i].tokenSet, lineResults[j].tokenSet);
        if (sim >= 0.75) {
          pairs.push({
            i: i + 1,
            j: j + 1,
            jaccard: Number(sim.toFixed(3)),
            sampleA: lineResults[i].text.slice(0, 120),
            sampleB: lineResults[j].text.slice(0, 120),
          });
          if (pairs.length >= 40) break;
        }
      }
      if (pairs.length >= 40) break;
    }

    const allChars = Array.from(rawText.toLowerCase());
    const allTokens = rawText.toLowerCase().match(/[\p{L}\p{N}]+/gu) || [];
    const avgHChar = Number(
      (lineResults.reduce((s, r) => s + r.hChar, 0) / Math.max(1, lineResults.length)).toFixed(3),
    );
    const avgHWord = Number(
      (lineResults.reduce((s, r) => s + r.hWord, 0) / Math.max(1, lineResults.length)).toFixed(3),
    );
    const avgHerdans = Number(
      (lineResults.reduce((s, r) => s + r.herdansC, 0) / Math.max(1, lineResults.length)).toFixed(3),
    );

    const counts = {
      organico: lineResults.filter((r) => r.classification === 'organico').length,
      intermediario: lineResults.filter((r) => r.classification === 'intermediario').length,
      sintetico: lineResults.filter((r) => r.classification === 'sintetico').length,
      reacao_afetiva: lineResults.filter((r) => r.classification === 'reacao_afetiva').length,
      evasionTotal: lineResults.reduce((s, r) => s + r.evasionHits.length, 0),
      narrativeTotal: lineResults.reduce((s, r) => s + r.narrativeHits.length, 0),
      nearDuplicatePairs: pairs.length,
    };

    const sha256 = crypto.createHash('sha256').update(rawText).digest('hex');

    return res.json({
      global: {
        linesAnalyzed: lineResults.length,
        totalLinesInput: lines.length,
        totalChars: allChars.length,
        totalTokens: allTokens.length,
        uniqueTokens: new Set(allTokens).size,
        globalHChar: shannonEntropy(allChars),
        globalHWord: shannonEntropy(allTokens),
        globalHerdansC: herdansC(allTokens),
        avgHChar,
        avgHWord,
        avgHerdans,
        sha256,
      },
      counts,
      nearDuplicates: pairs,
      lines: lineResults.map(({ tokenSet: _ts, ...rest }) => rest),
    });
  });

  app.get('/api/channels', (req: Request, res: Response) => {
    const data = getChannelsData();
    const q = String(req.query.q || '').trim().toLowerCase();
    const pq = String(req.query.pq || '').trim().toLowerCase();
    const onlyWatchlist = req.query.watchlist === '1';

    const canais = Object.entries((data.canais as Record<string, any>) || {})
      .map(([name, info]) => ({
        name,
        total_videos: Number(info.total_videos) || 0,
        total_comentarios: Number(info.total_comentarios) || 0,
        total_curtidas: Number(info.total_curtidas) || 0,
        total_autores: Number(info.total_autores) || 0,
        taxa_monocanal_pct: Number(info.taxa_monocanal_pct) || 0,
        contas_watchlist_count: Number(info.contas_watchlist_count) || 0,
        top_fas_leais: Array.isArray(info.top_fas_leais) ? info.top_fas_leais.slice(0, 5) : [],
      }))
      .filter((c) => !q || c.name.toLowerCase().includes(q))
      .sort((a, b) => b.total_comentarios - a.total_comentarios);

    const interseccaoRaw = (data.interseccao as Record<string, Record<string, number>>) || {};
    const topMatrixNames = Object.keys(interseccaoRaw).slice(0, 12);
    const interseccao = topMatrixNames.map((rowName) => ({
      channel: rowName,
      values: topMatrixNames.map((colName) => ({
        target: colName,
        count: Number(interseccaoRaw[rowName]?.[colName] ?? 0) || 0,
      })),
    }));

    const destaqueRaw: any[] = Array.isArray(data.perfis_destaque)
      ? data.perfis_destaque
      : Object.values(data.perfis_destaque || {});

    let destaque = destaqueRaw;
    if (pq) {
      destaque = destaque.filter(
        (p) =>
          String(p.author_name || '').toLowerCase().includes(pq) ||
          String(p.canal_predominante || '').toLowerCase().includes(pq) ||
          String(p.arqueotipo || '').toLowerCase().includes(pq),
      );
    }
    if (onlyWatchlist) {
      destaque = destaque.filter((p) => Boolean(p.na_watchlist));
    }

    res.json({
      metadados: data.metadados || {},
      canais,
      matrixChannels: topMatrixNames,
      interseccao,
      perfisDestaqueTotal: destaque.length,
      perfisDestaque: destaque.slice(0, 40),
    });
  });

  app.get('/api/docs', (_req: Request, res: Response) => {
    const cat = buildCatalog();
    const docs = DOC_ALLOWLIST.filter((d) => fs.existsSync(path.join(ROOT_DIR, d.file))).map((d) => {
      const fullPath = path.join(ROOT_DIR, d.file);
      const stat = fs.statSync(fullPath);
      return {
        slug: d.slug,
        title: d.title,
        file: d.file,
        category: d.category,
        description: d.description,
        sizeBytes: stat.size,
      };
    });
    const linter = safeReadJson<Record<string, unknown>>(path.join(CONFIG_DIR, 'linter.json'));
    const zipFilename = 'pacote_cluster_malevola_2026-12-08.zip';
    const zipPath = path.join(ROOT_DIR, 'exports', zipFilename);
    const zipExists = fs.existsSync(zipPath);
    const zipMeta = {
      exists: zipExists,
      sizeBytes: zipExists ? fs.statSync(zipPath).size : 0,
      filename: zipFilename,
    };
    res.json({
      docs,
      linter,
      zipMeta,
      reportsCatalog: cat.reportsCatalog.map((r) => ({
        ...r,
        hasLocalData: r.videoId ? cat.videosById.has(r.videoId) : false,
        hasForense: r.videoId ? Boolean(cat.videosById.get(r.videoId)?.hasForense) : false,
      })),
    });
  });

  app.get('/api/docs/:slug', (req: Request, res: Response) => {
    const slug = String(req.params.slug || '');
    const entry = DOC_ALLOWLIST.find((d) => d.slug === slug);
    if (!entry) return res.status(404).json({ error: 'Documento não encontrado' });
    const fullPath = path.join(ROOT_DIR, entry.file);
    if (!fs.existsSync(fullPath)) return res.status(404).json({ error: 'Arquivo ausente no repositório' });
    const content = fs.readFileSync(fullPath, 'utf8');
    const sha256 = crypto.createHash('sha256').update(content).digest('hex');
    return res.json({
      ...entry,
      sizeBytes: Buffer.byteLength(content, 'utf8'),
      sha256,
      content,
    });
  });

  app.get('/api/docs/:slug/download', (req: Request, res: Response) => {
    const slug = String(req.params.slug || '');
    const entry = DOC_ALLOWLIST.find((d) => d.slug === slug);
    if (!entry) return res.status(404).json({ error: 'Documento não encontrado' });
    const fullPath = path.join(ROOT_DIR, entry.file);
    if (!fs.existsSync(fullPath)) return res.status(404).json({ error: 'Arquivo ausente no repositório' });
    return res.download(fullPath, path.basename(entry.file));
  });

  app.get('/api/exports/malevola-pack.zip', (_req: Request, res: Response) => {
    const zipPath = path.join(ROOT_DIR, 'exports', 'pacote_cluster_malevola_2026-12-08.zip');
    if (!fs.existsSync(zipPath)) return res.status(404).json({ error: 'Pacote .zip não encontrado' });
    return res.download(zipPath, 'pacote_cluster_malevola_2026-12-08.zip');
  });

  app.get('/api/cluster/malevola', (_req: Request, res: Response) => {
    const clusterPath = path.join(DADOS_DIR, 'cluster_malevola_redcast_consolidado.json');
    const data = safeReadJson<Record<string, any>>(clusterPath);
    if (!data) return res.status(404).json({ error: 'Consolidado do cluster não encontrado' });
    let transcriptsReady = 0;
    const videos = Array.isArray(data.videos)
      ? data.videos.map((v: any) => {
          const tf = findTranscriptFile(ROOT_DIR, String(v.id));
          if (tf) transcriptsReady++;
          return {
            ...v,
            transcript_collected: Boolean(tf),
            transcript_file: tf?.relPath || null,
          };
        })
      : [];
    return res.json({
      ...data,
      totais: {
        ...(data.totais || {}),
        transcripts_prontos: transcriptsReady,
      },
      videos,
    });
  });

  app.post('/api/collect', async (req: Request, res: Response) => {
    try {
      const rawInput = String(req.body?.urlOrId || '').trim();
      const maxComments = Math.min(3500, Math.max(100, Number(req.body?.maxComments) || 1800));
      const videoId = extractYoutubeId(rawInput);
      if (!videoId) {
        return res.status(400).json({ error: 'Informe uma URL do YouTube válida ou ID de 11 caracteres.' });
      }
      const result = await collectAndAnalyzeVideo(ROOT_DIR, videoId, maxComments);
      catalogCache = null;
      transcriptSearchCache = null;
      buildCatalog();
      return res.json({ ok: true, result });
    } catch (err) {
      return res.status(500).json({
        error: err instanceof Error ? err.message : 'Falha na coleta pública do YouTube',
      });
    }
  });

  const saveVideoTranscript = (videoId: string, content: string, filename?: string) => {
    const ext = filename && /\.vtt$/i.test(filename) ? 'vtt' : undefined;
    const parsed = parseTranscriptContent(content, ext);
    if (!parsed.cues.length) {
      throw new Error('Nenhuma fala reconhecida no arquivo/texto enviado.');
    }
    const transDir = path.join(DADOS_DIR, 'transcricoes');
    fs.mkdirSync(transDir, { recursive: true });
    const outExt = parsed.format === 'vtt' ? 'pt.vtt' : 'txt';
    const outFile = `${videoId}.${outExt}`;
    const fullPath = path.join(transDir, outFile);
    fs.writeFileSync(fullPath, content, 'utf8');

    const metaPath = path.join(META_DIR, `${videoId}.json`);
    const meta = safeReadJson<Record<string, any>>(metaPath);
    if (meta) {
      meta.transcript_collected = true;
      meta.transcript_file = `dados/transcricoes/${outFile}`;
      if (!meta.duration && parsed.durationSec) meta.duration = parsed.durationSec;
      fs.writeFileSync(metaPath, JSON.stringify(meta, null, 2));
    }

    const clusterPath = path.join(DADOS_DIR, 'cluster_malevola_redcast_consolidado.json');
    const cluster = safeReadJson<Record<string, any>>(clusterPath);
    if (cluster && Array.isArray(cluster.videos)) {
      const target = cluster.videos.find((v: any) => v.id === videoId);
      if (target) {
        target.transcript_collected = true;
        target.transcript_file = `dados/transcricoes/${outFile}`;
        if (!target.duration_sec && parsed.durationSec) target.duration_sec = parsed.durationSec;
        fs.writeFileSync(clusterPath, JSON.stringify(cluster, null, 2));
      }
    }
    return { parsed, relPath: `dados/transcricoes/${outFile}` };
  };

  app.get('/api/videos/:id/transcript', (req: Request, res: Response) => {
    const id = String(req.params.id || '');
    if (!VIDEO_ID_RE.test(id)) return res.status(400).json({ error: 'ID inválido' });
    const loc = findTranscriptFile(ROOT_DIR, id);
    if (!loc) {
      return res.json({ available: false, file: null, cues: [], wordCount: 0, durationSec: null, burstSync: [] });
    }
    const raw = fs.readFileSync(loc.path, 'utf8');
    const parsed = parseTranscriptContent(raw, loc.path.endsWith('.vtt') ? 'vtt' : 'txt');

    // Correlate transcript cues with live_chat bursts (Z > 3.0) or second-screen timestamp hotspots
    const forense = safeReadJson<Record<string, any>>(path.join(FORENSE_DIR, `forense_${id}.json`));
    const auditoria = safeReadJson<Record<string, any>>(path.join(DADOS_DIR, `auditoria_publico_${id}.json`));
    const burstSync: Array<{ source: string; timeLabel: string; detail: string; cues: typeof parsed.cues }> = [];

    for (const pk of forense?.telemetria?.picos_anomalos || []) {
      const lbl = String(pk.janela || pk.minuto || '');
      const parts = lbl.split(':').map(Number);
      if (parts.length === 2 && !parts.some(Number.isNaN)) {
        const targetSec = parts[0] * 3600 + parts[1] * 60;
        const nearby = parsed.cues.filter((c) => c.startSec >= targetSec - 25 && c.startSec <= targetSec + 65).slice(0, 6);
        burstSync.push({
          source: 'Live Chat Burst',
          timeLabel: lbl,
          detail: `${pk.mensagens ?? 0} msgs/min · Z=${pk.z_score ?? pk.zscore ?? 0}`,
          cues: nearby,
        });
      }
    }

    // Correlate YouTube Heatmap ("Mais assistido") peaks with spoken text
    const meta = safeReadJson<Record<string, any>>(path.join(META_DIR, `${id}.json`));
    for (const hp of (meta?.heatmap_peaks || []).slice(0, 3)) {
      const startSec = Number(hp.start_sec) || 0;
      const endSec = Number(hp.end_sec) || startSec + 20;
      const nearby = parsed.cues.filter((c) => c.startSec >= startSec - 10 && c.startSec <= endSec + 15).slice(0, 5);
      if (nearby.length) {
        burstSync.push({
          source: 'Heatmap (Mais assistido)',
          timeLabel: String(hp.time_label || formatTimeLabel(startSec)),
          detail: `Retenção relativa ${Math.round((Number(hp.value) || 0) * 100)}%`,
          cues: nearby,
        });
      }
    }

    const seenMins = new Set<string>();
    for (const cit of auditoria?.timestamps?.citacoes || []) {
      if (seenMins.size >= 5) break;
      const lbl = String(cit.minuto || formatTimeLabel(cit.segundos || 0));
      if (seenMins.has(lbl)) continue;
      seenMins.add(lbl);
      const targetSec = Number(cit.segundos) || 0;
      const nearby = parsed.cues.filter((c) => c.startSec >= targetSec - 15 && c.startSec <= targetSec + 25).slice(0, 4);
      if (nearby.length) {
        burstSync.push({
          source: '2ª Tela (Comentários)',
          timeLabel: lbl,
          detail: `${cit.likes || 0} curtidas · ${cit.autor || ''}`,
          cues: nearby,
        });
      }
    }

    return res.json({
      available: true,
      file: loc.relPath,
      format: parsed.format,
      cueCount: parsed.cues.length,
      wordCount: parsed.wordCount,
      durationSec: parsed.durationSec,
      cues: parsed.cues,
      burstSync,
    });
  });

  app.post('/api/videos/:id/transcript', (req: Request, res: Response) => {
    try {
      const id = String(req.params.id || '');
      if (!VIDEO_ID_RE.test(id)) return res.status(400).json({ error: 'ID inválido' });
      const content = String(req.body?.content || '');
      const filename = typeof req.body?.filename === 'string' ? req.body.filename : undefined;
      if (!content.trim()) return res.status(400).json({ error: 'Conteúdo vazio' });
      const { parsed, relPath } = saveVideoTranscript(id, content, filename);
      catalogCache = null;
      transcriptSearchCache = null;
      return res.json({
        ok: true,
        id,
        file: relPath,
        cueCount: parsed.cues.length,
        wordCount: parsed.wordCount,
        durationSec: parsed.durationSec,
      });
    } catch (err) {
      return res.status(400).json({ error: err instanceof Error ? err.message : 'Falha ao importar transcrição' });
    }
  });

  app.post('/api/transcripts/batch', (req: Request, res: Response) => {
    const files = Array.isArray(req.body?.files) ? req.body.files : [];
    if (!files.length) return res.status(400).json({ error: 'Nenhum arquivo enviado' });

    const cluster = safeReadJson<Record<string, any>>(path.join(DADOS_DIR, 'cluster_malevola_redcast_consolidado.json'));
    const clusterIds: string[] = Array.isArray(cluster?.videos) ? cluster.videos.map((v: any) => String(v.id)) : [];
    const results: Array<{ filename: string; videoId: string | null; ok: boolean; cueCount?: number; error?: string }> = [];

    for (const item of files.slice(0, 60)) {
      const filename = String(item?.filename || '');
      const content = String(item?.content || '');
      // Match known cluster ID inside filename first, else generic 11-char YT ID
      let vid: string | null = clusterIds.find((cid) => filename.includes(cid)) || null;
      if (!vid) {
        const m = filename.match(/(?:^|[^A-Za-z0-9_-])([A-Za-z0-9_-]{11})(?:\.[A-Za-z-]+)*\.(?:vtt|txt|srt)$/i);
        if (m) vid = m[1];
      }
      if (!vid) {
        results.push({ filename, videoId: null, ok: false, error: 'ID do YouTube (11 chars) não encontrado no nome do arquivo' });
        continue;
      }
      try {
        const { parsed } = saveVideoTranscript(vid, content, filename);
        results.push({ filename, videoId: vid, ok: true, cueCount: parsed.cues.length });
      } catch (err) {
        results.push({ filename, videoId: vid, ok: false, error: err instanceof Error ? err.message : 'Erro ao processar' });
      }
    }
    catalogCache = null;
    transcriptSearchCache = null;
    return res.json({
      ok: true,
      imported: results.filter((r) => r.ok).length,
      failed: results.filter((r) => !r.ok).length,
      results,
    });
  });

  const buildTranscriptSearchIndex = (): TranscriptSearchVideoIndex[] => {
    if (transcriptSearchCache) return transcriptSearchCache;
    const cat = buildCatalog();
    const cluster = safeReadJson<Record<string, any>>(path.join(DADOS_DIR, 'cluster_malevola_redcast_consolidado.json'));
    const clusterById = new Map<string, any>();
    for (const cv of Array.isArray(cluster?.videos) ? cluster.videos : []) {
      clusterById.set(String(cv.id), cv);
    }

    const candidateIds = new Set<string>([
      ...cat.videos.map((v) => v.id),
      ...clusterById.keys(),
    ]);

    const indexed: TranscriptSearchVideoIndex[] = [];
    for (const id of candidateIds) {
      const loc = findTranscriptFile(ROOT_DIR, id);
      if (!loc) continue;
      const raw = fs.readFileSync(loc.path, 'utf8');
      const parsed = parseTranscriptContent(raw, loc.path.endsWith('.vtt') ? 'vtt' : 'txt');
      if (!parsed.cues.length) continue;

      const summary = cat.videosById.get(id);
      const cv = clusterById.get(id);
      indexed.push({
        id,
        title: summary?.title || String(cv?.titulo || `Vídeo ${id}`),
        channel: (summary?.channel || String(cv?.canal || 'Canal não mapeado')).trim(),
        grupo: cv?.grupo ? String(cv.grupo) : null,
        isCluster: Boolean(cv),
        durationSec: summary?.durationSec ?? (typeof cv?.duration_sec === 'number' ? cv.duration_sec : parsed.durationSec),
        views: summary?.views ?? (typeof cv?.views === 'number' ? cv.views : null),
        wordCount: parsed.wordCount,
        cues: parsed.cues.map((c, idx) => ({
          idx,
          startSec: c.startSec,
          timeLabel: c.timeLabel,
          text: c.text,
          folded: foldAccents(c.text),
        })),
      });
    }

    transcriptSearchCache = indexed;
    return indexed;
  };

  app.get('/api/transcripts/search', (req: Request, res: Response) => {
    const rawQ = String(req.query.q || '').trim();
    const grupo = String(req.query.grupo || '').trim();
    const scope = String(req.query.scope || 'cluster') === 'all' ? 'all' : 'cluster';
    const limit = Math.min(50, Math.max(1, parseInt(String(req.query.limit || '35'), 10) || 35));

    const index = buildTranscriptSearchIndex();
    const scoped = index.filter((v) => {
      if (scope === 'cluster' && !v.isCluster) return false;
      if (grupo && grupo !== 'all' && v.grupo !== grupo) return false;
      return true;
    });

    const totalIndexedWords = scoped.reduce((acc, v) => acc + v.wordCount, 0);
    if (rawQ.length < 2) {
      return res.json({
        query: rawQ,
        scope,
        totalIndexedVideos: scoped.length,
        totalIndexedWords,
        totalMatchingVideos: 0,
        totalMatchingCues: 0,
        items: [],
      });
    }

    const qFolded = foldAccents(rawQ);
    const matches: Array<{
      id: string;
      title: string;
      channel: string;
      grupo: string | null;
      durationSec: number | null;
      views: number | null;
      wordCount: number;
      matchCount: number;
      cues: Array<{ idx: number; startSec: number; timeLabel: string; text: string }>;
    }> = [];

    let totalMatchingCues = 0;
    for (const v of scoped) {
      const hitCues = v.cues.filter((c) => c.folded.includes(qFolded));
      if (!hitCues.length) continue;
      totalMatchingCues += hitCues.length;
      matches.push({
        id: v.id,
        title: v.title,
        channel: v.channel,
        grupo: v.grupo,
        durationSec: v.durationSec,
        views: v.views,
        wordCount: v.wordCount,
        matchCount: hitCues.length,
        cues: hitCues.slice(0, 6).map(({ idx, startSec, timeLabel, text }) => ({
          idx,
          startSec,
          timeLabel,
          text,
        })),
      });
    }

    matches.sort((a, b) => b.matchCount - a.matchCount || (b.views ?? 0) - (a.views ?? 0));

    return res.json({
      query: rawQ,
      scope,
      totalIndexedVideos: scoped.length,
      totalIndexedWords,
      totalMatchingVideos: matches.length,
      totalMatchingCues,
      items: matches.slice(0, limit),
    });
  });

  if (!IS_PROD) {
    const { createServer: createViteServer } = await import('vite');
    const vite = await createViteServer({
      server: { middlewareMode: true, hmr: false },
      appType: 'spa',
    });
    app.use(vite.middlewares);
  } else {
    const distDir = path.join(ROOT_DIR, 'dist');
    app.use(express.static(distDir));
    app.get('*', (_req: Request, res: Response) => {
      res.sendFile(path.join(distDir, 'index.html'));
    });
  }

  app.listen(PORT, '0.0.0.0', () => {
    console.log(`[Observatório 2026] Servidor ativo em http://0.0.0.0:${PORT} (${IS_PROD ? 'prod' : 'dev'})`);
  });
}

startServer().catch((err) => {
  console.error('[Observatório 2026] Falha ao iniciar servidor:', err);
  process.exit(1);
});
