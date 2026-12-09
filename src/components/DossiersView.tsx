import { useEffect, useState } from 'react';
import { ArrowDownUp, ArrowUpRight, ChevronLeft, ChevronRight, Search, X } from 'lucide-react';
import type { VideoSummary } from '../types';
import { achShortLabel, achTextColor, fmtDec, fmtInt, TTP_NAMES } from '../utils/format';

interface DossiersViewProps {
  initialAch?: string;
  initialTtp?: string;
  onOpenVideo: (id: string) => void;
}

interface VideosApiResponse {
  total: number;
  page: number;
  limit: number;
  totalPages: number;
  channels: string[];
  items: VideoSummary[];
}

const ACH_OPTIONS = [
  { key: 'all', label: 'Todos' },
  { key: 'H3', label: 'H3 · Coordenada' },
  { key: 'H2', label: 'H2 · Militância' },
  { key: 'H1', label: 'H1 · Orgânica' },
  { key: 'INCONCLUSIVO', label: 'Inconclusivo' },
];

export function DossiersView({ initialAch, initialTtp, onOpenVideo }: DossiersViewProps) {
  const [query, setQuery] = useState('');
  const [debouncedQuery, setDebouncedQuery] = useState('');
  const [ach, setAch] = useState(initialAch || 'all');
  const [ttp, setTtp] = useState(initialTtp || '');
  const [channel, setChannel] = useState('');
  const [hasForense, setHasForense] = useState(false);
  const [hasLikes, setHasLikes] = useState(false);
  const [hasTranscript, setHasTranscript] = useState(false);
  const [sort, setSort] = useState('comments');
  const [dir, setDir] = useState<'desc' | 'asc'>('desc');
  const [page, setPage] = useState(1);

  const [resp, setResp] = useState<VideosApiResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (initialAch) setAch(initialAch);
  }, [initialAch]);

  useEffect(() => {
    if (initialTtp !== undefined) setTtp(initialTtp);
  }, [initialTtp]);

  useEffect(() => {
    const t = window.setTimeout(() => {
      setDebouncedQuery(query);
      setPage(1);
    }, 200);
    return () => window.clearTimeout(t);
  }, [query]);

  useEffect(() => {
    let active = true;
    setLoading(true);
    const params = new URLSearchParams({
      page: String(page),
      limit: '25',
      sort,
      dir,
    });
    if (debouncedQuery) params.set('q', debouncedQuery);
    if (ach !== 'all') params.set('ach', ach);
    if (ttp) params.set('ttp', ttp);
    if (channel) params.set('channel', channel);
    if (hasForense) params.set('hasForense', '1');
    if (hasLikes) params.set('hasLikes', '1');
    if (hasTranscript) params.set('hasTranscript', '1');

    fetch(`/api/videos?${params.toString()}`)
      .then((r) => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        return r.json();
      })
      .then((json: VideosApiResponse) => {
        if (active) {
          setResp(json);
          setError(null);
        }
      })
      .catch((err) => {
        if (active) setError(err instanceof Error ? err.message : 'Erro ao consultar vídeos');
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, [debouncedQuery, ach, ttp, channel, hasForense, hasLikes, hasTranscript, sort, dir, page]);

  const toggleSort = (col: string) => {
    if (sort === col) {
      setDir((d) => (d === 'desc' ? 'asc' : 'desc'));
    } else {
      setSort(col);
      setDir(col === 'report' ? 'asc' : 'desc');
    }
    setPage(1);
  };

  const resetFilters = () => {
    setQuery('');
    setDebouncedQuery('');
    setAch('all');
    setTtp('');
    setChannel('');
    setHasForense(false);
    setHasLikes(false);
    setHasTranscript(false);
    setSort('comments');
    setDir('desc');
    setPage(1);
  };

  const hasActiveFilters = Boolean(query || ach !== 'all' || ttp || channel || hasForense || hasLikes || hasTranscript);

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-4 pb-5 border-b border-[#E2E6EC]">
        <div>
          <h1 className="text-2xl font-bold tracking-tight text-[#0F172A]">
            Dossiês e Auditorias Forenses
          </h1>
          <p className="text-sm text-[#475569] mt-1">
            Cruzamento entre <span className="font-mono text-xs">auditoria_publico_*.json</span>, <span className="font-mono text-xs">forense_*.json</span>, metadados e códigos canônicos do README.
          </p>
        </div>
        {resp && (
          <p className="text-xs font-mono tabular-nums text-[#475569] whitespace-nowrap">
            {fmtInt(resp.total)} {resp.total === 1 ? 'vídeo encontrado' : 'vídeos encontrados'}
          </p>
        )}
      </div>

      {/* Filters bar */}
      <div className="bg-white border border-[#E2E6EC] rounded-lg p-4 space-y-4">
        <div className="flex flex-col lg:flex-row gap-3">
          <div className="relative flex-1">
            <Search className="w-4 h-4 text-[#64748B] absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none" />
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Buscar por título, canal, ID do YouTube ou código (ex.: R29, Flow, Vorcaro)..."
              className="w-full pl-9 pr-8 py-2 text-sm bg-[#F8FAFC] border border-[#CBD5E1] rounded-md text-[#0F172A] placeholder:text-[#64748B] focus:outline-none focus:border-[#1D3557] focus:bg-white transition-colors"
            />
            {query && (
              <button
                type="button"
                onClick={() => setQuery('')}
                aria-label="Limpar busca"
                className="absolute right-2.5 top-1/2 -translate-y-1/2 text-[#64748B] hover:text-[#0F172A] cursor-pointer"
              >
                <X className="w-4 h-4" />
              </button>
            )}
          </div>

          <select
            aria-label="Filtrar por TTP DISARM"
            value={ttp}
            onChange={(e) => {
              setTtp(e.target.value);
              setPage(1);
            }}
            className="px-3 py-2 text-sm bg-[#F8FAFC] border border-[#CBD5E1] rounded-md text-[#0F172A] focus:outline-none focus:border-[#1D3557] cursor-pointer"
          >
            <option value="">Todos os TTPs DISARM</option>
            {Object.entries(TTP_NAMES).map(([id, name]) => (
              <option key={id} value={id}>
                {id} — {name}
              </option>
            ))}
          </select>

          <select
            aria-label="Filtrar por canal"
            value={channel}
            onChange={(e) => {
              setChannel(e.target.value);
              setPage(1);
            }}
            className="px-3 py-2 text-sm bg-[#F8FAFC] border border-[#CBD5E1] rounded-md text-[#0F172A] max-w-[240px] focus:outline-none focus:border-[#1D3557] cursor-pointer"
          >
            <option value="">Todos os canais</option>
            {(resp?.channels || []).map((c) => (
              <option key={c} value={c}>
                {c}
              </option>
            ))}
          </select>
        </div>

        <div className="flex flex-wrap items-center justify-between gap-3 pt-1">
          {/* Interactive segmented filter control for ACH */}
          <div className="inline-flex flex-wrap items-center gap-1 p-1 bg-[#F1F5F9] rounded-md">
            {ACH_OPTIONS.map((opt) => (
              <button
                key={opt.key}
                type="button"
                onClick={() => {
                  setAch(opt.key);
                  setPage(1);
                }}
                className={`px-3 py-1.5 text-xs font-medium rounded transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
                  ach === opt.key
                    ? 'bg-white text-[#0F172A] shadow-xs'
                    : 'text-[#475569] hover:text-[#0F172A]'
                }`}
              >
                {opt.label}
              </button>
            ))}
          </div>

          <div className="flex flex-wrap items-center gap-4 text-xs text-[#334155]">
            <label className="inline-flex items-center gap-2 cursor-pointer select-none">
              <input
                type="checkbox"
                checked={hasForense}
                onChange={(e) => {
                  setHasForense(e.target.checked);
                  setPage(1);
                }}
                className="rounded border-[#CBD5E1] text-[#1D3557] focus:ring-[#1D3557]"
              />
              Somente com Forense V2
            </label>
            <label className="inline-flex items-center gap-2 cursor-pointer select-none">
              <input
                type="checkbox"
                checked={hasLikes}
                onChange={(e) => {
                  setHasLikes(e.target.checked);
                  setPage(1);
                }}
                className="rounded border-[#CBD5E1] text-[#1D3557] focus:ring-[#1D3557]"
              />
              Com curtidas / Gini
            </label>
            <label className="inline-flex items-center gap-2 cursor-pointer select-none">
              <input
                type="checkbox"
                checked={hasTranscript}
                onChange={(e) => {
                  setHasTranscript(e.target.checked);
                  setPage(1);
                }}
                className="rounded border-[#CBD5E1] text-[#1D3557] focus:ring-[#1D3557]"
              />
              Com transcrição (Asa A)
            </label>
            {hasActiveFilters && (
              <button
                type="button"
                onClick={resetFilters}
                className="text-[#1D3557] font-medium hover:underline cursor-pointer"
              >
                Limpar filtros
              </button>
            )}
          </div>
        </div>
      </div>

      {/* Data grid */}
      <div className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
        {error ? (
          <div className="p-8 text-center text-sm text-[#B91C1C]">{error}</div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-sm border-collapse">
              <thead>
                <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                  <th className="text-left py-2.5 px-4 w-16">
                    <button type="button" onClick={() => toggleSort('report')} className="inline-flex items-center gap-1 hover:text-[#0F172A] cursor-pointer">
                      Ref.
                      <ArrowDownUp className="w-3 h-3" />
                    </button>
                  </th>
                  <th className="text-left py-2.5 px-4">Título e Canal</th>
                  <th className="text-right py-2.5 px-4">
                    <button type="button" onClick={() => toggleSort('comments')} className="inline-flex items-center gap-1 hover:text-[#0F172A] cursor-pointer whitespace-nowrap">
                      Comentários
                      <ArrowDownUp className="w-3 h-3" />
                    </button>
                  </th>
                  <th className="text-right py-2.5 px-4">
                    <button type="button" onClick={() => toggleSort('shannon')} className="inline-flex items-center gap-1 hover:text-[#0F172A] cursor-pointer whitespace-nowrap">
                      H char
                      <ArrowDownUp className="w-3 h-3" />
                    </button>
                  </th>
                  <th className="text-right py-2.5 px-4">
                    <button type="button" onClick={() => toggleSort('gini')} className="inline-flex items-center gap-1 hover:text-[#0F172A] cursor-pointer whitespace-nowrap">
                      Gini
                      <ArrowDownUp className="w-3 h-3" />
                    </button>
                  </th>
                  <th className="text-right py-2.5 px-4">
                    <button type="button" onClick={() => toggleSort('scripts')} className="inline-flex items-center gap-1 hover:text-[#0F172A] cursor-pointer whitespace-nowrap">
                      Scripts
                      <ArrowDownUp className="w-3 h-3" />
                    </button>
                  </th>
                  <th className="text-right py-2.5 px-4">
                    <button type="button" onClick={() => toggleSort('zscore')} className="inline-flex items-center gap-1 hover:text-[#0F172A] cursor-pointer whitespace-nowrap">
                      Max Z
                      <ArrowDownUp className="w-3 h-3" />
                    </button>
                  </th>
                  <th className="text-left py-2.5 px-4">ACH / Camadas</th>
                  <th className="py-2.5 px-3 w-8" aria-label="Abrir" />
                </tr>
              </thead>
              <tbody className="divide-y divide-[#EEF1F5]">
                {loading
                  ? Array.from({ length: 10 }).map((_, i) => (
                      <tr key={i} className="animate-pulse">
                        <td className="py-3.5 px-4"><div className="h-3.5 w-10 bg-slate-200 rounded" /></td>
                        <td className="py-3.5 px-4">
                          <div className="h-3.5 w-80 max-w-full bg-slate-200 rounded mb-1.5" />
                          <div className="h-2.5 w-44 bg-slate-100 rounded" />
                        </td>
                        <td className="py-3.5 px-4"><div className="h-3.5 w-12 bg-slate-200 rounded ml-auto" /></td>
                        <td className="py-3.5 px-4"><div className="h-3.5 w-12 bg-slate-200 rounded ml-auto" /></td>
                        <td className="py-3.5 px-4"><div className="h-3.5 w-10 bg-slate-200 rounded ml-auto" /></td>
                        <td className="py-3.5 px-4"><div className="h-3.5 w-8 bg-slate-200 rounded ml-auto" /></td>
                        <td className="py-3.5 px-4"><div className="h-3.5 w-10 bg-slate-200 rounded ml-auto" /></td>
                        <td className="py-3.5 px-4"><div className="h-3.5 w-28 bg-slate-200 rounded" /></td>
                        <td className="py-3.5 px-3" />
                      </tr>
                    ))
                  : resp && resp.items.length === 0
                    ? (
                      <tr>
                        <td colSpan={9} className="py-12 px-6 text-center">
                          <p className="text-sm font-medium text-[#0F172A]">Nenhum vídeo corresponde aos filtros aplicados.</p>
                          <p className="text-xs text-[#64748B] mt-1 mb-4">Ajuste a busca ou remova restrições de hipótese ACH / TTP.</p>
                          <button
                            type="button"
                            onClick={resetFilters}
                            className="px-4 py-2 text-xs font-medium text-white bg-[#1D3557] rounded-md hover:bg-[#162944] cursor-pointer"
                          >
                            Redefinir filtros
                          </button>
                        </td>
                      </tr>
                    )
                    : resp?.items.map((v) => (
                      <tr
                        key={v.id}
                        onClick={() => onOpenVideo(v.id)}
                        className="hover:bg-[#F8FAFC] transition-colors cursor-pointer"
                      >
                        <td className="py-3 px-4 font-mono text-xs text-[#475569] tabular-nums whitespace-nowrap">
                          {v.reportCode || '—'}
                        </td>
                        <td className="py-3 px-4 max-w-md">
                          <p className="font-medium text-[#0F172A] truncate">{v.title}</p>
                          <p className="text-xs text-[#64748B] mt-0.5 truncate">
                            {v.channel} · <span className="font-mono">{v.id}</span>
                            {v.views ? ` · ${fmtInt(v.views)} views` : ''}
                            {v.ttps.length > 0 ? ` · ${v.ttps.join(', ')}` : ''}
                          </p>
                        </td>
                        <td className="py-3 px-4 text-right font-mono tabular-nums text-[#0F172A] whitespace-nowrap">
                          {fmtInt(v.totalComments)}
                        </td>
                        <td className="py-3 px-4 text-right font-mono tabular-nums text-[#334155] whitespace-nowrap">
                          {v.shannonChar !== null ? fmtDec(v.shannonChar, 3) : '—'}
                        </td>
                        <td className="py-3 px-4 text-right font-mono tabular-nums text-[#334155] whitespace-nowrap">
                          {v.gini !== null ? fmtDec(v.gini, 3) : '—'}
                        </td>
                        <td className="py-3 px-4 text-right font-mono tabular-nums text-[#0F172A] whitespace-nowrap">
                          {v.hasForense ? fmtInt(v.scriptsCount) : '—'}
                        </td>
                        <td className="py-3 px-4 text-right font-mono tabular-nums text-[#334155] whitespace-nowrap">
                          {v.maxZscore !== null ? fmtDec(v.maxZscore, 2) : '—'}
                        </td>
                        <td className="py-3 px-4 whitespace-nowrap">
                          <span className={`text-xs font-medium ${achTextColor(v.achCode)}`}>
                            {achShortLabel(v.achCode)}
                          </span>
                          <p className="text-[11px] text-[#64748B]">
                            {[
                              v.hasForense ? 'Forense' : null,
                              v.hasAuditoria ? 'Público' : null,
                              v.hasRawComments ? 'Bruto' : null,
                              v.hasTranscript ? 'Asa A' : null,
                            ]
                              .filter(Boolean)
                              .join(' · ')}
                          </p>
                        </td>
                        <td className="py-3 px-3 text-right text-[#64748B]">
                          <ArrowUpRight className="w-4 h-4 inline-block" />
                        </td>
                      </tr>
                    ))}
              </tbody>
            </table>
          </div>
        )}

        {/* Pagination */}
        {resp && resp.totalPages > 1 && (
          <div className="px-4 py-3 border-t border-[#E2E6EC] bg-[#F8FAFC] flex items-center justify-between text-xs text-[#475569]">
            <span className="font-mono tabular-nums">
              Página {resp.page} de {resp.totalPages} ({fmtInt(resp.total)} registros)
            </span>
            <div className="flex items-center gap-2">
              <button
                type="button"
                disabled={resp.page <= 1}
                onClick={() => setPage((p) => Math.max(1, p - 1))}
                className="inline-flex items-center gap-1 px-3 py-1.5 border border-[#CBD5E1] bg-white rounded-md hover:bg-slate-50 disabled:opacity-40 disabled:cursor-not-allowed cursor-pointer"
              >
                <ChevronLeft className="w-3.5 h-3.5" />
                Anterior
              </button>
              <button
                type="button"
                disabled={resp.page >= resp.totalPages}
                onClick={() => setPage((p) => Math.min(resp.totalPages, p + 1))}
                className="inline-flex items-center gap-1 px-3 py-1.5 border border-[#CBD5E1] bg-white rounded-md hover:bg-slate-50 disabled:opacity-40 disabled:cursor-not-allowed cursor-pointer"
              >
                Próxima
                <ChevronRight className="w-3.5 h-3.5" />
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
