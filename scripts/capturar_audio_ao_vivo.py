#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de Captura e Transcrição em Tempo Real (Headless / Sem Scraper Visual)
Captura fluxo de áudio diretamente da transmissão ao vivo do YouTube via yt-dlp + ffmpeg
e transcreve localmente via faster-whisper com latência mínima.
"""

import sys
import os
import subprocess
import time
import imageio_ffmpeg
from faster_whisper import WhisperModel

try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

def capturar_e_transcrever_ao_vivo(video_url, duracao_segundos=15, modelo="tiny", idioma="pt"):
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    output_audio = os.path.abspath("dados/live_stream_chunk.mp4")
    
    if os.path.exists(output_audio):
        try:
            os.remove(output_audio)
        except Exception:
            pass

    cmd_dl = [
        sys.executable, "-m", "yt_dlp",
        "--ffmpeg-location", ffmpeg_exe,
        "--format", "ba/b",
        "--no-part",
        "--quiet",
        "--no-warnings",
        "--output", output_audio,
        video_url
    ]
    
    print(f"📡 [STREAMING HEADLESS] Conectando ao fluxo de áudio ao vivo ({duracao_segundos}s)...")
    proc = subprocess.Popen(cmd_dl)
    time.sleep(duracao_segundos)
    proc.terminate()
    try:
        proc.wait(timeout=3)
    except Exception:
        proc.kill()
    time.sleep(0.8) # Ensure Windows file handle is released
        
    if not os.path.exists(output_audio) or os.path.getsize(output_audio) < 1000:
        print("❌ Falha ao capturar fluxo de áudio da live.")
        return ""

    # Convert to clean WAV 16kHz for PyAV / faster_whisper
    clean_wav = os.path.abspath("dados/live_stream_clean.wav")
    subprocess.run([ffmpeg_exe, "-y", "-i", output_audio, "-ar", "16000", "-ac", "1", "-c:a", "pcm_s16le", clean_wav], capture_output=True)
    target_to_transcribe = clean_wav if os.path.exists(clean_wav) and os.path.getsize(clean_wav) > 1000 else output_audio
        
    print(f"🎙️ [TRANSCRIÇÃO NEURAL] Transcrevendo {os.path.getsize(target_to_transcribe)} bytes com faster-whisper ({modelo})...")
    model = WhisperModel(modelo, device="cpu", compute_type="int8")
    segments, info = model.transcribe(target_to_transcribe, language=idioma)
    
    transcricao_linhas = []
    print("\n" + "="*80)
    print(f"🔴 TRANSCRIÇÃO EM TEMPO REAL DIRETO DO MICROFONE ({time.strftime('%H:%M:%S')}):")
    print("="*80)
    for seg in segments:
        linha = f"[{seg.start:05.2f}s -> {seg.end:05.2f}s] {seg.text.strip()}"
        print(linha)
        transcricao_linhas.append(linha)
    print("="*80 + "\n")
    
    return "\n".join(transcricao_linhas)

if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "https://www.youtube.com/watch?v=gyEESYKtUA8"
    dur = int(sys.argv[2]) if len(sys.argv) > 2 else 15
    capturar_e_transcrever_ao_vivo(url, duracao_segundos=dur)
