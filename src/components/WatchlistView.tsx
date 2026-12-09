import { useEffect, useState } from 'react';
import { ArrowDownUp, ChevronLeft, ChevronRight, Search, X } from 'lucide-react';
import type { WatchlistProfile } from '../types';
import { certaintyTextColor, fmtDec, fmtInt, fmtPct, stripLeadingEmoji } from '../utils/format';

interface WatchlistResponse {
  metadata: Record<string, any>;
  estatisticas: Record<string, any>;
  facets: {
    certeza: Array<{ label: string; count: number }>;
    polo: Array<{ label: string; count: number }>;
  };
  totalAll: number;
  total: number;
  page: number;
  limit: number;
  totalPages: number;
  items: WatchlistProfile[];
}

export function WatchlistView() {
  const [query, setQuery] = useState('');
  const [debouncedQuery, setDebouncedQuery] = useState('');
  const [certeza, setCerteza] = useState('');
  const [polo, setPolo] = useState('');
  const [minVideos, setMinVideos] = useState(0);
  const [sort, setSort] = useState('score');
  const [dir, setDir] = useState<'desc' | 'asc'>('desc');
  const [page, setPage] = useState(1);

  const [resp, setResp] = useState<WatchlistResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [selected, setSelected] = useState<WatchlistProfile | null>(null);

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
    if (certeza) params.set('certeza', certeza);
    if (polo) params.set('polo', polo);
    if (minVideos > 0) params.set('minVideos', String(minVideos));

    fetch(`/api/watchlist?${params.toString()}`)
      .then((r) => (r.ok ? r.json() : Promise.reject(new Error(`HTTP ${r.status}`))))
      .then((json: WatchlistResponse) => {
        if (active) {
          setResp(json);
          setError(null);
        }
      })
      .catch((err) => {
        if (active) setError(err instanceof Error ? err.message : 'Erro ao carregar watchlist');
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, [debouncedQuery, certeza, polo, minVideos, sort, dir, page]);

  const toggleSort = (col: string) => {
    if (sort === col) setDir((d) => (d === 'desc' ? 'asc' : 'desc'));
    else {
      setSort(col);
      setDir(col === 'entropy' ? 'asc' : 'desc');
    }
    setPage(1);
  };

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-4 pb-5 border-b border-[#E2E6EC]">
        <div>
          <h1 className="text-2xl font-bold tracking-tight text-[#0F172A]">
            Watchlist e Calibração ICD-203
          </h1>
          <p className="text-sm text-[#475569] mt-1">
            Base <span className="font-mono text-xs">base_contas_inorganicas_bots.json</span> com reclassificação de falsos positivos humanos e errata de polos (2026-10-04).
          </p>
        </div>
        {resp && (
          <p className="text-xs font-mono tabular-nums text-[#475569]">
            {fmtInt(resp.total)} de {fmtInt(resp.totalAll)} perfis
          </p>
        )}
      </div>

      {/* Summary strip */}
      {resp && (
        <div className="grid grid-cols-2 lg:grid-cols-4 bg-white border border-[#E2E6EC] rounded-lg divide-y lg:divide-y-0 lg:divide-x divide-[#E2E6EC]">
          <div className="p-4">
            <p className="text-xs text-[#64748B]">Perfis catalogados</p>
            <p className="text-2xl font-semibold font-mono tabular-nums text-[#0F172A] mt-1">
              {fmtInt(resp.totalAll)}
            </p>
          </div>
          <div className="p-4">
            <p className="text-xs text-[#64748B]">Score anomalia &gt; 50</p>
            <p className="text-2xl font-semibold font-mono tabular-nums text-[#B91C1C] mt-1">
              {fmtInt(resp.estatisticas?.alta_suspeita_score_gt_50)}
            </p>
          </div>
          <div className="p-4">
            <p className="text-xs text-[#64748B]">Atores cross-video</p>
            <p className="text-2xl font-semibold font-mono tabular-nums text-[#0F172A] mt-1">
              {fmtInt(resp.estatisticas?.cross_video_actors)}
            </p>
          </div>
          <div className="p-4">
            <p className="text-xs text-[#64748B]">Disseminadores de script</p>
            <p className="text-2xl font-semibold font-mono tabular-nums text-[#B45309] mt-1">
              {fmtInt(resp.estatisticas?.disseminadores_script)}
            </p>
          </div>
        </div>
      )}

      {/* Filter toolbar */}
      <div className="bg-white border border-[#E2E6EC] rounded-lg p-4 grid grid-cols-1 md:grid-cols-12 gap-3">
        <div className="md:col-span-5 relative">
          <Search className="w-4 h-4 text-[#64748B] absolute left-3 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Buscar @handle, canal, categoria ou trecho de comentário..."
            className="w-full pl-9 pr-3 py-2 text-sm bg-[#F8FAFC] border border-[#CBD5E1] rounded-md focus:outline-none focus:border-[#1D3557] focus:bg-white"
          />
        </div>
        <select
          aria-label="Nível de certeza ICD-203"
          value={certeza}
          onChange={(e) => {
            setCerteza(e.target.value);
            setPage(1);
          }}
          className="md:col-span-3 px-3 py-2 text-sm bg-[#F8FAFC] border border-[#CBD5E1] rounded-md cursor-pointer"
        >
          <option value="">Todos os níveis ICD-203</option>
          {(resp?.facets.certeza || []).map((f) => (
            <option key={f.label} value={f.label}>
              {f.label} ({f.count})
            </option>
          ))}
        </select>
        <select
          aria-label="Polo político"
          value={polo}
          onChange={(e) => {
            setPolo(e.target.value);
            setPage(1);
          }}
          className="md:col-span-2 px-3 py-2 text-sm bg-[#F8FAFC] border border-[#CBD5E1] rounded-md cursor-pointer"
        >
          <option value="">Todos os polos</option>
          {(resp?.facets.polo || []).map((f) => (
            <option key={f.label} value={f.label}>
              {f.label} ({f.count})
            </option>
          ))}
        </select>
        <select
          aria-label="Mínimo de vídeos"
          value={minVideos}
          onChange={(e) => {
            setMinVideos(Number(e.target.value));
            setPage(1);
          }}
          className="md:col-span-2 px-3 py-2 text-sm bg-[#F8FAFC] border border-[#CBD5E1] rounded-md cursor-pointer"
        >
          <option value={0}>Qualquer alcance</option>
          <option value={2}>≥ 2 vídeos</option>
          <option value={4}>≥ 4 vídeos</option>
          <option value={8}>≥ 8 vídeos</option>
        </select>
      </div>

      {/* Table + Drawer layout */}
      <div className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
        {error ? (
          <div className="p-8 text-center text-sm text-[#B91C1C]">{error}</div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-sm border-collapse">
              <thead>
                <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                  <th className="text-left py-2.5 px-4">Perfil / Categoria</th>
                  <th className="text-right py-2.5 px-4">
                    <button type="button" onClick={() => toggleSort('score')} className="inline-flex items-center gap-1 cursor-pointer">
                      Score <ArrowDownUp className="w-3 h-3" />
                    </button>
                  </th>
                  <th className="text-right py-2.5 px-4">
                    <button type="button" onClick={() => toggleSort('imc')} className="inline-flex items-center gap-1 cursor-pointer">
                      IMC <ArrowDownUp className="w-3 h-3" />
                    </button>
                  </th>
                  <th className="text-right py-2.5 px-4">
                    <button type="button" onClick={() => toggleSort('comments')} className="inline-flex items-center gap-1 cursor-pointer">
                      Cmts <ArrowDownUp className="w-3 h-3" />
                    </button>
                  </th>
                  <th className="text-right py-2.5 px-4">
                    <button type="button" onClick={() => toggleSort('videos')} className="inline-flex items-center gap-1 cursor-pointer">
                      Vídeos <ArrowDownUp className="w-3 h-3" />
                    </button>
                  </th>
                  <th className="text-right py-2.5 px-4">
                    <button type="button" onClick={() => toggleSort('entropy')} className="inline-flex items-center gap-1 cursor-pointer">
                      H média <ArrowDownUp className="w-3 h-3" />
                    </button>
                  </th>
                  <th className="text-left py-2.5 px-4">Certeza ICD-203</th>
                  <th className="text-left py-2.5 px-4">Polo</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[#EEF1F5]">
                {loading
                  ? Array.from({ length: 10 }).map((_, i) => (
                      <tr key={i} className="animate-pulse">
                        <td className="py-3.5 px-4"><div className="h-3.5 w-48 bg-slate-200 rounded" /></td>
                        <td className="py-3.5 px-4"><div className="h-3.5 w-10 bg-slate-200 rounded ml-auto" /></td>
                        <td className="py-3.5 px-4"><div className="h-3.5 w-10 bg-slate-200 rounded ml-auto" /></td>
                        <td className="py-3.5 px-4"><div className="h-3.5 w-10 bg-slate-200 rounded ml-auto" /></td>
                        <td className="py-3.5 px-4"><div className="h-3.5 w-8 bg-slate-200 rounded ml-auto" /></td>
                        <td className="py-3.5 px-4"><div className="h-3.5 w-10 bg-slate-200 rounded ml-auto" /></td>
                        <td className="py-3.5 px-4"><div className="h-3.5 w-36 bg-slate-200 rounded" /></td>
                        <td className="py-3.5 px-4"><div className="h-3.5 w-28 bg-slate-200 rounded" /></td>
                      </tr>
                    ))
                  : resp && resp.items.length === 0
                    ? (
                      <tr>
                        <td colSpan={8} className="py-12 text-center text-sm text-[#64748B]">
                          Nenhum perfil encontrado com os filtros selecionados.
                        </td>
                      </tr>
                    )
                    : resp?.items.map((p, idx) => (
                      <tr
                        key={`${p.author_id || p.author}-${idx}`}
                        onClick={() => setSelected(p)}
                        className={`hover:bg-[#F8FAFC] transition-colors cursor-pointer ${
                          selected?.author === p.author ? 'bg-[#F1F5F9]' : ''
                        }`}
                      >
                        <td className="py-3 px-4 max-w-xs">
                          <p className="font-mono text-xs font-semibold text-[#0F172A] truncate">{p.author}</p>
                          <p className="text-xs text-[#64748B] truncate mt-0.5">
                            {stripLeadingEmoji(p.categoria_adequada)}
                          </p>
                        </td>
                        <td className="py-3 px-4 text-right font-mono tabular-nums font-semibold text-[#0F172A]">
                          {fmtInt(p.score)}
                        </td>
                        <td className="py-3 px-4 text-right font-mono tabular-nums text-[#334155]">
                          {p.imc !== null ? fmtDec(p.imc, 1) : '—'}
                        </td>
                        <td className="py-3 px-4 text-right font-mono tabular-nums text-[#334155]">
                          {fmtInt(p.comment_count)}
                        </td>
                        <td className="py-3 px-4 text-right font-mono tabular-nums text-[#334155]">
                          {fmtInt(p.videos_count)}
                        </td>
                        <td className="py-3 px-4 text-right font-mono tabular-nums text-[#334155]">
                          {p.avg_entropy !== null ? fmtDec(p.avg_entropy, 2) : '—'}
                        </td>
                        <td className={`py-3 px-4 text-xs font-medium max-w-[230px] truncate ${certaintyTextColor(p.nivel_certeza)}`}>
                          {p.nivel_certeza}
                        </td>
                        <td className="py-3 px-4 text-xs text-[#475569] max-w-[180px] truncate">
                          {p.polo}
                        </td>
                      </tr>
                    ))}
              </tbody>
            </table>
          </div>
        )}

        {resp && resp.totalPages > 1 && (
          <div className="px-4 py-3 border-t border-[#E2E6EC] bg-[#F8FAFC] flex items-center justify-between text-xs text-[#475569]">
            <span className="font-mono tabular-nums">
              Página {resp.page} de {resp.totalPages} ({fmtInt(resp.total)} perfis)
            </span>
            <div className="flex items-center gap-2">
              <button
                type="button"
                disabled={resp.page <= 1}
                onClick={() => setPage((p) => Math.max(1, p - 1))}
                className="inline-flex items-center gap-1 px-3 py-1.5 border border-[#CBD5E1] bg-white rounded-md disabled:opacity-40 cursor-pointer"
              >
                <ChevronLeft className="w-3.5 h-3.5" /> Anterior
              </button>
              <button
                type="button"
                disabled={resp.page >= resp.totalPages}
                onClick={() => setPage((p) => Math.min(resp.totalPages, p + 1))}
                className="inline-flex items-center gap-1 px-3 py-1.5 border border-[#CBD5E1] bg-white rounded-md disabled:opacity-40 cursor-pointer"
              >
                Próxima <ChevronRight className="w-3.5 h-3.5" />
              </button>
            </div>
          </div>
        )}
      </div>

      {/* Slide-over detail drawer */}
      {selected && (
        <div
          className="fixed inset-0 z-50 flex justify-end bg-slate-900/35"
          onClick={() => setSelected(null)}
        >
          <aside
            className="w-full max-w-lg bg-white h-full overflow-y-auto border-l border-[#CBD5E1] p-6 space-y-6"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-start justify-between gap-4 pb-4 border-b border-[#E2E6EC]">
              <div className="min-w-0">
                <p className={`text-xs font-medium mb-1 ${certaintyTextColor(selected.nivel_certeza)}`}>
                  {selected.nivel_certeza}
                </p>
                <h2 className="text-lg font-bold font-mono text-[#0F172A] break-all">{selected.author}</h2>
                <p className="text-xs text-[#64748B] mt-1">
                  {stripLeadingEmoji(selected.categoria_adequada)}
                  {selected.author_id ? ` · ${selected.author_id}` : ''}
                </p>
              </div>
              <button
                type="button"
                onClick={() => setSelected(null)}
                aria-label="Fechar ficha"
                className="p-1.5 text-[#64748B] hover:text-[#0F172A] cursor-pointer"
              >
                <X className="w-5 h-5" />
              </button>
            </div>

            <div className="grid grid-cols-3 gap-4 pb-4 border-b border-[#EEF1F5]">
              <div>
                <p className="text-xs text-[#64748B]">Score</p>
                <p className="text-xl font-semibold font-mono tabular-nums text-[#0F172A]">{fmtInt(selected.score)}</p>
              </div>
              <div>
                <p className="text-xs text-[#64748B]">IMC V3</p>
                <p className="text-xl font-semibold font-mono tabular-nums text-[#0F172A]">
                  {selected.imc !== null ? fmtDec(selected.imc, 1) : '—'}
                </p>
              </div>
              <div>
                <p className="text-xs text-[#64748B]">Repetição</p>
                <p className="text-xl font-semibold font-mono tabular-nums text-[#0F172A]">
                  {selected.repetition_ratio !== null ? fmtPct(selected.repetition_ratio * 100, 0) : '—'}
                </p>
              </div>
            </div>

            <dl className="space-y-2 text-xs">
              <div className="flex justify-between gap-4">
                <dt className="text-[#64748B]">Polo atual</dt>
                <dd className="text-[#0F172A] font-medium text-right">{selected.polo}</dd>
              </div>
              {selected.polo_original && selected.polo_original !== selected.polo && (
                <div className="flex justify-between gap-4">
                  <dt className="text-[#64748B]">Polo original (pré-errata)</dt>
                  <dd className="text-[#64748B] line-through text-right">{selected.polo_original}</dd>
                </div>
              )}
              {selected.joined_date && (
                <div className="flex justify-between gap-4">
                  <dt className="text-[#64748B]">Criação do canal</dt>
                  <dd className="text-[#0F172A] text-right">{selected.joined_date}</dd>
                </div>
              )}
              {selected.subscribers && (
                <div className="flex justify-between gap-4">
                  <dt className="text-[#64748B]">Inscritos</dt>
                  <dd className="text-[#0F172A] font-mono text-right">{selected.subscribers}</dd>
                </div>
              )}
              <div className="flex justify-between gap-4">
                <dt className="text-[#64748B]">Volume / Alcance</dt>
                <dd className="text-[#0F172A] font-mono tabular-nums text-right">
                  {fmtInt(selected.comment_count)} cmts · {fmtInt(selected.videos_count)} vídeos · {fmtInt(selected.shared_scripts)} scripts
                </dd>
              </div>
              {selected.evento_origem && (
                <div className="flex justify-between gap-4">
                  <dt className="text-[#64748B]">Origem do registro</dt>
                  <dd className="text-[#0F172A] text-right">{selected.evento_origem}</dd>
                </div>
              )}
            </dl>

            {selected.channels.length > 0 && (
              <div>
                <h3 className="text-xs font-semibold text-[#334155] mb-1.5">Canais onde atuou</h3>
                <p className="text-sm text-[#1E293B] leading-relaxed">
                  {selected.channels.join(' · ')}
                </p>
              </div>
            )}

            {selected.sample_comment && (
              <div>
                <h3 className="text-xs font-semibold text-[#334155] mb-1.5">Comentário amostra</h3>
                <p className="text-sm text-[#1E293B] bg-[#F8FAFC] border border-[#E2E6EC] rounded-md p-3.5 leading-relaxed whitespace-pre-wrap break-words">
                  {selected.sample_comment}
                </p>
              </div>
            )}

            {selected.evidencias_inorganicas.length > 0 && (
              <div>
                <h3 className="text-xs font-semibold text-[#B91C1C] mb-1.5">Evidências de anomalia / coordenação</h3>
                <ul className="list-disc pl-4 space-y-1 text-xs text-[#334155]">
                  {selected.evidencias_inorganicas.map((ev, i) => (
                    <li key={i}>{ev}</li>
                  ))}
                </ul>
              </div>
            )}

            {selected.evidencias_humanidade.length > 0 && (
              <div>
                <h3 className="text-xs font-semibold text-[#15803D] mb-1.5">Evidências de organicidade humana</h3>
                <ul className="list-disc pl-4 space-y-1 text-xs text-[#334155]">
                  {selected.evidencias_humanidade.map((ev, i) => (
                    <li key={i}>{ev}</li>
                  ))}
                </ul>
              </div>
            )}

            {selected.errata && (
              <div className="bg-[#F8FAFC] border border-[#E2E6EC] rounded-md p-3.5 text-xs text-[#475569]">
                <p className="font-semibold text-[#0F172A] mb-1">Nota de Errata</p>
                <p className="break-words">
                  {typeof selected.errata === 'string'
                    ? selected.errata
                    : JSON.stringify(selected.errata, null, 2)}
                </p>
              </div>
            )}
          </aside>
        </div>
      )}
    </div>
  );
}
