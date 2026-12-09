import sys
import os
import time
import csv
import subprocess
import atexit
from datetime import datetime
from collections import Counter

# Garantir UTF-8 no Windows
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

try:
    import pytchat
except ImportError:
    print("[!] pytchat não instalado.")
    sys.exit(1)

try:
    from faster_whisper import WhisperModel
    whisper_model = WhisperModel("tiny", device="cpu", compute_type="int8")
except Exception as e:
    print(f"[!] Erro ao carregar faster_whisper: {e}")
    whisper_model = None

FFMPEG_PATH = r"C:\Users\Henrique\Documents\cortes\tools\ffmpeg\ffmpeg-8.1.1-essentials_build\bin"
os.environ["PATH"] = FFMPEG_PATH + os.pathsep + os.environ.get("PATH", "")

def extrair_video_id(url_ou_id):
    if "youtu.be/" in url_ou_id:
        return url_ou_id.split("youtu.be/")[1].split("?")[0]
    elif "watch?v=" in url_ou_id:
        return url_ou_id.split("watch?v=")[1].split("&")[0]
    return url_ou_id

VIDEO_ID = "HUdHilEgtec"
if len(sys.argv) > 1 and sys.argv[1].strip():
    VIDEO_ID = extrair_video_id(sys.argv[1].strip())

VIDEO_URL = f"https://www.youtube.com/watch?v={VIDEO_ID}"

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS_DIR = os.path.join(BASE_DIR, "dados")
RELATORIOS_DIR = os.path.join(BASE_DIR, "relatorios")

LOCK_FILE = os.path.join(DADOS_DIR, f"monitor_{VIDEO_ID}.lock")
CHAT_CSV = os.path.join(DADOS_DIR, f"live_chat_tamir_{VIDEO_ID}.csv")
TRANSCRIPT_CSV = os.path.join(DADOS_DIR, f"live_transcript_tamir_{VIDEO_ID}.csv")
MD_FILE = os.path.join(RELATORIOS_DIR, "07_analise_live_tamir_missao_tse_HUdHilEgtec.md" if VIDEO_ID == "HUdHilEgtec" else f"13_analise_live_tamir_zap_vorcaro_nikolas_{VIDEO_ID}.md")
MD_TMP = MD_FILE + ".tmp"
SEGMENTS_DIR = os.path.join(DADOS_DIR, f"segments_{VIDEO_ID}")
MASTER_AUDIO = os.path.join(DADOS_DIR, f"live_audio_{VIDEO_ID}.m4a")
FULL_TRANSCRIPT_TXT = os.path.join(DADOS_DIR, f"transcript_{VIDEO_ID}.txt")

os.makedirs(DADOS_DIR, exist_ok=True)
os.makedirs(RELATORIOS_DIR, exist_ok=True)
os.makedirs(SEGMENTS_DIR, exist_ok=True)

ffmpeg_process = None

def acquire_lock():
    current_pid = os.getpid()
    if os.path.exists(LOCK_FILE):
        try:
            with open(LOCK_FILE, "r") as f:
                old_pid = int(f.read().strip())
            import psutil
            if psutil.pid_exists(old_pid) and old_pid != current_pid:
                print(f"[!] Instância com PID {old_pid} já está rodando. Encerrando duplicata.")
                sys.exit(0)
        except Exception:
            pass
    with open(LOCK_FILE, "w") as f:
        f.write(str(current_pid))

def release_lock():
    global ffmpeg_process
    if ffmpeg_process:
        try:
            ffmpeg_process.terminate()
            ffmpeg_process.wait(timeout=3)
        except Exception:
            try:
                ffmpeg_process.kill()
            except Exception:
                pass
    try:
        if os.path.exists(LOCK_FILE):
            os.remove(LOCK_FILE)
    except Exception:
        pass

atexit.register(release_lock)

def salvar_fala_no_csv(timestamp, speaker, text):
    file_exists = os.path.exists(TRANSCRIPT_CSV) and os.path.getsize(TRANSCRIPT_CSV) > 0
    with open(TRANSCRIPT_CSV, "a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["datetime", "speaker", "spoken_text"])
        writer.writerow([timestamp, speaker, text])

def append_full_transcript(timestamp, speaker, text):
    with open(FULL_TRANSCRIPT_TXT, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] ({speaker}): {text}\n\n")

INITIAL_PROMPT = (
    "Observatório do Cenário Político Brasileiro 2026. "
    "Nikolas Ferreira, Daniel Vorcaro, Banco Master, Alexandre de Moraes, "
    "Dias Toffoli, TSE, STF, Congresso Nacional, Thiago Rodrigues de Faria, "
    "ativo minerário, jatinho, voos de 2022, prestação de contas, PL, Centrão, PT, Lula, Renan Santos."
)

def obter_stream_audio_url(url):
    import yt_dlp
    ydl_opts = {
        'quiet': True,
        'skip_download': True,
        'ffmpeg_location': FFMPEG_PATH
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(url, download=False)
            for f in info.get('formats', []):
                if f.get('vcodec') == 'none' and f.get('url'):
                    return f.get('url')
        except Exception as e:
            print(f"[!] Erro ao extrair stream URL: {e}")
    return None

def iniciar_gravador_continuo(stream_url):
    global ffmpeg_process
    seg_pattern = os.path.join(SEGMENTS_DIR, "chunk_%04d.wav")
    cmd = [
        "ffmpeg",
        "-y",
        "-i", stream_url,
        "-map", "0:a",
        "-c:a", "aac",
        "-b:a", "128k",
        MASTER_AUDIO,
        "-map", "0:a",
        "-f", "segment",
        "-segment_time", "20",
        "-reset_timestamps", "1",
        "-c:a", "pcm_s16le",
        "-ar", "16000",
        "-ac", "1",
        seg_pattern
    ]
    try:
        ffmpeg_process = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return ffmpeg_process
    except Exception as e:
        print(f"[!] Falha ao iniciar gravador contínuo: {e}")
        return None

def transcrever_arquivo_wav(caminho_wav):
    if not whisper_model or not os.path.exists(caminho_wav):
        return ""
    try:
        if os.path.getsize(caminho_wav) < 10000:
            return ""
        segments, _ = whisper_model.transcribe(
            caminho_wav,
            language="pt",
            initial_prompt=INITIAL_PROMPT,
            vad_filter=True
        )
        text = " ".join([s.text for s in segments]).strip()
        return text
    except Exception as e:
        print(f"[!] Erro ao transcrever {caminho_wav}: {e}")
        return ""

def extrair_debates_chat(mensagens):
    debates_reinaldo = []
    debates_moraes = []
    debates_senado = []
    debates_missao = []
    debates_gerais = []

    for m in mensagens:
        msg_lower = m['msg'].lower()
        if "@" in m['msg'] and ("reinaldo" in msg_lower or "tio rei" in msg_lower or "cínico" in msg_lower or "vazajato" in msg_lower or "defesa" in msg_lower):
            debates_reinaldo.append(m)
        elif "@" in m['msg'] and ("morais" in msg_lower or "moraes" in msg_lower or "vorcaro" in msg_lower or "master" in msg_lower or "esposa" in msg_lower or "ciro" in msg_lower or "gonet" in msg_lower):
            debates_moraes.append(m)
        elif "@" in m['msg'] and ("alcolumbre" in msg_lower or "toffoli" in msg_lower or "supremo" in msg_lower or "impeachment" in msg_lower or "cai" in msg_lower):
            debates_senado.append(m)
        elif "@" in m['msg'] and ("renan" in msg_lower or "missão" in msg_lower or "14" in msg_lower or "motoboy" in msg_lower or "trabalhadora" in msg_lower):
            debates_missao.append(m)
        elif "@" in m['msg']:
            debates_gerais.append(m)

    bloco = ""
    if debates_reinaldo:
        bloco += "#### 🔹 Debate 1: Reação ao Comentário de Reinaldo Azevedo & Devido Processo Legal vs 'Lava Jato 2.0'\n"
        for d in debates_reinaldo[-4:]:
            bloco += f"* **[{d['time']}]** `{d['author']}`: *\"{d['msg']}\"*\n"
        bloco += "\n"

    if debates_moraes:
        bloco += "#### 🔹 Debate 2: Investigação Banco Master, Daniel Vorcaro, Ciro Nogueira e Paulo Gonet\n"
        for d in debates_moraes[-4:]:
            bloco += f"* **[{d['time']}]** `{d['author']}`: *\"{d['msg']}\"*\n"
        bloco += "\n"

    if debates_senado:
        bloco += "#### 🔹 Debate 3: Viabilidade de Impeachment no Senado (Alcolumbre) e Queda de Ministros\n"
        for d in debates_senado[-4:]:
            bloco += f"* **[{d['time']}]** `{d['author']}`: *\"{d['msg']}\"*\n"
        bloco += "\n"

    if debates_missao:
        bloco += "#### 🔹 Debate 4: Decisão de Toffoli, Partido Missão / Renan Santos e Eleições 2026\n"
        for d in debates_missao[-4:]:
            bloco += f"* **[{d['time']}]** `{d['author']}`: *\"{d['msg']}\"*\n"
        bloco += "\n"

    if not bloco and debates_gerais:
        bloco += "#### 🔹 Interações Diretas Recentes entre Espectadores\n"
        for d in debates_gerais[-5:]:
            bloco += f"* **[{d['time']}]** `{d['author']}`: *\"{d['msg']}\"*\n"
        bloco += "\n"

    return bloco if bloco else "*Detectando novas interações e respostas diretas entre os usuários do chat...*\n"

def atualizar_relatorio_e_json(total_msgs, ultimas_msgs, top_autores, termos_frequentes, historico_falas):
    timestamp_atual = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    
    # Montar relatório Markdown
    linhas_recentes = ""
    for m in ultimas_msgs[-12:]:
        linhas_recentes += f"* **[{m['time']}]** `{m['author']}`: {m['msg']}\n"
    
    top_termos_str = ", ".join([f"`{t[0]}` ({t[1]}x)" for t in termos_frequentes[:8]])
    top_autores_str = ", ".join([f"@{a[0]} ({a[1]})" for a in top_autores[:5]])

    bloco_falas_md = ""
    if historico_falas:
        bloco_falas_md = "### 🎙️ Histórico Recente de Falas do Apresentador (Capturadas e Transcritas ao Vivo):\n"
        for f in historico_falas[-5:]:
            bloco_falas_md += f"* **[{f['time']}]** *(Tamir Felipe)*: *\"{f['text']}\"*\n"
    else:
        bloco_falas_md = "*Capturando e transcrevendo os primeiros trechos de áudio...*\n"

    bloco_debates = extrair_debates_chat(ultimas_msgs)

    conteudo_md = f"""# 📊 Relatório 07: Live Tamir Felipe — Denúncia do MBL no TSE, Censura a Renan e Tensões no STF

* **Transmissão:** [FÃ DO MISSÃO ME DENUNCIOU NO TSE / CENSURA AO RENAN? / XANDÃO COM B.O (youtube.com/watch?v={VIDEO_ID})](https://www.youtube.com/watch?v={VIDEO_ID})
* **Canal:** *Tamir Felipe* (Transmissão ao Vivo)
* **Status da Coleta:** 🟢 **MONITORAMENTO MULTIMODAL ATIVO (ÁUDIO AO VIVO + CHAT + DEBATES)**
* **Última Atualização:** {timestamp_atual}
* **Total de Mensagens Capturadas no Chat:** **{total_msgs:,}**
* **Blocos de Áudio Transcritos:** **{len(historico_falas)}**

---

## ⏱️ 1. Linha do Tempo & Eixos Temáticos da Transmissão

| Horário Estimado | Eixo Temático Central | Fato Chave / Matéria em Debate |
| :--- | :--- | :--- |
| **17:00 – 17:25** | **Eixo TSE & Partido Missão** | Denúncia protocolada contra o canal no TSE por análise das pesquisas eleitorais BTG Nexus. |
| **17:25 – 17:50** | **Eixo Renan Santos & Toffoli** | Reconsideração monocrática de Toffoli liberando parte dos atos de campanha; matéria da Folha sobre os 16 perfis não declarados. |
| **17:50 – 18:15** | **Eixo STF, Banco Master, Vorcaro & Fábio Faria** | Contrato de R$ 3 milhões/mês de escritório familiar, intermediação política, menções a Ciro Nogueira e Paulo Gonet. |
| **18:15 – Atual** | **Eixo Batalha da Comunicação & Senado** | React a Reinaldo Azevedo sobre 'Lava Jato 2.0', atuação de Alcolumbre e risco institucional. |

---

## 🎙️ 2. Transcrição de Áudio (Whisper AI) & Termômetro do Chat

{bloco_falas_md}

* **Principais Termos Mencionados no Chat:** {top_termos_str if top_termos_str else "Nenhum termo relevante ainda."}
* **Espectadores Mais Ativos:** {top_autores_str if top_autores_str else "Nenhum autor frequente."}

### 💬 Mensagens Recentes do Chat:
{linhas_recentes if linhas_recentes else "*Aguardando novas mensagens...*"}

---

## 🗣️ 3. Debates & Discussões em Destaque entre Espectadores do Chat

{bloco_debates}

---

## 🏛️ 4. Matriz de Impacto Político-Eleitoral para 2026

* **Impacto em Lula & Base Governista:** A blindagem do STF e a postura do Senado (Davi Alcolumbre) buscam evitar crises antes das eleições de 2026, mas ampliam o desgaste em pautas de transparência e reforma política.
* **Impacto em Flávio Bolsonaro & Oposição:** A oposição capitaliza os vazamentos do Banco Master e contratos privados para pressionar por pautas de anistia e enfraquecimento das investigações judiciais.
* **Impacto em Renan Santos & Partido Missão:** A decisão de Toffoli de modular a suspensão garante sobrevida à campanha digital, gerando capital político através do discurso de "perseguição do establishment".
* **Impacto na Terceira Via (Caiado e Cury):** Consolida o espaço para discursos de pacificação institucional, governança e foco na segurança pública e saúde mental, sem envolvimento nos conflitos diretos de Brasília.

---

## ⚖️ 5. Fact-Checking Jurídico-Eleitoral & Origem das Alegações

| Origem / Fato Gerador (Fala ou Comentário) | Alegação / Tese Levantada | Avaliação Técnica & Fundamentação Jurídica |
| :--- | :--- | :--- |
| **Notícia Urgente / Fala de Tamir na Live:**<br>*"O Ministro Dias Toffoli liberou parte da campanha de Renan Santos que havia suspendido."* | A reconsideração monocrática de liminar permite ao candidato retomar atos públicos de campanha antes do plenário. | ✅ **Procedente / Art. 16-A da Lei 9.504/97.**<br>O relator pode modular ou reconsiderar decisão cautelar para assegurar a igualdade na disputa e a realização de atos de propaganda política enquanto o registro definitivo é apreciado pelo Plenário do TSE. |
| **Relato de Tamir Felipe na Live:**<br>*"Fã do Missão protocolou denúncia no TSE contra o canal por causa do vídeo sobre a pesquisa BTG Nexus."* | Um cidadão ou partido pode censurar ou punir um canal de YouTube por opinar sobre pesquisas de intenção de voto. | ❌ **Improcedente / Liberdade de Expressão.**<br>O **Art. 220 da CF/88** e a **Resolução TSE nº 23.600** asseguram expressamente o direito de análise crítica e divulgação jornalística de pesquisas eleitorais previamente registradas. Sanções só se aplicam à divulgação de enquetes fraudulentas com falsa roupagem científica. |
| **Debate no Chat / Comentário de @pc12gauge:**<br>*"129 milhões por tráfico de influência via desculpa de que é escritório da esposa? Tráfico de influência é crime formal."* | Contratos privados de consultoria de parentes de ministros com empresas investigadas configuram crime automático de tráfico de influência. | ⚠️ **Depende de Elemento Subjetivo / Art. 332 do CP.**<br>O crime de tráfico de influência exige a comprovação de que o agente solicitou ou obteve vantagem a pretexto de influenciar ato praticado por funcionário público no exercício da função. No plano ético-disciplinar, impõe o dever de suspeição/impedimento do magistrado (Art. 144 do CPC e LOMAN). |
| **Comentário no Chat / Fala de @marcel9859:**<br>*"Já saiu matéria dizendo que o Alcolumbre não tem intenção de levar o impeachment de ministro pra frente."* | O Presidente do Senado pode arquivar ou travar monocraticamente pedidos de impeachment de ministros do STF. | ✅ **Competência Regimental Exclusiva.**<br>Pelo **Art. 52, II da CF/88** e pela Lei nº 1.079/50, o Presidente do Senado detém o juízo discricionário de admissibilidade preliminar para pautar ou arquivar representações contra ministros do Supremo Tribunal Federal. |
| **Comentário no Chat / Fala de @macielx531:**<br>*"Bem provável que coloquem sigilo de julgamento."* | O TSE e o STF podem decretar sigilo em ações de impugnação de registro de candidatura presidencial. | ❌ **Incompatível com o Princípio da Publicidade.**<br>Pelo **Art. 93, IX da CF/88** e pelas normas do Direito Eleitoral, julgamentos de registro de candidatura e inelegibilidade são estritamente públicos, ressalvadas apenas provas específicas que envolvam sigilo bancário/fiscal individual. |

---

## 📁 Arquivos Vinculados no Banco de Dados
* 📄 **Transcrição Contínua de Áudio (CSV):** [live_transcript_tamir_{VIDEO_ID}.csv](../dados/live_transcript_tamir_{VIDEO_ID}.csv)
* 💬 **Mensagens do Chat ao Vivo (CSV):** [live_chat_tamir_{VIDEO_ID}.csv](../dados/live_chat_tamir_{VIDEO_ID}.csv)
"""

    with open(MD_TMP, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    try:
        os.replace(MD_TMP, MD_FILE)
    except Exception:
        with open(MD_FILE, "w", encoding="utf-8") as f:
            f.write(conteudo_md)

def run_monitor():
    acquire_lock()
    print("=" * 65)
    print(f"[*] Monitoramento multimodal ativo (PID: {os.getpid()}): {VIDEO_ID}")
    print(f"[*] Destino Chat CSV: {CHAT_CSV}")
    print(f"[*] Destino Transcrição CSV: {TRANSCRIPT_CSV}")
    print(f"[*] Destino Relatório: {MD_FILE}")
    print("=" * 65)

    chat = pytchat.create(video_id=VIDEO_ID)
    
    chat_exists = os.path.exists(CHAT_CSV) and os.path.getsize(CHAT_CSV) > 0
    chat_file = open(CHAT_CSV, "a", encoding="utf-8", newline="")
    chat_writer = csv.writer(chat_file)
    if not chat_exists:
        chat_writer.writerow(["datetime", "author", "message"])
        chat_file.flush()

    all_messages = []
    if chat_exists:
        try:
            with open(CHAT_CSV, "r", encoding="utf-8") as rf:
                reader = csv.DictReader(rf)
                for row in reader:
                    if row.get("datetime") and row.get("author"):
                        all_messages.append({
                            "time": row["datetime"],
                            "author": row["author"],
                            "msg": row.get("message", "")
                        })
        except Exception:
            pass

    historico_falas = []
    if os.path.exists(TRANSCRIPT_CSV) and os.path.getsize(TRANSCRIPT_CSV) > 0:
        try:
            with open(TRANSCRIPT_CSV, "r", encoding="utf-8") as rf:
                reader = csv.DictReader(rf)
                for row in reader:
                    if row.get("datetime") and row.get("spoken_text"):
                        historico_falas.append({
                            "time": row["datetime"],
                            "speaker": row.get("speaker", "Tamir Felipe"),
                            "text": row["spoken_text"]
                        })
        except Exception:
            pass

    author_counter = Counter([m["author"] for m in all_messages])
    word_counter = Counter()
    stop_words = {"de", "a", "o", "que", "e", "do", "da", "em", "um", "para", "é", "com", "não", "uma", "os", "no", "se", "na", "por", "mais", "as", "dos", "como", "mas", "foi", "ao", "ele", "das", "tem", "à", "seu", "sua", "ou", "ser", "quando", "muito", "nos", "já", "eu", "também", "só", "pelo", "pela", "até", "isso", "ela", "entre", "era", "depois", "sem", "mesmo", "aos", "ter", "seus", "quem", "nas", "me", "esse", "eles", "está", "você", "tinha", "foram", "essa", "num", "nem", "suas", "meu", "às", "minha", "têm", "numa", "pelos", "elas", "havia", "seja", "qual", "será", "nós", "tenho", "lhe", "deles", "essas", "esses", "pelas", "este", "fosse", "dele", "tu", "te", "vocês", "vos", "lhes", "meus", "minhas", "teu", "tua", "teus", "tuas", "nosso", "nossa", "nossos", "nossas", "dela", "delas", "esta", "estes", "estas", "aquele", "aquela", "aqueles", "aquelas", "isto", "aquilo", "estou", "está", "estamos", "estão", "estive", "esteve", "estivemos", "estiveram"}

    for m in all_messages:
        words = [w.lower().strip(".,!?\"'()[]{}") for w in m["msg"].split() if len(w) > 3]
        for w in words:
            if w not in stop_words:
                word_counter[w] += 1

    last_update_time = time.time()
    last_audio_time = time.time() - 30
    msgs_since_last_update = 0

    atualizar_relatorio_e_json(
        len(all_messages),
        all_messages,
        author_counter.most_common(5),
        word_counter.most_common(10),
        historico_falas
    )

    stream_url = obter_stream_audio_url(VIDEO_URL)
    if stream_url:
        iniciar_gravador_continuo(stream_url)

    chat = pytchat.create(video_id=VIDEO_ID)
    processed_chunks = set()
    for f in os.listdir(SEGMENTS_DIR):
        if f.endswith(".wav"):
            try:
                os.remove(os.path.join(SEGMENTS_DIR, f))
            except Exception:
                pass

    try:
        while True:
            if chat and chat.is_alive():
                for c in chat.get().sync_items():
                    chat_writer.writerow([c.datetime, c.author.name, c.message])
                    chat_file.flush()
                    
                    msg_dict = {"time": c.datetime, "author": c.author.name, "msg": c.message}
                    all_messages.append(msg_dict)
                    author_counter[c.author.name] += 1
                    msgs_since_last_update += 1
                    
                    words = [w.lower().strip(".,!?\"'()[]{}") for w in c.message.split() if len(w) > 3]
                    for w in words:
                        if w not in stop_words:
                            word_counter[w] += 1
                    
                    print(f"[{c.datetime}] @{c.author.name}: {c.message}")

            # Processamento contínuo de segmentos de áudio sem lacunas
            chunks = sorted([f for f in os.listdir(SEGMENTS_DIR) if f.startswith("chunk_") and f.endswith(".wav")])
            for i, chunk_file in enumerate(chunks):
                if chunk_file in processed_chunks:
                    continue
                if i == len(chunks) - 1 and ffmpeg_process and ffmpeg_process.poll() is None:
                    continue
                
                chunk_path = os.path.join(SEGMENTS_DIR, chunk_file)
                if os.path.exists(chunk_path) and os.path.getsize(chunk_path) > 32000:
                    agora_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    print(f"[*] Transcrevendo segmento contínuo: {chunk_file}...")
                    texto = transcrever_arquivo_wav(chunk_path)
                    processed_chunks.add(chunk_file)
                    
                    if texto and len(texto) > 5:
                        salvar_fala_no_csv(agora_str, "Tamir Felipe", texto)
                        append_full_transcript(agora_str, "Tamir Felipe", texto)
                        historico_falas.append({"time": agora_str, "speaker": "Tamir Felipe", "text": texto})
                        print(f"[🎙️ Áudio Contínuo Transcrito]: {texto}")
                        atualizar_relatorio_e_json(
                            len(all_messages),
                            all_messages,
                            author_counter.most_common(5),
                            word_counter.most_common(10),
                            historico_falas
                        )
                        last_update_time = time.time()
                        msgs_since_last_update = 0

            # Atualizar relatório periodicamente
            tempo_decorrido = time.time() - last_update_time
            if (tempo_decorrido >= 15 and msgs_since_last_update > 0) or msgs_since_last_update >= 10:
                atualizar_relatorio_e_json(
                    len(all_messages),
                    all_messages,
                    author_counter.most_common(5),
                    word_counter.most_common(10),
                    historico_falas
                )
                last_update_time = time.time()
                msgs_since_last_update = 0
                
            if (not chat or not chat.is_alive()) and (ffmpeg_process and ffmpeg_process.poll() is not None):
                print("[+] Transmissão ao vivo encerrada.")
                break

            time.sleep(1)
            
    except Exception as e:
        print(f"[!] Live finalizada ou conexão encerrada: {e}")
    finally:
        chat_file.close()
        remaining = sorted([f for f in os.listdir(SEGMENTS_DIR) if f.startswith("chunk_") and f.endswith(".wav") and f not in processed_chunks])
        for r in remaining:
            rp = os.path.join(SEGMENTS_DIR, r)
            if os.path.exists(rp) and os.path.getsize(rp) > 16000:
                t = transcrever_arquivo_wav(rp)
                if t:
                    agora_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    salvar_fala_no_csv(agora_str, "Tamir Felipe", t)
                    append_full_transcript(agora_str, "Tamir Felipe", t)
                    historico_falas.append({"time": agora_str, "speaker": "Tamir Felipe", "text": t})

        atualizar_relatorio_e_json(
            len(all_messages),
            all_messages,
            author_counter.most_common(5),
            word_counter.most_common(10),
            historico_falas
        )
        print(f"[+] Chat ao vivo encerrado. Total de mensagens salvas: {len(all_messages)}")
        print(f"[+] Transcrição completa e contínua garantida em: {FULL_TRANSCRIPT_TXT}")
        print(f"[+] Áudio master preservado em: {MASTER_AUDIO}")

if __name__ == "__main__":
    run_monitor()
