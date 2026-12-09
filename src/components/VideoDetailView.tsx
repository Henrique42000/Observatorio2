import { useEffect, useState } from 'react';
import {
  Bar,
  BarChart,
  CartesianGrid,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts';
import { ArrowLeft, Check, ChevronLeft, ChevronRight, Copy, Download, ExternalLink, FileUp, Loader2, Search } from 'lucide-react';
import type { RawCommentItem, VideoDetailResponse } from '../types';
import {
  achShortLabel,
  achTextColor,
  fmtBytes,
  fmtDec,
  fmtDuration,
  fmtInt,
  fmtPct,
  fmtUploadDate,
} from '../utils/format';

type DetailTab = 'forense' | 'publico' | 'comentarios' | 'transcricao' | 'custodia';

interface VideoDetailViewProps {
  videoId: string;
  initialTab?: DetailTab;
  highlightSec?: number;
  onBack: () => void;
}

type CatalogBucket = 'top_likes' | 'com_timestamp' | 'faixa_media' | 'sem_likes' | 'criticos_ao_canal';

const BUCKET_LABELS: Record<CatalogBucket, string> = {
  top_likes: 'Mais curtidos',
  com_timestamp: 'Com timestamp (2ª tela)',
  faixa_media: 'Faixa mediana',
  sem_likes: 'Sem curtidas',
  criticos_ao_canal: 'Críticos ao canal',
};

const SENTIMENT_LABELS: Record<string, string> = {
  neutro: 'Neutro',
  escarnio: 'Escárnio',
  indignacao: 'Indignação',
  elogio: 'Elogio',
  tecnico: 'Técnico',
};

export function VideoDetailView({ videoId, initialTab, highlightSec, onBack }: VideoDetailViewProps) {
  const [data, setData] = useState<VideoDetailResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [tab, setTab] = useState<DetailTab>(initialTab || 'forense');
  const [bucket, setBucket] = useState<CatalogBucket>('top_likes');
  const [copiedHash, setCopiedHash] = useState<string | null>(null);
  const [copiedTrans, setCopiedTrans] = useState(false);

  // Raw comments search state
  const [commentMode, setCommentMode] = useState<'catalogo' | 'bruto'>('catalogo');
  const [rawQuery, setRawQuery] = useState('');
  const [debouncedRawQuery, setDebouncedRawQuery] = useState('');
  const [rawSort, setRawSort] = useState('likes');
  const [rawPage, setRawPage] = useState(1);
  const [rawResp, setRawResp] = useState<{
    total: number;
    rawTotal: number;
    page: number;
    totalPages: number;
    file: string;
    items: RawCommentItem[];
  } | null>(null);
  const [rawLoading, setRawLoading] = useState(false);

  // Transcript state
  const [transcript, setTranscript] = useState<{
    available: boolean;
    file: string | null;
    cueCount?: number;
    wordCount?: number;
    durationSec?: number | null;
    cues: Array<{ idx: number; startSec: number; timeLabel: string; text: string }>;
    burstSync: Array<{ source: string; timeLabel: string; detail: string; cues: Array<{ timeLabel: string; text: string }> }>;
  } | null>(null);
  const [transQuery, setTransQuery] = useState('');
  const [pasteTrans, setPasteTrans] = useState('');
  const [transSaving, setTransSaving] = useState(false);
  const [transMsg, setTransMsg] = useState<string | null>(null);

  useEffect(() => {
    let active = true;
    setLoading(true);
    setData(null);
    setRawResp(null);
    setCommentMode('catalogo');
    fetch(`/api/videos/${encodeURIComponent(videoId)}`)
      .then((r) => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        return r.json();
      })
      .then((json: VideoDetailResponse) => {
        if (active) {
          setData(json);
          setTab(initialTab || (json.forense ? 'forense' : 'publico'));
          setError(null);
        }
      })
      .catch((err) => {
        if (active) setError(err instanceof Error ? err.message : 'Erro ao carregar dossiê');
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, [videoId, initialTab]);

  const loadTranscript = () => {
    fetch(`/api/videos/${encodeURIComponent(videoId)}/transcript`)
      .then((r) => (r.ok ? r.json() : null))
      .then((json) => {
        if (json) setTranscript(json);
      })
      .catch(() => null);
  };

  useEffect(() => {
    setTranscript(null);
    setTransMsg(null);
    setTransQuery('');
    loadTranscript();
  }, [videoId]);

  const highlightedCueIdx = (() => {
    if (highlightSec === undefined || !transcript?.cues?.length) return null;
    let bestIdx = transcript.cues[0].idx;
    let bestDiff = Infinity;
    for (const c of transcript.cues) {
      const diff = Math.abs(c.startSec - highlightSec);
      if (diff < bestDiff) {
        bestDiff = diff;
        bestIdx = c.idx;
      }
    }
    return bestIdx;
  })();

  useEffect(() => {
    if (tab !== 'transcricao' || highlightedCueIdx === null) return;
    const t = window.setTimeout(() => {
      const el = document.querySelector(`[data-cue-idx="${highlightedCueIdx}"]`);
      if (el instanceof HTMLElement) {
        el.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }
    }, 100);
    return () => window.clearTimeout(t);
  }, [tab, highlightedCueIdx]);

  useEffect(() => {
    const t = window.setTimeout(() => {
      setDebouncedRawQuery(rawQuery);
      setRawPage(1);
    }, 250);
    return () => window.clearTimeout(t);
  }, [rawQuery]);

  useEffect(() => {
    if (tab !== 'comentarios' || commentMode !== 'bruto' || !data?.summary.hasRawComments) return;
    let active = true;
    setRawLoading(true);
    const params = new URLSearchParams({
      page: String(rawPage),
      limit: '30',
      sort: rawSort,
    });
    if (debouncedRawQuery) params.set('q', debouncedRawQuery);
    fetch(`/api/videos/${encodeURIComponent(videoId)}/comments?${params.toString()}`)
      .then((r) => (r.ok ? r.json() : Promise.reject(new Error(`HTTP ${r.status}`))))
      .then((json) => {
        if (active) setRawResp(json);
      })
      .catch(() => {
        if (active) setRawResp(null);
      })
      .finally(() => {
        if (active) setRawLoading(false);
      });
    return () => {
      active = false;
    };
  }, [tab, commentMode, videoId, rawPage, rawSort, debouncedRawQuery, data?.summary.hasRawComments]);

  const copyHash = (hash: string) => {
    navigator.clipboard?.writeText(hash).then(() => {
      setCopiedHash(hash);
      window.setTimeout(() => setCopiedHash(null), 1500);
    });
  };

  const downloadJson = () => {
    if (!data) return;
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `observatorio_dossie_${data.summary.id}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

  const uploadTranscriptText = async (content: string, filename?: string) => {
    if (!content.trim() || transSaving) return;
    setTransSaving(true);
    setTransMsg(null);
    try {
      const r = await fetch(`/api/videos/${encodeURIComponent(videoId)}/transcript`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ content, filename }),
      });
      const j = await r.json();
      if (!r.ok) throw new Error(j.error || `HTTP ${r.status}`);
      setTransMsg(`Transcrição salva (${j.cueCount} falas · ${j.wordCount} palavras) em ${j.file}`);
      setPasteTrans('');
      loadTranscript();
    } catch (err) {
      setTransMsg(err instanceof Error ? err.message : 'Erro ao salvar transcrição');
    } finally {
      setTransSaving(false);
    }
  };

  if (loading) {
    return (
      <div className="space-y-6 animate-pulse">
        <div className="h-6 w-32 bg-slate-200 rounded" />
        <div className="h-28 bg-white border border-[#E2E6EC] rounded-lg" />
        <div className="h-96 bg-white border border-[#E2E6EC] rounded-lg" />
      </div>
    );
  }

  if (error || !data) {
    return (
      <div className="space-y-4">
        <button
          type="button"
          onClick={onBack}
          className="inline-flex items-center gap-1.5 text-sm text-[#475569] hover:text-[#0F172A] cursor-pointer"
        >
          <ArrowLeft className="w-4 h-4" />
          Voltar aos dossiês
        </button>
        <div className="bg-white border border-[#E2E6EC] rounded-lg p-8 text-center">
          <p className="text-sm font-medium text-[#B91C1C]">Não foi possível carregar este vídeo</p>
          <p className="text-xs text-[#64748B] mt-1">{error}</p>
        </div>
      </div>
    );
  }

  const { summary, forense, auditoria, custody } = data;
  const ach = forense?.ach_heuer;
  const achConfVal = typeof ach?.confianca_pct === 'number'
    ? ach.confianca_pct
    : typeof ach?.confianca === 'number'
      ? (ach.confianca <= 1 ? Math.round(ach.confianca * 100) : Math.round(ach.confianca))
      : null;
  const ttps: any[] = forense?.disarm_ttps?.ttps || [];
  const scripts: any[] = forense?.near_duplicates?.scripts_coordenados_multi_autor || [];
  const exactScripts: any[] = forense?.near_duplicates?.exact_scripts || [];
  const peaksRaw: any[] = forense?.telemetria?.picos_anomalos || [];
  const peaks = peaksRaw.map((p) => ({
    minuto: String(p.minuto || p.janela || '—'),
    mensagens: Number(p.mensagens) || 0,
    zscore: Number(p.zscore ?? p.z_score) || 0,
  }));
  const spammers: any[] = forense?.profiling_autores?.top_spammers || [];
  const rede = forense?.rede_coordenacao;

  const sentPct: Record<string, number> = auditoria?.sentimento?.percentual || {};
  const sentDist: Record<string, number> = auditoria?.sentimento?.distribuicao || {};
  const sentimentRows = Object.keys(SENTIMENT_LABELS).map((k) => ({
    key: k,
    label: SENTIMENT_LABELS[k],
    count: Number(sentDist[k] || 0),
    pct: Number(sentPct[k] || 0),
  }));

  const citedActors: Array<{ ator: string; mencoes: number; likes_acumulados?: number }> =
    Array.isArray(auditoria?.atores_citados) ? auditoria.atores_citados : [];

  const deciles: number[] = Array.isArray(auditoria?.timestamps?.faixas_decimais)
    ? auditoria.timestamps.faixas_decimais
    : [];
  const decileData = deciles.map((count, i) => ({
    faixa: `${i * 10}–${(i + 1) * 10}%`,
    count,
  }));

  const catalogObj: Record<string, any[]> = auditoria?.catalogo || {};
  const activeCatalogList = Array.isArray(catalogObj[bucket]) ? catalogObj[bucket] : [];

  return (
    <div className="space-y-6">
      {/* Back + Actions */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <button
          type="button"
          onClick={onBack}
          className="inline-flex items-center gap-1.5 text-sm font-medium text-[#475569] hover:text-[#0F172A] transition-colors cursor-pointer"
        >
          <ArrowLeft className="w-4 h-4" />
          Voltar ao catálogo
        </button>
        <div className="flex items-center gap-3">
          <a
            href={data.youtubeUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-1.5 px-3 py-1.5 text-xs font-medium text-[#334155] bg-white border border-[#CBD5E1] rounded-md hover:bg-[#F8FAFC] whitespace-nowrap shrink-0"
          >
            Abrir no YouTube
            <ExternalLink className="w-3.5 h-3.5" />
          </a>
          <button
            type="button"
            onClick={downloadJson}
            className="inline-flex items-center gap-1.5 px-3 py-1.5 text-xs font-medium text-white bg-[#1D3557] rounded-md hover:bg-[#162944] whitespace-nowrap shrink-0 cursor-pointer"
          >
            <Download className="w-3.5 h-3.5" />
            Exportar JSON
          </button>
        </div>
      </div>

      {/* Video Header */}
      <div className="bg-white border border-[#E2E6EC] rounded-lg p-6">
        <div className="flex flex-wrap items-center gap-x-2 gap-y-1 text-xs text-[#64748B] mb-2">
          {summary.reportCode && (
            <>
              <span className="font-mono font-semibold text-[#1D3557]">{summary.reportCode}</span>
              <span aria-hidden="true">·</span>
            </>
          )}
          <span className="font-medium text-[#334155]">{summary.channel}</span>
          <span aria-hidden="true">·</span>
          <span className="font-mono">{summary.id}</span>
          {summary.durationSec && (
            <>
              <span aria-hidden="true">·</span>
              <span className="font-mono tabular-nums">{fmtDuration(summary.durationSec)}</span>
            </>
          )}
          {summary.uploadDate && (
            <>
              <span aria-hidden="true">·</span>
              <span className="font-mono tabular-nums">{fmtUploadDate(summary.uploadDate)}</span>
            </>
          )}
          {summary.achCode && (
            <>
              <span aria-hidden="true">·</span>
              <span className={`font-medium ${achTextColor(summary.achCode)}`}>
                {achShortLabel(summary.achCode)}
                {summary.achConfidence !== null ? ` (${summary.achConfidence}%)` : ''}
              </span>
            </>
          )}
        </div>
        <h1 className="text-xl sm:text-2xl font-bold tracking-tight text-[#0F172A]">
          {summary.title}
        </h1>

        <div className="mt-5 pt-5 border-t border-[#EEF1F5] grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-4">
          <div>
            <p className="text-xs text-[#64748B]">Visualizações</p>
            <p className="text-base font-semibold font-mono tabular-nums text-[#0F172A] mt-0.5">
              {fmtInt(summary.views)}
            </p>
          </div>
          <div>
            <p className="text-xs text-[#64748B]">Comentários</p>
            <p className="text-base font-semibold font-mono tabular-nums text-[#0F172A] mt-0.5">
              {fmtInt(summary.totalComments)}
            </p>
          </div>
          <div>
            <p className="text-xs text-[#64748B]">Autores únicos</p>
            <p className="text-base font-semibold font-mono tabular-nums text-[#0F172A] mt-0.5">
              {fmtInt(summary.uniqueAuthors)}
            </p>
          </div>
          <div>
            <p className="text-xs text-[#64748B]">Shannon H char</p>
            <p className="text-base font-semibold font-mono tabular-nums text-[#0F172A] mt-0.5">
              {fmtDec(summary.shannonChar, 3)}
            </p>
          </div>
          <div>
            <p className="text-xs text-[#64748B]">Scripts coord.</p>
            <p className="text-base font-semibold font-mono tabular-nums text-[#0F172A] mt-0.5">
              {summary.hasForense ? fmtInt(summary.scriptsCount) : '—'}
            </p>
          </div>
          <div>
            <p className="text-xs text-[#64748B]">Gini curtidas</p>
            <p className="text-base font-semibold font-mono tabular-nums text-[#0F172A] mt-0.5">
              {summary.gini !== null ? fmtDec(summary.gini, 4) : '—'}
            </p>
          </div>
        </div>
      </div>

      {/* Section Tabs */}
      <div className="border-b border-[#E2E6EC] flex items-center gap-6 overflow-x-auto">
        {(
          [
            { key: 'forense', label: 'Forense (7 Camadas)', available: Boolean(forense) },
            { key: 'publico', label: 'Público e Sentimento', available: Boolean(auditoria) },
            { key: 'comentarios', label: '§11 Comentários', available: Boolean(auditoria || summary.hasRawComments) },
            { key: 'transcricao', label: 'Transcrição (Asa A)', available: Boolean(transcript?.available || data.hasTranscript) },
            { key: 'custodia', label: 'Cadeia de Custódia', available: true },
          ] as Array<{ key: DetailTab; label: string; available: boolean }>
        ).map((t) => (
          <button
            key={t.key}
            type="button"
            onClick={() => setTab(t.key)}
            className={`pb-3 text-sm font-medium border-b-2 transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
              tab === t.key
                ? 'border-[#1D3557] text-[#0F172A]'
                : 'border-transparent text-[#64748B] hover:text-[#0F172A]'
            }`}
          >
            {t.label}
            {!t.available && <span className="ml-1.5 text-xs text-[#94A3B8]">(indisponível)</span>}
          </button>
        ))}
      </div>

      {/* TAB 1: FORENSE 7 CAMADAS */}
      {tab === 'forense' && (
        !forense ? (
          <div className="bg-white border border-[#E2E6EC] rounded-lg p-10 text-center">
            <p className="text-sm font-medium text-[#0F172A]">Análise do Motor Forense V2 não disponível para este vídeo</p>
            <p className="text-xs text-[#64748B] mt-1 mb-4">
              Este registro possui auditoria de público, mas ainda não tem arquivo <span className="font-mono">dados/forense/forense_{summary.id}.json</span> no acervo.
            </p>
            {auditoria && (
              <button
                type="button"
                onClick={() => setTab('publico')}
                className="px-4 py-2 text-xs font-medium text-white bg-[#1D3557] rounded-md cursor-pointer"
              >
                Abrir Auditoria de Público
              </button>
            )}
          </div>
        ) : (
          <div className="space-y-6">
            {/* Layer 7: ACH Matrix (placed high as executive forensic verdict) */}
            {ach && (
              <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
                <div className="px-6 py-4 border-b border-[#E2E6EC] flex flex-wrap items-baseline justify-between gap-3">
                  <div>
                    <h2 className="text-base font-semibold text-[#0F172A]">
                      07. Matriz ACH — Análise de Hipóteses Concorrentes (CIA/Heuer)
                    </h2>
                    <p className={`text-sm font-medium mt-1 ${achTextColor(summary.achCode)}`}>
                      Veredito: {ach.hipotese_vencedora}
                      {achConfVal !== null ? ` · Confiança ${achConfVal}%` : ''}
                    </p>
                  </div>
                  {ach.inconsistencias && (
                    <div className="text-xs font-mono tabular-nums text-[#475569]">
                      Inconsistências: H1={ach.inconsistencias.H1 ?? '—'} · H2={ach.inconsistencias.H2 ?? '—'} · H3={ach.inconsistencias.H3 ?? '—'}
                    </div>
                  )}
                </div>
                {Array.isArray(ach.evidencias) && ach.evidencias.length > 0 && (
                  <div className="overflow-x-auto">
                    <table className="w-full text-sm border-collapse">
                      <thead>
                        <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                          <th className="text-left py-2.5 px-4 w-16">ID</th>
                          <th className="text-left py-2.5 px-4">Evidência extraída dos dados</th>
                          <th className="text-center py-2.5 px-4 w-28">H1 Orgânica</th>
                          <th className="text-center py-2.5 px-4 w-28">H2 Militância</th>
                          <th className="text-center py-2.5 px-4 w-28">H3 CIB</th>
                        </tr>
                      </thead>
                      <tbody className="divide-y divide-[#EEF1F5]">
                        {ach.evidencias.map((ev: any, idx: number) => {
                          const cellClass = (v: string) =>
                            v === 'I'
                              ? 'text-[#B91C1C] font-semibold'
                              : v === 'C'
                                ? 'text-[#15803D] font-semibold'
                                : 'text-[#64748B]';
                          const cellText = (v: string) =>
                            v === 'I' ? 'Inconsistente (I)' : v === 'C' ? 'Consistente (C)' : 'Neutro (N)';
                          const evId = ev.id || `E${idx + 1}`;
                          return (
                            <tr key={`${evId}-${idx}`}>
                              <td className="py-2.5 px-4 font-mono text-xs text-[#475569]">{evId}</td>
                              <td className="py-2.5 px-4 text-[#1E293B]">{ev.descricao || ev.evidencia || '—'}</td>
                              <td className={`py-2.5 px-4 text-center text-xs ${cellClass(ev.H1)}`}>{cellText(ev.H1)}</td>
                              <td className={`py-2.5 px-4 text-center text-xs ${cellClass(ev.H2)}`}>{cellText(ev.H2)}</td>
                              <td className={`py-2.5 px-4 text-center text-xs ${cellClass(ev.H3)}`}>{cellText(ev.H3)}</td>
                            </tr>
                          );
                        })}
                      </tbody>
                    </table>
                  </div>
                )}
              </section>
            )}

            {/* Layer 1 & 2 side by side */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              <section className="bg-white border border-[#E2E6EC] rounded-lg p-6">
                <h2 className="text-base font-semibold text-[#0F172A] mb-1">
                  01. Telemetria e Detecção de Rajadas (Z &gt; 3,0)
                </h2>
                <p className="text-xs text-[#64748B] mb-4">
                  Com timestamp: <span className="font-mono tabular-nums text-[#0F172A]">{fmtInt(forense.telemetria?.total_com_timestamp ?? forense.telemetria?.total_mensagens)}</span> · Sem timestamp: <span className="font-mono tabular-nums text-[#0F172A]">{fmtInt(forense.telemetria?.total_sem_timestamp ?? 0)}</span>
                  {(forense.telemetria?.periodo?.inicio || forense.telemetria?.intervalo_inicio) && (
                    <> · Janela: <span className="font-mono">{forense.telemetria?.periodo?.inicio || forense.telemetria?.intervalo_inicio}</span> → <span className="font-mono">{forense.telemetria?.periodo?.fim || forense.telemetria?.intervalo_fim}</span></>
                  )}
                </p>
                {peaks.length === 0 ? (
                  <p className="text-sm text-[#64748B] py-6">
                    Nenhum pico anômalo com Z-score superior a 3,0 detectado nas janelas temporais disponíveis.
                  </p>
                ) : (
                  <>
                    <div className="h-44 w-full mb-4">
                      <ResponsiveContainer width="100%" height="100%">
                        <BarChart data={peaks.slice(0, 15)}>
                          <CartesianGrid stroke="#EEF1F5" vertical={false} />
                          <XAxis dataKey="minuto" tick={{ fontSize: 11, fontFamily: 'IBM Plex Mono', fill: '#475569' }} />
                          <YAxis tick={{ fontSize: 11, fontFamily: 'IBM Plex Mono', fill: '#64748B' }} />
                          <Tooltip
                            formatter={(val: number, name: string) => [
                              name === 'zscore' ? fmtDec(val, 2) : fmtInt(val),
                              name === 'zscore' ? 'Z-Score' : 'Mensagens',
                            ]}
                          />
                          <Bar dataKey="mensagens" fill="#DC2626" radius={[3, 3, 0, 0]} />
                        </BarChart>
                      </ResponsiveContainer>
                    </div>
                    <table className="w-full text-xs border-collapse">
                      <thead>
                        <tr className="border-b border-[#E2E6EC] text-[#64748B]">
                          <th className="text-left py-1.5">Janela</th>
                          <th className="text-right py-1.5">Mensagens</th>
                          <th className="text-right py-1.5">Z-Score</th>
                        </tr>
                      </thead>
                      <tbody className="divide-y divide-[#EEF1F5]">
                        {peaks.slice(0, 10).map((p, i) => (
                          <tr key={i}>
                            <td className="py-1.5 font-mono text-[#0F172A]">{p.minuto}</td>
                            <td className="py-1.5 text-right font-mono tabular-nums">{fmtInt(p.mensagens)}</td>
                            <td className="py-1.5 text-right font-mono tabular-nums font-semibold text-[#B91C1C]">
                              {fmtDec(p.zscore, 2)}
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </>
                )}
              </section>

              <section className="bg-white border border-[#E2E6EC] rounded-lg p-6">
                <h2 className="text-base font-semibold text-[#0F172A] mb-1">
                  02. Entropia de Shannon Multinível e Herdan&apos;s C
                </h2>
                <p className="text-xs text-[#64748B] mb-5">
                  Limiar sintético H char &lt; 2,2 · Limiar orgânico H char &gt; 3,2.
                </p>
                <div className="grid grid-cols-3 gap-4 pb-5 border-b border-[#EEF1F5]">
                  <div>
                    <p className="text-xs text-[#64748B]">H char médio</p>
                    <p className="text-2xl font-semibold font-mono tabular-nums text-[#0F172A] mt-1">
                      {fmtDec(forense.entropia?.global?.media_shannon_char, 3)}
                    </p>
                  </div>
                  <div>
                    <p className="text-xs text-[#64748B]">H palavra médio</p>
                    <p className="text-2xl font-semibold font-mono tabular-nums text-[#0F172A] mt-1">
                      {fmtDec(forense.entropia?.global?.media_shannon_palavra, 3)}
                    </p>
                  </div>
                  <div>
                    <p className="text-xs text-[#64748B]">Herdan&apos;s C</p>
                    <p className="text-2xl font-semibold font-mono tabular-nums text-[#0F172A] mt-1">
                      {fmtDec(forense.entropia?.global?.media_herdans_c, 3)}
                    </p>
                  </div>
                </div>
                <div className="mt-5 space-y-3 text-sm">
                  <div className="flex justify-between">
                    <span className="text-[#334155]">Mensagens orgânicas estimadas (H &gt; 3,2)</span>
                    <span className="font-mono tabular-nums font-medium text-[#15803D]">
                      {fmtInt(forense.entropia?.global?.organicos_estimados)}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-[#334155]">Mensagens sintéticas / baixa entropia (H &lt; 2,2)</span>
                    <span className="font-mono tabular-nums font-medium text-[#B91C1C]">
                      {fmtInt(forense.entropia?.global?.sinteticos_estimados)}
                    </span>
                  </div>
                  {auditoria?.entropia?.reacao_afetiva_sem_conteudo !== undefined && (
                    <div className="flex justify-between">
                      <span className="text-[#334155]">Reação afetiva pura (emoji/risada — Regra R4)</span>
                      <span className="font-mono tabular-nums text-[#475569]">
                        {fmtInt(auditoria.entropia.reacao_afetiva_sem_conteudo)}
                      </span>
                    </div>
                  )}
                  <div className="flex justify-between pt-3 border-t border-[#EEF1F5]">
                    <span className="text-[#334155]">Textos únicos / analisados (MinHash)</span>
                    <span className="font-mono tabular-nums text-[#0F172A]">
                      {fmtInt(forense.near_duplicates?.textos_unicos ?? forense.near_duplicates?.elegiveis)} / {fmtInt(forense.near_duplicates?.total_textos_analisados ?? forense.total_messages)}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-[#334155]">Pares Jaccard ≥ 0,75 confirmados</span>
                    <span className="font-mono tabular-nums text-[#0F172A]">
                      {fmtInt(forense.near_duplicates?.pares_jaccard_confirmados ?? forense.near_duplicates?.pares_confirmados)}
                    </span>
                  </div>
                </div>
              </section>
            </div>

            {/* Layer 6: DISARM TTPs */}
            <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
              <div className="px-6 py-4 border-b border-[#E2E6EC]">
                <h2 className="text-base font-semibold text-[#0F172A]">
                  06. TTPs Inferidos — Framework DISARM (MITRE IO)
                </h2>
              </div>
              {ttps.length === 0 ? (
                <p className="px-6 py-6 text-sm text-[#64748B]">Nenhum TTP de guerra de informação disparou os limiares nesta transmissão.</p>
              ) : (
                <div className="divide-y divide-[#EEF1F5]">
                  {ttps.map((t, i) => (
                    <div key={i} className="px-6 py-4 flex flex-col sm:flex-row sm:items-baseline justify-between gap-2">
                      <div>
                        <p className="text-sm font-semibold text-[#0F172A]">
                          <span className="font-mono text-[#1D3557] mr-2">{t.ttp_id || t.id}</span>
                          {t.nome}
                        </p>
                        <p className="text-sm text-[#475569] mt-1">{t.evidencia}</p>
                      </div>
                      <span className="text-xs font-mono tabular-nums text-[#334155] whitespace-nowrap shrink-0">
                        Certeza: {t.grau_certeza || '—'}
                      </span>
                    </div>
                  ))}
                </div>
              )}
            </section>

            {/* Layer 3: Near-Duplicates & Exact scripts */}
            <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
              <div className="px-6 py-4 border-b border-[#E2E6EC] flex items-baseline justify-between gap-3">
                <h2 className="text-base font-semibold text-[#0F172A]">
                  03. Near-Duplicates e Scripts Coordenados (MinHash + LSH)
                </h2>
                <span className="text-xs font-mono tabular-nums text-[#64748B]">
                  {fmtInt(scripts.length)} grupos multi-autor · {fmtInt(exactScripts.length)} cópias exatas
                </span>
              </div>
              {scripts.length === 0 ? (
                <p className="px-6 py-6 text-sm text-[#64748B]">Nenhum grupo de script coordenado multi-autor acima do limiar Jaccard 0,75.</p>
              ) : (
                <div className="overflow-x-auto">
                  <table className="w-full text-sm border-collapse">
                    <thead>
                      <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                        <th className="text-left py-2.5 px-4">Texto amostra</th>
                        <th className="text-right py-2.5 px-4">Ocorrências</th>
                        <th className="text-right py-2.5 px-4">Autores distintos</th>
                        <th className="text-right py-2.5 px-4">Razão autores</th>
                        <th className="text-right py-2.5 px-4">Variações</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-[#EEF1F5]">
                      {scripts.slice(0, 20).map((s, i) => {
                        const autDist = Number(s.autores_distintos ?? s.autores_unicos ?? 0);
                        const ocor = Number(s.ocorrencias) || 0;
                        const razao = typeof s.razao_autores === 'number' ? s.razao_autores : (ocor ? autDist / ocor : null);
                        return (
                          <tr key={i}>
                            <td className="py-2.5 px-4 text-[#0F172A] max-w-xl break-words">
                              {s.texto_amostra || s.texto_canonico || s.texto || '—'}
                            </td>
                            <td className="py-2.5 px-4 text-right font-mono tabular-nums">{fmtInt(ocor)}</td>
                            <td className="py-2.5 px-4 text-right font-mono tabular-nums">{fmtInt(autDist)}</td>
                            <td className="py-2.5 px-4 text-right font-mono tabular-nums">{fmtDec(razao, 3)}</td>
                            <td className="py-2.5 px-4 text-right font-mono tabular-nums">{fmtInt(s.variacoes_distintas ?? 1)}</td>
                          </tr>
                        );
                      })}
                    </tbody>
                  </table>
                </div>
              )}
            </section>

            {/* Layer 4 & 5: Profiling & Coordination Network */}
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
              <section className="lg:col-span-8 bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
                <div className="px-6 py-4 border-b border-[#E2E6EC] flex items-baseline justify-between">
                  <h2 className="text-base font-semibold text-[#0F172A]">
                    04. Profiling de Autores (Maior Volume)
                  </h2>
                  <span className="text-xs font-mono tabular-nums text-[#64748B]">
                    {fmtInt(forense.profiling_autores?.autores_msg_unica)} msg única
                  </span>
                </div>
                <div className="overflow-x-auto">
                  <table className="w-full text-sm border-collapse">
                    <thead>
                      <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                        <th className="text-left py-2.5 px-4">Autor</th>
                        <th className="text-right py-2.5 px-4">Msgs</th>
                        <th className="text-right py-2.5 px-4">H char</th>
                        <th className="text-right py-2.5 px-4">TTR</th>
                        <th className="text-left py-2.5 px-4">Sinal</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-[#EEF1F5]">
                      {spammers.slice(0, 12).map((sp, i) => (
                        <tr key={i}>
                          <td className="py-2.5 px-4 font-mono text-xs text-[#0F172A]">{sp.autor}</td>
                          <td className="py-2.5 px-4 text-right font-mono tabular-nums">{fmtInt(sp.total_msgs ?? sp.total_mensagens)}</td>
                          <td className="py-2.5 px-4 text-right font-mono tabular-nums">{fmtDec(sp.entropia_char_media ?? sp.h_char_medio, 3)}</td>
                          <td className="py-2.5 px-4 text-right font-mono tabular-nums">{fmtDec(sp.ttr_global ?? sp.ttr, 3)}</td>
                          <td className={`py-2.5 px-4 text-xs font-medium ${sp.suspeito ? 'text-[#B91C1C]' : 'text-[#64748B]'}`}>
                            {sp.suspeito ? 'Suspeito' : 'Normal'}
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </section>

              <section className="lg:col-span-4 bg-white border border-[#E2E6EC] rounded-lg p-6">
                <h2 className="text-base font-semibold text-[#0F172A] mb-1">
                  05. Rede de Coordenação
                </h2>
                <p className="text-xs text-[#64748B] mb-5">Grafo bipartido Autor ↔ Script.</p>
                <dl className="space-y-3 text-sm">
                  <div className="flex justify-between">
                    <dt className="text-[#475569]">Frases coordenadas</dt>
                    <dd className="font-mono tabular-nums font-medium text-[#0F172A]">{fmtInt(rede?.frases_coordenadas ?? rede?.nos_scripts)}</dd>
                  </div>
                  <div className="flex justify-between">
                    <dt className="text-[#475569]">Autores na rede</dt>
                    <dd className="font-mono tabular-nums font-medium text-[#0F172A]">{fmtInt(rede?.autores_na_rede ?? rede?.nos_autores)}</dd>
                  </div>
                  <div className="flex justify-between">
                    <dt className="text-[#475569]">Arestas totais</dt>
                    <dd className="font-mono tabular-nums font-medium text-[#0F172A]">{fmtInt(rede?.arestas_total ?? rede?.arestas)}</dd>
                  </div>
                  <div className="flex justify-between">
                    <dt className="text-[#475569]">Atores multi-frase</dt>
                    <dd className="font-mono tabular-nums font-medium text-[#0F172A]">{fmtInt(rede?.atores_multi_frase ?? 0)}</dd>
                  </div>
                </dl>
                {Array.isArray(rede?.top_atores_multi_frase) && rede.top_atores_multi_frase.length > 0 && (
                  <div className="mt-5 pt-4 border-t border-[#EEF1F5]">
                    <p className="text-xs font-medium text-[#475569] mb-2">Top atores multi-script</p>
                    <ul className="space-y-1.5 text-xs">
                      {rede.top_atores_multi_frase.slice(0, 8).map((item: any, idx: number) => (
                        <li key={idx} className="flex justify-between font-mono">
                          <span className="truncate text-[#0F172A] pr-2">{Array.isArray(item) ? item[0] : item.autor}</span>
                          <span className="tabular-nums text-[#64748B]">{Array.isArray(item) ? item[1] : item.scripts}</span>
                        </li>
                      ))}
                    </ul>
                  </div>
                )}
              </section>
            </div>
          </div>
        )
      )}

      {/* TAB 2: PUBLICO & SENTIMENTO */}
      {tab === 'publico' && (
        !auditoria ? (
          <div className="bg-white border border-[#E2E6EC] rounded-lg p-10 text-center text-sm text-[#64748B]">
            Arquivo <span className="font-mono">auditoria_publico_{summary.id}.json</span> não disponível para este vídeo.
          </div>
        ) : (
          <div className="space-y-6">
            {/* Curtidas & Threads KPI grid */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              <section className="bg-white border border-[#E2E6EC] rounded-lg p-6">
                <h2 className="text-base font-semibold text-[#0F172A] mb-1">
                  Concentração de Curtidas (Regra R2)
                </h2>
                {auditoria.curtidas?.coletado === false || !auditoria.curtidas?.total_likes ? (
                  <p className="text-sm text-[#64748B] mt-3">
                    {auditoria.curtidas?.motivo || 'Curtidas individuais não coletadas ou zeradas nesta captura.'}
                  </p>
                ) : (
                  <dl className="mt-4 grid grid-cols-2 gap-y-3 gap-x-6 text-sm">
                    <div className="flex justify-between border-b border-[#EEF1F5] pb-2">
                      <dt className="text-[#475569]">Total curtidas</dt>
                      <dd className="font-mono tabular-nums font-medium">{fmtInt(auditoria.curtidas.total_likes)}</dd>
                    </div>
                    <div className="flex justify-between border-b border-[#EEF1F5] pb-2">
                      <dt className="text-[#475569]">Índice Gini</dt>
                      <dd className="font-mono tabular-nums font-medium">{fmtDec(auditoria.curtidas.gini, 4)}</dd>
                    </div>
                    <div className="flex justify-between border-b border-[#EEF1F5] pb-2">
                      <dt className="text-[#475569]">Máximo</dt>
                      <dd className="font-mono tabular-nums">{fmtInt(auditoria.curtidas.maximo)}</dd>
                    </div>
                    <div className="flex justify-between border-b border-[#EEF1F5] pb-2">
                      <dt className="text-[#475569]">Sem curtida</dt>
                      <dd className="font-mono tabular-nums">{fmtPct(auditoria.curtidas.pct_zero_likes)}</dd>
                    </div>
                    <div className="flex justify-between">
                      <dt className="text-[#475569]">Top 5 concentração</dt>
                      <dd className="font-mono tabular-nums">{fmtPct(auditoria.curtidas.concentracao_top5_pct)}</dd>
                    </div>
                    <div className="flex justify-between">
                      <dt className="text-[#475569]">Top 10 concentração</dt>
                      <dd className="font-mono tabular-nums">{fmtPct(auditoria.curtidas.concentracao_top10_pct)}</dd>
                    </div>
                  </dl>
                )}
              </section>

              <section className="bg-white border border-[#E2E6EC] rounded-lg p-6">
                <h2 className="text-base font-semibold text-[#0F172A] mb-1">
                  Estrutura de Threads (Raiz vs. Respostas)
                </h2>
                <dl className="mt-4 grid grid-cols-2 gap-y-3 gap-x-6 text-sm">
                  <div className="flex justify-between border-b border-[#EEF1F5] pb-2">
                    <dt className="text-[#475569]">Comentários raiz</dt>
                    <dd className="font-mono tabular-nums font-medium">{fmtInt(auditoria.threads?.comentarios_raiz)}</dd>
                  </div>
                  <div className="flex justify-between border-b border-[#EEF1F5] pb-2">
                    <dt className="text-[#475569]">Respostas</dt>
                    <dd className="font-mono tabular-nums font-medium">{fmtInt(auditoria.threads?.respostas)}</dd>
                  </div>
                  <div className="flex justify-between border-b border-[#EEF1F5] pb-2">
                    <dt className="text-[#475569]">Taxa de resposta</dt>
                    <dd className="font-mono tabular-nums">{fmtPct(auditoria.threads?.taxa_resposta_pct)}</dd>
                  </div>
                  <div className="flex justify-between border-b border-[#EEF1F5] pb-2">
                    <dt className="text-[#475569]">Máx. respostas/raiz</dt>
                    <dd className="font-mono tabular-nums">{fmtInt(auditoria.threads?.max_respostas_em_uma_raiz)}</dd>
                  </div>
                </dl>
                {auditoria.threads?.aviso && (
                  <p className="text-xs text-[#64748B] mt-3">{auditoria.threads.aviso}</p>
                )}
              </section>
            </div>

            {/* Sentiment & Cited actors */}
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
              <section className="lg:col-span-5 bg-white border border-[#E2E6EC] rounded-lg p-6">
                <h2 className="text-base font-semibold text-[#0F172A] mb-4">Tom e Sentimento</h2>
                <div className="space-y-4">
                  {sentimentRows.map((s) => (
                    <div key={s.key}>
                      <div className="flex justify-between text-sm mb-1">
                        <span className="font-medium text-[#0F172A]">{s.label}</span>
                        <span className="font-mono tabular-nums text-xs text-[#475569]">
                          {fmtInt(s.count)} · {fmtDec(s.pct, 1)}%
                        </span>
                      </div>
                      <div className="h-2 bg-[#EEF1F5] rounded-sm overflow-hidden">
                        <div className="h-full bg-[#1D3557]" style={{ width: `${Math.max(1.5, s.pct)}%` }} />
                      </div>
                    </div>
                  ))}
                </div>
              </section>

              <section className="lg:col-span-7 bg-white border border-[#E2E6EC] rounded-lg p-6">
                <h2 className="text-base font-semibold text-[#0F172A] mb-4">
                  Atores Citados ({fmtInt(citedActors.length)})
                </h2>
                {citedActors.length === 0 ? (
                  <p className="text-sm text-[#64748B]">Nenhuma menção nominal mapeada.</p>
                ) : (
                  <div className="h-64 w-full">
                    <ResponsiveContainer width="100%" height="100%">
                      <BarChart data={citedActors.slice(0, 10)} layout="vertical" margin={{ left: 24, right: 20 }}>
                        <CartesianGrid stroke="#EEF1F5" horizontal={false} />
                        <XAxis type="number" tick={{ fontSize: 11, fontFamily: 'IBM Plex Mono', fill: '#64748B' }} />
                        <YAxis type="category" dataKey="ator" width={105} tick={{ fontSize: 12, fill: '#0F172A' }} />
                        <Tooltip formatter={(val: number) => [`${fmtInt(val)} menções`, 'Citação']} />
                        <Bar dataKey="mencoes" fill="#334155" radius={[0, 3, 3, 0]} barSize={18} />
                      </BarChart>
                    </ResponsiveContainer>
                  </div>
                )}
              </section>
            </div>

            {/* Second screen timestamps */}
            <section className="bg-white border border-[#E2E6EC] rounded-lg p-6">
              <div className="flex flex-wrap items-baseline justify-between gap-2 mb-4">
                <div>
                  <h2 className="text-base font-semibold text-[#0F172A]">
                    Segunda Tela — Minutos Citados (Regra R3)
                  </h2>
                  <p className="text-xs text-[#64748B]">
                    {fmtInt(auditoria.timestamps?.total_citacoes)} citações em {fmtInt(auditoria.timestamps?.comentarios_distintos)} comentários distintos.
                  </p>
                </div>
              </div>
              {deciles.some((d) => d > 0) && (
                <div className="h-44 w-full mb-5">
                  <ResponsiveContainer width="100%" height="100%">
                    <BarChart data={decileData}>
                      <CartesianGrid stroke="#EEF1F5" vertical={false} />
                      <XAxis dataKey="faixa" tick={{ fontSize: 11, fontFamily: 'IBM Plex Mono', fill: '#475569' }} />
                      <YAxis tick={{ fontSize: 11, fontFamily: 'IBM Plex Mono', fill: '#64748B' }} />
                      <Tooltip formatter={(val: number) => [`${fmtInt(val)} citações`, 'Decil']} />
                      <Bar dataKey="count" fill="#1D3557" radius={[3, 3, 0, 0]} />
                    </BarChart>
                  </ResponsiveContainer>
                </div>
              )}
              {Array.isArray(auditoria.timestamps?.citacoes) && auditoria.timestamps.citacoes.length > 0 ? (
                <div className="divide-y divide-[#EEF1F5]">
                  {auditoria.timestamps.citacoes.slice(0, 15).map((c: any, idx: number) => (
                    <div key={idx} className="py-2.5 flex items-baseline gap-4 text-sm">
                      <span className="font-mono tabular-nums text-xs font-semibold text-[#1D3557] w-14 shrink-0">
                        {c.minuto}
                      </span>
                      <span className="font-mono text-xs text-[#64748B] w-36 truncate shrink-0">
                        {c.autor}
                      </span>
                      <p className="text-[#1E293B] flex-1 break-words">{c.texto}</p>
                    </div>
                  ))}
                </div>
              ) : (
                <p className="text-sm text-[#64748B]">Nenhum timestamp literal encontrado nos comentários.</p>
              )}
            </section>
          </div>
        )
      )}

      {/* TAB 3: §11 COMENTÁRIOS */}
      {tab === 'comentarios' && (
        <div className="space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="inline-flex p-1 bg-[#E8ECF2] rounded-md gap-1">
              <button
                type="button"
                onClick={() => setCommentMode('catalogo')}
                className={`px-3 py-1.5 text-xs font-medium rounded transition-colors cursor-pointer ${
                  commentMode === 'catalogo' ? 'bg-white text-[#0F172A] shadow-xs' : 'text-[#475569]'
                }`}
              >
                Catálogo §11 Curado
              </button>
              {summary.hasRawComments && (
                <button
                  type="button"
                  onClick={() => setCommentMode('bruto')}
                  className={`px-3 py-1.5 text-xs font-medium rounded transition-colors cursor-pointer ${
                    commentMode === 'bruto' ? 'bg-white text-[#0F172A] shadow-xs' : 'text-[#475569]'
                  }`}
                >
                  Base Bruta Completa ({fmtInt(summary.totalComments)})
                </button>
              )}
            </div>

            {commentMode === 'catalogo' && auditoria?.catalogo && (
              <div className="inline-flex flex-wrap p-1 bg-[#F1F5F9] rounded-md gap-1">
                {(Object.keys(BUCKET_LABELS) as CatalogBucket[]).map((bk) => {
                  const len = Array.isArray(catalogObj[bk]) ? catalogObj[bk].length : 0;
                  return (
                    <button
                      key={bk}
                      type="button"
                      onClick={() => setBucket(bk)}
                      className={`px-2.5 py-1 text-xs font-medium rounded transition-colors whitespace-nowrap cursor-pointer ${
                        bucket === bk ? 'bg-white text-[#0F172A] shadow-xs' : 'text-[#475569] hover:text-[#0F172A]'
                      }`}
                    >
                      {BUCKET_LABELS[bk]} ({len})
                    </button>
                  );
                })}
              </div>
            )}
          </div>

          {commentMode === 'catalogo' ? (
            <div className="bg-white border border-[#E2E6EC] rounded-lg divide-y divide-[#EEF1F5]">
              {activeCatalogList.length === 0 ? (
                <p className="p-8 text-center text-sm text-[#64748B]">
                  Nenhum comentário registrado na faixa &ldquo;{BUCKET_LABELS[bucket]}&rdquo;.
                </p>
              ) : (
                activeCatalogList.map((c: any, idx: number) => (
                  <article key={c.id || idx} className="px-6 py-4">
                    <div className="flex flex-wrap items-center gap-x-2 text-xs text-[#64748B] mb-1.5">
                      <span className="font-mono font-medium text-[#0F172A]">{c.author || c.autor || 'Anônimo'}</span>
                      <span aria-hidden="true">·</span>
                      <span className="font-mono tabular-nums">{fmtInt(c.like_count ?? c.likes ?? 0)} curtidas</span>
                      {c.parent && c.parent !== 'root' && (
                        <>
                          <span aria-hidden="true">·</span>
                          <span>Resposta</span>
                        </>
                      )}
                      {c._time_text && (
                        <>
                          <span aria-hidden="true">·</span>
                          <span>{c._time_text}</span>
                        </>
                      )}
                    </div>
                    <p className="text-sm text-[#1E293B] leading-relaxed whitespace-pre-wrap break-words">
                      {c.text || c.texto}
                    </p>
                  </article>
                ))
              )}
            </div>
          ) : (
            <div className="space-y-4">
              <div className="bg-white border border-[#E2E6EC] rounded-lg p-4 flex flex-col sm:flex-row gap-3">
                <div className="relative flex-1">
                  <Search className="w-4 h-4 text-[#64748B] absolute left-3 top-1/2 -translate-y-1/2" />
                  <input
                    type="text"
                    value={rawQuery}
                    onChange={(e) => setRawQuery(e.target.value)}
                    placeholder="Buscar texto literal ou @autor na base bruta JSON..."
                    className="w-full pl-9 pr-3 py-2 text-sm bg-[#F8FAFC] border border-[#CBD5E1] rounded-md focus:outline-none focus:border-[#1D3557] focus:bg-white"
                  />
                </div>
                <select
                  value={rawSort}
                  onChange={(e) => {
                    setRawSort(e.target.value);
                    setRawPage(1);
                  }}
                  className="px-3 py-2 text-sm bg-[#F8FAFC] border border-[#CBD5E1] rounded-md cursor-pointer"
                >
                  <option value="likes">Ordenar por curtidas</option>
                  <option value="recent">Mais recentes</option>
                  <option value="entropy_asc">Menor entropia H char</option>
                  <option value="entropy_desc">Maior entropia H char</option>
                  <option value="length">Mais extensos</option>
                </select>
              </div>

              <div className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
                {rawLoading ? (
                  <div className="p-8 text-center text-sm text-[#64748B]">Consultando arquivo bruto de comentários...</div>
                ) : !rawResp || rawResp.items.length === 0 ? (
                  <div className="p-8 text-center text-sm text-[#64748B]">Nenhum comentário encontrado para esta busca.</div>
                ) : (
                  <>
                    <div className="divide-y divide-[#EEF1F5]">
                      {rawResp.items.map((c) => (
                        <article key={`${c.id}-${c.idx}`} className="px-6 py-4">
                          <div className="flex flex-wrap items-center gap-x-2 text-xs text-[#64748B] mb-1.5">
                            <span className="font-mono font-medium text-[#0F172A]">{c.author}</span>
                            <span aria-hidden="true">·</span>
                            <span className="font-mono tabular-nums">{fmtInt(c.likes)} curtidas</span>
                            <span aria-hidden="true">·</span>
                            <span className="font-mono tabular-nums">H={fmtDec(c.hChar, 2)}</span>
                            {c.affective && (
                              <>
                                <span aria-hidden="true">·</span>
                                <span className="text-[#475569]">Reação afetiva (R4)</span>
                              </>
                            )}
                            {!c.affective && c.hChar < 2.2 && (
                              <>
                                <span aria-hidden="true">·</span>
                                <span className="text-[#B91C1C] font-medium">Baixa entropia</span>
                              </>
                            )}
                            {c.isReply && (
                              <>
                                <span aria-hidden="true">·</span>
                                <span>Resposta</span>
                              </>
                            )}
                            {c.timeText && (
                              <>
                                <span aria-hidden="true">·</span>
                                <span>{c.timeText}</span>
                              </>
                            )}
                          </div>
                          <p className="text-sm text-[#1E293B] leading-relaxed whitespace-pre-wrap break-words">{c.text}</p>
                        </article>
                      ))}
                    </div>
                    <div className="px-4 py-3 border-t border-[#E2E6EC] bg-[#F8FAFC] flex items-center justify-between text-xs text-[#475569]">
                      <span className="font-mono tabular-nums">
                        {fmtInt(rawResp.total)} de {fmtInt(rawResp.rawTotal)} · Página {rawResp.page}/{rawResp.totalPages}
                      </span>
                      <div className="flex items-center gap-2">
                        <button
                          type="button"
                          disabled={rawResp.page <= 1}
                          onClick={() => setRawPage((p) => Math.max(1, p - 1))}
                          className="inline-flex items-center gap-1 px-3 py-1.5 border border-[#CBD5E1] bg-white rounded-md disabled:opacity-40 cursor-pointer"
                        >
                          <ChevronLeft className="w-3.5 h-3.5" />
                          Anterior
                        </button>
                        <button
                          type="button"
                          disabled={rawResp.page >= rawResp.totalPages}
                          onClick={() => setRawPage((p) => Math.min(rawResp.totalPages, p + 1))}
                          className="inline-flex items-center gap-1 px-3 py-1.5 border border-[#CBD5E1] bg-white rounded-md disabled:opacity-40 cursor-pointer"
                        >
                          Próxima
                          <ChevronRight className="w-3.5 h-3.5" />
                        </button>
                      </div>
                    </div>
                  </>
                )}
              </div>
            </div>
          )}
        </div>
      )}

      {/* TAB 3B: TRANSCRIÇÃO (ASA A) */}
      {tab === 'transcricao' && (
        <div className="space-y-6">
          <section className="bg-white border border-[#E2E6EC] rounded-lg p-6 space-y-4">
            <div className="flex flex-wrap items-start justify-between gap-4">
              <div>
                <h2 className="text-base font-semibold text-[#0F172A]">
                  Transcrição (Asa A) & Sincronização Fala ↔ Chat
                </h2>
                <p className="text-xs text-[#64748B] mt-0.5">
                  Importe arquivos <span className="font-mono">.pt.vtt</span>, <span className="font-mono">.srt</span> ou <span className="font-mono">.txt</span> para habilitar a correlação automática com picos <span className="font-mono">Z &gt; 3,0</span> e citações de 2ª tela.
                </p>
              </div>
              <label className="inline-flex items-center gap-2 px-3.5 py-2 text-xs font-medium text-white bg-[#1D3557] hover:bg-[#162944] rounded-md cursor-pointer">
                {transSaving ? <Loader2 className="w-3.5 h-3.5 animate-spin" /> : <FileUp className="w-3.5 h-3.5" />}
                <span>{transcript?.available ? 'Substituir .vtt / .txt' : 'Enviar .vtt / .txt'}</span>
                <input
                  type="file"
                  accept=".vtt,.txt,.srt"
                  className="sr-only"
                  disabled={transSaving}
                  onChange={async (e) => {
                    const file = e.target.files?.[0];
                    if (!file) return;
                    const text = await file.text();
                    await uploadTranscriptText(text, file.name);
                    e.target.value = '';
                  }}
                />
              </label>
            </div>

            {transMsg && (
              <div className="px-3.5 py-2.5 rounded-md border border-[#CBD5E1] bg-[#F8FAFC] text-xs text-[#0F172A]">
                {transMsg}
              </div>
            )}

            {transcript?.available ? (
              <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 pt-3 border-t border-[#EEF1F5]">
                <div>
                  <p className="text-xs text-[#64748B]">Arquivo custodiado</p>
                  <p className="text-xs font-mono text-[#0F172A] mt-1 truncate" title={transcript.file || ''}>
                    {transcript.file}
                  </p>
                </div>
                <div>
                  <p className="text-xs text-[#64748B]">Blocos de fala</p>
                  <p className="text-sm font-semibold font-mono tabular-nums text-[#0F172A] mt-0.5">
                    {fmtInt(transcript.cueCount ?? transcript.cues.length)}
                  </p>
                </div>
                <div>
                  <p className="text-xs text-[#64748B]">Palavras extraídas</p>
                  <p className="text-sm font-semibold font-mono tabular-nums text-[#0F172A] mt-0.5">
                    {fmtInt(transcript.wordCount ?? 0)}
                  </p>
                </div>
                <div>
                  <p className="text-xs text-[#64748B]">Duração detectada</p>
                  <p className="text-sm font-semibold font-mono tabular-nums text-[#0F172A] mt-0.5">
                    {fmtDuration(transcript.durationSec)}
                  </p>
                </div>
              </div>
            ) : (
              <div className="rounded-md border border-dashed border-[#CBD5E1] bg-[#F8FAFC] p-4 space-y-3">
                <p className="text-xs font-medium text-[#334155]">
                  Nenhuma transcrição local encontrada para <span className="font-mono">{summary.id}</span>.
                </p>
                <p className="text-xs text-[#64748B]">
                  No seu computador (IP residencial com sessão do navegador), execute o comando abaixo e envie o arquivo gerado acima:
                </p>
                <pre className="p-2.5 rounded bg-[#0F172A] text-[#E2E8F0] text-xs font-mono overflow-x-auto">
                  {`yt-dlp --cookies-from-browser chrome --write-auto-sub --sub-lang pt --skip-download -o "%(id)s" "https://www.youtube.com/watch?v=${summary.id}"`}
                </pre>
                <div className="space-y-2 pt-1">
                  <label className="block text-xs font-medium text-[#334155]">
                    Ou cole abaixo o conteúdo VTT / texto da transcrição:
                  </label>
                  <textarea
                    rows={4}
                    value={pasteTrans}
                    onChange={(e) => setPasteTrans(e.target.value)}
                    placeholder="WEBVTT&#10;&#10;00:00:01.000 --> 00:00:04.500&#10;Trecho falado..."
                    className="w-full px-3 py-2 text-xs font-mono border border-[#CBD5E1] rounded-md bg-white focus:outline-none focus:border-[#1D3557]"
                  />
                  <div className="flex justify-end">
                    <button
                      type="button"
                      disabled={transSaving || !pasteTrans.trim()}
                      onClick={() => uploadTranscriptText(pasteTrans, `${summary.id}.txt`)}
                      className="px-3.5 py-1.5 text-xs font-medium text-white bg-[#1D3557] hover:bg-[#162944] rounded-md disabled:opacity-40 cursor-pointer"
                    >
                      {transSaving ? 'Processando...' : 'Salvar transcrição colada'}
                    </button>
                  </div>
                </div>
              </div>
            )}
          </section>

          {transcript?.available && transcript.burstSync.length > 0 && (
            <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
              <div className="px-6 py-4 border-b border-[#E2E6EC]">
                <h3 className="text-base font-semibold text-[#0F172A]">
                  Sincronização Automática Fala ↔ Picos de Audiência (Regra #4)
                </h3>
                <p className="text-xs text-[#64748B] mt-0.5">
                  Trechos da fala exatamente na janela de rajadas <span className="font-mono">Z &gt; 3,0</span> do live chat ou minutos citados por comentários de 2ª tela.
                </p>
              </div>
              <div className="divide-y divide-[#EEF1F5]">
                {transcript.burstSync.map((sync, idx) => (
                  <div key={`${sync.source}-${sync.timeLabel}-${idx}`} className="p-5 space-y-2.5">
                    <div className="flex flex-wrap items-center gap-2 text-xs">
                      <span className="px-2 py-0.5 rounded bg-[#EEF2FF] text-[#1D3557] font-medium">
                        {sync.source}
                      </span>
                      <span className="font-mono font-semibold text-[#0F172A]">{sync.timeLabel}</span>
                      <span className="text-[#64748B]">· {sync.detail}</span>
                    </div>
                    {sync.cues.length > 0 ? (
                      <div className="space-y-1.5 border border-[#E2E6EC] bg-[#F8FAFC] rounded-md p-3">
                        {sync.cues.map((c, cIdx) => (
                          <div key={`${c.timeLabel}-${cIdx}`} className="text-xs leading-relaxed text-[#1E293B]">
                            <span className="font-mono text-[#64748B] mr-2">[{c.timeLabel}]</span>
                            <span>{c.text}</span>
                          </div>
                        ))}
                      </div>
                    ) : (
                      <p className="text-xs text-[#94A3B8]">Sem falas detectadas nesta janela temporal.</p>
                    )}
                  </div>
                ))}
              </div>
            </section>
          )}

          {transcript?.available && (
            <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
              <div className="px-6 py-4 border-b border-[#E2E6EC] flex flex-wrap items-center justify-between gap-3">
                <div>
                  <h3 className="text-base font-semibold text-[#0F172A]">
                    Transcrição Verbatim Limpa
                  </h3>
                  <p className="text-xs text-[#64748B] mt-0.5">
                    Tags inline de legenda automática e sobreposições de 10 ms removidas automaticamente.
                  </p>
                </div>
                <div className="flex flex-wrap items-center gap-2 w-full sm:w-auto">
                  <button
                    type="button"
                    onClick={() => {
                      const plain = transcript.cues.map((c) => `[${c.timeLabel}] ${c.text}`).join('\n');
                      navigator.clipboard?.writeText(plain).then(() => {
                        setCopiedTrans(true);
                        window.setTimeout(() => setCopiedTrans(false), 1600);
                      });
                    }}
                    className="inline-flex items-center gap-1.5 px-2.5 py-1.5 text-xs font-medium text-[#334155] bg-[#F8FAFC] border border-[#CBD5E1] rounded-md hover:bg-white cursor-pointer whitespace-nowrap"
                  >
                    {copiedTrans ? <Check className="w-3.5 h-3.5 text-[#15803D]" /> : <Copy className="w-3.5 h-3.5" />}
                    {copiedTrans ? 'Copiado' : 'Copiar texto limpo'}
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      const plain = transcript.cues.map((c) => `[${c.timeLabel}] ${c.text}`).join('\n');
                      const blob = new Blob([plain], { type: 'text/plain;charset=utf-8' });
                      const url = URL.createObjectURL(blob);
                      const a = document.createElement('a');
                      a.href = url;
                      a.download = `${summary.id}_transcricao_limpa.txt`;
                      a.click();
                      URL.revokeObjectURL(url);
                    }}
                    className="inline-flex items-center gap-1.5 px-2.5 py-1.5 text-xs font-medium text-[#334155] bg-[#F8FAFC] border border-[#CBD5E1] rounded-md hover:bg-white cursor-pointer whitespace-nowrap"
                  >
                    <Download className="w-3.5 h-3.5" />
                    Baixar .txt
                  </button>
                  <div className="relative flex-1 sm:w-64">
                    <Search className="w-4 h-4 text-[#94A3B8] absolute left-3 top-1/2 -translate-y-1/2" />
                    <input
                      type="text"
                      value={transQuery}
                      onChange={(e) => setTransQuery(e.target.value)}
                      placeholder="Buscar termo na fala..."
                      className="w-full pl-9 pr-3 py-1.5 text-xs bg-white border border-[#CBD5E1] rounded-md focus:outline-none focus:border-[#1D3557]"
                    />
                  </div>
                </div>
              </div>
              <div className="max-h-[540px] overflow-y-auto divide-y divide-[#F1F5F9]">
                {transcript.cues
                  .filter((c) => !transQuery.trim() || c.text.toLowerCase().includes(transQuery.trim().toLowerCase()))
                  .map((c) => {
                    const isHighlighted = highlightedCueIdx === c.idx && !transQuery.trim();
                    return (
                      <div
                        key={c.idx}
                        data-cue-idx={c.idx}
                        data-cue-sec={c.startSec}
                        className={`px-6 py-2.5 flex items-start gap-4 text-sm transition-colors ${
                          isHighlighted ? 'bg-[#EFF6FF]' : 'hover:bg-[#F8FAFC]'
                        }`}
                      >
                        <span className={`font-mono text-xs tabular-nums shrink-0 pt-0.5 w-16 ${isHighlighted ? 'font-semibold text-[#1D3557]' : 'text-[#64748B]'}`}>
                          {c.timeLabel}
                        </span>
                        <p className="text-[#1E293B] leading-relaxed">{c.text}</p>
                      </div>
                    );
                  })}
              </div>
            </section>
          )}
        </div>
      )}

      {/* TAB 4: CADEIA DE CUSTODIA */}
      {tab === 'custodia' && (
        <div className="space-y-6">
          <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
            <div className="px-6 py-4 border-b border-[#E2E6EC]">
              <h2 className="text-base font-semibold text-[#0F172A]">
                Cadeia de Custódia — Hashes SHA-256 (Regra R6)
              </h2>
              <p className="text-xs text-[#64748B] mt-0.5">
                Calculados em tempo real sobre os artefatos locais do repositório.
              </p>
            </div>
            <div className="overflow-x-auto">
              <table className="w-full text-sm border-collapse">
                <thead>
                  <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                    <th className="text-left py-2.5 px-4">Arquivo</th>
                    <th className="text-left py-2.5 px-4">Status</th>
                    <th className="text-right py-2.5 px-4">Tamanho</th>
                    <th className="text-left py-2.5 px-4">SHA-256</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[#EEF1F5]">
                  {custody.map((c) => (
                    <tr key={c.file}>
                      <td className="py-3 px-4 font-mono text-xs text-[#0F172A]">{c.file}</td>
                      <td className={`py-3 px-4 text-xs font-medium ${c.exists ? 'text-[#15803D]' : 'text-[#64748B]'}`}>
                        {c.exists ? 'Custodiado' : 'Ausente'}
                      </td>
                      <td className="py-3 px-4 text-right font-mono tabular-nums text-xs text-[#334155]">
                        {c.exists ? fmtBytes(c.sizeBytes) : '—'}
                      </td>
                      <td className="py-3 px-4 font-mono text-xs text-[#334155]">
                        {c.sha256 ? (
                          <div className="flex items-center gap-2">
                            <span className="truncate max-w-[340px]">{c.sha256}</span>
                            <button
                              type="button"
                              onClick={() => copyHash(c.sha256!)}
                              aria-label="Copiar hash SHA-256"
                              className="text-[#64748B] hover:text-[#0F172A] cursor-pointer"
                            >
                              {copiedHash === c.sha256 ? (
                                <Check className="w-3.5 h-3.5 text-[#15803D]" />
                              ) : (
                                <Copy className="w-3.5 h-3.5" />
                              )}
                            </button>
                          </div>
                        ) : (
                          '—'
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>

          {data.description && (
            <section className="bg-white border border-[#E2E6EC] rounded-lg p-6">
              <h3 className="text-sm font-semibold text-[#0F172A] mb-2">Descrição registrada nos metadados</h3>
              <p className="text-xs text-[#475569] whitespace-pre-wrap leading-relaxed font-mono">
                {data.description}
              </p>
            </section>
          )}
        </div>
      )}
    </div>
  );
}
