import { useEffect, useState } from 'react';
import { ChevronDown, ChevronUp } from 'lucide-react';
import type { EvasionDict, FactNarrative } from '../types';
import { verdictTextColor } from '../utils/format';

interface FatosPayload {
  fatos: {
    _metadados: { titulo?: string; versao?: string; ultima_atualizacao?: string; total_narrativas_indexadas?: number };
    narrativas: FactNarrative[];
  };
  evasion: EvasionDict;
}

const CAT_LABELS: Record<string, string> = {
  extremismo_e_ideologia: 'Extremismo e Ideologia',
  crimes_e_violencia: 'Crimes e Violência',
  ofensas_e_palavroes_camuflados: 'Ofensas Camufladas',
  pejorativos_politicos_e_partidarios: 'Pejorativos Políticos e Partidários',
};

export function FatosView() {
  const [data, setData] = useState<FatosPayload | null>(null);
  const [loading, setLoading] = useState(true);
  const [expanded, setExpanded] = useState<string | null>('NAR-001-GLENDA-VAROTTO');
  const [subTab, setSubTab] = useState<'narrativas' | 'evasao'>('narrativas');

  useEffect(() => {
    fetch('/api/fatos')
      .then((r) => r.json())
      .then((json: FatosPayload) => {
        setData(json);
        if (json.fatos?.narrativas?.[0]?.id) setExpanded(json.fatos.narrativas[0].id);
      })
      .finally(() => setLoading(false));
  }, []);

  if (loading || !data) {
    return (
      <div className="space-y-4 animate-pulse">
        <div className="h-8 w-64 bg-slate-200 rounded" />
        <div className="h-44 bg-white border border-[#E2E6EC] rounded-lg" />
        <div className="h-44 bg-white border border-[#E2E6EC] rounded-lg" />
      </div>
    );
  }

  const narrativas = data.fatos.narrativas || [];
  const categories = Object.entries(data.evasion.categorias || {});

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-4 pb-5 border-b border-[#E2E6EC]">
        <div>
          <h1 className="text-2xl font-bold tracking-tight text-[#0F172A]">
            Banco de Fatos, Autos e Evasão Lexical
          </h1>
          <p className="text-sm text-[#475569] mt-1">
            Triangulação probatória em 3 vértices (<span className="font-mono text-xs">banco_fatos_e_autos.json</span>) e dicionário forense de leet-speak ({data.evasion.total_padroes} padrões).
          </p>
        </div>

        <div className="inline-flex p-1 bg-[#E8ECF2] rounded-md gap-1 self-start sm:self-auto">
          <button
            type="button"
            onClick={() => setSubTab('narrativas')}
            className={`px-3 py-1.5 text-xs font-medium rounded whitespace-nowrap cursor-pointer ${
              subTab === 'narrativas' ? 'bg-white text-[#0F172A] shadow-xs' : 'text-[#475569]'
            }`}
          >
            Narrativas Verificadas ({narrativas.length})
          </button>
          <button
            type="button"
            onClick={() => setSubTab('evasao')}
            className={`px-3 py-1.5 text-xs font-medium rounded whitespace-nowrap cursor-pointer ${
              subTab === 'evasao' ? 'bg-white text-[#0F172A] shadow-xs' : 'text-[#475569]'
            }`}
          >
            Dicionário Leet-Speak ({data.evasion.total_padroes})
          </button>
        </div>
      </div>

      {subTab === 'narrativas' ? (
        <div className="space-y-4">
          {narrativas.map((nar) => {
            const isOpen = expanded === nar.id;
            return (
              <article key={nar.id} className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
                <button
                  type="button"
                  onClick={() => setExpanded(isOpen ? null : nar.id)}
                  className="w-full px-6 py-5 text-left flex items-start justify-between gap-4 hover:bg-[#F8FAFC] transition-colors cursor-pointer"
                >
                  <div className="space-y-1.5">
                    <div className="flex flex-wrap items-center gap-x-2 text-xs text-[#64748B]">
                      <span className="font-mono text-[#334155]">{nar.id}</span>
                      <span aria-hidden="true">·</span>
                      <span className={`font-semibold ${verdictTextColor(nar.veredito_pericial)}`}>
                        {nar.veredito_pericial}
                      </span>
                      <span aria-hidden="true">·</span>
                      <span>{nar.classificacao_ach}</span>
                    </div>
                    <h2 className="text-lg font-semibold text-[#0F172A]">{nar.tema}</h2>
                    <p className="text-sm text-[#475569] leading-relaxed">{nar.alegacao_militancia}</p>
                  </div>
                  <span className="text-[#64748B] mt-1 shrink-0">
                    {isOpen ? <ChevronUp className="w-5 h-5" /> : <ChevronDown className="w-5 h-5" />}
                  </span>
                </button>

                {isOpen && (
                  <div className="px-6 pb-6 pt-4 border-t border-[#EEF1F5] space-y-5">
                    <div>
                      <p className="text-xs font-semibold text-[#475569] mb-1">Autos processuais e registros</p>
                      <p className="text-sm font-mono text-[#0F172A]">{nar.autos_processuais}</p>
                    </div>

                    <div className="grid grid-cols-1 md:grid-cols-3 gap-6 pt-2 border-t border-[#EEF1F5]">
                      <div>
                        <p className="text-xs font-semibold text-[#0F172A] mb-1">01. Vértice Testemunhal</p>
                        <p className="text-sm text-[#334155] leading-relaxed">
                          {nar.triangulacao_3v.vertice_1_testemunhal}
                        </p>
                      </div>
                      <div>
                        <p className="text-xs font-semibold text-[#0F172A] mb-1">02. Vértice Documental</p>
                        <p className="text-sm text-[#334155] leading-relaxed">
                          {nar.triangulacao_3v.vertice_2_documental}
                        </p>
                      </div>
                      <div>
                        <p className="text-xs font-semibold text-[#0F172A] mb-1">03. Contexto Histórico</p>
                        <p className="text-sm text-[#334155] leading-relaxed">
                          {nar.triangulacao_3v.vertice_3_contextual}
                        </p>
                      </div>
                    </div>

                    <div className="pt-3 border-t border-[#EEF1F5]">
                      <p className="text-xs font-semibold text-[#0F172A] mb-2">Provas materiais custodiadas</p>
                      <ul className="list-disc pl-5 space-y-1.5 text-sm text-[#334155]">
                        {nar.provas_materiais.map((pm, idx) => (
                          <li key={idx}>{pm}</li>
                        ))}
                      </ul>
                    </div>

                    <div className="bg-[#F8FAFC] border border-[#E2E6EC] rounded-md p-4">
                      <p className="text-xs font-semibold text-[#0F172A] mb-1">Síntese do Contraditório</p>
                      <p className="text-sm text-[#1E293B] leading-relaxed">{nar.sintese_contraditorio}</p>
                    </div>

                    <div className="text-xs text-[#64748B]">
                      <span className="font-semibold text-[#334155]">Gatilhos léxicos monitorados: </span>
                      <span className="font-mono">{nar.gatilhos_lexicos.join(' · ')}</span>
                    </div>
                  </div>
                )}
              </article>
            );
          })}
        </div>
      ) : (
        <div className="space-y-6">
          <section className="bg-white border border-[#E2E6EC] rounded-lg p-6">
            <h2 className="text-base font-semibold text-[#0F172A] mb-2">Regras de Ofuscação Mapeadas</h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6 text-sm text-[#334155]">
              <div>
                <p className="text-xs font-semibold text-[#475569] mb-1">Substituição Leet</p>
                <p className="font-mono text-xs text-[#0F172A]">
                  {Object.entries(data.evasion.regras_ofuscacao.substituicao_leet)
                    .map(([k, v]) => `${k}→${v.join('/')}`)
                    .join(' · ')}
                </p>
              </div>
              <div>
                <p className="text-xs font-semibold text-[#475569] mb-1">Espaçamento intercalado</p>
                <p className="text-xs">{data.evasion.regras_ofuscacao.espacamento_intercalado}</p>
              </div>
              <div>
                <p className="text-xs font-semibold text-[#475569] mb-1">Pontuação evasiva</p>
                <p className="text-xs">{data.evasion.regras_ofuscacao.pontuacao_evasiva}</p>
              </div>
            </div>
          </section>

          {categories.map(([key, cat]) => (
            <section key={key} className="bg-white border border-[#E2E6EC] rounded-lg overflow-hidden">
              <div className="px-6 py-4 border-b border-[#E2E6EC]">
                <h3 className="text-base font-semibold text-[#0F172A]">{CAT_LABELS[key] || key}</h3>
                <p className="text-xs text-[#64748B] mt-0.5">{cat.descricao}</p>
              </div>
              <div className="overflow-x-auto">
                <table className="w-full text-sm border-collapse">
                  <thead>
                    <tr className="bg-[#F8FAFC] border-b border-[#E2E6EC] text-xs font-medium text-[#475569]">
                      <th className="text-left py-2 px-4">Termo base</th>
                      <th className="text-left py-2 px-4">Regex forense</th>
                      <th className="text-left py-2 px-4">Exemplos reais coletados</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-[#EEF1F5]">
                    {cat.termos.map((t, idx) => (
                      <tr key={idx}>
                        <td className="py-2.5 px-4 font-medium text-[#0F172A]">{t.termo_base}</td>
                        <td className="py-2.5 px-4 font-mono text-xs text-[#1D3557]">{t.regex}</td>
                        <td className="py-2.5 px-4 font-mono text-xs text-[#475569]">{t.exemplo_real}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </section>
          ))}
        </div>
      )}
    </div>
  );
}
