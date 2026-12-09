import { useState } from 'react';
import { Play, RotateCcw } from 'lucide-react';
import { fmtDec, fmtInt } from '../utils/format';

interface LineAnalysis {
  index: number;
  text: string;
  chars: number;
  tokens: number;
  hChar: number;
  hWord: number;
  herdansC: number;
  classification: 'reacao_afetiva' | 'sintetico' | 'intermediario' | 'organico';
  evasionHits: Array<{ match: string; termo_base: string; category: string }>;
  narrativeHits: Array<{ id: string; tema: string; veredito: string; gatilho: string }>;
}

interface AnalysisResponse {
  global: {
    linesAnalyzed: number;
    totalLinesInput: number;
    totalChars: number;
    totalTokens: number;
    uniqueTokens: number;
    globalHChar: number;
    globalHWord: number;
    globalHerdansC: number;
    avgHChar: number;
    avgHWord: number;
    avgHerdans: number;
    sha256: string;
  };
  counts: {
    organico: number;
    intermediario: number;
    sintetico: number;
    reacao_afetiva: number;
    evasionTotal: number;
    narrativeTotal: number;
    nearDuplicatePairs: number;
  };
  nearDuplicates: Array<{ i: number; j: number; jaccard: number; sampleA: string; sampleB: string }>;
  lines: LineAnalysis[];
}

const SAMPLE_BATCH = `Flávio Bolsonaro 2026 mito brasil acima de tudo
Flávio Bolsonaro 2026 mito brasil acima de tudo!
A análise jurídica sobre o inquérito das milícias digitais (INQ 4874) precisa considerar a competência constitucional do plenário.
Esse p4rtid0 cheio de hip0cr1sias só faz m3rda e c0ação nos bastidores
kkkkkkkkk 👏👏👏
❤️❤️❤️
A cassação do Arthur na ALESP foi 73x0, não foi só perseguição como dizem.
AAAAaaaaAAAA
O relato da Glenda Varotto foi apenas 1 hora de conversa inventada sem gravação!`;

const CLASS_META: Record<LineAnalysis['classification'], { label: string; color: string }> = {
  organico: { label: 'Orgânico (H > 3,2)', color: 'text-[#15803D]' },
  intermediario: { label: 'Intermediário (2,2–3,2)', color: 'text-[#B45309]' },
  sintetico: { label: 'Sintético / Baixa entropia (< 2,2)', color: 'text-[#B91C1C]' },
  reacao_afetiva: { label: 'Reação afetiva pura (Regra R4)', color: 'text-[#475569]' },
};

export function AnalyzerView() {
  const [text, setText] = useState(SAMPLE_BATCH);
  const [result, setResult] = useState<AnalysisResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const runAnalysis = async () => {
    if (!text.trim()) {
      setError('Cole ao menos uma linha de comentário para executar o protocolo.');
      return;
    }
    setLoading(true);
    setError(null);
    try {
      const r = await fetch('/api/analyze-text', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text }),
      });
      const json = await r.json();
      if (!r.ok) throw new Error(json.error || `HTTP ${r.status}`);
      setResult(json);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Erro ao executar análise forense');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="pb-5 border-b border-[#E2E6EC]">
        <h1 className="text-2xl font-bold tracking-tight text-[#0F172A]">
          Analisador Forense Interativo
        </h1>
        <p className="text-sm text-[#475569] mt-1">
          Aplica em tempo real as métricas do Motor V2 em Node.js: Entropia de Shannon multinível, Herdan&apos;s C, filtro R4 de reação afetiva, Jaccard ≥ 0,75 entre linhas, dicionário de evasão lexical (34 regexes) e gatilhos do banco de fatos e autos.
        </p>
      </div>

      <section className="bg-white border border-[#E2E6EC] rounded-lg p-6 space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <label htmlFor="forensic-input" className="text-sm font-semibold text-[#0F172A]">
            Lote de comentários (uma mensagem por linha, até 500 linhas)
          </label>
          <button
            type="button"
            onClick={() => {
              setText(SAMPLE_BATCH);
              setResult(null);
              setError(null);
            }}
            className="text-xs text-[#1D3557] hover:underline cursor-pointer"
          >
            Carregar amostra demonstrativa
          </button>
        </div>

        <textarea
          id="forensic-input"
          rows={8}
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Cole comentários do YouTube ou chat ao vivo, um por linha..."
          className="w-full p-3.5 text-sm font-mono bg-[#F8FAFC] border border-[#CBD5E1] rounded-md text-[#0F172A] focus:outline-none focus:border-[#1D3557] focus:bg-white leading-relaxed"
        />

        {error && <p className="text-xs font-medium text-[#B91C1C]">{error}</p>}

        <div className="flex flex-wrap items-center justify-between gap-3">
          <span className="text-xs font-mono tabular-nums text-[#64748B]">
            {fmtInt(text.split(/\r?\n/).filter((l) => l.trim()).length)} linhas · {fmtInt(text.length)} caracteres
          </span>
          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={() => {
                setText('');
                setResult(null);
                setError(null);
              }}
              className="inline-flex items-center gap-1.5 px-3.5 py-2 text-xs font-medium text-[#334155] border border-[#CBD5E1] bg-white rounded-md hover:bg-[#F8FAFC] cursor-pointer"
            >
              <RotateCcw className="w-3.5 h-3.5" />
              Limpar
            </button>
            <button
              type="button"
              onClick={runAnalysis}
              disabled={loading}
              className="inline-flex items-center gap-1.5 px-4 py-2 text-xs font-medium text-white bg-[#1D3557] rounded-md hover:bg-[#162944] disabled:opacity-50 cursor-pointer"
            >
              <Play className="w-3.5 h-3.5" />
              {loading ? 'Analisando...' : 'Executar protocolo'}
            </button>
          </div>
        </div>
      </section>

      {result && (
        <div className="space-y-6">
          {/* KPI strip */}
          <div className="grid grid-cols-2 lg:grid-cols-5 bg-white border border-[#E2E6EC] rounded-lg divide-y lg:divide-y-0 lg:divide-x divide-[#E2E6EC]">
            <div className="p-4">
              <p className="text-xs text-[#64748B]">H char médio</p>
              <p className="text-2xl font-semibold font-mono tabular-nums text-[#0F172A] mt-1">
                {fmtDec(result.global.avgHChar, 3)}
              </p>
            </div>
            <div className="p-4">
              <p className="text-xs text-[#64748B]">H palavra médio</p>
              <p className="text-2xl font-semibold font-mono tabular-nums text-[#0F172A] mt-1">
                {fmtDec(result.global.avgHWord, 3)}
              </p>
            </div>
            <div className="p-4">
              <p className="text-xs text-[#64748B]">Herdan&apos;s C global</p>
              <p className="text-2xl font-semibold font-mono tabular-nums text-[#0F172A] mt-1">
                {fmtDec(result.global.globalHerdansC, 3)}
              </p>
            </div>
            <div className="p-4">
              <p className="text-xs text-[#64748B]">Pares Jaccard ≥ 0,75</p>
              <p className="text-2xl font-semibold font-mono tabular-nums text-[#B45309] mt-1">
                {fmtInt(result.counts.nearDuplicatePairs)}
              </p>
            </div>
            <div className="p-4">
              <p className="text-xs text-[#64748B]">Evasões / Gatilhos</p>
              <p className="text-2xl font-semibold font-mono tabular-nums text-[#B91C1C] mt-1">
                {fmtInt(result.counts.evasionTotal)} / {fmtInt(result.counts.narrativeTotal)}
              </p>
            </div>
          </div>

          <p className="text-xs font-mono text-[#64748B] break-all">
            SHA-256 do lote: {result.global.sha256} · Orgânicos: {result.counts.organico} · Intermediários: {result.counts.intermediario} · Sintéticos: {result.counts.sintetico} · Reação afetiva (R4): {result.counts.reacao_afetiva}
          </p>

          {/* Near duplicates */}
          {result.nearDuplicates.length > 0 && (
            <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
              <div className="px-6 py-4 border-b border-[#E2E6EC]">
                <h2 className="text-base font-semibold text-[#0F172A]">
                  Pares Near-Duplicate Detectados (Jaccard ≥ 0,75)
                </h2>
              </div>
              <div className="divide-y divide-[#EEF1F5]">
                {result.nearDuplicates.map((p, idx) => (
                  <div key={idx} className="px-6 py-3 text-xs space-y-1">
                    <p className="font-mono text-[#B91C1C] font-semibold">
                      Linhas #{p.i} ↔ #{p.j} · Jaccard = {fmtDec(p.jaccard, 3)}
                    </p>
                    <p className="text-[#334155]">A: {p.sampleA}</p>
                    <p className="text-[#64748B]">B: {p.sampleB}</p>
                  </div>
                ))}
              </div>
            </section>
          )}

          {/* Per-line table */}
          <section className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
            <div className="px-6 py-4 border-b border-[#E2E6EC]">
              <h2 className="text-base font-semibold text-[#0F172A]">Detalhamento por Mensagem</h2>
            </div>
            <div className="overflow-x-auto">
              <table className="w-full text-sm border-collapse">
                <thead>
                  <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                    <th className="text-right py-2.5 px-3 w-10">#</th>
                    <th className="text-left py-2.5 px-4">Mensagem</th>
                    <th className="text-right py-2.5 px-3">H char</th>
                    <th className="text-right py-2.5 px-3">H pal.</th>
                    <th className="text-right py-2.5 px-3">C</th>
                    <th className="text-left py-2.5 px-4">Classificação</th>
                    <th className="text-left py-2.5 px-4">Alertas (Evasão / Autos)</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[#EEF1F5]">
                  {result.lines.map((line) => {
                    const meta = CLASS_META[line.classification];
                    return (
                      <tr key={line.index}>
                        <td className="py-3 px-3 text-right font-mono text-xs text-[#64748B] tabular-nums">
                          {line.index}
                        </td>
                        <td className="py-3 px-4 text-[#0F172A] max-w-md break-words">{line.text}</td>
                        <td className="py-3 px-3 text-right font-mono text-xs tabular-nums">{fmtDec(line.hChar, 3)}</td>
                        <td className="py-3 px-3 text-right font-mono text-xs tabular-nums">{fmtDec(line.hWord, 3)}</td>
                        <td className="py-3 px-3 text-right font-mono text-xs tabular-nums">{fmtDec(line.herdansC, 3)}</td>
                        <td className={`py-3 px-4 text-xs font-medium whitespace-nowrap ${meta.color}`}>
                          {meta.label}
                        </td>
                        <td className="py-3 px-4 text-xs space-y-1">
                          {line.evasionHits.length === 0 && line.narrativeHits.length === 0 && (
                            <span className="text-[#94A3B8]">—</span>
                          )}
                          {line.evasionHits.map((e, i) => (
                            <p key={i} className="text-[#B45309]">
                              Leet: <span className="font-mono">{e.match}</span> → {e.termo_base}
                            </p>
                          ))}
                          {line.narrativeHits.map((n, i) => (
                            <p key={i} className="text-[#B91C1C]">
                              {n.id}: {n.veredito} (<span className="font-mono">{n.gatilho}</span>)
                            </p>
                          ))}
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          </section>
        </div>
      )}
    </div>
  );
}
