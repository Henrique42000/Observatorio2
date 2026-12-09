import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib_venn import venn3, venn3_circles
import numpy as np

# Configurações globais de estilo
plt.rcParams['font.sans-serif'] = ['Segoe UI Symbol', 'Segoe UI', 'Arial']
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['text.color'] = '#f8fafc'
plt.rcParams['axes.labelcolor'] = '#94a3b8'

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "relatorios", "consolidados", "imagens")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def gerar_diagrama_1_temas():
    """Diagrama 1: Teoria dos Conjuntos aplicada aos Temas dos Vídeos (Venn Triplo)"""
    fig = plt.figure(figsize=(16, 13), facecolor='#0b0f19')
    ax = fig.add_subplot(111, facecolor='#0b0f19')

    # Cores personalizadas
    color_a = '#0284c7'  # Azul Celeste (Mídia Independente)
    color_b = '#7c3aed'  # Roxo/Violeta (Bastidores/Podcasts)
    color_c = '#059669'  # Verde Esmeralda (Imprensa Tradicional)

    # Subsets: (Abc, aBc, ABc, abC, AbC, aBC, ABC)
    v = venn3(subsets=(12, 12, 6, 12, 4, 4, 9),
              set_labels=('CONJUNTO A\nMídia Independente\n(TV Coiote & Tamir Felipe)',
                          'CONJUNTO B\nBastidores Políticos & Podcasts\n(Flow News, FMB, O Antagonista)',
                          'CONJUNTO C\nImprensa Tradicional & Institucional\n(G1, SBT News, Poder360)'),
              set_colors=(color_a, color_b, color_c),
              alpha=0.45,
              ax=ax)

    # Estilizar as bordas dos círculos
    c = venn3_circles(subsets=(12, 12, 6, 12, 4, 4, 9),
                      linestyle='solid',
                      linewidth=2.4,
                      color='#94a3b8',
                      ax=ax)
    c[0].set_edgecolor('#38bdf8')
    c[1].set_edgecolor('#c084fc')
    c[2].set_edgecolor('#34d399')

    # 100: A exclusivo
    if v.get_label_by_id('100'):
        v.get_label_by_id('100').set_text(
            "[EXCLUSIVO A]\n"
            "• R$ 41 mi Zettel / Lagoinha\n"
            "• Vício das Bets / Tigrinho\n"
            "• Zap do Vorcaro & Tamir"
        )
        v.get_label_by_id('100').set_fontsize(9.5)
        v.get_label_by_id('100').set_color('#bae6fd')

    # 010: B exclusivo
    if v.get_label_by_id('010'):
        v.get_label_by_id('010').set_text(
            "[EXCLUSIVO B]\n"
            "• Metadados Office 365\n"
            "• Cartões Família Moraes\n"
            "• Decisões Toffoli (TSE)\n"
            "• Dívidas e Disparos de Redes"
        )
        v.get_label_by_id('010').set_fontsize(9.5)
        v.get_label_by_id('010').set_color('#e9d5ff')

    # 001: C exclusivo
    if v.get_label_by_id('001'):
        v.get_label_by_id('001').set_text(
            "[EXCLUSIVO C]\n"
            "• Sabatinas Oficiais G1 e SBT\n"
            "• Augusto Cury (Drones / IA)\n"
            "• Pesquisas BTG Nexus e Quaest\n"
            "• Horário Eleitoral e Regras"
        )
        v.get_label_by_id('001').set_fontsize(9.5)
        v.get_label_by_id('001').set_color('#a7f3d0')

    # 110: A ∩ B (Independente + Bastidores)
    if v.get_label_by_id('110'):
        v.get_label_by_id('110').set_text(
            "INTERSEÇÃO A ∩ B:\n"
            "★ R$ 131 mi Viviane Barci\n"
            "★ R$ 131 mi 'Dark Horse' Flávio\n"
            "★ Propina Credcesta (Kassab/Tarcísio)\n"
            "★ Áudios de Nikolas Ferreira"
        )
        v.get_label_by_id('110').set_fontsize(9.5)
        v.get_label_by_id('110').set_color('#fef08a')
        v.get_label_by_id('110').set_weight('bold')

    # 101: A ∩ C (Independente + Tradicional)
    if v.get_label_by_id('101'):
        v.get_label_by_id('101').set_text(
            "INTERSEÇÃO A ∩ C:\n"
            "• Balcão do Centrão\n"
            "• Isolamento de Flávio\n"
            "• Disputa Presidencial"
        )
        v.get_label_by_id('101').set_fontsize(8.8)
        v.get_label_by_id('101').set_color('#bae6fd')

    # 011: B ∩ C (Bastidores + Tradicional)
    if v.get_label_by_id('011'):
        v.get_label_by_id('011').set_text(
            "INTERSEÇÃO B ∩ C:\n"
            "• 54 Vagas no Senado\n"
            "• Rombo Fiscal e Previdência\n"
            "• Plano Sulpol (Caiado GO)"
        )
        v.get_label_by_id('011').set_fontsize(8.8)
        v.get_label_by_id('011').set_color('#ddd6fe')

    # 111: Interseção Central Máxima (A ∩ B ∩ C)
    if v.get_label_by_id('111'):
        v.get_label_by_id('111').set_text(
            "★ NÚCLEO TOTAL ★\n(A ∩ B ∩ C)\n\n"
            "BANCO MASTER\n"
            "(Daniel Vorcaro)\n\n"
            "CRISE STF / MORAES\n"
            "(Compliance Zero)\n\n"
            "ELEIÇÕES 2026\n"
            "(Lula x Flávio x Caiado)"
        )
        v.get_label_by_id('111').set_fontsize(10.5)
        v.get_label_by_id('111').set_color('#ffffff')
        v.get_label_by_id('111').set_weight('bold')

    # Customização dos Títulos dos Conjuntos
    for text in v.set_labels:
        if text:
            text.set_fontsize(12.5)
            text.set_weight('bold')
            text.set_color('#f8fafc')

    # Box explicativo inferior
    box_props = dict(boxstyle='round,pad=0.8', facecolor='#1e293b', edgecolor='#38bdf8', alpha=0.95)
    ax.text(0.5, -0.16,
            "★ TEOREMA DA ASSIMETRIA INFORMACIONAL: (A ∩ B) \\ C ≠ ∅\n"
            "A grande imprensa tradicional (C) omite a triangulação de jatinhos de Nikolas, os contratos familiares de R$ 131 mi de Moraes\n"
            "e a propina do Credcesta, pautas que formam o núcleo de denúncia dos canais independentes (A) e dos podcasts de bastidores (B).",
            transform=ax.transAxes, ha='center', va='center', fontsize=11, color='#f1f5f9', bbox=box_props)

    plt.title("DIAGRAMA DE VENN I: INTERSEÇÃO TEMÁTICA DOS VÍDEOS ANALISADOS (2026)\n"
              "Mídia Independente vs. Bastidores Políticos vs. Imprensa Tradicional",
              fontsize=16, fontweight='bold', color='#38bdf8', pad=35)

    out_file = os.path.join(OUTPUT_DIR, "diagrama_1_temas_videos_venn.png")
    plt.savefig(out_file, dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close()
    print(f"[+] Diagrama 1 salvo com sucesso em: {out_file}")

def gerar_diagrama_2_candidatos():
    """Diagrama 2: Tabuleiro Presidencial e Sobreposições Partidárias (Euler / Venn Político)"""
    fig, ax = plt.subplots(figsize=(17, 13), facecolor='#0b0f19')
    ax.set_facecolor('#0b0f19')
    ax.set_xlim(-11, 11)
    ax.set_ylim(-10, 10)
    ax.axis('off')

    # 1. Conjunto D (Campo da Direita / Conservador) - Elipse Azul
    el_d = patches.Ellipse((-3.8, 1.8), 10.0, 10.0, angle=10, facecolor='#1e3a8a', alpha=0.35, edgecolor='#3b82f6', linewidth=2.5)
    ax.add_patch(el_d)
    ax.text(-7.8, 5.8, "CONJUNTO D\n(Direita & Liberais)", fontsize=14, fontweight='bold', color='#60a5fa')

    # 2. Conjunto E (Campo da Esquerda / Progressista) - Elipse Vermelha
    el_e = patches.Ellipse((4.2, 1.8), 9.0, 10.0, angle=-10, facecolor='#7f1d1d', alpha=0.35, edgecolor='#ef4444', linewidth=2.5)
    ax.add_patch(el_e)
    ax.text(6.2, 5.8, "CONJUNTO E\n(Esquerda & Governo)", fontsize=14, fontweight='bold', color='#f87171')

    # 3. Conjunto K (Centrão Fisiológico / Kassabismo / Emendas) - Grande Elipse Dourada no Centro
    el_k = patches.Ellipse((0.2, 0.8), 11.5, 6.5, angle=0, facecolor='#78350f', alpha=0.42, edgecolor='#f59e0b', linewidth=3.0, linestyle='--')
    ax.add_patch(el_k)
    ax.text(0.2, 3.5, "CONJUNTO K: O SUPER-CENTRÃO (Kassab, Motta, Alcolumbre, Lira)\n★ Balcão de Emendas Orçamentárias & Fisiologismo Partidário ★",
            fontsize=12, fontweight='bold', color='#fcd34d', ha='center',
            bbox=dict(boxstyle='round,pad=0.4', facecolor='#0f172a', edgecolor='#f59e0b', alpha=0.9))

    # 4. Conjunto TV (Terceira Via / Antissistema / Despolarização) - Elipse Verde/Teal
    el_tv = patches.Ellipse((-1.5, -4.8), 13.0, 5.6, angle=-3, facecolor='#064e3b', alpha=0.35, edgecolor='#10b981', linewidth=2.5)
    ax.add_patch(el_tv)
    ax.text(-7.0, -7.0, "CONJUNTO TV\n(Terceira Via / Antissistema)", fontsize=13, fontweight='bold', color='#34d399')

    # --- INSERÇÃO DOS CANDIDATOS COM CARDS MODERNOS BEM ESPAÇADOS ---

    # D ∩ K (Direita com Centrão): Tarcísio, Caiado, Flávio, Ratinho Jr
    ax.text(-3.4, 0.8,
            "[ D ∩ K ] Direita com Centrão:\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            "• Tarcísio de Freitas (SP / Kassab / Credcesta)\n"
            "• Ronaldo Caiado (GO / Sulpol / Kassab Vice)\n"
            "• Flávio Bolsonaro (PL / 'Dark Horse' / Master)\n"
            "• Ratinho Júnior (PSD de Kassab)",
            fontsize=10, color='#ffffff', weight='bold',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='#1e293b', edgecolor='#60a5fa', alpha=0.95))

    # E ∩ K (Esquerda com Centrão): Lula, Simone Tebet
    ax.text(2.6, 0.8,
            "[ E ∩ K ] Esquerda com Centrão:\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            "• Lula (PT / R$ 50 bi em emendas / Motta)\n"
            "• Simone Tebet (MDB / Planejamento)",
            fontsize=10, color='#ffffff', weight='bold',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='#1e293b', edgecolor='#f87171', alpha=0.95))

    # D ∩ TV (Direita Antissistema Digital): Marçal e Renan Santos
    ax.text(-5.8, -3.2,
            "[ D ∩ TV ] Direita Insurgente:\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            "• Pablo Marçal (PRTB / Pegasus / Laudo)\n"
            "• Renan Santos (Missão / Bukele / TSE)",
            fontsize=10, color='#ffffff', weight='bold',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='#0f172a', edgecolor='#34d399', alpha=0.95))

    # D Puro (Fora do Centrão e da TV Radical): Romeu Zema
    ax.text(-8.8, 1.0,
            "[ D Puro ]\n"
            "• Romeu Zema (Novo)\n"
            "Liberal / Ficha Limpa\n"
            "Aumento Salarial 298%",
            fontsize=9.5, color='#93c5fd', weight='bold',
            bbox=dict(boxstyle='round,pad=0.4', facecolor='#0f172a', edgecolor='#3b82f6', alpha=0.9))

    # E Puro (Esquerda Anti-Lula/Anti-Centrão): Ciro Gomes
    ax.text(6.8, -0.8,
            "[ E ∩ TV ]\n"
            "• Ciro Gomes (PDT)\n"
            "Nacional-Desenvolvimentista\n"
            "Crítico de Lula e do Master",
            fontsize=9.5, color='#fca5a5', weight='bold',
            bbox=dict(boxstyle='round,pad=0.4', facecolor='#0f172a', edgecolor='#ef4444', alpha=0.9))

    # TV Pura (Despolarização Total / Saúde Mental): Augusto Cury
    ax.text(1.0, -4.8,
            "[ TV Pura ] Despolarizados:\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            "• Augusto Cury (Cury 70)\n"
            "19% no segmento Despolarizado (BTG Nexus)\n"
            "Gestão da Emoção / Omissão total STF",
            fontsize=10, color='#ffffff', weight='bold',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='#1e293b', edgecolor='#10b981', alpha=0.95))

    # Caixa de Conclusão Axiomática
    ax.text(0, -9.0,
            "★ TEOREMA DA POLARIZAÇÃO FAKE: (D ∩ K) ~ (E ∩ K)\n"
            "Enquanto a polarização ideológica simula um combate mortal entre Direita (D) e Esquerda (E),\n"
            "as duas máquinas convergem para o mesmo conjunto intermediário K (Centrão), nutrido pelo Banco Master e pelo orçamento secreto.",
            ha='center', va='center', fontsize=11, color='#f8fafc',
            bbox=dict(boxstyle='round,pad=0.6', facecolor='#1e293b', edgecolor='#f59e0b', alpha=0.95))

    plt.title("DIAGRAMA DE EULER II: O TABULEIRO PRESIDENCIAL BRASIL 2026\n"
              "Sobreposição dos Campos Ideológicos, a Captura do Centrão (Kassab) e a Terceira Via",
              fontsize=16, fontweight='bold', color='#fcd34d', pad=25)

    out_file = os.path.join(OUTPUT_DIR, "diagrama_2_candidatos_euler.png")
    plt.savefig(out_file, dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close()
    print(f"[+] Diagrama 2 salvo com sucesso em: {out_file}")

def gerar_diagrama_3_conluio():
    """Diagrama 3: A Teia de Conluio Institucional - Rede e Interseções de Interesses do Banco Master"""
    fig, ax = plt.subplots(figsize=(17, 13), facecolor='#0b0f19')
    ax.set_facecolor('#0b0f19')
    ax.set_xlim(-11, 11)
    ax.set_ylim(-11, 11)
    ax.axis('off')

    # Definição das 5 Cúpulas em círculo pentagonal expandido
    angles = np.linspace(0, 2*np.pi, 6)[:-1] + np.pi/10
    radius = 7.4

    coords = {}
    nodes = [
        ("BANCO MASTER\n(Daniel Vorcaro / Fabiano Zettel)", "#d97706", "#f59e0b"),
        ("CÚPULA STF\n(Alexandre de Moraes / Dias Toffoli)", "#7c3aed", "#a855f7"),
        ("CENTRÃO\n(Gilberto Kassab / Arthur Lira / Hugo Motta)", "#b45309", "#fbbf24"),
        ("CÚPULA PL / DIREITA\n(Flávio Bolsonaro / Nikolas Ferreira)", "#1d4ed8", "#3b82f6"),
        ("GOVERNO FEDERAL\n(Lula / Presidência / PT)", "#b91c1c", "#ef4444")
    ]

    for i, (name, bg, border) in enumerate(nodes):
        x = radius * np.cos(angles[i])
        y = radius * np.sin(angles[i])
        coords[i] = (x, y)

        el = patches.FancyBboxPatch((x-2.7, y-1.1), 5.4, 2.2,
                                    boxstyle="round,pad=0.35",
                                    facecolor=bg, alpha=0.55,
                                    edgecolor=border, linewidth=2.8)
        ax.add_patch(el)
        ax.text(x, y, name, ha='center', va='center', fontsize=11, fontweight='bold', color='#ffffff')

    # Nó Central: O Hiper-Conluio
    circle_center = patches.Circle((0, 0), 2.7, facecolor='#450a0a', alpha=0.9, edgecolor='#ef4444', linewidth=3.5, linestyle='--')
    ax.add_patch(circle_center)
    ax.text(0, 0,
            "★ O HIPER-CONLUIO ★\n"
            "(B ∩ J ∩ C ∩ P ∩ G)\n"
            "━━━━━━━━━━━━━━━\n"
            "PACTO DO SILÊNCIO\n"
            "Abafamento da CPI do Master\n"
            "no Senado para blindar\n"
            "Moraes, Flávio, Kassab e Lula\n"
            "simultaneamente!",
            ha='center', va='center', fontsize=10.5, fontweight='bold', color='#ffffff')

    # Linhas de conexão e valores de conluio
    def draw_link(idx1, idx2, text, pos_ratio=0.5, offset_x=0, offset_y=0, text_color='#fef08a'):
        x1, y1 = coords[idx1]
        x2, y2 = coords[idx2]
        ax.plot([x1, x2], [y1, y2], color='#475569', linestyle='-', linewidth=2.2, alpha=0.7, zorder=1)

        # Posição ponderada para o texto
        mx = x1 * (1 - pos_ratio) + x2 * pos_ratio + offset_x
        my = y1 * (1 - pos_ratio) + y2 * pos_ratio + offset_y
        ax.text(mx, my, text, ha='center', va='center', fontsize=9.2, fontweight='bold',
                color=text_color,
                bbox=dict(boxstyle='round,pad=0.45', facecolor='#0f172a', edgecolor='#94a3b8', alpha=0.96),
                zorder=3)

    # Master (0) ∩ STF (1): R$ 131 mi Barci (lado direito superior)
    draw_link(0, 1, "R$ 131 mi em Contratos\nEscritório Viviane Barci (STF)", pos_ratio=0.5, offset_x=2.2, offset_y=0.4, text_color='#c084fc')

    # Master (0) ∩ PL (3): R$ 131 mi Dark Horse + Jatinhos (lado direito inferior)
    draw_link(0, 3, "R$ 131 mi 'Dark Horse' (Flávio)\n+ Jatinhos e Caronas (Nikolas)", pos_ratio=0.33, offset_x=2.0, offset_y=-1.6, text_color='#93c5fd')

    # Master (0) ∩ Centrão (2): Propina Credcesta (topo do círculo central, ligeiramente à direita)
    draw_link(0, 2, "R$ 5 mi Propina Tarcísio/Bolsonaro\n+ R$ 10 mi Caixa 2 PSD (Kassab)", pos_ratio=0.55, offset_x=1.1, offset_y=2.0, text_color='#fde047')

    # Centrão (2) ∩ Governo (4): Emendas R$ 50 bi (diagonal inferior esquerda)
    draw_link(2, 4, "R$ 50 bi em Emendas Orçamentárias\n+ Controle da Câmara e Senado", pos_ratio=0.30, offset_x=0.2, offset_y=-2.3, text_color='#fca5a5')

    # STF (1) ∩ PL (3): Trégua Judicial e Negociação de Vagas (lado esquerdo superior, mais alto e à esquerda)
    draw_link(1, 3, "Negociação de Vagas no STF\n& Apoio ao Filme Trump", pos_ratio=0.30, offset_x=-2.2, offset_y=2.2, text_color='#e2e8f0')

    # Centrão (2) ∩ PL (3): Apoio tácito regional (lateral externa esquerda)
    draw_link(2, 3, "Chapa Tarcísio/Kassab em SP\n& Apoio à Vice de Caiado", pos_ratio=0.5, offset_x=-2.6, offset_y=0.2, text_color='#cbd5e1')

    # Governo (4) ∩ STF (1): Blindagem Ministerial (lateral direita)
    draw_link(4, 1, "Blindagem de Juscelino Filho\n& Arquivamento de Ações", pos_ratio=0.45, offset_x=2.1, offset_y=0.6, text_color='#fca5a5')

    # Título do Diagrama
    plt.title("DIAGRAMA DE CONJUNTO III: A TEIA DO HIPER-CONLUIO INSTITUCIONAL (2026)\n"
              "Mapeamento Topológico de Repasses, Propinas e Interesses Cruzados do Banco Master",
              fontsize=16, fontweight='bold', color='#ef4444', pad=25)

    # Nota explicativa inferior
    ax.text(0, -9.8,
            "★ FUNDAMENTAÇÃO MATEMÁTICA E CRIMINAL: B ∩ J ∩ C ∩ P ∩ G ≠ ∅\n"
            "O cruzamento das investigações da PF (Compliance Zero) com as delações de Daniel Vorcaro e os contratos contratuais periciados\n"
            "comprova que não há antagonismo real entre as cúpulas: o mesmo capital financeiro irriga e neutraliza todos os polos do poder.",
            ha='center', va='center', fontsize=11, color='#f1f5f9',
            bbox=dict(boxstyle='round,pad=0.6', facecolor='#1e293b', edgecolor='#ef4444', alpha=0.95))

    out_file = os.path.join(OUTPUT_DIR, "diagrama_3_conluio_institucional_venn.png")
    plt.savefig(out_file, dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close()
    print(f"[+] Diagrama 3 salvo com sucesso em: {out_file}")

if __name__ == "__main__":
    print("[*] Iniciando renderização dos diagramas visuais em alta resolução...")
    gerar_diagrama_1_temas()
    gerar_diagrama_2_candidatos()
    gerar_diagrama_3_conluio()
    print("[+] Todos os diagramas foram gerados com sucesso!")

