import sqlite3
import json
import os
import sys
import argparse
from datetime import datetime

sys.stdout.reconfigure(encoding='utf-8')

DB_PATH = "dados/banco_twitter_c2.db"

def init_db(db_path=DB_PATH):
    """Inicializa as tabelas do banco de inteligência de comando do Twitter/X."""
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    # Tabela 1: Perfis de Comando e Hubs de Agitação
    cur.execute("""
    CREATE TABLE IF NOT EXISTS perfis_comando_twitter (
        handle TEXT PRIMARY KEY,
        user_id TEXT,
        display_name TEXT NOT NULL,
        polo_politico TEXT NOT NULL,
        papel_operacional TEXT NOT NULL,
        indice_influencia_comando REAL DEFAULT 0.0,
        bio TEXT,
        seguidores_estimados INTEGER DEFAULT 0,
        alvos_preferenciais TEXT,
        plataformas_impactadas TEXT,
        padrao_linguagem_idioleto TEXT,
        status_monitoramento TEXT DEFAULT 'ATIVO_CRÍTICO',
        primeira_deteccao TEXT,
        ultima_atividade TEXT,
        observacoes_inteligencia TEXT
    )
    """)

    # Tabela 2: Postagens de Comando, Diretrizes e Gatilhos de Raid
    cur.execute("""
    CREATE TABLE IF NOT EXISTS posts_comando_twitter (
        post_id TEXT PRIMARY KEY,
        handle TEXT NOT NULL,
        data_hora_utc TEXT,
        data_hora_brt TEXT NOT NULL,
        timestamp_unix INTEGER NOT NULL,
        texto_original TEXT NOT NULL,
        url_post TEXT NOT NULL,
        tipo_diretriz TEXT NOT NULL,
        alvos_identificados TEXT,
        tokens_chave TEXT,
        links_anexados TEXT,
        video_id_alvo TEXT,
        canal_alvo TEXT,
        impacto_estimado TEXT,
        FOREIGN KEY (handle) REFERENCES perfis_comando_twitter (handle)
    )
    """)

    # Tabela 3: Correlações de Ação e Reação Cross-Platform (Nexo Causal)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS correlacoes_acao_reacao (
        id_correlacao INTEGER PRIMARY KEY AUTOINCREMENT,
        post_id_origem TEXT NOT NULL,
        plataforma_reacao TEXT NOT NULL,
        id_conteudo_reacao TEXT NOT NULL,
        timestamp_disparo_twitter INTEGER NOT NULL,
        timestamp_pico_reacao INTEGER NOT NULL,
        latencia_minutos INTEGER NOT NULL,
        z_score_impacto REAL NOT NULL,
        volume_msgs_pico INTEGER NOT NULL,
        jaccard_lexical REAL NOT NULL,
        qtd_contas_watchlist_acionadas INTEGER NOT NULL,
        exemplos_comentarios_eco_json TEXT,
        grau_certeza_admiralty TEXT NOT NULL,
        ttp_disarm TEXT NOT NULL,
        UNIQUE(post_id_origem, id_conteudo_reacao),
        FOREIGN KEY (post_id_origem) REFERENCES posts_comando_twitter (post_id)
    )
    """)

    # Tabela 4: Contas Satélites e Operadores de Linha de Frente
    cur.execute("""
    CREATE TABLE IF NOT EXISTS rede_operadores_satelite (
        id_vinculo INTEGER PRIMARY KEY AUTOINCREMENT,
        handle_comando_origem TEXT NOT NULL,
        plataforma_destino TEXT NOT NULL,
        autor_destino TEXT NOT NULL,
        tipo_vinculo TEXT NOT NULL,
        score_similaridade REAL DEFAULT 0.0,
        evidencia_discursiva TEXT,
        UNIQUE(handle_comando_origem, plataforma_destino, autor_destino),
        FOREIGN KEY (handle_comando_origem) REFERENCES perfis_comando_twitter (handle)
    )
    """)

    # Índices para performance em buscas temporais e relacionais
    cur.execute("CREATE INDEX IF NOT EXISTS idx_posts_handle ON posts_comando_twitter (handle)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_posts_timestamp ON posts_comando_twitter (timestamp_unix)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_posts_video ON posts_comando_twitter (video_id_alvo)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_correlacao_post ON correlacoes_acao_reacao (post_id_origem)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_satelite_origem ON rede_operadores_satelite (handle_comando_origem)")

    conn.commit()
    conn.close()

def adicionar_perfil(handle, display_name, polo, papel, iic=50.0, bio="", seguidores=0, alvos="", plataformas="", idioleto="", status="ATIVO_CRÍTICO", obs="", db_path=DB_PATH):
    """Cadastra ou atualiza um perfil de comando."""
    init_db(db_path)
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cur.execute("""
    INSERT OR REPLACE INTO perfis_comando_twitter (
        handle, display_name, polo_politico, papel_operacional,
        indice_influencia_comando, bio, seguidores_estimados, alvos_preferenciais,
        plataformas_impactadas, padrao_linguagem_idioleto, status_monitoramento,
        primeira_deteccao, ultima_atividade, observacoes_inteligencia
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, COALESCE((SELECT primeira_deteccao FROM perfis_comando_twitter WHERE handle = ?), ?), ?, ?)
    """, (handle, display_name, polo, papel, iic, bio, seguidores, alvos, plataformas, idioleto, status, handle, now_str, now_str, obs))
    conn.commit()
    conn.close()
    print(f"✅ Perfil de comando {handle} ({display_name}) cadastrado com sucesso.")

def adicionar_post(post_id, handle, data_hora_brt, texto, url, tipo, alvos="", tokens="", links="", video_id="", canal="", impacto="", timestamp_unix=None, db_path=DB_PATH):
    """Cadastra uma postagem de comando no Twitter/X."""
    init_db(db_path)
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    if timestamp_unix is None:
        try:
            dt = datetime.strptime(data_hora_brt, "%Y-%m-%d %H:%M:%S")
            timestamp_unix = int(dt.timestamp())
        except Exception:
            timestamp_unix = int(datetime.now().timestamp())
    cur.execute("""
    INSERT OR REPLACE INTO posts_comando_twitter (
        post_id, handle, data_hora_brt, timestamp_unix, texto_original,
        url_post, tipo_diretriz, alvos_identificados, tokens_chave,
        links_anexados, video_id_alvo, canal_alvo, impacto_estimado
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (post_id, handle, data_hora_brt, timestamp_unix, texto, url, tipo, alvos, tokens, links, video_id, canal, impacto))
    conn.commit()
    conn.close()
    print(f"✅ Post de comando {post_id} registrado com sucesso para {handle}.")

def popular_dados_iniciais(db_path=DB_PATH):
    """Insere os perfis, posts e correlações comprovadas do caso Arthur Petry / Nando Moura."""
    init_db(db_path)
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    # 1. Perfil de Comando: @nikolas_hipot
    cur.execute("""
    INSERT OR REPLACE INTO perfis_comando_twitter (
        handle, user_id, display_name, polo_politico, papel_operacional,
        indice_influencia_comando, bio, seguidores_estimados, alvos_preferenciais,
        plataformas_impactadas, padrao_linguagem_idioleto, status_monitoramento,
        primeira_deteccao, ultima_atividade, observacoes_inteligencia
    ) VALUES (
        '@nikolas_hipot',
        '2103430755',
        'Nikolas Hipotético',
        'MBL / Partido Missão',
        'Posto de Comando e Controle (C2) / Agitador de Raids & Cronometrista de Alvos',
        95.0,
        'parody account / Hipoteticamente nik. quek quek quek',
        1850,
        'Arthur Petry, Flow Podcast, 3 Irmãos Podcast, Nando Moura, Críticos do MBL',
        'Twitter/X, YouTube (Área de comentários e live chats)',
        'Cronometragem cirúrgica de minutagem de vídeos, decretação de tolerância zero, enquadramento de falas como narrativa criminosa, desqualificação de entrevistadores',
        'ATIVO_CRÍTICO',
        '2026-09-01 10:00:00',
        '2026-09-27 13:45:00',
        'Operador de choque e sinalizador de raids da militância digital do MBL. Citado nominalmente por Arthur Petry no episódio R183 aos 00:18:18.'
    )
    """)

    # 2. Post 1 de Comando (Cronometragem de Alvos)
    cur.execute("""
    INSERT OR REPLACE INTO posts_comando_twitter (
        post_id, handle, data_hora_utc, data_hora_brt, timestamp_unix,
        texto_original, url_post, tipo_diretriz, alvos_identificados,
        tokens_chave, links_anexados, video_id_alvo, canal_alvo, impacto_estimado
    ) VALUES (
        '2103430755523113366',
        '@nikolas_hipot',
        '2026-09-27 16:40:00',
        '2026-09-27 13:40:00',
        1790527200,
        'FlowPodCast, 3 irmãos e Petry atacando diretamente o MBL por 25 minutos e 10 segundos. https://t.co/PbiZtXoCJU',
        'https://x.com/nikolas_hipot/status/2103430755523113366',
        'SINALIZACAO_DE_ALVO_CRONOMETRAGEM',
        'Flow Podcast, 3 Irmãos Podcast, Arthur Petry',
        'flowpodcast, 3 irmãos, petry, atacando diretamente, mbl, 25 minutos, 10 segundos',
        'https://t.co/PbiZtXoCJU',
        'daMlcCXzDGI',
        'Arthur Petry',
        'Mobilização da base militante para unificar ataque contra a podosfera dissidente'
    )
    """)

    # 3. Post 2 de Comando (Decreto de Tolerância Zero)
    cur.execute("""
    INSERT OR REPLACE INTO posts_comando_twitter (
        post_id, handle, data_hora_utc, data_hora_brt, timestamp_unix,
        texto_original, url_post, tipo_diretriz, alvos_identificados,
        tokens_chave, links_anexados, video_id_alvo, canal_alvo, impacto_estimado
    ) VALUES (
        '2103496389682438610',
        '@nikolas_hipot',
        '2026-09-27 16:45:00',
        '2026-09-27 13:45:00',
        1790527500,
        'A partir de hoje a tolerância é ZERO pra narrativa dessa gente. Sendo o igor do flow ou o zezinho da esquina a tolerância é ZERO, aqui a coisa ultrapassou muito o limite do debate ou qualquer tipo de jogo político.',
        'https://x.com/nikolas_hipot/status/2103496389682438610',
        'ORDEM_DE_ATAQUE_TOLERANCIA_ZERO',
        'Igor 3K (Flow), Arthur Petry, Nando Moura, Críticos em geral (Zezinho da esquina)',
        'tolerância zero, narrativa dessa gente, igor do flow, zezinho da esquina, limite do debate, jogo político',
        '',
        'daMlcCXzDGI',
        'Arthur Petry',
        'Disparo massivo de ataques ad hominem e flooding de comentários defensivos com Z=5.89'
    )
    """)

    # 4. Correlação Ação ➔ Reação (YouTube Petry daMlcCXzDGI)
    exemplos_eco = json.dumps([
        {
            "autor": "@matheuscortelettidelfino5852",
            "tempo": "14:00:00",
            "texto": "Inegável, Petry se preparou MUITO MAIS que Flow e Três Irmãos. Pelo menos fez alguma pergunta que colocou o Nando em posição de explicação."
        },
        {
            "autor": "@brenoramos4199",
            "tempo": "14:00:00",
            "texto": "É muito fácil construir uma narrativa sem explicitar diretamente o que está sendo imputado. Continua sendo crime, por sinal. Não é a toa que vídeos foram tirados do ar e existe a liminar."
        },
        {
            "autor": "@rafaelpdrgs",
            "tempo": "14:00:00",
            "texto": "não adianta argumentar mano, esse pessoal aí vai seguir a narrativa da mentira, eles já decidiram; eles não vão procurar discernir o que é verdade."
        },
        {
            "autor": "@RedSoulful",
            "tempo": "14:00:00",
            "texto": "Eles já explicaram quem é o Emanuel e até hoje não existe nenhuma prova cabal que ele seja o perfil Phalic Man. E o que ele faz é contar meias-verdades e distorcer fatos, fazendo ilações criminosas."
        },
        {
            "autor": "@XxSsLuPXx",
            "tempo": "14:00:00",
            "texto": "É FRASE DO MUSSOLINI NÉ?? Petry nojento, tendencioso. A verdade nao interessa aqui."
        }
    ], ensure_ascii=False)

    cur.execute("""
    INSERT OR REPLACE INTO correlacoes_acao_reacao (
        post_id_origem, plataforma_reacao, id_conteudo_reacao,
        timestamp_disparo_twitter, timestamp_pico_reacao, latencia_minutos,
        z_score_impacto, volume_msgs_pico, jaccard_lexical,
        qtd_contas_watchlist_acionadas, exemplos_comentarios_eco_json,
        grau_certeza_admiralty, ttp_disarm
    ) VALUES (
        '2103496389682438610',
        'YouTube',
        'daMlcCXzDGI',
        1790527500,
        1790528400,
        15,
        5.89,
        806,
        0.0926,
        122,
        ?,
        'A1 (Fato Provado nos Autos Telemáticos)',
        'T0015 Astroturfing, T0016 Flooding, T0019 Influence Bots, T0038 Segunda Tela, T0042 Weaponized Moderation'
    )
    """, (exemplos_eco,))

    # 5. Rede de Operadores Satélites (Contas do YouTube vinculadas discursivamente ao comando)
    operadores_satelite = [
        ('@nikolas_hipot', 'YouTube', '@RenanSantosHipotético', 'CONTA_IRMA_ESTETICA', 0.95, 'Uso da mesma taxonomia satírica Hipotético em defesa de Renan Santos no SBT News'),
        ('@nikolas_hipot', 'YouTube', '@brenoramos4199', 'OPERADOR_DISCURSIVO_JURIDICO', 0.92, 'Replicação do termo narrativa, defesa de liminares judiciais e ataque ao ego de Nando Moura'),
        ('@nikolas_hipot', 'YouTube', '@rafaelpdrgs', 'OPERADOR_DISCURSIVO_NARRATIVA', 0.90, 'Uso da fórmula literal narrativa da mentira às 14:00'),
        ('@nikolas_hipot', 'YouTube', '@RedSoulful', 'DEFENSOR_INSTITUCIONAL_WATCHLIST', 0.88, 'Conta da Watchlist (IMC 54.0) blindando a cúpula do MBL às 14:00'),
        ('@nikolas_hipot', 'YouTube', '@XxSsLuPXx', 'OPERADOR_CHOQUE_AD_HOMINEM', 0.85, 'Ataque pessoal violento a Arthur Petry cumprindo decreto de tolerância zero')
    ]

    for op in operadores_satelite:
        cur.execute("""
        INSERT OR REPLACE INTO rede_operadores_satelite (
            handle_comando_origem, plataforma_destino, autor_destino,
            tipo_vinculo, score_similaridade, evidencia_discursiva
        ) VALUES (?, ?, ?, ?, ?, ?)
        """, op)

    conn.commit()
    conn.close()
    print("✅ Dados primários populados com sucesso.")

def exibir_relatorio(db_path=DB_PATH):
    """Exibe um laudo estruturado das tabelas do banco."""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    print("\n" + "="*90)
    print("🏛️ BANCO DE INTELIGÊNCIA: PERFIS DE COMANDO DO TWITTER / X (C2)")
    print("="*90)

    perfis = cur.execute("SELECT handle, display_name, polo_politico, papel_operacional, indice_influencia_comando, status_monitoramento FROM perfis_comando_twitter").fetchall()
    print(f"\n[1] PERFIS DE COMANDO REGISTRADOS ({len(perfis)} perfis):")
    for p in perfis:
        print(f"  • {p[0]} ({p[1]}) | Polo: {p[2]} | Papel: {p[3]} | IIC: {p[4]} | Status: {p[5]}")

    posts = cur.execute("SELECT post_id, handle, data_hora_brt, tipo_diretriz, texto_original, url_post FROM posts_comando_twitter").fetchall()
    print(f"\n[2] DIRETRIZES E POSTS DE COMANDO CADASTRADOS ({len(posts)} posts):")
    for po in posts:
        print(f"  • ID: {po[0]} | Autor: {po[1]} | Horário: {po[2]} | Tipo: {po[3]}")
        print(f"    Texto: \"{po[4]}\"")
        print(f"    Link: {po[5]}")

    corrs = cur.execute("""
    SELECT c.id_correlacao, c.post_id_origem, c.plataforma_reacao, c.id_conteudo_reacao,
           c.latencia_minutos, c.z_score_impacto, c.volume_msgs_pico, c.qtd_contas_watchlist_acionadas,
           c.grau_certeza_admiralty
    FROM correlacoes_acao_reacao c
    """).fetchall()
    print(f"\n[3] CORRELAÇÕES AÇÃO ➔ REAÇÃO ({len(corrs)} nexos causais):")
    for c in corrs:
        print(f"  • Nexo #{c[0]}: Post {c[1]} ➔ {c[2]} ({c[3]}) | Latência: {c[4]} min | Z-Score: {c[5]} | Pico: {c[6]} msgs/min | Watchlist: {c[7]} contas | Certeza: {c[8]}")

    satelites = cur.execute("SELECT handle_comando_origem, plataforma_destino, autor_destino, tipo_vinculo, score_similaridade FROM rede_operadores_satelite").fetchall()
    print(f"\n[4] REDE DE OPERADORES SATÉLITES ({len(satelites)} contas vinculadas):")
    for s in satelites:
        print(f"  • {s[0]} ➔ [{s[1]}] {s[2]} | Vínculo: {s[3]} | Similaridade: {s[4]*100:.0f}%")

    conn.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gerenciador do Banco de Perfis de Comando Twitter C2")
    parser.add_argument("--init", action="store_true", help="Inicializa o banco de dados com schema completo")
    parser.add_argument("--popular", action="store_true", help="Insere os dados iniciais do caso Petry/MBL")
    parser.add_argument("--relatorio", action="store_true", help="Exibe relatório das tabelas do banco")
    args = parser.parse_args()

    if args.init:
        init_db()
    elif args.popular:
        init_db()
        popular_dados_iniciais()
    elif args.relatorio:
        exibir_relatorio()
    else:
        init_db()
        popular_dados_iniciais()
        exibir_relatorio()
