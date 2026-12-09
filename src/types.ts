export type SectionKey =
  | 'overview'
  | 'cluster'
  | 'dossiers'
  | 'watchlist'
  | 'fatos'
  | 'channels'
  | 'analyzer'
  | 'docs';

export interface VideoSummary {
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
}

export interface OverviewData {
  counts: {
    videosIndexed: number;
    forenseCount: number;
    auditoriaCount: number;
    commentsFilesCount: number;
    metaFilesCount: number;
    transcriptsCount: number;
    videosWithLikes: number;
    videosWithBursts: number;
    totalCommentsAudited: number;
    totalCommentLikesSum: number;
    totalAuthorsEngajados: number;
    totalChannelsMapped: number;
    watchlistTotal: number;
    fatosCount: number;
    evasionPatternsCount: number;
    reportsInReadme: number;
    docsCount: number;
    liveStreamsCount: number;
  };
  achDistribution: Array<{ code: string; label: string; count: number; color: string }>;
  ttpDistribution: Array<{ id: string; name: string; count: number }>;
  sentimentAggregate: Array<{ key: string; label: string; count: number; pct: number }>;
  sentimentAuditedVideos: number;
  topCitedActors: Array<{ ator: string; mencoes: number }>;
  topChannels: Array<{
    name: string;
    videos: number;
    comments: number;
    likes: number;
    authors: number;
    monocanalPct: number;
    watchlistCount: number;
  }>;
  topForensicVideos: VideoSummary[];
  mediaFrames: Array<{ filename: string; url: string; label: string }>;
  uniqueChannelsCount: number;
}

export interface CustodyFile {
  file: string;
  exists: boolean;
  sizeBytes: number;
  sha256: string | null;
}

export interface VideoDetailResponse {
  summary: VideoSummary;
  description: string | null;
  youtubeUrl: string;
  hasTranscript?: boolean;
  transcriptFile?: string | null;
  forense: Record<string, any> | null;
  auditoria: Record<string, any> | null;
  custody: CustodyFile[];
}

export interface RawCommentItem {
  idx: number;
  id: string;
  author: string;
  text: string;
  likes: number;
  parent: string;
  isReply: boolean;
  timeText: string;
  timestamp: number;
  hChar: number;
  affective: boolean;
}

export interface WatchlistProfile {
  author: string;
  author_id: string;
  score: number;
  imc: number | null;
  imc_breakdown: Record<string, number> | null;
  comment_count: number;
  videos_count: number;
  channels: string[];
  avg_entropy: number | null;
  repetition_ratio: number | null;
  shared_scripts: number;
  suspicious_handle: boolean;
  sample_comment: string;
  joined_date: string | null;
  subscribers: string | null;
  categoria_adequada: string;
  nivel_certeza: string;
  confianca_certeza: number | string | null;
  polo: string;
  polo_original: string | null;
  errata: string | Record<string, unknown> | null;
  evento_origem: string | null;
  evidencias_inorganicas: string[];
  evidencias_humanidade: string[];
  comentarios_auditados: Array<string | { text?: string; texto?: string; video?: string; video_id?: string; canal?: string }>;
}

export interface FactNarrative {
  id: string;
  tema: string;
  gatilhos_lexicos: string[];
  alegacao_militancia: string;
  veredito_pericial: string;
  classificacao_ach: string;
  autos_processuais: string;
  provas_materiais: string[];
  triangulacao_3v: {
    vertice_1_testemunhal: string;
    vertice_2_documental: string;
    vertice_3_contextual: string;
  };
  sintese_contraditorio: string;
}

export interface EvasionDict {
  versao: string;
  descricao: string;
  total_padroes: number;
  regras_ofuscacao: {
    substituicao_leet: Record<string, string[]>;
    espacamento_intercalado: string;
    pontuacao_evasiva: string;
  };
  categorias: Record<
    string,
    {
      descricao: string;
      termos: Array<{ regex: string; termo_base: string; exemplo_real: string }>;
    }
  >;
}

export interface DocMeta {
  slug: string;
  title: string;
  file: string;
  category: string;
  description: string;
  sizeBytes: number;
}

export interface ReportCatalogEntry {
  code: string;
  num: number;
  filename: string;
  title: string;
  videoId: string | null;
  hasLocalData: boolean;
  hasForense: boolean;
}

export interface TranscriptSearchMatch {
  id: string;
  title: string;
  channel: string;
  grupo: string | null;
  durationSec: number | null;
  views: number | null;
  wordCount: number;
  matchCount: number;
  cues: Array<{
    idx: number;
    startSec: number;
    timeLabel: string;
    text: string;
  }>;
}

export interface TranscriptSearchResponse {
  query: string;
  scope: 'cluster' | 'all';
  totalIndexedVideos: number;
  totalIndexedWords: number;
  totalMatchingVideos: number;
  totalMatchingCues: number;
  items: TranscriptSearchMatch[];
}
