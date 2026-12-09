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
import { ArrowRight, ArrowUpRight } from 'lucide-react';
import type { OverviewData, SectionKey } from '../types';
import { achShortLabel, achTextColor, fmtDec, fmtInt } from '../utils/format';

interface OverviewViewProps {
  onOpenVideo: (id: string) => void;
  onNavigate: (section: SectionKey, filter?: { ach?: string; ttp?: string }) => void;
}

const SENTIMENT_COLORS: Record<string, string> = {
  neutro: '#64748B',
  escarnio: '#D97706',
  indignacao: '#DC2626',
  elogio: '#16A34A',
  tecnico: '#1D3557',
};

export function OverviewView({ onOpenVideo, onNavigate }: OverviewViewProps) {
  const [data, setData] = useState<OverviewData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [failedImages, setFailedImages] = useState<Record<string, boolean>>({});

  useEffect(() => {
    let active = true;
    setLoading(true);
    fetch('/api/overview')
      .then((r) => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        return r.json();
      })
      .then((json: OverviewData) => {
        if (active) {
          setData(json);
          setError(null);
        }
      })
      .catch((err) => {
        if (active) setError(err instanceof Error ? err.message : 'Falha ao carregar visão geral');
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, []);

  if (loading) {
    return (
      <div className="space-y-6">
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {Array.from({ length: 4 }).map((_, i) => (
            <div key={i} className="bg-white border border-[#E2E6EC] rounded-lg p-5 h-28 animate-pulse">
              <div className="h-3 w-28 bg-slate-200 rounded mb-4" />
              <div className="h-7 w-24 bg-slate-200 rounded" />
            </div>
          ))}
        </div>
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <div className="bg-white border border-[#E2E6EC] rounded-lg p-6 h-80 animate-pulse" />
          <div className="bg-white border border-[#E2E6EC] rounded-lg p-6 h-80 animate-pulse" />
        </div>
      </div>
    );
  }

  if (error || !data) {
    return (
      <div className="bg-white border border-[#E2E6EC] rounded-lg p-8 text-center">
        <p className="text-sm font-medium text-[#B91C1C] mb-1">Erro ao indexar acervo local</p>
        <p className="text-sm text-[#475569]">{error || 'Nenhum dado retornado pelo servidor.'}</p>
      </div>
    );
  }

  const { counts } = data;
  const totalAch = data.achDistribution.reduce((s, d) => s + d.count, 0) || 1;

  return (
    <div className="space-y-8">
      {/* Header lead */}
      <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-4 pb-6 border-b border-[#E2E6EC]">
        <div className="max-w-3xl">
          <p className="text-xs font-medium text-[#475569] mb-1.5">
            Acervo ativo · {fmtInt(counts.reportsInReadme)} relatórios indexados no README · {fmtInt(counts.docsCount)} documentos metodológicos
          </p>
          <h1 className="text-2xl sm:text-3xl font-bold tracking-tight text-[#0F172A]">
            Cenário Político Brasileiro — Painel Forense
          </h1>
          <p className="text-sm text-[#475569] mt-2 leading-relaxed">
            Consolidação direta dos arquivos JSON custodiados em <span className="font-mono text-xs text-[#0F172A]">dados/</span>: auditorias de público, protocolo forense em 7 camadas (Shannon, Herdan&apos;s C, MinHash/LSH, DISARM e matriz ACH), watchlist calibrada ICD-203 e autos verificados.
          </p>
        </div>
        <div className="flex items-center gap-3 shrink-0">
          <button
            type="button"
            onClick={() => onNavigate('dossiers')}
            className="inline-flex items-center gap-2 px-4 py-2 text-sm font-medium text-white bg-[#1D3557] rounded-md hover:bg-[#162944] transition-colors whitespace-nowrap shrink-0 cursor-pointer"
          >
            Explorar dossiês
            <ArrowRight className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* 4-column KPI strip */}
      <section aria-label="Indicadores do acervo" className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 border border-[#E2E6EC] rounded-lg bg-white divide-y sm:divide-y-0 sm:divide-x divide-[#E2E6EC]">
        <div className="p-5">
          <p className="text-xs font-medium text-[#475569]">Auditorias de Público</p>
          <p className="mt-2 text-3xl font-semibold font-mono tabular-nums text-[#0F172A]">
            {fmtInt(counts.auditoriaCount)}
          </p>
          <p className="mt-1.5 text-xs text-[#64748B] tabular-nums">
            {fmtInt(counts.videosIndexed)} vídeos · {fmtInt(counts.transcriptsCount)} transcrições · {fmtInt(counts.videosWithLikes)} com Gini
          </p>
        </div>
        <div className="p-5">
          <p className="text-xs font-medium text-[#475569]">Dossiês Forenses V2</p>
          <p className="mt-2 text-3xl font-semibold font-mono tabular-nums text-[#0F172A]">
            {fmtInt(counts.forenseCount)}
          </p>
          <p className="mt-1.5 text-xs text-[#64748B] tabular-nums">
            {fmtInt(counts.videosWithBursts)} com rajadas Z &gt; 3,0 · 7 camadas
          </p>
        </div>
        <div className="p-5">
          <p className="text-xs font-medium text-[#475569]">Comentários Auditados</p>
          <p className="mt-2 text-3xl font-semibold font-mono tabular-nums text-[#0F172A]">
            {fmtInt(counts.totalCommentsAudited)}
          </p>
          <p className="mt-1.5 text-xs text-[#64748B] tabular-nums">
            {fmtInt(counts.commentsFilesCount)} bases brutas · {fmtInt(counts.totalChannelsMapped)} canais
          </p>
        </div>
        <div className="p-5">
          <p className="text-xs font-medium text-[#475569]">Contas na Watchlist</p>
          <p className="mt-2 text-3xl font-semibold font-mono tabular-nums text-[#0F172A]">
            {fmtInt(counts.watchlistTotal)}
          </p>
          <p className="mt-1.5 text-xs text-[#64748B] tabular-nums">
            Calibração ICD-203 · {fmtInt(counts.fatosCount)} narrativas nos autos
          </p>
        </div>
      </section>

      {/* Primary analytical row: ACH Matrix distribution & DISARM TTPs */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <section className="lg:col-span-5 bg-white border border-[#E2E6EC] rounded-lg p-6 flex flex-col justify-between">
          <div>
            <div className="flex items-baseline justify-between gap-4 mb-1">
              <h2 className="text-base font-semibold text-[#0F172A]">
                Hipótese Vencedora (Matriz ACH)
              </h2>
              <span className="text-xs font-mono tabular-nums text-[#64748B]">
                n = {fmtInt(totalAch)} vídeos
              </span>
            </div>
            <p className="text-xs text-[#64748B] mb-6">
              Clique em uma hipótese para filtrar o catálogo de dossiês forenses.
            </p>

            {/* Stacked proportion bar */}
            <div className="h-3 w-full rounded-sm overflow-hidden flex bg-slate-100 mb-6">
              {data.achDistribution.map((item) => (
                <button
                  key={item.code}
                  type="button"
                  title={`${item.label}: ${item.count}`}
                  onClick={() => onNavigate('dossiers', { ach: item.code })}
                  style={{ width: `${(item.count / totalAch) * 100}%`, backgroundColor: item.color }}
                  className="h-full transition-opacity hover:opacity-80 cursor-pointer"
                />
              ))}
            </div>

            <div className="divide-y divide-[#EEF1F5]">
              {data.achDistribution.map((item) => {
                const pct = ((item.count / totalAch) * 100).toFixed(1);
                return (
                  <button
                    key={item.code}
                    type="button"
                    onClick={() => onNavigate('dossiers', { ach: item.code })}
                    className="w-full py-3 flex items-center justify-between text-left hover:bg-[#F8FAFC] -mx-2 px-2 rounded transition-colors cursor-pointer"
                  >
                    <span className="text-sm font-medium text-[#0F172A]">{item.label}</span>
                    <span className="text-sm font-mono tabular-nums text-[#334155]">
                      {fmtInt(item.count)}{' '}
                      <span className="text-xs text-[#64748B]">({pct}%)</span>
                    </span>
                  </button>
                );
              })}
            </div>
          </div>

          <div className="pt-4 mt-4 border-t border-[#EEF1F5] text-xs text-[#64748B]">
            Protocolo CIA / Richards Heuer Jr. com inferência automática de inconsistências.
          </div>
        </section>

        <section className="lg:col-span-7 bg-white border border-[#E2E6EC] rounded-lg p-6">
          <div className="flex items-baseline justify-between gap-4 mb-1">
            <h2 className="text-base font-semibold text-[#0F172A]">
              TTPs Detectados (Framework DISARM)
            </h2>
            <span className="text-xs text-[#64748B]">Ocorrências em dossiês V2</span>
          </div>
          <p className="text-xs text-[#64748B] mb-5">
            Frequência de técnicas de operação de informação identificadas por inferência dinâmica.
          </p>
          <div className="h-64 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart
                data={data.ttpDistribution}
                layout="vertical"
                margin={{ top: 4, right: 24, left: 8, bottom: 4 }}
              >
                <CartesianGrid stroke="#EEF1F5" horizontal={false} />
                <XAxis
                  type="number"
                  tick={{ fontSize: 11, fill: '#64748B', fontFamily: 'IBM Plex Mono' }}
                  axisLine={{ stroke: '#E2E6EC' }}
                  tickLine={false}
                />
                <YAxis
                  type="category"
                  dataKey="id"
                  width={56}
                  tick={{ fontSize: 12, fill: '#0F172A', fontFamily: 'IBM Plex Mono', fontWeight: 500 }}
                  axisLine={false}
                  tickLine={false}
                />
                <Tooltip
                  cursor={{ fill: '#F8FAFC' }}
                  contentStyle={{
                    backgroundColor: '#FFFFFF',
                    border: '1px solid #CBD5E1',
                    borderRadius: 6,
                    fontSize: 12,
                  }}
                  formatter={(value: number, _name: string, props: any) => [
                    `${fmtInt(value)} vídeos`,
                    props?.payload?.name || 'TTP',
                  ]}
                />
                <Bar
                  dataKey="count"
                  fill="#1D3557"
                  radius={[0, 3, 3, 0]}
                  barSize={22}
                  className="cursor-pointer"
                  onClick={(entry) => {
                    if (entry?.id) onNavigate('dossiers', { ttp: String(entry.id) });
                  }}
                />
              </BarChart>
            </ResponsiveContainer>
          </div>
          <div className="mt-3 flex flex-wrap gap-x-4 gap-y-1 text-xs text-[#64748B]">
            {data.ttpDistribution.map((t) => (
              <button
                key={t.id}
                type="button"
                onClick={() => onNavigate('dossiers', { ttp: t.id })}
                className="hover:text-[#0F172A] transition-colors cursor-pointer"
              >
                <span className="font-mono text-[#0F172A]">{t.id}</span> {t.name}
              </button>
            ))}
          </div>
        </section>
      </div>

      {/* Second row: Cited political actors & Aggregated audience sentiment */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <section className="lg:col-span-7 bg-white border border-[#E2E6EC] rounded-lg p-6">
          <div className="flex items-baseline justify-between gap-4 mb-1">
            <h2 className="text-base font-semibold text-[#0F172A]">
              Atores Mais Citados pela Audiência
            </h2>
            <span className="text-xs font-mono tabular-nums text-[#64748B]">
              Soma em {fmtInt(counts.auditoriaCount)} auditorias
            </span>
          </div>
          <p className="text-xs text-[#64748B] mb-5">
            Menções nominais mineradas diretamente dos comentários permanentes.
          </p>
          <div className="h-72 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart
                data={data.topCitedActors.slice(0, 10)}
                margin={{ top: 8, right: 12, left: 0, bottom: 28 }}
              >
                <CartesianGrid stroke="#EEF1F5" vertical={false} />
                <XAxis
                  dataKey="ator"
                  angle={-25}
                  textAnchor="end"
                  interval={0}
                  height={56}
                  tick={{ fontSize: 11, fill: '#334155' }}
                  axisLine={{ stroke: '#E2E6EC' }}
                  tickLine={false}
                />
                <YAxis
                  tick={{ fontSize: 11, fill: '#64748B', fontFamily: 'IBM Plex Mono' }}
                  axisLine={false}
                  tickLine={false}
                />
                <Tooltip
                  cursor={{ fill: '#F8FAFC' }}
                  contentStyle={{
                    backgroundColor: '#FFFFFF',
                    border: '1px solid #CBD5E1',
                    borderRadius: 6,
                    fontSize: 12,
                  }}
                  formatter={(value: number) => [`${fmtInt(value)} menções`, 'Audiência']}
                />
                <Bar dataKey="mencoes" fill="#334155" radius={[3, 3, 0, 0]} barSize={28} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </section>

        <section className="lg:col-span-5 bg-white border border-[#E2E6EC] rounded-lg p-6 flex flex-col justify-between">
          <div>
            <div className="flex items-baseline justify-between gap-4 mb-1">
              <h2 className="text-base font-semibold text-[#0F172A]">
                Distribuição Global de Tom
              </h2>
              <span className="text-xs font-mono tabular-nums text-[#64748B]">
                {fmtInt(data.sentimentAuditedVideos)} vídeos
              </span>
            </div>
            <p className="text-xs text-[#64748B] mb-6">
              Classificação lexical de comentários permanentes em cinco categorias.
            </p>

            <div className="space-y-4">
              {data.sentimentAggregate.map((s) => (
                <div key={s.key}>
                  <div className="flex items-baseline justify-between text-sm mb-1.5">
                    <span className="text-[#0F172A] font-medium">{s.label}</span>
                    <span className="font-mono tabular-nums text-xs text-[#475569]">
                      {fmtInt(s.count)} · {s.pct.toFixed(1)}%
                    </span>
                  </div>
                  <div className="h-2 w-full bg-[#EEF1F5] rounded-sm overflow-hidden">
                    <div
                      className="h-full rounded-sm"
                      style={{
                        width: `${Math.max(1.5, s.pct)}%`,
                        backgroundColor: SENTIMENT_COLORS[s.key] || '#1D3557',
                      }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </div>

          <div className="pt-4 mt-6 border-t border-[#EEF1F5] flex items-center justify-between text-xs text-[#64748B]">
            <span>Top canais mapeados: {fmtInt(counts.totalChannelsMapped)}</span>
            <button
              type="button"
              onClick={() => onNavigate('channels')}
              className="text-[#1D3557] font-medium hover:underline cursor-pointer"
            >
              Ver rede de canais
            </button>
          </div>
        </section>
      </div>

      {/* Highest-priority forensic dossiers table */}
      <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
        <div className="px-6 py-4 border-b border-[#E2E6EC] flex items-center justify-between gap-4">
          <div>
            <h2 className="text-base font-semibold text-[#0F172A]">
              Dossiês com Maior Volume de Scripts Coordenados
            </h2>
            <p className="text-xs text-[#64748B] mt-0.5">
              Ordenados por grupos near-duplicate multi-autor (MinHash/LSH, Jaccard ≥ 0,75) e volume de mensagens.
            </p>
          </div>
          <button
            type="button"
            onClick={() => onNavigate('dossiers')}
            className="text-xs font-medium text-[#1D3557] hover:underline whitespace-nowrap shrink-0 cursor-pointer"
          >
            Ver todos ({fmtInt(counts.videosIndexed)})
          </button>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-sm border-collapse">
            <thead>
              <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                <th className="text-left py-2.5 px-4 w-16">Ref.</th>
                <th className="text-left py-2.5 px-4">Vídeo / Canal</th>
                <th className="text-right py-2.5 px-4">Comentários</th>
                <th className="text-right py-2.5 px-4">H char</th>
                <th className="text-right py-2.5 px-4">Scripts</th>
                <th className="text-right py-2.5 px-4">Max Z</th>
                <th className="text-left py-2.5 px-4">Veredito ACH</th>
                <th className="py-2.5 px-4 w-10" aria-label="Abrir" />
              </tr>
            </thead>
            <tbody className="divide-y divide-[#EEF1F5]">
              {data.topForensicVideos.map((v) => (
                <tr
                  key={v.id}
                  onClick={() => onOpenVideo(v.id)}
                  className="hover:bg-[#F8FAFC] transition-colors cursor-pointer"
                >
                  <td className="py-3 px-4 font-mono text-xs text-[#475569] tabular-nums whitespace-nowrap">
                    {v.reportCode || v.id.slice(0, 6)}
                  </td>
                  <td className="py-3 px-4 max-w-md">
                    <p className="font-medium text-[#0F172A] truncate">{v.title}</p>
                    <p className="text-xs text-[#64748B] mt-0.5 truncate">
                      {v.channel} · <span className="font-mono">{v.id}</span>
                      {v.ttps.length > 0 ? ` · ${v.ttps.join(', ')}` : ''}
                    </p>
                  </td>
                  <td className="py-3 px-4 text-right font-mono tabular-nums text-[#0F172A] whitespace-nowrap">
                    {fmtInt(v.totalComments)}
                  </td>
                  <td className="py-3 px-4 text-right font-mono tabular-nums text-[#334155] whitespace-nowrap">
                    {fmtDec(v.shannonChar, 3)}
                  </td>
                  <td className="py-3 px-4 text-right font-mono tabular-nums text-[#0F172A] whitespace-nowrap">
                    {fmtInt(v.scriptsCount)}
                  </td>
                  <td className="py-3 px-4 text-right font-mono tabular-nums text-[#334155] whitespace-nowrap">
                    {v.maxZscore !== null ? fmtDec(v.maxZscore, 2) : '—'}
                  </td>
                  <td className={`py-3 px-4 text-xs font-medium whitespace-nowrap ${achTextColor(v.achCode)}`}>
                    {achShortLabel(v.achCode)}
                    {v.achConfidence !== null ? ` (${v.achConfidence}%)` : ''}
                  </td>
                  <td className="py-3 px-4 text-right text-[#64748B]">
                    <ArrowUpRight className="w-4 h-4 inline-block" />
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      {/* Studio capture frames from dados/media/ */}
      {data.mediaFrames.length > 0 && (
        <section className="space-y-3">
          <div className="flex items-baseline justify-between">
            <h2 className="text-base font-semibold text-[#0F172A]">
              Registros Visuais de Auditoria de Cena
            </h2>
            <span className="text-xs font-mono text-[#64748B]">dados/media/</span>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 items-stretch">
            {data.mediaFrames.map((frame) => (
              <figure
                key={frame.filename}
                className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden flex flex-col"
              >
                <div className="aspect-video bg-slate-100 overflow-hidden">
                  {failedImages[frame.filename] ? (
                    <div className="w-full h-full flex items-center justify-center text-xs text-[#64748B] font-mono px-4 text-center">
                      {frame.filename}
                    </div>
                  ) : (
                    <img
                      src={frame.url}
                      alt={frame.label}
                      referrerPolicy="no-referrer"
                      onError={() => setFailedImages((prev) => ({ ...prev, [frame.filename]: true }))}
                      className="w-full h-full object-cover"
                    />
                  )}
                </div>
                <figcaption className="px-4 py-3 text-xs text-[#475569] flex items-center justify-between gap-2 border-t border-[#EEF1F5]">
                  <span className="truncate font-medium text-[#0F172A]">{frame.label}</span>
                  <span className="font-mono text-[#64748B] shrink-0">{frame.filename}</span>
                </figcaption>
              </figure>
            ))}
          </div>
        </section>
      )}
    </div>
  );
}
