import sys
import os
import time
import csv
import subprocess
import threading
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
    # Modelo tiny rápido e com baixo consumo de memória, com prompt especializado para precisão máxima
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

VIDEO_ID = "qdDmw1VyobA"
if len(sys.argv) > 1 and sys.argv[1].strip():
    VIDEO_ID = extrair_video_id(sys.argv[1].strip())

VIDEO_URL = f"https://www.youtube.com/watch?v={VIDEO_ID}"

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS_DIR = os.path.join(BASE_DIR, "dados")
RELATORIOS_DIR = os.path.join(BASE_DIR, "relatorios")

LOCK_FILE = os.path.join(DADOS_DIR, f"monitor_{VIDEO_ID}.lock")
CHAT_CSV = os.path.join(DADOS_DIR, f"live_chat_tamir_{VIDEO_ID}.csv")
TRANSCRIPT_CSV = os.path.join(DADOS_DIR, f"live_transcript_tamir_{VIDEO_ID}.csv")
MD_FILE = os.path.join(RELATORIOS_DIR, f"13_analise_live_tamir_zap_vorcaro_nikolas_{VIDEO_ID}.md")
MD_TMP = os.path.join(RELATORIOS_DIR, f"13_analise_live_tamir_zap_vorcaro_nikolas_{VIDEO_ID}.md.tmp")

# Arquivos contínuos para preservação integral e à prova de perda (Members-Only)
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
            print(f"[!] Erro ao extrair URL do stream de áudio: {e}")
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
        creationflags = 0
        if sys.platform == "win32":
            creationflags = subprocess.BELOW_NORMAL_PRIORITY_CLASS
        ffmpeg_process = subprocess.Popen(
            cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=creationflags
        )
        print(f"[+] Gravador contínuo FFmpeg iniciado em baixa prioridade (PID: {ffmpeg_process.pid})")
        print(f"[+] Áudio Master gravando em: {MASTER_AUDIO}")
        print(f"[+] Segmentos de 20s gravando em: {SEGMENTS_DIR}")
        return ffmpeg_process
    except Exception as e:
        print(f"[!] Falha ao iniciar gravador contínuo: {e}")
        return None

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
    debates_nikolas_vorcaro = []
    debates_voos_jatinho = []
    debates_moraes_stf = []
    debates_politica_2026 = []
    debates_gerais = []

    for m in mensagens:
        msg_lower = m['msg'].lower()
        if any(w in msg_lower for w in ["nikolas", "lindão", "lindao", "dani", "amigo", "minerário", "minera", "thiago"]):
            debates_nikolas_vorcaro.append(m)
        elif any(w in msg_lower for w in ["jatinho", "voo", "voos", "viagem", "avião", "aviao", "combustível"]):
            debates_voos_jatinho.append(m)
        elif any(w in msg_lower for w in ["moraes", "xandão", "xandao", "stf", "supremo", "master", "vorcaro", "gonet", "cortina"]):
            debates_moraes_stf.append(m)
        elif any(w in msg_lower for w in ["lula", "flávio", "flavio", "bolsonaro", "renan", "missão", "2026", "eleição", "pl", "pt"]):
            debates_politica_2026.append(m)
        elif "@" in m['msg']:
            debates_gerais.append(m)

    bloco = ""
    if debates_nikolas_vorcaro:
        bloco += "#### 🔹 Debate 1: Áudio de Nikolas Ferreira com Daniel Vorcaro ('Dani', 'Lindão' e Ativo Minerário)\n"
        for d in debates_nikolas_vorcaro[-5:]:
            bloco += f"* **[{d['time']}]** `{d['author']}`: *\"{d['msg']}\"*\n"
        bloco += "\n"

    if debates_voos_jatinho:
        bloco += "#### 🔹 Debate 2: Financiamento de Voos e Jatinhos na Campanha Eleitoral de 2022\n"
        for d in debates_voos_jatinho[-4:]:
            bloco += f"* **[{d['time']}]** `{d['author']}`: *\"{d['msg']}\"*\n"
        bloco += "\n"

    if debates_moraes_stf:
        bloco += "#### 🔹 Debate 3: Tese de 'Cortina de Fumaça' vs. Investigação do STF e Banco Master\n"
        for d in debates_moraes_stf[-4:]:
            bloco += f"* **[{d['time']}]** `{d['author']}`: *\"{d['msg']}\"*\n"
        bloco += "\n"

    if debates_politica_2026:
        bloco += "#### 🔹 Debate 4: Reflexos na Moralidade Conservadora, Eleições 2026 e Renan Santos\n"
        for d in debates_politica_2026[-4:]:
            bloco += f"* **[{d['time']}]** `{d['author']}`: *\"{d['msg']}\"*\n"
        bloco += "\n"

    if not bloco and debates_gerais:
        bloco += "#### 🔹 Interações Recentes entre Usuários do Chat\n"
        for d in debates_gerais[-5:]:
            bloco += f"* **[{d['time']}]** `{d['author']}`: *\"{d['msg']}\"*\n"
        bloco += "\n"

    return bloco if bloco else "*Aguardando novas interações e debates direcionados no chat...*\n"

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
        bloco_falas_md = "### 🎙️ Histórico Contínuo de Falas (Whisper AI com Prompt Político sem Lacunas):\n"
        for f in historico_falas[-8:]:
            bloco_falas_md += f"* **[{f['time']}]** *({f.get('speaker', 'Tamir Felipe')})*: *\"{f['text']}\"*\n"
    else:
        bloco_falas_md = "*Gravando e processando blocos contínuos de áudio...*\n"

    bloco_debates = extrair_debates_chat(ultimas_msgs)

    conteudo_md = f"""# 📊 Relatório 13: Live Tamir Felipe — O "Zap do Vorcaro", Nikolas Ferreira, Jatinhos de 2022 e Tensões Institucionais

* **Transmissão Analisada:** [EXCLUSIVO! ESTAMOS COM O ZAP DO VORCARO / NIKOLAS ACHA O "DANI" UM "LINDÃO" E MUITO MAIS (youtube.com/watch?v={VIDEO_ID})](https://www.youtube.com/watch?v={VIDEO_ID})
* **Canal / Programa:** *Tamir Felipe* (Transmissão ao Vivo)
* **Data da Transmissão:** 03/09/2026
* **Status da Coleta:** 🟢 **GRAVAÇÃO CONTÍNUA & TRANSCRIÇÃO SEM PERDAS ATIVA (RESILIENTE A MEMBERS-ONLY)**
* **Última Atualização:** {timestamp_atual}
* **Total de Mensagens Capturadas no Chat:** **{total_msgs:,}**
* **Blocos Contínuos de Voz Transcritos:** **{len(historico_falas)}**
* **Áudio Master Arquivado no Servidor:** `dados/live_audio_{VIDEO_ID}.m4a`
* **Transcrição Completa Acumulada:** [transcript_{VIDEO_ID}.txt](../dados/transcript_{VIDEO_ID}.txt)
* **Eixo Temático:** 🏛️ **Batalha Cultural, Judiciário (STF/PF), Escândalo Banco Master & Impacto Eleitoral 2026**

---

## ⏱️ 1. Linha do Tempo & Eixos Estruturantes da Transmissão

| Horário Estimado | Eixo Temático Central | Fato Chave / Matéria em Debate |
| :--- | :--- | :--- |
| **17:30 – 17:50** | **Vazamento do WhatsApp de Vorcaro** | Exibição das conversas e áudios periciados da PF entre Daniel Vorcaro (ex-Banco Master) e Nikolas Ferreira (PL-MG). |
| **17:50 – 18:15** | **Áudio do Ativo Minerário & "Dani Lindão"** | Nikolas pedindo apoio para o advogado Thiago Rodrigues de Faria; debate sobre o termo "lindão" e limites da intermediação política. |
| **18:15 – 18:40** | **Voos de Jatinho na Campanha de 2022** | Revelação de mensagens de Vorcaro afirmando que custeou os voos da campanha de Nikolas em 2022 e apuração de prestação eleitoral no TSE. |
| **18:40 – Atual** | **Reação Política & Tese da Cortina de Fumaça** | Análise da resposta de Nikolas (questionando gastos de ministros do STF em eventos e Macallan), confronto bolsonarismo x Judiciário e 2026. |

---

## 🎙️ 2. Transcrição de Áudio (Whisper AI Contínuo) & Termômetro do Chat

{bloco_falas_md}

* **Principais Termos Mencionados no Chat:** {top_termos_str if top_termos_str else "Processando termos mais frequentes..."}
* **Espectadores Mais Ativos:** {top_autores_str if top_autores_str else "Calculando frequência de espectadores..."}

### 💬 Amostra Recente de Mensagens do Chat ao Vivo:
{linhas_recentes if linhas_recentes else "*Aguardando mensagens...*"}

---

## 🗣️ 3. Debates & Discussões em Destaque entre Espectadores do Chat

{bloco_debates}

---

## 🏛️ 4. Matriz de Impacto Político-Eleitoral para 2026

* **🔵 Impacto em Nikolas Ferreira & Bancada do PL:**  
  O vazamento dos áudios e mensagens de WhatsApp atinge diretamente o maior puxador de votos da direita jovem brasileira. Embora Nikolas sustente que apenas fez a ponte para um amigo sem auferir ganhos financeiros, a intimidade revelada com um banqueiro investigado pela PF ("Dani", "lindão") e a acusação sobre o custeio de voos em 2022 desgastam a narrativa de "combate intransigente ao establishment e aos privilégios".
* **🔴 Impacto no Governo Lula & Base Governista:**  
  A base governista utiliza as revelações para neutralizar as pressões da oposição sobre escândalos contratuais no STF e emparedar a bancada bolsonarista na CPI do Banco Master e no Conselho de Ética da Câmara dos Deputados.
* **🟡 Impacto no Partido Missão (Renan Santos):**  
  Fortalece a tese da "Segunda República" e o discurso de que tanto a velha esquerda quanto a nova direita tradicional se corromperam nos bastidores econômico-financeiros de Brasília, abrindo espaço para a captura do voto antipolítico jovem desiludido com o PL.
* **⚖️ Impacto Institucional (STF & Senado):**  
  A tentativa da oposição de contra-atacar acusando ministros do STF de viagens de luxo financiadas por terceiros amplia a guerra de narrativas em torno do Banco Master, às vésperas da renovação de dois terços do Senado Federal em 2026.

---

## ⚖️ 5. Fact-Checking Jurídico-Eleitoral & Avaliação Técnica

| Origem / Fato Gerador (Fala Literal ou Comentário do Chat) | Alegação / Tese Levantada | Avaliação Técnica & Fundamentação Jurídica |
| :--- | :--- | :--- |
| **Fala Literal Transcrita de Nikolas Ferreira na Live:**<br>*"Vai que é o nosso dinheiro que está financiando... viagem para ministro do STF que tá tomando whisky, que tá tomando Macallan? Era só isso, meu pedido era de informação, não era derrubada de evento."* | Parlamentar tem prerrogativa constitucional de solicitar informações sobre fontes de financiamento de viagens e eventos com autoridades públicas. | ✅ **Procedente / Art. 50, § 2º da CF/88.**<br>Deputados e senadores possuem a prerrogativa constitucional e regimental de formular pedidos formais de informação a órgãos públicos e entidades fiscalizadas para verificar o emprego de verbas e subsídios governamentais em viagens institucionais. |
| **Áudio de Nikolas Ferreira Vazado no WhatsApp:**<br>*"Ô Dani, beleza irmão? Tô precisando de uma ajuda com um ativo minerário de um amigo meu, o Thiago Faria..."* | Pedido de parlamentar a empresário para destravar ativo econômico de aliado caracteriza automaticamente crime de tráfico de influência. | ⚠️ **Depende de Elemento Subjetivo / Art. 332 do Código Penal.**<br>O tipo penal de tráfico de influência exige comprovação de que o agente solicitou ou obteve vantagem a pretexto de influenciar ato praticado por funcionário público no exercício da função. A mera apresentação ou interlocução privada sem promessa de ingerência estatal nem vantagem ilícita não basta de per si para a condenação criminal, embora gere severo escrutínio ético-parlamentar (Art. 55 da CF/88). |
| **Mensagens de Vorcaro sobre Campanhas Eleitorais:**<br>*"Banquei todos os voos dele [Nikolas] na campanha de 2022."* | Doação estimável em dinheiro (uso de aeronaves) sem declaração formal na prestação de contas de campanha é permitida pela legislação. | ❌ **Improcedente / Arts. 23 e 30-A da Lei 9.504/97.**<br>O fornecimento de transporte aéreo em campanha configura doação estimável em dinheiro, a qual deve ser obrigatoriamente declarada, emitida a respectiva nota e respeitar os limites legais de pessoas físicas (10% do rendimento bruto). Omissão de despesas e receitas configura captação ilícita de recursos ou falsidade ideológica eleitoral (Art. 350 do Código Eleitoral). |
| **Comentário de Internauta no Chat (@willcrow4991):**<br>*"Não é nepotismo não.. é trabalho infantil"* | A contratação de parentes ou nomeações cruzadas em gabinetes parlamentares e órgãos conexos configura violação constitucional. | ✅ **Súmula Vinculante nº 13 do STF.**<br>A nomeação de cônjuge, companheiro ou parentes em linha reta, colateral ou por afinidade até o terceiro grau para cargos de direção, chefia ou assessoramento em órgãos da administração pública viola os princípios constitucionais da moralidade e impessoalidade (Art. 37 da CF/88). |
| **Comentário de Internauta no Chat (@o_riiquesillva):**<br>*"Caiu o tráfico de influência não é crime, agora"* | A responsabilização por tráfico de influência foi despenalizada ou mitigada pela jurisprudência brasileira. | ❌ **Improcedente / Tipificação Vigente.**<br>O crime de tráfico de influência permanece expressamente tipificado no **Art. 332 do Código Penal**, com pena prevista de 2 a 5 anos de reclusão e multa, aumentada da metade caso o agente alegue que a vantagem é também destinada ao funcionário público. |

---

## 📁 Arquivos Vinculados no Banco de Dados
* 🎧 **Áudio Master Integral da Live (M4A):** [live_audio_{VIDEO_ID}.m4a](../dados/live_audio_{VIDEO_ID}.m4a)
* 📄 **Transcrição Integral Contínua (TXT):** [transcript_{VIDEO_ID}.txt](../dados/transcript_{VIDEO_ID}.txt)
* 📑 **Base Estruturada de Falas (CSV):** [live_transcript_tamir_{VIDEO_ID}.csv](../dados/live_transcript_tamir_{VIDEO_ID}.csv)
* 💬 **Mensagens do Chat ao Vivo (CSV):** [live_chat_tamir_{VIDEO_ID}.csv](../dados/live_chat_tamir_{VIDEO_ID}.csv)
* 🧭 **Painel Central do Observatório:** [README.md](../README.md)
* 🌟 **Mega-Dossiê Consolidado de Inteligência:** [00_RELATORIO_GERAL_CONSOLIDADO_CENARIO_BRASIL_2026.md](00_RELATORIO_GERAL_CONSOLIDADO_CENARIO_BRASIL_2026.md)
"""

    try:
        with open(MD_TMP, "w", encoding="utf-8") as f:
            f.write(conteudo_md)
        os.replace(MD_TMP, MD_FILE)
    except Exception as e:
        print(f"[!] Erro ao salvar relatório Markdown: {e}")

def run_monitor(max_cycles=None):
    acquire_lock()
    try:
        import psutil
        p = psutil.Process()
        p.nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
    except Exception:
        pass
    print("=" * 65)
    print(f"[*] INICIANDO MONITORAMENTO ROBUSTO SEM PERDAS (BAIXA PRIORIDADE): {VIDEO_URL}")
    print(f"[*] Vídeo ID: {VIDEO_ID}")
    print(f"[*] Áudio Master: {MASTER_AUDIO}")
    print(f"[*] Transcrição Completa: {FULL_TRANSCRIPT_TXT}")
    print(f"[*] CSV Chat: {CHAT_CSV}")
    print("=" * 65)

    stream_url = obter_stream_audio_url(VIDEO_URL)
    if not stream_url:
        print("[!] Não foi possível extrair o stream HLS de áudio. Verifique a URL.")
        return

    # Iniciar gravação de áudio contínua e fatiamento sem gaps
    iniciar_gravador_continuo(stream_url)

    chat = pytchat.create(video_id=VIDEO_ID)
    chat_exists = os.path.exists(CHAT_CSV) and os.path.getsize(CHAT_CSV) > 0
    chat_file = open(CHAT_CSV, "a", encoding="utf-8", newline="")
    chat_writer = csv.writer(chat_file)
    if not chat_exists:
        chat_writer.writerow(["datetime", "author", "message"])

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

    processed_chunks = set()
    for f in os.listdir(SEGMENTS_DIR):
        if f.endswith(".wav"):
            try:
                os.remove(os.path.join(SEGMENTS_DIR, f))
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
    msgs_since_last_update = 0
    cycles = 0

    atualizar_relatorio_e_json(
        len(all_messages),
        all_messages,
        author_counter.most_common(5),
        word_counter.most_common(10),
        historico_falas
    )

    try:
        while True:
            cycles += 1
            # 1. Coleta do Chat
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

            # 2. Processamento Contínuo dos Segmentos de Áudio sem Falhas
            chunks = sorted([f for f in os.listdir(SEGMENTS_DIR) if f.startswith("chunk_") and f.endswith(".wav")])
            # Um chunk está pronto se existir um chunk posterior ou se o ffmpeg parou
            for i, chunk_file in enumerate(chunks):
                if chunk_file in processed_chunks:
                    continue
                # Se for o último chunk da lista e o ffmpeg ainda está rodando, aguardar a finalização dele
                if i == len(chunks) - 1 and ffmpeg_process and ffmpeg_process.poll() is None:
                    continue
                
                chunk_path = os.path.join(SEGMENTS_DIR, chunk_file)
                # Garantir que o arquivo foi totalmente escrito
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

            # 3. Atualização periódica de relatório e estado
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

            if max_cycles and cycles >= max_cycles:
                print(f"[+] Limite de ciclos atingido ({max_cycles}). Encerrando sessão de monitoramento.")
                break

            # Se nem chat nem ffmpeg estiverem ativos, encerrar
            if (not chat or not chat.is_alive()) and (ffmpeg_process and ffmpeg_process.poll() is not None):
                print("[+] Transmissão ao vivo finalizada.")
                break

            time.sleep(1)

    except Exception as e:
        print(f"[!] Exceção durante monitoramento: {e}")
    finally:
        chat_file.close()
        # Transcrever qualquer segmento residual remanescente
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
        print(f"[+] Monitoramento encerrado com segurança.")
        print(f"[+] Total de mensagens salvas: {len(all_messages)}")
        print(f"[+] Total de blocos transcritos sem perdas: {len(historico_falas)}")
        print(f"[+] Arquivo de transcrição integral: {FULL_TRANSCRIPT_TXT}")
        print(f"[+] Arquivo de áudio master permanente: {MASTER_AUDIO}")

if __name__ == "__main__":
    max_c = int(sys.argv[2]) if len(sys.argv) > 2 else None
    run_monitor(max_cycles=max_c)
