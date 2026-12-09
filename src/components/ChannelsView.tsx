import { useEffect, useState } from 'react';
import { Search } from 'lucide-react';
import { fmtInt, fmtPct, stripLeadingEmoji } from '../utils/format';

interface ChannelRow {
  name: string;
  total_videos: number;
  total_comentarios: number;
  total_curtidas: number;
  total_autores: number;
  taxa_monocanal_pct: number;
  contas_watchlist_count: number;
  top_fas_leais: Array<{ author_name: string; comentarios_no_canal: number; fidelidade_pct: number }>;
}

interface ChannelsResponse {
  metadados: {
    gerado_em?: string;
    total_comentarios_processados?: number;
    total_autores_unicos?: number;
    total_canais_mapeados?: number;
    total_perfis_destaque?: number;
  };
  canais: ChannelRow[];
  matrixChannels: string[];
  interseccao: Array<{ channel: string; values: Array<{ target: string; count: number }> }>;
  perfisDestaqueTotal: number;
  perfisDestaque: Array<{
    author_name: string;
    total_comentarios: number;
    total_curtidas: number;
    total_canais: number;
    canal_predominante: string;
    fidelidade_pct: number;
    arqueotipo: string;
    na_watchlist: boolean;
    polo: string;
  }>;
}

export function ChannelsView() {
  const [data, setData] = useState<ChannelsResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [tab, setTab] = useState<'canais' | 'matriz' | 'perfis'>('canais');
  const [q, setQ] = useState('');
  const [pq, setPq] = useState('');
  const [onlyWatchlist, setOnlyWatchlist] = useState(false);

  useEffect(() => {
    const t = window.setTimeout(() => {
      const params = new URLSearchParams();
      if (q) params.set('q', q);
      if (pq) params.set('pq', pq);
      if (onlyWatchlist) params.set('watchlist', '1');
      fetch(`/api/channels?${params.toString()}`)
        .then((r) => r.json())
        .then((json: ChannelsResponse) => setData(json))
        .finally(() => setLoading(false));
    }, 180);
    return () => window.clearTimeout(t);
  }, [q, pq, onlyWatchlist]);

  if (loading || !data) {
    return <div className="h-72 bg-white border border-[#E2E6EC] rounded-lg animate-pulse" />;
  }

  const maxMatrixVal = Math.max(
    1,
    ...data.interseccao.flatMap((r) =>
      r.values.filter((v) => v.target !== r.channel).map((v) => v.count),
    ),
  );

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-4 pb-5 border-b border-[#E2E6EC]">
        <div>
          <h1 className="text-2xl font-bold tracking-tight text-[#0F172A]">
            Canais e Rede de Audiência
          </h1>
          <p className="text-sm text-[#475569] mt-1">
            Mapeamento de <span className="font-mono text-xs">{fmtInt(data.metadados.total_comentarios_processados)}</span> comentários e <span className="font-mono text-xs">{fmtInt(data.metadados.total_autores_unicos)}</span> autores únicos em <span className="font-mono text-xs">{fmtInt(data.metadados.total_canais_mapeados)}</span> canais.
          </p>
        </div>

        <div className="inline-flex p-1 bg-[#E8ECF2] rounded-md gap-1 self-start sm:self-auto">
          <button
            type="button"
            onClick={() => setTab('canais')}
            className={`px-3 py-1.5 text-xs font-medium rounded whitespace-nowrap cursor-pointer ${
              tab === 'canais' ? 'bg-white text-[#0F172A] shadow-xs' : 'text-[#475569]'
            }`}
          >
            Ranking de Canais ({data.canais.length})
          </button>
          <button
            type="button"
            onClick={() => setTab('matriz')}
            className={`px-3 py-1.5 text-xs font-medium rounded whitespace-nowrap cursor-pointer ${
              tab === 'matriz' ? 'bg-white text-[#0F172A] shadow-xs' : 'text-[#475569]'
            }`}
          >
            Intersecção de Público
          </button>
          <button
            type="button"
            onClick={() => setTab('perfis')}
            className={`px-3 py-1.5 text-xs font-medium rounded whitespace-nowrap cursor-pointer ${
              tab === 'perfis' ? 'bg-white text-[#0F172A] shadow-xs' : 'text-[#475569]'
            }`}
          >
            Super-Comentaristas
          </button>
        </div>
      </div>

      {tab === 'canais' && (
        <div className="space-y-4">
          <div className="relative max-w-md">
            <Search className="w-4 h-4 text-[#64748B] absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={q}
              onChange={(e) => setQ(e.target.value)}
              placeholder="Filtrar canal..."
              className="w-full pl-9 pr-3 py-2 text-sm bg-white border border-[#CBD5E1] rounded-md focus:outline-none focus:border-[#1D3557]"
            />
          </div>

          <div className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
            <div className="overflow-x-auto">
              <table className="w-full text-sm border-collapse">
                <thead>
                  <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                    <th className="text-left py-2.5 px-4">Canal</th>
                    <th className="text-right py-2.5 px-4">Vídeos</th>
                    <th className="text-right py-2.5 px-4">Comentários</th>
                    <th className="text-right py-2.5 px-4">Autores únicos</th>
                    <th className="text-right py-2.5 px-4">Monocanal</th>
                    <th className="text-right py-2.5 px-4">Na Watchlist</th>
                    <th className="text-left py-2.5 px-4">Principal fã leal</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[#EEF1F5]">
                  {data.canais.map((c) => (
                    <tr key={c.name} className="hover:bg-[#F8FAFC]">
                      <td className="py-2.5 px-4 font-medium text-[#0F172A]">{c.name}</td>
                      <td className="py-2.5 px-4 text-right font-mono tabular-nums text-[#334155]">{fmtInt(c.total_videos)}</td>
                      <td className="py-2.5 px-4 text-right font-mono tabular-nums text-[#0F172A]">{fmtInt(c.total_comentarios)}</td>
                      <td className="py-2.5 px-4 text-right font-mono tabular-nums text-[#334155]">{fmtInt(c.total_autores)}</td>
                      <td className="py-2.5 px-4 text-right font-mono tabular-nums text-[#334155]">{fmtPct(c.taxa_monocanal_pct)}</td>
                      <td className={`py-2.5 px-4 text-right font-mono tabular-nums font-medium ${c.contas_watchlist_count > 50 ? 'text-[#B91C1C]' : 'text-[#334155]'}`}>
                        {fmtInt(c.contas_watchlist_count)}
                      </td>
                      <td className="py-2.5 px-4 font-mono text-xs text-[#64748B] truncate max-w-[200px]">
                        {c.top_fas_leais[0]
                          ? `${c.top_fas_leais[0].author_name} (${c.top_fas_leais[0].comentarios_no_canal})`
                          : '—'}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}

      {tab === 'matriz' && (
        <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
          <div className="px-6 py-4 border-b border-[#E2E6EC]">
            <h2 className="text-base font-semibold text-[#0F172A]">
              Matriz de Sobreposição de Autores (Top {data.matrixChannels.length} Canais)
            </h2>
            <p className="text-xs text-[#64748B] mt-0.5">
              Quantidade de contas únicas que comentaram simultaneamente em ambos os canais.
            </p>
          </div>
          <div className="overflow-x-auto p-4">
            <table className="w-full text-xs border-collapse">
              <thead>
                <tr>
                  <th className="text-left p-2 font-medium text-[#475569] bg-[#F8FAFC] border border-[#E2E6EC]">Canal</th>
                  {data.matrixChannels.map((col) => (
                    <th
                      key={col}
                      title={col}
                      className="p-2 font-medium text-[#475569] bg-[#F8FAFC] border border-[#E2E6EC] max-w-[90px] truncate text-center"
                    >
                      {col}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {data.interseccao.map((row) => (
                  <tr key={row.channel}>
                    <td className="p-2 font-medium text-[#0F172A] bg-[#F8FAFC] border border-[#E2E6EC] whitespace-nowrap">
                      {row.channel}
                    </td>
                    {row.values.map((cell) => {
                      const isDiag = cell.target === row.channel;
                      const intensity = isDiag ? 0 : Math.min(1, cell.count / maxMatrixVal);
                      const bg = isDiag
                        ? '#E2E8F0'
                        : cell.count === 0
                          ? '#FFFFFF'
                          : `rgba(29, 53, 87, ${(0.08 + intensity * 0.78).toFixed(2)})`;
                      const fg = !isDiag && intensity > 0.45 ? '#FFFFFF' : '#0F172A';
                      return (
                        <td
                          key={cell.target}
                          title={`${row.channel} ∩ ${cell.target}: ${fmtInt(cell.count)} autores`}
                          style={{ backgroundColor: bg, color: fg }}
                          className="p-2 text-center font-mono tabular-nums border border-[#E2E6EC]"
                        >
                          {isDiag ? '—' : fmtInt(cell.count)}
                        </td>
                      );
                    })}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      )}

      {tab === 'perfis' && (
        <div className="space-y-4">
          <div className="flex flex-wrap items-center gap-4">
            <div className="relative flex-1 min-w-[240px] max-w-md">
              <Search className="w-4 h-4 text-[#64748B] absolute left-3 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={pq}
                onChange={(e) => setPq(e.target.value)}
                placeholder="Buscar @autor, canal ou arquétipo..."
                className="w-full pl-9 pr-3 py-2 text-sm bg-white border border-[#CBD5E1] rounded-md focus:outline-none focus:border-[#1D3557]"
              />
            </div>
            <label className="inline-flex items-center gap-2 text-xs text-[#334155] cursor-pointer">
              <input
                type="checkbox"
                checked={onlyWatchlist}
                onChange={(e) => setOnlyWatchlist(e.target.checked)}
                className="rounded border-[#CBD5E1]"
              />
              Apenas presentes na Watchlist
            </label>
            <span className="text-xs font-mono tabular-nums text-[#64748B]">
              Mostrando até 40 de {fmtInt(data.perfisDestaqueTotal)}
            </span>
          </div>

          <div className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
            <div className="overflow-x-auto">
              <table className="w-full text-sm border-collapse">
                <thead>
                  <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                    <th className="text-left py-2.5 px-4">Autor</th>
                    <th className="text-left py-2.5 px-4">Canal predominante</th>
                    <th className="text-right py-2.5 px-4">Comentários</th>
                    <th className="text-right py-2.5 px-4">Canais</th>
                    <th className="text-right py-2.5 px-4">Fidelidade</th>
                    <th className="text-left py-2.5 px-4">Arquétipo</th>
                    <th className="text-left py-2.5 px-4">Watchlist</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[#EEF1F5]">
                  {data.perfisDestaque.map((p, idx) => (
                    <tr key={`${p.author_name}-${idx}`} className="hover:bg-[#F8FAFC]">
                      <td className="py-2.5 px-4 font-mono text-xs font-medium text-[#0F172A]">{p.author_name}</td>
                      <td className="py-2.5 px-4 text-xs text-[#334155]">{p.canal_predominante}</td>
                      <td className="py-2.5 px-4 text-right font-mono tabular-nums text-[#0F172A]">{fmtInt(p.total_comentarios)}</td>
                      <td className="py-2.5 px-4 text-right font-mono tabular-nums text-[#334155]">{fmtInt(p.total_canais)}</td>
                      <td className="py-2.5 px-4 text-right font-mono tabular-nums text-[#334155]">{fmtPct(p.fidelidade_pct)}</td>
                      <td className="py-2.5 px-4 text-xs text-[#475569]">{stripLeadingEmoji(p.arqueotipo)}</td>
                      <td className={`py-2.5 px-4 text-xs font-medium ${p.na_watchlist ? 'text-[#B91C1C]' : 'text-[#64748B]'}`}>
                        {p.na_watchlist ? 'Sinalizado' : 'Não'}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
