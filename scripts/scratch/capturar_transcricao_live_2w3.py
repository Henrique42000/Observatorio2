import os
import sys
import subprocess
import time
import imageio_ffmpeg
from faster_whisper import WhisperModel

try:
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
except Exception:
    pass

def capturar_trecho(video_url, duracao=60):
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    out_mp4 = os.path.abspath("dados/live_stream_chunk_2w3.mp4")
    clean_wav = os.path.abspath("dados/live_stream_clean_2w3.wav")
    out_txt = os.path.abspath("dados/transcript_2w3ow8x7q_s.txt")
    
    for f in [out_mp4, clean_wav]:
        if os.path.exists(f):
            try: os.remove(f)
            except: pass

    cmd_dl = [
        sys.executable, "-m", "yt_dlp",
        "--ffmpeg-location", ffmpeg_exe,
        "--format", "ba/b",
        "--no-part",
        "--quiet",
        "--no-warnings",
        "--output", out_mp4,
        video_url
    ]
    
    print(f"📡 Conectando ao fluxo de áudio ao vivo ({duracao}s)...")
    proc = subprocess.Popen(cmd_dl)
    time.sleep(duracao)
    proc.terminate()
    try: proc.wait(timeout=3)
    except: proc.kill()
    time.sleep(1)
    
    if not os.path.exists(out_mp4) or os.path.getsize(out_mp4) < 1000:
        print("❌ Falha ao capturar áudio da live.")
        return
        
    subprocess.run([ffmpeg_exe, "-y", "-i", out_mp4, "-ar", "16000", "-ac", "1", "-c:a", "pcm_s16le", clean_wav], capture_output=True)
    target = clean_wav if os.path.exists(clean_wav) else out_mp4
    
    print(f"🎙️ Transcrevendo áudio com faster-whisper...")
    model = WhisperModel("base", device="cpu", compute_type="int8")
    segments, _ = model.transcribe(target, language="pt")
    
    linhas = []
    print("\n" + "="*80)
    print("🔴 TRANSCRIÇÃO EM TEMPO REAL:")
    print("="*80)
    for seg in segments:
        l = f"[{seg.start:05.2f}s -> {seg.end:05.2f}s] {seg.text.strip()}"
        print(l)
        linhas.append(l)
    print("="*80)
    
    with open(out_txt, "a", encoding="utf-8") as f:
        f.write("\n".join(linhas) + "\n")
    print(f"💾 Transcrição salva em {out_txt}")

if __name__ == "__main__":
    capturar_trecho("https://www.youtube.com/watch?v=2w3ow8x7q_s", duracao=50)
