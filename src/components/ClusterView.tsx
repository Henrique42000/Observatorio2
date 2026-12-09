import { useEffect, useState } from 'react';
import {
  ArrowUpRight,
  Check,
  Copy,
  Download,
  FileUp,
  Loader2,
  Play,
  Search,
  X,
} from 'lucide-react';
import type { TranscriptSearchResponse } from '../types';
import { achShortLabel, achTextColor, fmtDec, fmtDuration, fmtInt, fmtPct } from '../utils/format';

interface ClusterViewProps {
  onOpenVideo: (
    id: string,
    opts?: { tab?: 'forense' | 'publico' | 'comentarios' | 'transcricao' | 'custodia'; highlightSec?: number },
  ) => void;
  onOpenDoc: () => void;
}

type ClusterTab = 'eixos' | 'asaa' | 'rede' | 'pendencias';

interface ClusterResponse {
  cluster: string;
  gerado_em: string;
  totais: {
    videos_total: number;
    canais_distintos: number;
    comentarios_coletados: number;
    comentarios_reportados: number;
    cobertura_pct: number;
    comentarios_likes_total: number;
    autores_unicos_global: number;
    autores_multi_video_2plus: number;
    autores_multi_video_3plus: number;
    autores_cross_eixo: number;
    watchlist_icd203_unicos: number;
    views_29_novos: number;
    live_chat_streams_coletados: number;
    live_chat_mensagens: number;
    live_chat_superchats: number;
    transcripts_prontos?: number;
    duracao_total_horas?: number;
    palavras_transcritas_total?: number;
    blocos_fala_total?: number;
    videos_com_heatmap?: number;
    views_total_cluster?: number;
    comentarios_recuperados_obs2?: number;
    ach_distribuicao: Record<string, number>;
  };
  por_grupo: Array<{
    grupo: string;
    videos: number;
    views: number;
    comments: number;
    autores_unicos: number;
    comment_likes: number;
    stances: Record<string, number>;
    sentiment: Record<string, number>;
  }>;
  videos: Array<{
    id: string;
    ref: string;
    prio: string;
    eixo: string;
    grupo: string;
    is_new: boolean;
    canal: string;
    title: string;
    upload_date: string | null;
    duration_sec: number | null;
    views: number | null;
    reported_comments: number;
    collected_comments: number;
    coverage_pct: number;
    gini: number | null;
    h_char: number | null;
    scripts_confirmados: number;
    perfis_suspeitos: number;
    watchlist_hits: number;
    ach: 'H1' | 'H2' | 'H3' | 'INCONCLUSIVO';
    ach_conf: number;
    live_chat_collected: number;
    live_chat_superchats: number;
    transcript_collected: boolean;
    transcript_file?: string | null;
  }>;
  live_chats: Array<{
    id: string;
    canal: string;
    total_mensagens: number;
    autores_unicos: number;
    minutos_distintos: number;
    media_por_minuto: number;
    picos_z_maior_3: Array<{ janela: string; mensagens: number; z_score: number }>;
    superchats: Array<{ author: string; amount_string: string; offset_min: number | null; message: string }>;
  }>;
  top_autores_cross_video: Array<{
    handle: string;
    author_id: string;
    videos_count: number;
    videos: string[];
    grupos_count: number;
    grupos: string[];
    total_comments: number;
    total_likes: number;
    in_watchlist: boolean;
    wl_score: number;
    samples: Array<{ video_id: string; canal: string; likes: number; text: string }>;
  }>;
  watchlist_detectados: Array<{
    handle: string;
    wl_score: number;
    videos_count: number;
    videos: string[];
    total_comments: number;
    total_likes: number;
    sample: { video_id: string; canal: string; text: string } | null;
  }>;
  scripts_cross_video: Array<{
    texto_amostra: string;
    ocorrencias: number;
    videos_distintos: number;
    videos: string[];
    autores_distintos: number;
    tipo: string;
    autores: string[];
  }>;
  asa_a_consolidado?: {
    videos_transcritos: number;
    duracao_total_seg: number;
    duracao_total_horas: number;
    palavras_total: number;
    blocos_fala_total: number;
    termos_frequencia: Array<{
      termo: string;
      total_mencoes: number;
      videos_distintos: number;
      top_videos: Array<{ id: string; canal: string; count: number }>;
    }>;
    live_chat_burst_sync: Array<{
      id: string;
      canal: string;
      total_mensagens: number;
      total_picos: number;
      picos_sincronizados: Array<{
        janela: string;
        mensagens: number;
        z_score: number;
        resumo_fala: string;
      }>;
    }>;
    heatmap_sync: Array<{
      id: string;
      canal: string;
      title: string;
      views: number;
      duration_sec: number;
      picos: Array<{
        time_label: string;
        value: number;
        fala_verbatim: string;
      }>;
    }>;
  };
}

export function ClusterView({ onOpenVideo, onOpenDoc }: ClusterViewProps) {
  const [data, setData] = useState<ClusterResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [tab, setTab] = useState<ClusterTab>('eixos');
  const [grupoFilter, setGrupoFilter] = useState('all');
  const [videoSearch, setVideoSearch] = useState('');

  // Cross-video filter
  const [authorQuery, setAuthorQuery] = useState('');
  const [onlyWl, setOnlyWl] = useState(false);

  // Live collector state
  const [collectInput, setCollectInput] = useState('');
  const [collecting, setCollecting] = useState(false);
  const [collectMsg, setCollectMsg] = useState<{ ok: boolean; text: string; id?: string } | null>(null);

  // Batch VTT upload + copy state
  const [uploading, setUploading] = useState(false);
  const [uploadResult, setUploadResult] = useState<{ imported: number; failed: number; results: any[] } | null>(null);
  const [copiedCmd, setCopiedCmd] = useState<'ps' | 'bash' | null>(null);

  // Global Asa A transcript search state
  const [tsQuery, setTsQuery] = useState('');
  const [tsGrupo, setTsGrupo] = useState('all');
  const [tsResp, setTsResp] = useState<TranscriptSearchResponse | null>(null);
  const [tsLoading, setTsLoading] = useState(false);
  const [tsError, setTsError] = useState<string | null>(null);

  const loadCluster = () => {
    setLoading(true);
    fetch('/api/cluster/malevola')
      .then((r) => r.json())
      .then((json: ClusterResponse) => setData(json))
      .finally(() => setLoading(false));
  };

  useEffect(() => {
    loadCluster();
  }, []);

  useEffect(() => {
    if (tab !== 'asaa') return;
    const trimmed = tsQuery.trim();
    if (trimmed.length < 2) {
      setTsResp(null);
      setTsError(null);
      setTsLoading(false);
      return;
    }
    let active = true;
    const timer = window.setTimeout(() => {
      setTsLoading(true);
      setTsError(null);
      const params = new URLSearchParams({
        q: trimmed,
        scope: 'cluster',
        limit: '35',
      });
      if (tsGrupo !== 'all') params.set('grupo', tsGrupo);
      fetch(`/api/transcripts/search?${params.toString()}`)
        .then((r) => {
          if (!r.ok) throw new Error(`HTTP ${r.status}`);
          return r.json();
        })
        .then((json: TranscriptSearchResponse) => {
          if (active) setTsResp(json);
        })
        .catch((err) => {
          if (active) setTsError(err instanceof Error ? err.message : 'Erro na busca global de falas');
        })
        .finally(() => {
          if (active) setTsLoading(false);
        });
    }, 220);

    return () => {
      active = false;
      window.clearTimeout(timer);
    };
  }, [tab, tsQuery, tsGrupo]);

  const handleCollect = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!collectInput.trim() || collecting) return;
    setCollecting(true);
    setCollectMsg(null);
    try {
      const r = await fetch('/api/collect', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ urlOrId: collectInput.trim(), maxComments: 1800 }),
      });
      const j = await r.json();
      if (!r.ok) throw new Error(j.error || `HTTP ${r.status}`);
      setCollectMsg({
        ok: true,
        id: j.result.id,
        text: `Coletado ${j.result.id} (${j.result.channel}): ${fmtInt(j.result.collectedComments)} comentários${j.result.liveChatCount ? ` + ${fmtInt(j.result.liveChatCount)} chat` : ''} · ${j.result.achLabel}`,
      });
      setCollectInput('');
    } catch (err) {
      setCollectMsg({
        ok: false,
        text: err instanceof Error ? err.message : 'Erro ao coletar vídeo',
      });
    } finally {
      setCollecting(false);
    }
  };

  const handleBatchUpload = async (filesList: FileList | null) => {
    if (!filesList || filesList.length === 0) return;
    setUploading(true);
    setUploadResult(null);
    try {
      const files = await Promise.all(
        Array.from(filesList).slice(0, 50).map(async (f) => ({
          filename: f.name,
          content: await f.text(),
        }))
      );
      const r = await fetch('/api/transcripts/batch', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ files }),
      });
      const j = await r.json();
      if (!r.ok) throw new Error(j.error || `HTTP ${r.status}`);
      setUploadResult(j);
      loadCluster();
    } catch (err) {
      setUploadResult({
        imported: 0,
        failed: 1,
        results: [{ filename: 'envio', ok: false, error: err instanceof Error ? err.message : 'Erro' }],
      });
    } finally {
      setUploading(false);
    }
  };

  if (loading || !data) {
    return (
      <div className="space-y-6 animate-pulse">
        <div className="h-24 bg-white border border-[#E2E6EC] rounded-lg" />
        <div className="h-72 bg-white border border-[#E2E6EC] rounded-lg" />
      </div>
    );
  }

  const T = data.totais;
  const missingVttIds = data.videos.filter((v) => !v.transcript_collected).map((v) => v.id);
  const psCommand = missingVttIds.length
    ? `mkdir dados\\transcricoes -Force\n$ids = @(${missingVttIds.map((id) => `"${id}"`).join(', ')})\nforeach ($id in $ids) {\n  yt-dlp --skip-download --write-auto-sub --write-sub --sub-lang "pt,pt-BR" --sub-format vtt --write-info-json -o "dados/transcricoes/%(id)s.%(ext)s" "https://www.youtube.com/watch?v=$id"\n}`
    : '# Todas as 35 legendas já foram importadas!';
  const bashCommand = missingVttIds.length
    ? `mkdir -p dados/transcricoes\nfor id in ${missingVttIds.join(' ')}; do\n  yt-dlp --skip-download --write-auto-sub --write-sub --sub-lang "pt,pt-BR" --sub-format vtt --write-info-json -o "dados/transcricoes/%(id)s.%(ext)s" "https://www.youtube.com/watch?v=$id"\ndone`
    : '# Todas as 35 legendas já foram importadas!';

  const copyCommand = (kind: 'ps' | 'bash') => {
    navigator.clipboard?.writeText(kind === 'ps' ? psCommand : bashCommand).then(() => {
      setCopiedCmd(kind);
      window.setTimeout(() => setCopiedCmd(null), 1600);
    });
  };

  const filteredVideos = data.videos.filter((v) => {
    if (grupoFilter !== 'all' && v.grupo !== grupoFilter) return false;
    if (!videoSearch.trim()) return true;
    const q = videoSearch.toLowerCase();
    return v.id.toLowerCase().includes(q) || v.canal.toLowerCase().includes(q) || v.title.toLowerCase().includes(q);
  });

  const authorSource = onlyWl
    ? data.watchlist_detectados.map((w) => ({
        handle: w.handle,
        videos_count: w.videos_count,
        videos: w.videos,
        grupos_count: 0,
        total_comments: w.total_comments,
        total_likes: w.total_likes,
        in_watchlist: true,
        wl_score: w.wl_score,
        sampleText: w.sample?.text || '',
      }))
    : data.top_autores_cross_video.map((a) => ({
        handle: a.handle,
        videos_count: a.videos_count,
        videos: a.videos,
        grupos_count: a.grupos_count,
        total_comments: a.total_comments,
        total_likes: a.total_likes,
        in_watchlist: a.in_watchlist,
        wl_score: a.wl_score,
        sampleText: a.samples?.[0]?.text || '',
      }));

  const filteredAuthors = authorSource.filter((a) => {
    if (!authorQuery.trim()) return true;
    return (
      a.handle.toLowerCase().includes(authorQuery.toLowerCase()) ||
      a.sampleText.toLowerCase().includes(authorQuery.toLowerCase())
    );
  });

  return (
    <div className="space-y-6">
      {/* Header + Actions */}
      <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-4 pb-5 border-b border-[#E2E6EC]">
        <div>
          <h1 className="text-2xl font-bold tracking-tight text-[#0F172A]">
            Cluster Malévola Alves × RedCast & Coleta ao Vivo
          </h1>
          <p className="text-sm text-[#475569] mt-1">
            Monitoramento cruzado de {T.videos_total} vídeos em {T.canais_distintos} canais · {fmtInt(T.comentarios_coletados)} comentários e {fmtInt(T.live_chat_mensagens)} mensagens de live chat.
          </p>
        </div>
        <div className="flex flex-wrap items-center gap-2 shrink-0">
          <button
            type="button"
            onClick={onOpenDoc}
            className="inline-flex items-center gap-1.5 px-3 py-1.5 text-xs font-medium rounded-md border border-[#CBD5E1] bg-white text-[#0F172A] hover:bg-[#F8FAFC] whitespace-nowrap cursor-pointer"
          >
            Ler Mega-Dossiê (Vols. 01–03)
            <ArrowUpRight className="w-3.5 h-3.5" />
          </button>
          <a
            href="/api/exports/malevola-pack.zip"
            download="pacote_cluster_malevola_2026-12-08.zip"
            className="inline-flex items-center gap-1.5 px-3 py-1.5 text-xs font-medium rounded-md bg-[#1D3557] text-white hover:bg-[#152843] whitespace-nowrap"
          >
            <Download className="w-3.5 h-3.5" />
            Exportar Pacote (.zip)
          </a>
        </div>
      </div>

      {/* Live YouTube Collector Bar (no API key required) */}
      <section className="bg-white border border-[#E2E6EC] rounded-lg p-5">
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-3 mb-3">
          <div>
            <h2 className="text-sm font-semibold text-[#0F172A]">
              Coletor Público ao Vivo (YouTube → 7 Camadas Forenses + Auditoria §11)
            </h2>
            <p className="text-xs text-[#64748B] mt-0.5">
              Cole qualquer URL ou ID do YouTube para coletar comentários públicos e replay de live chat em tempo real (sem chave de API). Legendas continuam exigindo importação .vtt local.
            </p>
          </div>
        </div>
        <form onSubmit={handleCollect} className="flex flex-col sm:flex-row gap-2.5">
          <input
            type="text"
            value={collectInput}
            onChange={(e) => setCollectInput(e.target.value)}
            placeholder="Ex.: https://www.youtube.com/watch?v=CKDQItjxT2Y ou ID de 11 caracteres..."
            className="flex-1 px-3.5 py-2 text-sm bg-[#F8FAFC] border border-[#CBD5E1] rounded-md text-[#0F172A] placeholder:text-[#64748B] focus:outline-none focus:border-[#1D3557] focus:bg-white"
          />
          <button
            type="submit"
            disabled={collecting || !collectInput.trim()}
            className="inline-flex items-center justify-center gap-2 px-4 py-2 text-xs font-semibold rounded-md bg-[#1D3557] text-white hover:bg-[#152843] disabled:opacity-50 whitespace-nowrap cursor-pointer"
          >
            {collecting ? <Loader2 className="w-3.5 h-3.5 animate-spin" /> : <Play className="w-3.5 h-3.5" />}
            {collecting ? 'Coletando e auditando...' : 'Coletar e Auditar'}
          </button>
        </form>
        {collectMsg && (
          <div className={`mt-3 text-xs flex flex-wrap items-center justify-between gap-2 ${collectMsg.ok ? 'text-[#15803D]' : 'text-[#DC2626]'}`}>
            <span>{collectMsg.text}</span>
            {collectMsg.ok && collectMsg.id && (
              <button
                type="button"
                onClick={() => onOpenVideo(collectMsg.id!)}
                className="font-semibold text-[#1D3557] hover:underline inline-flex items-center gap-1 cursor-pointer"
              >
                Abrir dossiê de {collectMsg.id}
                <ArrowUpRight className="w-3.5 h-3.5" />
              </button>
            )}
          </div>
        )}
      </section>

      {/* KPI Strip */}
      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-4">
        <div className="bg-white border border-[#E2E6EC] rounded-lg p-4">
          <p className="text-xs text-[#64748B]">Vídeos / Canais</p>
          <p className="text-xl font-bold font-mono tabular-nums text-[#0F172A] mt-1">
            {T.videos_total} / {T.canais_distintos}
          </p>
        </div>
        <div className="bg-white border border-[#E2E6EC] rounded-lg p-4">
          <p className="text-xs text-[#64748B]">Comentários (cobert.)</p>
          <p className="text-xl font-bold font-mono tabular-nums text-[#0F172A] mt-1">
            {fmtInt(T.comentarios_coletados)}
          </p>
          <p className="text-[11px] font-mono text-[#64748B] mt-0.5">{fmtPct(T.cobertura_pct)} do total</p>
        </div>
        <div className="bg-white border border-[#E2E6EC] rounded-lg p-4">
          <p className="text-xs text-[#64748B]">Live Chat Replay</p>
          <p className="text-xl font-bold font-mono tabular-nums text-[#0F172A] mt-1">
            {fmtInt(T.live_chat_mensagens)}
          </p>
          <p className="text-[11px] font-mono text-[#64748B] mt-0.5">{T.live_chat_streams_coletados} streams · {T.live_chat_superchats} SC</p>
        </div>
        <div className="bg-white border border-[#E2E6EC] rounded-lg p-4">
          <p className="text-xs text-[#64748B]">Autores multi-vídeo</p>
          <p className="text-xl font-bold font-mono tabular-nums text-[#0F172A] mt-1">
            {fmtInt(T.autores_multi_video_2plus)}
          </p>
          <p className="text-[11px] font-mono text-[#64748B] mt-0.5">{fmtInt(T.autores_cross_eixo)} cross-eixo</p>
        </div>
        <div className="bg-white border border-[#E2E6EC] rounded-lg p-4">
          <p className="text-xs text-[#64748B]">Watchlist ICD-203</p>
          <p className="text-xl font-bold font-mono tabular-nums text-[#DC2626] mt-1">
            {fmtInt(T.watchlist_icd203_unicos)}
          </p>
          <p className="text-[11px] text-[#64748B] mt-0.5">Contas reincidentes</p>
        </div>
        <div className="bg-white border border-[#E2E6EC] rounded-lg p-4">
          <p className="text-xs text-[#64748B]">Transcrições (.vtt)</p>
          <p className={`text-xl font-bold font-mono tabular-nums mt-1 ${(T.transcripts_prontos || 0) >= T.videos_total ? 'text-[#15803D]' : 'text-[#D97706]'}`}>
            {T.transcripts_prontos || 0} / {T.videos_total}
          </p>
          <p className="text-[11px] font-mono text-[#64748B] mt-0.5">
            {T.duracao_total_horas ? `${T.duracao_total_horas}h · ${fmtInt(T.palavras_transcritas_total || 0)} pal.` : 'Asa A importada'}
          </p>
        </div>
      </div>

      {/* Sub-navigation tabs */}
      <div className="inline-flex flex-wrap p-1 bg-[#E8ECF2] rounded-md gap-1">
        <button
          type="button"
          onClick={() => setTab('eixos')}
          className={`px-3 py-1.5 text-xs font-medium rounded whitespace-nowrap cursor-pointer ${
            tab === 'eixos' ? 'bg-white text-[#0F172A] shadow-xs' : 'text-[#475569]'
          }`}
        >
          7 Eixos & Vídeos ({data.videos.length})
        </button>
        {data.asa_a_consolidado && (
          <button
            type="button"
            onClick={() => setTab('asaa')}
            className={`px-3 py-1.5 text-xs font-medium rounded whitespace-nowrap cursor-pointer ${
              tab === 'asaa' ? 'bg-white text-[#0F172A] shadow-xs' : 'text-[#475569]'
            }`}
          >
            Asa A (Fala, Picos & Heatmaps)
          </button>
        )}
        <button
          type="button"
          onClick={() => setTab('rede')}
          className={`px-3 py-1.5 text-xs font-medium rounded whitespace-nowrap cursor-pointer ${
            tab === 'rede' ? 'bg-white text-[#0F172A] shadow-xs' : 'text-[#475569]'
          }`}
        >
          Rede Cross-Video & Live Chats
        </button>
        <button
          type="button"
          onClick={() => setTab('pendencias')}
          className={`px-3 py-1.5 text-xs font-medium rounded whitespace-nowrap cursor-pointer ${
            tab === 'pendencias' ? 'bg-white text-[#0F172A] shadow-xs' : 'text-[#475569]'
          }`}
        >
          Importar .vtt ({missingVttIds.length === 0 ? '35/35 OK' : `${missingVttIds.length} faltam`})
        </button>
      </div>

      {/* TAB 1: 7 AXES + 35 VIDEOS */}
      {tab === 'eixos' && (
        <div className="space-y-6">
          <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
            <div className="px-6 py-4 border-b border-[#E2E6EC]">
              <h2 className="text-base font-semibold text-[#0F172A]">Comparativo entre os 7 Eixos Ideológicos</h2>
              <p className="text-xs text-[#64748B] mt-0.5">
                Clique em qualquer eixo para filtrar a tabela de 35 vídeos abaixo.
              </p>
            </div>
            <div className="overflow-x-auto">
              <table className="w-full text-sm border-collapse">
                <thead>
                  <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                    <th className="text-left py-2.5 px-4">Eixo</th>
                    <th className="text-right py-2.5 px-4">Vídeos</th>
                    <th className="text-right py-2.5 px-4">Comentários</th>
                    <th className="text-right py-2.5 px-4">Autores</th>
                    <th className="text-right py-2.5 px-4">Pró-Malévola</th>
                    <th className="text-right py-2.5 px-4">Contra Agressão</th>
                    <th className="text-right py-2.5 px-4">Escárnio</th>
                    <th className="text-right py-2.5 px-4">Técnico</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[#EEF1F5]">
                  {data.por_grupo.map((g) => {
                    const c = g.comments || 1;
                    const active = grupoFilter === g.grupo;
                    return (
                      <tr
                        key={g.grupo}
                        onClick={() => setGrupoFilter(active ? 'all' : g.grupo)}
                        className={`cursor-pointer transition-colors ${active ? 'bg-[#EFF6FF]' : 'hover:bg-[#F8FAFC]'}`}
                      >
                        <td className="py-3 px-4 font-medium text-[#0F172A]">{g.grupo}</td>
                        <td className="py-3 px-4 text-right font-mono tabular-nums text-xs">{g.videos}</td>
                        <td className="py-3 px-4 text-right font-mono tabular-nums text-xs font-semibold">{fmtInt(g.comments)}</td>
                        <td className="py-3 px-4 text-right font-mono tabular-nums text-xs">{fmtInt(g.autores_unicos)}</td>
                        <td className="py-3 px-4 text-right font-mono tabular-nums text-xs text-[#15803D]">
                          {fmtInt(g.stances.pro_malevola)} ({fmtPct((g.stances.pro_malevola * 100) / c)})
                        </td>
                        <td className="py-3 px-4 text-right font-mono tabular-nums text-xs text-[#DC2626]">
                          {fmtInt(g.stances.contra_agressao)} ({fmtPct((g.stances.contra_agressao * 100) / c)})
                        </td>
                        <td className="py-3 px-4 text-right font-mono tabular-nums text-xs">{fmtPct((g.sentiment.escarnio * 100) / c)}</td>
                        <td className="py-3 px-4 text-right font-mono tabular-nums text-xs">{fmtPct((g.sentiment.tecnico * 100) / c)}</td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          </section>

          <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
            <div className="px-6 py-4 border-b border-[#E2E6EC] flex flex-col sm:flex-row sm:items-center justify-between gap-3">
              <div>
                <h2 className="text-base font-semibold text-[#0F172A]">
                  Todos os Vídeos do Cluster ({filteredVideos.length})
                </h2>
                <p className="text-xs text-[#64748B] mt-0.5">
                  {grupoFilter !== 'all' ? `Filtrado por: ${grupoFilter}` : 'Clique em qualquer linha para abrir a auditoria forense completa'}
                </p>
              </div>
              <div className="flex items-center gap-2">
                {grupoFilter !== 'all' && (
                  <button
                    type="button"
                    onClick={() => setGrupoFilter('all')}
                    className="px-2.5 py-1.5 text-xs font-medium text-[#1D3557] border border-[#CBD5E1] rounded-md hover:bg-[#F8FAFC] cursor-pointer"
                  >
                    Limpar eixo
                  </button>
                )}
                <div className="relative">
                  <Search className="w-3.5 h-3.5 text-[#64748B] absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none" />
                  <input
                    type="text"
                    value={videoSearch}
                    onChange={(e) => setVideoSearch(e.target.value)}
                    placeholder="Filtrar vídeo ou canal..."
                    className="pl-8 pr-3 py-1.5 text-xs bg-[#F8FAFC] border border-[#CBD5E1] rounded-md text-[#0F172A] focus:outline-none focus:border-[#1D3557]"
                  />
                </div>
              </div>
            </div>
            <div className="overflow-x-auto">
              <table className="w-full text-sm border-collapse">
                <thead>
                  <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                    <th className="text-left py-2.5 px-4">Vídeo / Canal</th>
                    <th className="text-left py-2.5 px-4">Eixo</th>
                    <th className="text-right py-2.5 px-4">Views</th>
                    <th className="text-right py-2.5 px-4">Cmts (cobert.)</th>
                    <th className="text-right py-2.5 px-4">Chat</th>
                    <th className="text-right py-2.5 px-4">WL</th>
                    <th className="text-left py-2.5 px-4">ACH</th>
                    <th className="text-left py-2.5 px-4">Asa A (.vtt)</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[#EEF1F5]">
                  {filteredVideos.map((v) => (
                    <tr
                      key={v.id}
                      onClick={() => onOpenVideo(v.id)}
                      className="hover:bg-[#F8FAFC] cursor-pointer transition-colors"
                    >
                      <td className="py-3 px-4 max-w-[360px]">
                        <p className="text-xs font-medium text-[#0F172A] truncate">{v.title}</p>
                        <p className="text-[11px] text-[#64748B] font-mono mt-0.5">
                          {v.canal} · {v.id} · {v.duration_sec ? fmtDuration(v.duration_sec) : '—'}
                        </p>
                      </td>
                      <td className="py-3 px-4 text-xs text-[#475569] whitespace-nowrap">{v.grupo}</td>
                      <td className="py-3 px-4 text-right font-mono tabular-nums text-xs">{fmtInt(v.views)}</td>
                      <td className="py-3 px-4 text-right font-mono tabular-nums text-xs">
                        {fmtInt(v.collected_comments)} ({fmtPct(v.coverage_pct)})
                      </td>
                      <td className="py-3 px-4 text-right font-mono tabular-nums text-xs">
                        {v.live_chat_collected > 0 ? fmtInt(v.live_chat_collected) : '—'}
                      </td>
                      <td className="py-3 px-4 text-right font-mono tabular-nums text-xs">{v.watchlist_hits}</td>
                      <td className={`py-3 px-4 text-xs font-medium whitespace-nowrap ${achTextColor(v.ach)}`}>
                        {achShortLabel(v.ach)}
                      </td>
                      <td className={`py-3 px-4 text-xs font-medium whitespace-nowrap ${v.transcript_collected ? 'text-[#15803D]' : 'text-[#D97706]'}`}>
                        {v.transcript_collected ? 'Importada' : 'Pendente'}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>
        </div>
      )}

      {/* TAB 2: CROSS-VIDEO NETWORK & LIVE CHATS */}
      {tab === 'rede' && (
        <div className="space-y-6">
          {/* Live Chat Bursts & Superchats */}
          <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
            <div className="px-6 py-4 border-b border-[#E2E6EC]">
              <h2 className="text-base font-semibold text-[#0F172A]">Replays de Live Chat & Picos Z &gt; 3,0</h2>
              <p className="text-xs text-[#64748B] mt-0.5">
                {fmtInt(T.live_chat_mensagens)} mensagens em 6 transmissões ao vivo com 5 rajadas anômalas e {T.live_chat_superchats} Superchats.
              </p>
            </div>
            <div className="overflow-x-auto">
              <table className="w-full text-sm border-collapse">
                <thead>
                  <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                    <th className="text-left py-2.5 px-4">Vídeo / Canal</th>
                    <th className="text-right py-2.5 px-4">Mensagens</th>
                    <th className="text-right py-2.5 px-4">Autores</th>
                    <th className="text-right py-2.5 px-4">Média/min</th>
                    <th className="text-left py-2.5 px-4">Picos Z &gt; 3,0</th>
                    <th className="text-left py-2.5 px-4">Superchats</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[#EEF1F5]">
                  {data.live_chats.map((lc) => (
                    <tr
                      key={lc.id}
                      onClick={() => onOpenVideo(lc.id)}
                      className="hover:bg-[#F8FAFC] cursor-pointer"
                    >
                      <td className="py-3 px-4 text-xs">
                        <span className="font-mono font-medium text-[#1D3557]">{lc.id}</span>
                        <span className="text-[#64748B]"> · {lc.canal}</span>
                      </td>
                      <td className="py-3 px-4 text-right font-mono tabular-nums text-xs">{fmtInt(lc.total_mensagens)}</td>
                      <td className="py-3 px-4 text-right font-mono tabular-nums text-xs">{fmtInt(lc.autores_unicos)}</td>
                      <td className="py-3 px-4 text-right font-mono tabular-nums text-xs">{fmtDec(lc.media_por_minuto, 2)}</td>
                      <td className="py-3 px-4 font-mono text-xs text-[#DC2626]">
                        {lc.picos_z_maior_3.length
                          ? lc.picos_z_maior_3.map((p) => `${p.janela} (Z=${p.z_score})`).join(' · ')
                          : 'Nenhum'}
                      </td>
                      <td className="py-3 px-4 text-xs text-[#334155]">
                        {lc.superchats.length
                          ? lc.superchats.map((s) => `${s.amount_string} (${s.author}): "${s.message.slice(0, 70)}..."`).join(' | ')
                          : '—'}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>

          {/* Multi-video Authors & Watchlist */}
          <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
            <div className="px-6 py-4 border-b border-[#E2E6EC] flex flex-col sm:flex-row sm:items-center justify-between gap-3">
              <div>
                <h2 className="text-base font-semibold text-[#0F172A]">
                  {onlyWl ? `Contas da Watchlist ICD-203 no Cluster (${data.watchlist_detectados.length})` : `Top Autores Multi-Vídeo (${T.autores_multi_video_2plus} contas em 2+ vídeos)`}
                </h2>
                <p className="text-xs text-[#64748B] mt-0.5">
                  Cruzamento por ID de canal e handle através dos 35 vídeos.
                </p>
              </div>
              <div className="flex flex-wrap items-center gap-2">
                <button
                  type="button"
                  onClick={() => setOnlyWl((v) => !v)}
                  className={`px-3 py-1.5 text-xs font-medium rounded-md border cursor-pointer ${
                    onlyWl ? 'bg-[#1D3557] text-white border-[#1D3557]' : 'bg-white text-[#334155] border-[#CBD5E1]'
                  }`}
                >
                  {onlyWl ? 'Mostrando Watchlist ICD-203' : 'Filtrar Watchlist ICD-203'}
                </button>
                <input
                  type="text"
                  value={authorQuery}
                  onChange={(e) => setAuthorQuery(e.target.value)}
                  placeholder="Buscar @handle ou texto..."
                  className="px-3 py-1.5 text-xs bg-[#F8FAFC] border border-[#CBD5E1] rounded-md text-[#0F172A] focus:outline-none focus:border-[#1D3557]"
                />
              </div>
            </div>
            <div className="overflow-x-auto">
              <table className="w-full text-sm border-collapse">
                <thead>
                  <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                    <th className="text-left py-2.5 px-4">Autor</th>
                    <th className="text-right py-2.5 px-4">Vídeos</th>
                    <th className="text-right py-2.5 px-4">Cmts</th>
                    <th className="text-right py-2.5 px-4">Likes</th>
                    <th className="text-left py-2.5 px-4">Watchlist</th>
                    <th className="text-left py-2.5 px-4">IDs & Amostra</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[#EEF1F5]">
                  {filteredAuthors.slice(0, 35).map((a) => (
                    <tr key={a.handle}>
                      <td className="py-3 px-4 font-mono text-xs font-medium text-[#0F172A] whitespace-nowrap">{a.handle}</td>
                      <td className="py-3 px-4 text-right font-mono tabular-nums text-xs">{a.videos_count}</td>
                      <td className="py-3 px-4 text-right font-mono tabular-nums text-xs">{a.total_comments}</td>
                      <td className="py-3 px-4 text-right font-mono tabular-nums text-xs">{fmtInt(a.total_likes)}</td>
                      <td className={`py-3 px-4 text-xs font-medium whitespace-nowrap ${a.in_watchlist ? 'text-[#DC2626]' : 'text-[#64748B]'}`}>
                        {a.in_watchlist ? `ICD-203 (${a.wl_score})` : 'Não'}
                      </td>
                      <td className="py-3 px-4 text-xs text-[#475569]">
                        <p className="font-mono text-[11px] text-[#1D3557]">{a.videos.join(', ')}</p>
                        {a.sampleText && <p className="mt-0.5 line-clamp-2">{a.sampleText}</p>}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>

          {/* Cross-video Scripts */}
          <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
            <div className="px-6 py-4 border-b border-[#E2E6EC]">
              <h2 className="text-base font-semibold text-[#0F172A]">Frases Idênticas Propagadas Entre Vídeos ({data.scripts_cross_video.length})</h2>
              <p className="text-xs text-[#64748B] mt-0.5">
                Separação entre frases multi-autor ({data.scripts_cross_video.filter((s) => s.autores_distintos >= 2).length} casos) e auto-copy-paste individual ({data.scripts_cross_video.filter((s) => s.autores_distintos < 2).length} casos).
              </p>
            </div>
            <div className="overflow-x-auto">
              <table className="w-full text-sm border-collapse">
                <thead>
                  <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                    <th className="text-left py-2.5 px-4">Classificação</th>
                    <th className="text-right py-2.5 px-4">Vídeos</th>
                    <th className="text-right py-2.5 px-4">Autores</th>
                    <th className="text-left py-2.5 px-4">Texto Literal & Autores</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[#EEF1F5]">
                  {data.scripts_cross_video.map((s, idx) => (
                    <tr key={idx}>
                      <td className="py-3 px-4 text-xs font-medium text-[#0F172A] whitespace-nowrap">
                        {s.autores_distintos >= 2 ? 'Meme / Multi-autor' : 'Auto-copy-paste'}
                      </td>
                      <td className="py-3 px-4 text-right font-mono tabular-nums text-xs">{s.videos_distintos}</td>
                      <td className="py-3 px-4 text-right font-mono tabular-nums text-xs">{s.autores_distintos}</td>
                      <td className="py-3 px-4 text-xs text-[#334155]">
                        <p>"{s.texto_amostra}"</p>
                        <p className="font-mono text-[11px] text-[#64748B] mt-1">
                          {s.videos.join(', ')} · {s.autores.join(', ')}
                        </p>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>
        </div>
      )}

      {/* TAB 1B: ASA A SPOKEN CORPUS & SYNCHRONIZATION */}
      {tab === 'asaa' && data.asa_a_consolidado && (
        <div className="space-y-6">
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
            <div className="bg-white border border-[#E2E6EC] rounded-lg p-4">
              <p className="text-xs text-[#64748B]">Horas Transcritas</p>
              <p className="text-xl font-bold font-mono tabular-nums text-[#0F172A] mt-1">
                {data.asa_a_consolidado.duracao_total_horas} h
              </p>
              <p className="text-[11px] font-mono text-[#64748B] mt-0.5">{fmtInt(data.asa_a_consolidado.duracao_total_seg)} seg exatos</p>
            </div>
            <div className="bg-white border border-[#E2E6EC] rounded-lg p-4">
              <p className="text-xs text-[#64748B]">Palavras Limpas</p>
              <p className="text-xl font-bold font-mono tabular-nums text-[#0F172A] mt-1">
                {fmtInt(data.asa_a_consolidado.palavras_total)}
              </p>
              <p className="text-[11px] font-mono text-[#64748B] mt-0.5">{fmtInt(data.asa_a_consolidado.blocos_fala_total)} blocos deduplicados</p>
            </div>
            <div className="bg-white border border-[#E2E6EC] rounded-lg p-4">
              <p className="text-xs text-[#64748B]">Heatmaps ("Mais assistido")</p>
              <p className="text-xl font-bold font-mono tabular-nums text-[#0F172A] mt-1">
                {data.asa_a_consolidado.heatmap_sync.length} / {T.videos_total}
              </p>
              <p className="text-[11px] text-[#64748B] mt-0.5">Sincronizados com falas</p>
            </div>
            <div className="bg-white border border-[#E2E6EC] rounded-lg p-4">
              <p className="text-xs text-[#64748B]">Comentários Recuperados</p>
              <p className="text-xl font-bold font-mono tabular-nums text-[#15803D] mt-1">
                +{fmtInt(T.comentarios_recuperados_obs2 || 0)}
              </p>
              <p className="text-[11px] text-[#64748B] mt-0.5">7 vídeos (incl. LL06xePN5k0)</p>
            </div>
          </div>

          {/* Global Search across all 35 transcripts */}
          <section className="bg-white border border-[#E2E6EC] rounded-lg p-6 space-y-4">
            <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-2">
              <div>
                <h2 className="text-base font-semibold text-[#0F172A]">
                  Busca Global nas {data.asa_a_consolidado.videos_transcritos} Transcrições ({fmtInt(data.asa_a_consolidado.palavras_total)} palavras)
                </h2>
                <p className="text-xs text-[#64748B] mt-0.5">
                  Pesquisa insensível a acentos em todos os blocos falados deduplicados. Clique em qualquer timestamp para abrir a transcrição no ponto exato.
                </p>
              </div>
              {tsResp && (
                <span className="text-xs font-mono tabular-nums text-[#475569] shrink-0">
                  {fmtInt(tsResp.totalMatchingCues)} falas em {fmtInt(tsResp.totalMatchingVideos)}/{tsResp.totalIndexedVideos} vídeos
                </span>
              )}
            </div>

            <div className="flex flex-col sm:flex-row gap-3">
              <div className="relative flex-1">
                <Search className="w-4 h-4 text-[#64748B] absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none" />
                <input
                  type="text"
                  value={tsQuery}
                  onChange={(e) => setTsQuery(e.target.value)}
                  placeholder="Ex.: megafone, audiência quer sangue, custeio, SuperPop, processo..."
                  className="w-full pl-9 pr-8 py-2 text-sm bg-[#F8FAFC] border border-[#CBD5E1] rounded-md text-[#0F172A] placeholder:text-[#64748B] focus:outline-none focus:border-[#1D3557] focus:bg-white transition-colors"
                />
                {tsQuery && (
                  <button
                    type="button"
                    onClick={() => setTsQuery('')}
                    aria-label="Limpar busca nas transcrições"
                    className="absolute right-2.5 top-1/2 -translate-y-1/2 text-[#64748B] hover:text-[#0F172A] cursor-pointer"
                  >
                    <X className="w-4 h-4" />
                  </button>
                )}
              </div>

              <select
                aria-label="Filtrar busca por eixo"
                value={tsGrupo}
                onChange={(e) => setTsGrupo(e.target.value)}
                className="px-3 py-2 text-sm bg-[#F8FAFC] border border-[#CBD5E1] rounded-md text-[#0F172A] focus:outline-none focus:border-[#1D3557] cursor-pointer"
              >
                <option value="all">Todos os 7 eixos</option>
                {data.por_grupo.map((g) => (
                  <option key={g.grupo} value={g.grupo}>
                    {g.grupo}
                  </option>
                ))}
              </select>
            </div>

            <div className="flex flex-wrap items-center gap-2 text-xs">
              <span className="text-[#64748B]">Consultas rápidas:</span>
              {['megafone', 'audiência quer sangue', 'custeio', 'SuperPop', 'processo', 'TSE'].map((term) => (
                <button
                  key={term}
                  type="button"
                  onClick={() => setTsQuery(term)}
                  className="px-2.5 py-1 rounded border border-[#CBD5E1] bg-[#F8FAFC] text-[#334155] hover:bg-white hover:border-[#1D3557] hover:text-[#0F172A] transition-colors cursor-pointer"
                >
                  {term}
                </button>
              ))}
            </div>

            {tsLoading ? (
              <div className="py-6 flex items-center gap-2 text-xs text-[#64748B]">
                <Loader2 className="w-4 h-4 animate-spin" />
                Varrendo {data.asa_a_consolidado.videos_transcritos} transcrições (.vtt)...
              </div>
            ) : tsError ? (
              <div className="p-3 border border-[#FECACA] bg-[#FEF2F2] rounded-md text-xs text-[#B91C1C]">
                {tsError}
              </div>
            ) : tsQuery.trim().length >= 2 && tsResp ? (
              tsResp.items.length === 0 ? (
                <p className="py-4 text-xs text-[#64748B]">
                  Nenhuma ocorrência encontrada para &ldquo;{tsResp.query}&rdquo; neste recorte.
                </p>
              ) : (
                <div className="border border-[#E2E6EC] rounded-md divide-y divide-[#EEF1F5] max-h-[520px] overflow-y-auto">
                  {tsResp.items.map((item) => (
                    <div key={item.id} className="p-4 space-y-2.5">
                      <div className="flex flex-wrap items-baseline justify-between gap-2">
                        <div className="min-w-0">
                          <p className="text-sm font-semibold text-[#0F172A] truncate">{item.title}</p>
                          <p className="text-xs text-[#64748B] mt-0.5">
                            <span className="font-medium text-[#334155]">{item.channel}</span>
                            {item.grupo ? ` · ${item.grupo}` : ''}
                            {' · '}
                            <span className="font-mono">{item.id}</span>
                            {' · '}
                            <span className="font-mono font-semibold text-[#1D3557]">{item.matchCount} ocorrência(s)</span>
                          </p>
                        </div>
                        <button
                          type="button"
                          onClick={() =>
                            onOpenVideo(item.id, {
                              tab: 'transcricao',
                              highlightSec: item.cues[0]?.startSec,
                            })
                          }
                          className="text-xs font-medium text-[#1D3557] hover:underline inline-flex items-center gap-1 whitespace-nowrap shrink-0 cursor-pointer"
                        >
                          Abrir transcrição <ArrowUpRight className="w-3.5 h-3.5" />
                        </button>
                      </div>
                      <div className="space-y-1.5 border border-[#E2E6EC] bg-[#F8FAFC] rounded-md p-3">
                        {item.cues.map((cue) => (
                          <div key={cue.idx} className="flex items-start gap-2.5 text-xs leading-relaxed">
                            <button
                              type="button"
                              onClick={() =>
                                onOpenVideo(item.id, { tab: 'transcricao', highlightSec: cue.startSec })
                              }
                              className="font-mono font-semibold text-[#1D3557] hover:underline shrink-0 tabular-nums cursor-pointer"
                            >
                              [@{cue.timeLabel}]
                            </button>
                            <span className="text-[#1E293B]">{cue.text}</span>
                          </div>
                        ))}
                      </div>
                    </div>
                  ))}
                </div>
              )
            ) : null}
          </section>

          <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
            <div className="px-6 py-4 border-b border-[#E2E6EC]">
              <h2 className="text-base font-semibold text-[#0F172A]">
                Sincronização Fala ↔ Rajadas de Live Chat (Z &gt; 3,0 — Regra #4)
              </h2>
              <p className="text-xs text-[#64748B] mt-0.5">
                Trecho exato falado na janela de cada pico anômalo do replay de chat ao vivo.
              </p>
            </div>
            <div className="divide-y divide-[#EEF1F5]">
              {data.asa_a_consolidado.live_chat_burst_sync
                .filter((lc) => lc.picos_sincronizados.length > 0)
                .map((lc) =>
                  lc.picos_sincronizados.map((pk, idx) => (
                    <div key={`${lc.id}-${pk.janela}-${idx}`} className="p-5 space-y-2">
                      <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
                        <div className="flex flex-wrap items-center gap-2">
                          <span className="font-semibold text-[#0F172A]">{lc.canal}</span>
                          <span className="font-mono text-[#64748B]">({lc.id})</span>
                          <span className="font-mono font-semibold text-[#B91C1C]">
                            @{pk.janela} · Z={pk.z_score} · {pk.mensagens} msgs/min
                          </span>
                        </div>
                        <button
                          type="button"
                          onClick={() => onOpenVideo(lc.id, { tab: 'transcricao' })}
                          className="text-xs font-medium text-[#1D3557] hover:underline inline-flex items-center gap-1 cursor-pointer"
                        >
                          Abrir dossiê <ArrowUpRight className="w-3.5 h-3.5" />
                        </button>
                      </div>
                      <p className="text-xs text-[#334155] leading-relaxed border border-[#E2E6EC] bg-[#F8FAFC] rounded-md p-3">
                        "{pk.resumo_fala}"
                      </p>
                    </div>
                  )),
                )}
            </div>
          </section>

          <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
            <div className="px-6 py-4 border-b border-[#E2E6EC]">
              <h2 className="text-base font-semibold text-[#0F172A]">
                Frequência Lexical no Corpus Falado (35 Transcrições Deduplicadas)
              </h2>
              <p className="text-xs text-[#64748B] mt-0.5">
                Menções exatas em {fmtInt(data.asa_a_consolidado.palavras_total)} palavras limpas (sem tags inline nem sobreposição VTT).
              </p>
            </div>
            <div className="overflow-x-auto">
              <table className="w-full text-sm border-collapse">
                <thead>
                  <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                    <th className="text-left py-2.5 px-4">Eixo / Termo Falado</th>
                    <th className="text-right py-2.5 px-4">Menções</th>
                    <th className="text-right py-2.5 px-4">Vídeos</th>
                    <th className="text-left py-2.5 px-4">Principais Canais</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[#EEF1F5]">
                  {data.asa_a_consolidado.termos_frequencia.map((t) => (
                    <tr key={t.termo}>
                      <td className="py-2.5 px-4 text-xs font-medium text-[#0F172A]">{t.termo}</td>
                      <td className="py-2.5 px-4 text-right font-mono tabular-nums text-xs text-[#0F172A]">
                        {fmtInt(t.total_mencoes)}
                      </td>
                      <td className="py-2.5 px-4 text-right font-mono tabular-nums text-xs text-[#475569]">
                        {t.videos_distintos}/35
                      </td>
                      <td className="py-2.5 px-4 text-xs text-[#64748B]">
                        {t.top_videos.slice(0, 3).map((tv) => `${tv.canal} (${tv.count})`).join(' · ')}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>

          <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
            <div className="px-6 py-4 border-b border-[#E2E6EC]">
              <h2 className="text-base font-semibold text-[#0F172A]">
                Picos "Mais Assistido" (YouTube Heatmap) ↔ Fala Verbatim ({data.asa_a_consolidado.heatmap_sync.length} vídeos)
              </h2>
              <p className="text-xs text-[#64748B] mt-0.5">
                Instantes de maior retenção/replay do público alinhados ao trecho exato transcrito.
              </p>
            </div>
            <div className="divide-y divide-[#EEF1F5]">
              {data.asa_a_consolidado.heatmap_sync.map((hm) => (
                <div key={hm.id} className="p-5 space-y-2.5">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <div className="text-xs">
                      <span className="font-semibold text-[#0F172A]">{hm.canal}</span>
                      <span className="text-[#64748B]"> · {hm.title} · {fmtInt(hm.views)} views ({fmtDuration(hm.duration_sec)})</span>
                    </div>
                    <button
                      type="button"
                      onClick={() => onOpenVideo(hm.id, { tab: 'transcricao' })}
                      className="text-xs font-medium text-[#1D3557] hover:underline inline-flex items-center gap-1 cursor-pointer"
                    >
                      Ver transcrição <ArrowUpRight className="w-3.5 h-3.5" />
                    </button>
                  </div>
                  <div className="space-y-1.5 border border-[#E2E6EC] bg-[#F8FAFC] rounded-md p-3">
                    {hm.picos.slice(0, 2).map((p, i) => (
                      <p key={i} className="text-xs text-[#334155] leading-relaxed">
                        <span className="font-mono font-semibold text-[#1D3557] mr-1.5">
                          @{p.time_label} ({Math.round(p.value * 100)}%)
                        </span>
                        "{p.fala_verbatim}"
                      </p>
                    ))}
                  </div>
                </div>
              ))}
            </div>
          </section>
        </div>
      )}

      {/* TAB 3: PENDING .VTT & BATCH UPLOAD */}
      {tab === 'pendencias' && (
        <div className="space-y-6">
          <section className="bg-white border border-[#E2E6EC] rounded-lg p-6 space-y-4">
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
              <div>
                <h2 className="text-base font-semibold text-[#0F172A]">
                  Importador em Lote de Legendas (.vtt / .txt)
                </h2>
                <p className="text-xs text-[#64748B] mt-1">
                  Baixe os arquivos <span className="font-mono">.vtt</span> no seu PC local (onde o YouTube não exige login) e selecione todos os arquivos de uma vez aqui — o sistema detecta o ID de cada arquivo automaticamente, sincroniza com os picos de chat e atualiza o dossiê.
                </p>
              </div>
              <label className="inline-flex items-center gap-2 px-4 py-2 text-xs font-semibold rounded-md bg-[#1D3557] text-white hover:bg-[#152843] whitespace-nowrap cursor-pointer shrink-0">
                {uploading ? <Loader2 className="w-3.5 h-3.5 animate-spin" /> : <FileUp className="w-3.5 h-3.5" />}
                {uploading ? 'Importando...' : 'Selecionar arquivos .vtt / .txt'}
                <input
                  type="file"
                  multiple
                  accept=".vtt,.txt,.srt"
                  onChange={(e) => handleBatchUpload(e.target.files)}
                  className="hidden"
                />
              </label>
            </div>

            {uploadResult && (
              <div className="p-3 bg-[#F8FAFC] border border-[#E2E6EC] rounded text-xs text-[#0F172A]">
                <p className="font-semibold">
                  Importação concluída: {uploadResult.imported} salvo(s), {uploadResult.failed} falha(s).
                </p>
                <div className="mt-2 max-h-36 overflow-y-auto space-y-1 font-mono text-[11px]">
                  {uploadResult.results.map((r, i) => (
                    <div key={i} className={r.ok ? 'text-[#15803D]' : 'text-[#DC2626]'}>
                      {r.ok ? `OK ${r.videoId} (${r.cueCount} falas) — ${r.filename}` : `ERRO ${r.filename}: ${r.error}`}
                    </div>
                  ))}
                </div>
              </div>
            )}

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-4 pt-2">
              <div className="border border-[#E2E6EC] rounded-md p-4 bg-[#F8FAFC]">
                <div className="flex items-center justify-between mb-2">
                  <span className="text-xs font-semibold text-[#0F172A]">
                    Comando Windows (PowerShell) — {missingVttIds.length} faltantes
                  </span>
                  <button
                    type="button"
                    onClick={() => copyCommand('ps')}
                    className="inline-flex items-center gap-1 text-xs font-medium text-[#1D3557] hover:underline cursor-pointer"
                  >
                    {copiedCmd === 'ps' ? <Check className="w-3.5 h-3.5 text-[#15803D]" /> : <Copy className="w-3.5 h-3.5" />}
                    {copiedCmd === 'ps' ? 'Copiado' : 'Copiar'}
                  </button>
                </div>
                <pre className="text-[11px] font-mono text-[#334155] overflow-x-auto whitespace-pre-wrap break-all">
                  {psCommand}
                </pre>
              </div>

              <div className="border border-[#E2E6EC] rounded-md p-4 bg-[#F8FAFC]">
                <div className="flex items-center justify-between mb-2">
                  <span className="text-xs font-semibold text-[#0F172A]">
                    Comando Linux / macOS (Bash) — {missingVttIds.length} faltantes
                  </span>
                  <button
                    type="button"
                    onClick={() => copyCommand('bash')}
                    className="inline-flex items-center gap-1 text-xs font-medium text-[#1D3557] hover:underline cursor-pointer"
                  >
                    {copiedCmd === 'bash' ? <Check className="w-3.5 h-3.5 text-[#15803D]" /> : <Copy className="w-3.5 h-3.5" />}
                    {copiedCmd === 'bash' ? 'Copiado' : 'Copiar'}
                  </button>
                </div>
                <pre className="text-[11px] font-mono text-[#334155] overflow-x-auto whitespace-pre-wrap break-all">
                  {bashCommand}
                </pre>
              </div>
            </div>
          </section>
        </div>
      )}
    </div>
  );
}
