# -*- coding: utf-8 -*-
"""
Gerador do README de Navegação do Dossiê R185
"""

import os
import sys
import hashlib

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA_DOSSIE = os.path.join(BASE_DIR, 'relatorios', 'R185_historia_cabeluda_gaiofato_conexao_mbl_nova_direita_R_rks4_zRhk')
os.makedirs(PASTA_DOSSIE, exist_ok=True)

vid = 'R_rks4_zRhk'

def get_hash(rel_path):
    p = os.path.join(BASE_DIR, rel_path)
    if os.path.exists(p):
        with open(p, 'rb') as f:
            return hashlib.sha256(f.read()).hexdigest()
    return "N/A"

h_comments = get_hash(f'dados/comments/comments_{vid}.json')
h_forense = get_hash(f'dados/forense/forense_{vid}.json')
h_meta = get_hash(f'dados/meta/meta_{vid}.json')
h_transcript = get_hash(f'dados/transcripts/transcript_{vid}.txt')

readme_content = f"""# 🏛️ DOSSIÊ TRÍPTICO R185 — ÍNDICE DE NAVEGAÇÃO
## Vídeo: "A CONEXÃO BIZARRA DO MBL COM A NOVA DIREITA"
### Canal: História Cabeluda | Apresentador: Gustavo Gaiofato (@gustavogaiofato)
### Identificador: `R_rks4_zRhk` | Publicação: 24/09/2026 | Duração: 62m 29s

---

## 📑 Estrutura do Dossiê Tríptico

Em estrito cumprimento às diretrizes permanentes do **Observatório 2026 (AGENTS.md)**, esta pasta reúne os três volumes analíticos especializados do evento, garantindo profundidade máxima, rigor pericial documental e auditoria comportamental de público:

| Volume | Título & Foco Analítico | Arquivo Local (Link Clicável) |
| :---: | :--- | :--- |
| **Volume 01** | **Relatório Central:** Síntese Executiva, Auditoria de Presença em Estúdio & Dinâmica Cênica (Anti-Alucinação), Contexto Político-Institucional, Tríade do Discurso e Prognóstico nos Três Horizontes (D+7, D+30, Pleito 2026). | [01_RELATORIO_CENTRAL.md](file:///c:/Users/Henrique/Documents/Observatório/relatorios/R185_historia_cabeluda_gaiofato_conexao_mbl_nova_direita_R_rks4_zRhk/01_RELATORIO_CENTRAL.md) |
| **Volume 02** | **Verificação de Falas e Dados:** Cronologia Pericial Completa (62m29s), Transcrições Literais Extensivas (*verbatim*) Bloco a Bloco, Matriz Probatória Admiralty System com Triangulação 3V, Gabarito Penal e O Contraditório dos Citados. | [02_VERIFICACAO_FALAS_E_DADOS.md](file:///c:/Users/Henrique/Documents/Observatório/relatorios/R185_historia_cabeluda_gaiofato_conexao_mbl_nova_direita_R_rks4_zRhk/02_VERIFICACAO_FALAS_E_DADOS.md) |
| **Volume 03** | **Análise de Público e Chat:** Mineração Estruturada de Comentários, Catálogo dos Top Comentários, Protocolo Forense em 7 Camadas (Motor V2: Shannon, Herdan's C, MinHash/LSH, Profiling de Autores, DISARM e Matriz ACH) e Cruzamento com Banco de Perfis. | [03_ANALISE_PUBLICO_E_CHAT.md](file:///c:/Users/Henrique/Documents/Observatório/relatorios/R185_historia_cabeluda_gaiofato_conexao_mbl_nova_direita_R_rks4_zRhk/03_ANALISE_PUBLICO_E_CHAT.md) |

---

## 🔒 Cadeia de Custódia Probatória (Hashes Criptográficos SHA-256)

Todos os artefatos brutos que deram origem a esta perícia estão preservados localmente no repositório, com integridade certificada por hashes SHA-256:

| Artefato Primário de Custódia | Caminho Local no Repositório | Hash SHA-256 |
| :--- | :--- | :--- |
| **Metadados Oficiais da API** | [meta_R_rks4_zRhk.json](file:///c:/Users/Henrique/Documents/Observatório/dados/meta/meta_R_rks4_zRhk.json) | `{h_meta}` |
| **Transcrição Integral Bruta** | [transcript_R_rks4_zRhk.txt](file:///c:/Users/Henrique/Documents/Observatório/dados/transcripts/transcript_R_rks4_zRhk.txt) | `{h_transcript}` |
| **Base Minerada de Comentários** | [comments_R_rks4_zRhk.json](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_R_rks4_zRhk.json) | `{h_comments}` |
| **Relatório Forense de Motor V2** | [forense_R_rks4_zRhk.json](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_R_rks4_zRhk.json) | `{h_forense}` |

---

## 📊 Síntese dos Resultados Técnicos de Inteligência

1. **Autenticidade Documental (Página 26, Tópico 11):** Confirmada pericialmente a existência da petição do advogado do MBL ratificada por Renan Santos em que é declarada formalmente à autoridade policial a identidade de *"The Phallic Man"* como sendo Emanuel, aliado do grupo. Classificação Admiralty: **🟢 A1 (FATO PROVADO NOS AUTOS)**;
2. **Conexão Curtis Yarvin (Mencius Moldbug):** Comprovada documental e fotograficamente a presença do ideólogo neorreacionário no Brasil financiado por estruturas vinculadas ao MBL. Classificação Admiralty: **🟢 A1 (FATO PROVADO)**;
3. **Comportamento da Audiência:** 93,2% do público é orgânico ($H_{char} = 4{,}028$ bits), porém com infiltração de **18 contas monitoradas de alto IMC** oriundas da bolha de atrito Nando Moura vs. MBL, evidenciando o efeito de transversalidade política. Hipótese ACH vencedora: **H2 — Militância Emocional Sem Coordenação Central**.
"""

readme_path = os.path.join(PASTA_DOSSIE, 'README.md')
with open(readme_path, 'w', encoding='utf-8') as f:
    f.write(readme_content.strip() + '\n')

print(f"[+] README gerado com sucesso: {readme_path}")
