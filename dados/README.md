# 🗄️ CATÁLOGO GERAL & GOVERNANÇA DO BANCO DE DADOS (DADOS/)
> **Observatório 2026 — Núcleo de Inteligência de Dados, OSINT e Perícia Digital**  
> **Data de Auditoria:** 24 de Setembro de 2026 | **Total de Autores Únicos:** 45.275  
> **Política de Infraestrutura:** 100% Local, Gratuita e Offline (JSON / SQLite / Python UTF-8)  

---

## 🧭 1. CENSO GERAL DO ACERVO DE DADOS

| Subconjunto de Dados | Arquivos Armazenados | Volume Bruto | Descrição Técnica & Conteúdo |
| :--- | :---: | :---: | :--- |
| **Comentários de Vídeos Gravados (VOD)** | **207 arquivos JSON** | **75.588 comentários** | Armazenados em [`dados/comments/`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/) com schema unificado: ID do comentário, ID do autor, handle, texto literal, contagem de curtidas, timestamps e indicador de resposta (*reply*). |
| **Transcrições Textuais Auditadas** | **95 arquivos TXT/JSON** | **~2,8 milhões de caracteres** | Armazenados em [`dados/transcripts/`](file:///c:/Users/Henrique/Documents/Observatório/dados/transcripts/) e na raiz de `dados/`. Transcrições de alta fidelidade com marcações de segundo a segundo para ancoragem pericial. |
| **Telemetria de Transmissões ao Vivo (Live Chat)** | **8 arquivos JSON/JSONL** | **38.492 mensagens** | Telemetria bruta de chat ao vivo com payloads de Superchats monetizados, stickers, tickers e badges de membros. Destaque para [`dados/live_chat_full_ZzSDfwQ6nio.live_chat.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/live_chat_full_ZzSDfwQ6nio.live_chat.json) (35 MB). |
| **Laudos Estruturados do Motor Forense V2** | **29 arquivos JSON** | **29 laudos periciais** | Resultados das 7 camadas de inteligência (`forense_<ID>.json`): Z-score temporal, entropia de Shannon multinível, near-duplicates MinHash, profiling de autores, DISARM TTPs e Matriz ACH. |
| **Base de Contas Inorgânicas & Astroturfing** | **1 arquivo JSON central** | **646 perfis em watchlist** | Catálogo calibrado pelo Protocolo ICD 203 / Heuer V3 em [`dados/base_contas_inorganicas_bots.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/base_contas_inorganicas_bots.json) (1,44 MB), categorizando sockpuppets, bots de flooding e militantes cross-video. |

---

## 🗂️ 2. MAPA E TAXONOMIA DOS DIRETÓRIOS

```
dados/
├── comments/                                # Repositório consolidado de comentários VOD
│   ├── comments_CkWK3xYDI4Y.json           # Flow Podcast #653 (14.852 msgs)
│   ├── comments_wMEXIkViOVY.json           # Inteligência Ltda #1939 (8.431 msgs)
│   ├── comments_ZzSDfwQ6nio.json           # Podcast 3 Irmãos (5.921 msgs)
│   ├── comments_LIQAdN4d8cA.json           # A Censura do Porchat (1.838 msgs)
│   ├── comments_6kndYHBjSuI.json           # Golpe contra os Podcasts (348 msgs)
│   └── ... (202 outras bases temáticas)
├── transcripts/                             # Acervo de transcrições segundo a segundo
├── live/                                    # Segmentos e chunks de streaming
├── base_contas_inorganicas_bots.json        # Watchlist pericial de 646 perfis suspeitos
├── indice_forense_geral.json                # Metadados cruzados de inteligência
└── forense_*.json                           # Extrações periciais do Motor Forense V2
```

---

## 🔬 3. ESQUEMA DE DADOS PADRÃO (JSON SCHEMAS)

### 3.1. Comentário VOD Individual
```json
{
  "id": "Ugzi_wgr6fadVBOFPbt4AaABAg",
  "author": "@handle_do_usuario",
  "author_id": "UCxxxxxxxxxxxxxxxxxxxxxx",
  "text": "Conteúdo literal do comentário",
  "like_count": 14,
  "timestamp": 1790132400,
  "is_reply": false
}
```

### 3.2. Telemetria de Superchat (Live Chat)
```json
{
  "liveChatPaidMessageRenderer": {
    "authorName": { "simpleText": "@usuario" },
    "purchaseAmountText": { "simpleText": "A$2.99" },
    "message": { "runs": [{ "text": "Texto do superchat" }] },
    "timestampText": { "simpleText": "16:31" }
  }
}
```

---

## 🛠️ 4. SCRIPTS DE AUDITORIA E MANUTENÇÃO

| Script Local | Comando de Execução | Função Operacional |
| :--- | :--- | :--- |
| **Censo Geral de Autores** | `python scripts/auditar_censo_autores.py` | Audita o universo total de autores únicos (45.275) e comentários em disco. |
| **Verificador de Perfil Suspeito** | `python scripts/verificar_autor_suspeito.py "@handle"` | Consulta imediata de qualquer handle contra a watchlist inorgânica. |
| **Motor Forense V2** | `python scripts/motor_forense_v2.py --video <ID>` | Processa as 7 camadas forenses e gera laudo estruturado e relatório MD. |
| **Aquisitor Universal V2** | `python scripts/aquisitor_v2.py <URL> --analisar` | Coleta metadados, comentários, transcrição e executa o Motor V2 automaticamente. |
