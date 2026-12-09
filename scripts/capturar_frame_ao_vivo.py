#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de Captura de Frame de Vídeo em Tempo Real (Headless / Zero Scraper Visual)
Extrai diretamente um frame estático do fluxo de vídeo HLS do YouTube via ffmpeg sem navegador.
"""

import sys
import os
import subprocess
import imageio_ffmpeg
import yt_dlp

try:
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
except Exception:
    pass

def capturar_frame_ao_vivo(video_url, output_path="dados/frame_ao_vivo_atual.jpg"):
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    
    ydl_opts = {
        'format': 'bv/b',
        'quiet': True,
        'no_warnings': True,
    }
    
    print(f"📡 [VIDEO STREAM HEADLESS] Obtendo URL do fluxo de vídeo...")
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(video_url, download=False)
        video_stream_url = info['url']
        
    out_abs = os.path.abspath(output_path)
    if os.path.exists(out_abs):
        try:
            os.remove(out_abs)
        except Exception:
            pass
            
    cmd = [
        ffmpeg_exe,
        "-y",
        "-headers", "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36\r\n",
        "-i", video_stream_url,
        "-vframes", "1",
        "-q:v", "2",
        out_abs
    ]
    
    print(f"📸 Extraindo frame estático com ffmpeg...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if os.path.exists(out_abs) and os.path.getsize(out_abs) > 1000:
        print(f"✅ Frame capturado com sucesso! ({os.path.getsize(out_abs)} bytes) -> {out_abs}")
        return out_abs
    else:
        print("❌ Falha ao capturar frame:", res.stderr[-300:])
        return None

if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "https://www.youtube.com/watch?v=gyEESYKtUA8"
    capturar_frame_ao_vivo(url)
