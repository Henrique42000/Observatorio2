import { useEffect, useState } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import { ArrowUpRight, Download, Search } from 'lucide-react';
import type { DocMeta, ReportCatalogEntry } from '../types';
import { fmtBytes, fmtInt } from '../utils/format';

interface DocsViewProps {
  onOpenVideo: (id: string) => void;
}

interface DocsListResponse {
  docs: DocMeta[];
  linter: {
    versao?: number;
    pesos?: Record<string, number>;
    falhas_duras?: string[];
    tamanho_total_minimo_kb?: number;
    timestamps_minimos?: number;
    limiar_citacao?: number;
    secoes?: Record<string, Record<string, number>>;
  } | null;
  zipMeta?: {
    exists: boolean;
    sizeBytes: number;
    filename: string;
  };
  reportsCatalog: ReportCatalogEntry[];
}

export function DocsView({ onOpenVideo }: DocsViewProps) {
  const [meta, setMeta] = useState<DocsListResponse | null>(null);
  const [subTab, setSubTab] = useState<'docs' | 'indice' | 'linter'>('docs');
  const [activeSlug, setActiveSlug] = useState<string>('mega-malevola-readme');
  const [docContent, setDocContent] = useState<{ title: string; file: string; sha256: string; sizeBytes: number; content: string } | null>(null);
  const [docLoading, setDocLoading] = useState(false);
  const [reportQuery, setReportQuery] = useState('');
  const [onlyWithData, setOnlyWithData] = useState(false);

  useEffect(() => {
    fetch('/api/docs')
      .then((r) => r.json())
      .then((json: DocsListResponse) => {
        setMeta(json);
        if (json.docs.length > 0 && !json.docs.some((d) => d.slug === activeSlug)) {
          setActiveSlug(json.docs[0].slug);
        }
      });
  }, []);

  useEffect(() => {
    if (subTab !== 'docs' || !activeSlug) return;
    let active = true;
    setDocLoading(true);
    fetch(`/api/docs/${encodeURIComponent(activeSlug)}`)
      .then((r) => r.json())
      .then((json) => {
        if (active) setDocContent(json);
      })
      .finally(() => {
        if (active) setDocLoading(false);
      });
    return () => {
      active = false;
    };
  }, [subTab, activeSlug]);

  if (!meta) {
    return <div className="h-72 bg-white border border-[#E2E6EC] rounded-lg animate-pulse" />;
  }

  const filteredReports = meta.reportsCatalog.filter((r) => {
    if (onlyWithData && !r.hasLocalData) return false;
    if (!reportQuery.trim()) return true;
    const q = reportQuery.toLowerCase();
    return (
      r.code.toLowerCase().includes(q) ||
      r.title.toLowerCase().includes(q) ||
      (r.videoId && r.videoId.toLowerCase().includes(q))
    );
  });

  const hardFails = new Set(meta.linter?.falhas_duras || []);

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-4 pb-5 border-b border-[#E2E6EC]">
        <div>
          <h1 className="text-2xl font-bold tracking-tight text-[#0F172A]">
            Acervo, Metodologia e Linter
          </h1>
          <p className="text-sm text-[#475569] mt-1">
            Documentos canônicos Markdown, índice R01–R225 extraído do README e matriz de pesos <span className="font-mono text-xs">config/linter.json</span>.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2 self-start sm:self-auto">
          <a
            href="/api/exports/malevola-pack.zip"
            download="pacote_cluster_malevola_2026-12-08.zip"
            className="inline-flex items-center gap-1.5 px-3 py-1.5 text-xs font-semibold rounded-md bg-[#1D3557] text-white hover:bg-[#152843] transition-colors whitespace-nowrap"
          >
            <Download className="w-3.5 h-3.5" />
            {meta.zipMeta?.exists
              ? `Baixar pacote Malévola (.zip · ${fmtBytes(meta.zipMeta.sizeBytes)})`
              : 'Baixar pacote Malévola (.zip)'}
          </a>
          <div className="inline-flex p-1 bg-[#E8ECF2] rounded-md gap-1">
          <button
            type="button"
            onClick={() => setSubTab('docs')}
            className={`px-3 py-1.5 text-xs font-medium rounded whitespace-nowrap cursor-pointer ${
              subTab === 'docs' ? 'bg-white text-[#0F172A] shadow-xs' : 'text-[#475569]'
            }`}
          >
            Documentos ({meta.docs.length})
          </button>
          <button
            type="button"
            onClick={() => setSubTab('indice')}
            className={`px-3 py-1.5 text-xs font-medium rounded whitespace-nowrap cursor-pointer ${
              subTab === 'indice' ? 'bg-white text-[#0F172A] shadow-xs' : 'text-[#475569]'
            }`}
          >
            Índice R01–R225 ({meta.reportsCatalog.length})
          </button>
          <button
            type="button"
            onClick={() => setSubTab('linter')}
            className={`px-3 py-1.5 text-xs font-medium rounded whitespace-nowrap cursor-pointer ${
              subTab === 'linter' ? 'bg-white text-[#0F172A] shadow-xs' : 'text-[#475569]'
            }`}
          >
            Linter Tier S
          </button>
          </div>
        </div>
      </div>

      {subTab === 'docs' && (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
          <nav className="lg:col-span-4 bg-white border border-[#E2E6EC] rounded-lg divide-y divide-[#EEF1F5] overflow-hidden">
            {meta.docs.map((d) => {
              const active = d.slug === activeSlug;
              return (
                <button
                  key={d.slug}
                  type="button"
                  onClick={() => setActiveSlug(d.slug)}
                  className={`w-full px-4 py-3.5 text-left transition-colors cursor-pointer ${
                    active ? 'bg-[#1D3557] text-white' : 'hover:bg-[#F8FAFC] text-[#0F172A]'
                  }`}
                >
                  <p className={`text-[11px] mb-0.5 ${active ? 'text-slate-200' : 'text-[#64748B]'}`}>
                    {d.category} · {fmtBytes(d.sizeBytes)}
                  </p>
                  <p className="text-sm font-semibold leading-snug">{d.title}</p>
                  <p className={`text-xs mt-1 line-clamp-2 ${active ? 'text-slate-200' : 'text-[#64748B]'}`}>
                    {d.description}
                  </p>
                </button>
              );
            })}
          </nav>

          <article className="lg:col-span-8 bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
            {docLoading || !docContent ? (
              <div className="p-8 text-sm text-[#64748B]">Carregando documento...</div>
            ) : (
              <>
                <div className="px-6 py-4 border-b border-[#E2E6EC] bg-[#F8FAFC] flex flex-wrap items-center justify-between gap-2 text-xs text-[#64748B]">
                  <span className="font-mono text-[#0F172A]">{docContent.file}</span>
                  <div className="flex items-center gap-3">
                    <span className="font-mono tabular-nums">
                      {fmtBytes(docContent.sizeBytes)} · SHA-256 {docContent.sha256.slice(0, 12)}…
                    </span>
                    <a
                      href={`/api/docs/${encodeURIComponent(activeSlug)}/download`}
                      download
                      className="inline-flex items-center gap-1 px-2.5 py-1 rounded border border-[#CBD5E1] bg-white text-[#0F172A] hover:bg-[#F1F5F9] font-medium transition-colors"
                    >
                      <Download className="w-3 h-3" />
                      Baixar .md
                    </a>
                  </div>
                </div>
                <div className="p-6 sm:p-8 obs-markdown max-h-[75vh] overflow-y-auto">
                  <ReactMarkdown
                    remarkPlugins={[remarkGfm]}
                    components={{
                      a: ({ href, children }) => {
                        if (href?.startsWith('http://') || href?.startsWith('https://')) {
                          return (
                            <a href={href} target="_blank" rel="noopener noreferrer">
                              {children}
                            </a>
                          );
                        }
                        return <span className="text-[#334155] font-medium">{children}</span>;
                      },
                    }}
                  >
                    {docContent.content}
                  </ReactMarkdown>
                </div>
              </>
            )}
          </article>
        </div>
      )}

      {subTab === 'indice' && (
        <div className="space-y-4">
          <div className="flex flex-wrap items-center gap-4">
            <div className="relative flex-1 min-w-[240px] max-w-md">
              <Search className="w-4 h-4 text-[#64748B] absolute left-3 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={reportQuery}
                onChange={(e) => setReportQuery(e.target.value)}
                placeholder="Buscar código (ex.: R42), tema ou ID do vídeo..."
                className="w-full pl-9 pr-3 py-2 text-sm bg-white border border-[#CBD5E1] rounded-md focus:outline-none focus:border-[#1D3557]"
              />
            </div>
            <label className="inline-flex items-center gap-2 text-xs text-[#334155] cursor-pointer">
              <input
                type="checkbox"
                checked={onlyWithData}
                onChange={(e) => setOnlyWithData(e.target.checked)}
                className="rounded border-[#CBD5E1]"
              />
              Somente com JSON local clicável
            </label>
            <span className="text-xs font-mono tabular-nums text-[#64748B]">
              {fmtInt(filteredReports.length)} registros
            </span>
          </div>

          <div className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
            <div className="overflow-x-auto">
              <table className="w-full text-sm border-collapse">
                <thead>
                  <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                    <th className="text-left py-2.5 px-4 w-20">Código</th>
                    <th className="text-left py-2.5 px-4">Título no README</th>
                    <th className="text-left py-2.5 px-4 w-32">Vídeo ID</th>
                    <th className="text-left py-2.5 px-4 w-36">Base local</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[#EEF1F5]">
                  {filteredReports.map((r) => (
                    <tr
                      key={`${r.code}-${r.filename}`}
                      onClick={() => r.hasLocalData && r.videoId && onOpenVideo(r.videoId)}
                      className={r.hasLocalData ? 'hover:bg-[#F8FAFC] cursor-pointer' : ''}
                    >
                      <td className="py-2.5 px-4 font-mono text-xs font-semibold text-[#1D3557]">{r.code}</td>
                      <td className="py-2.5 px-4 text-[#0F172A] max-w-2xl">{r.title}</td>
                      <td className="py-2.5 px-4 font-mono text-xs text-[#64748B]">{r.videoId || '—'}</td>
                      <td className="py-2.5 px-4 text-xs whitespace-nowrap">
                        {r.hasLocalData ? (
                          <span className="inline-flex items-center gap-1 text-[#15803D] font-medium">
                            {r.hasForense ? 'Forense + Público' : 'Público'}
                            <ArrowUpRight className="w-3.5 h-3.5" />
                          </span>
                        ) : (
                          <span className="text-[#94A3B8]">Somente índice</span>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}

      {subTab === 'linter' && meta.linter && (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
          <section className="lg:col-span-7 bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
            <div className="px-6 py-4 border-b border-[#E2E6EC]">
              <h2 className="text-base font-semibold text-[#0F172A]">
                Pesos de Validação Pré-Voo (C01–C17)
              </h2>
              <p className="text-xs text-[#64748B] mt-0.5">
                Homologação Tier S exige ≥ 90 pontos sem nenhuma falha dura.
              </p>
            </div>
            <table className="w-full text-sm border-collapse">
              <thead>
                <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                  <th className="text-left py-2 px-4">Checagem</th>
                  <th className="text-right py-2 px-4">Peso (pts)</th>
                  <th className="text-left py-2 px-4">Criticidade</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[#EEF1F5]">
                {Object.entries(meta.linter.pesos || {}).map(([code, weight]) => (
                  <tr key={code}>
                    <td className="py-2 px-4 font-mono text-xs font-medium text-[#0F172A]">{code}</td>
                    <td className="py-2 px-4 text-right font-mono tabular-nums">{weight}</td>
                    <td className={`py-2 px-4 text-xs font-medium ${hardFails.has(code) ? 'text-[#B91C1C]' : 'text-[#475569]'}`}>
                      {hardFails.has(code) ? 'Falha dura (bloqueante)' : 'Pontuação regular'}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </section>

          <section className="lg:col-span-5 bg-white border border-[#E2E6EC] rounded-lg p-6 space-y-5">
            <div>
              <h2 className="text-base font-semibold text-[#0F172A] mb-3">Parâmetros Globais</h2>
              <dl className="space-y-2.5 text-sm">
                <div className="flex justify-between border-b border-[#EEF1F5] pb-2">
                  <dt className="text-[#475569]">Tamanho mínimo total</dt>
                  <dd className="font-mono tabular-nums font-medium">{meta.linter.tamanho_total_minimo_kb} KB</dd>
                </div>
                <div className="flex justify-between border-b border-[#EEF1F5] pb-2">
                  <dt className="text-[#475569]">Timestamps mínimos</dt>
                  <dd className="font-mono tabular-nums font-medium">{meta.linter.timestamps_minimos}</dd>
                </div>
                <div className="flex justify-between border-b border-[#EEF1F5] pb-2">
                  <dt className="text-[#475569]">Limiar de citação verbatim</dt>
                  <dd className="font-mono tabular-nums font-medium">{((meta.linter.limiar_citacao || 0) * 100).toFixed(0)}%</dd>
                </div>
              </dl>
            </div>

            <div>
              <h3 className="text-sm font-semibold text-[#0F172A] mb-3">
                Pisos de Caracteres por Volume Tríptico
              </h3>
              <div className="space-y-4">
                {Object.entries(meta.linter.secoes || {}).map(([vol, secs]) => (
                  <div key={vol}>
                    <p className="font-mono text-xs font-semibold text-[#1D3557] mb-1.5">{vol}</p>
                    <div className="grid grid-cols-2 gap-x-4 gap-y-1 text-xs font-mono tabular-nums text-[#334155]">
                      {Object.entries(secs).map(([sNum, minChars]) => (
                        <div key={sNum} className="flex justify-between">
                          <span>Seção §{sNum}</span>
                          <span>{fmtInt(minChars)} ch</span>
                        </div>
                      ))}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </section>
        </div>
      )}
    </div>
  );
}
