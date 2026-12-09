import os
import shutil

src_root = r"c:\Users\Henrique\Documents\Observatório"
dst_root = r"c:\Users\Henrique\Documents\Observatório"

files_to_sync = [
    r"relatorios\59_analise_cnn_live_mendonca_surpreso_dino_cortina_fumaca_vorcaro_8SfbA38a7do.md",
    r"relatorios\60_analise_folha_politica_senado_impeachment_moraes_prisao_gyEESYKtUA8.md",
    r"relatorios\consolidados\00_RELATORIO_GERAL_CONSOLIDADO_CENARIO_BRASIL_2026.md",
    r"relatorios\consolidados\CATALOGO_GERAL_E_ORGANIZACAO_DE_FONTES_OBSERVATORIO.md",
    r"relatorios\consolidados\MAPA_LIGACOES_ERRADAS_E_CONEXOES_COMPROMETEDORAS_2026.md",
    r"relatorios\consolidados\grafo_interativo_conexoes_2026.html",
    r"dados\videos_descobertos.json",
    r"dados\transcript_8SfbA38a7do.txt",
    r"dados\transcript_8SfbA38a7do.json",
    r"dados\meta_8SfbA38a7do.json",
    r"dados\meta_gyEESYKtUA8.json",
    r"dados\meta_gyEESYKtUA8_full.json",
    r"dados\details_gyEESYKtUA8.txt",
    r"dados\comments_8SfbA38a7do.json",
    r"scripts\gerar_grafo_interativo.py",
]

synced = 0
for rel_path in files_to_sync:
    src_file = os.path.join(src_root, rel_path)
    dst_file = os.path.join(dst_root, rel_path)
    
    if os.path.exists(src_file):
        os.makedirs(os.path.dirname(dst_file), exist_ok=True)
        # If it's a markdown or text file, check if we need to adjust any absolute path references
        if src_file.endswith(('.md', '.html', '.json', '.py', '.txt')):
            with open(src_file, 'r', encoding='utf-8') as f:
                content = f.read()
            # In destination, make sure paths pointing to Observatório are mapped to Observatório
            content_dst = content.replace("Observatório", "Observatório")
            with open(dst_file, 'w', encoding='utf-8') as f:
                f.write(content_dst)
        else:
            shutil.copy2(src_file, dst_file)
        synced += 1
        print(f"Synced: {rel_path}")
    else:
        print(f"Source not found: {rel_path}")

print(f"\nTotal synchronized files: {synced}/{len(files_to_sync)}")
