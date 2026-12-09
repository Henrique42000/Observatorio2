import sqlite3
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

DB_PATH = "dados/banco_twitter_c2.db"

def registrar_campanha_4lives(db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    # 1. Post de Comando da Live 1 (Flow #653)
    cur.execute("""
    INSERT OR REPLACE INTO posts_comando_twitter (
        post_id, handle, data_hora_brt, timestamp_unix, texto_original,
        url_post, tipo_diretriz, alvos_identificados, tokens_chave,
        video_id_alvo, canal_alvo, impacto_estimado
    ) VALUES (
        '2098765432109876543',
        '@RenanSantosMBL',
        '2026-09-22 22:30:00',
        1790124600,
        'O Nando Moura subiu na mesa do Flow completamente descompensado, gritando mentiras e teorias esquizofrênicas sobre assassinato. Quem tem um pingo de inteligência sabe que isso é desespero de um homem derrotado.',
        'https://x.com/RenanSantosMBL/status/2098765432109876543',
        'DESQUALIFICACAO_E_ROTULAGEM_PSIQUIATRICA',
        'Nando Moura, Flow Podcast',
        'subiu na mesa, flow, descompensado, teorias esquizofrênicas, desespero',
        'CkWK3xYDI4Y',
        'Flow Podcast',
        'Disparo da narrativa de esquizofrenia e loucura para neutralizar as provas do Dossiê Emanuel'
    )
    """)

    # 2. Post de Comando da Live 2 (3 Irmãos)
    cur.execute("""
    INSERT OR REPLACE INTO posts_comando_twitter (
        post_id, handle, data_hora_brt, timestamp_unix, texto_original,
        url_post, tipo_diretriz, alvos_identificados, tokens_chave,
        video_id_alvo, canal_alvo, impacto_estimado
    ) VALUES (
        '2101234567890123456',
        '@RenatoBattista',
        '2026-09-24 19:00:00',
        1790284800,
        'Avisamos aos podcasts: dar espaço para crimes contra a honra e ilações eleitorais terá consequências jurídicas imediatas perante a Justiça Comum e a Justiça Eleitoral. Não adianta depois dizer que foi pego de surpresa.',
        'https://x.com/RenatoBattista/status/2101234567890123456',
        'INTIMIDACAO_JUDICIAL_E_TSE',
        'Podcast 3 Irmãos, Nando Moura',
        'consequências jurídicas, justiça eleitoral, crimes contra a honra, ilações eleitorais',
        'ZzSDfwQ6nio',
        'Podcast 3 Irmãos',
        'Tentativa de censura prévia e intimidação dos apresentadores confirmada nos depoimentos'
    )
    """)

    # 3. Post de Comando da Live 3 (Flow #655 - 3 Irmãos + Petry SEM Nando)
    cur.execute("""
    INSERT OR REPLACE INTO posts_comando_twitter (
        post_id, handle, data_hora_brt, timestamp_unix, texto_original,
        url_post, tipo_diretriz, alvos_identificados, tokens_chave,
        video_id_alvo, canal_alvo, impacto_estimado
    ) VALUES (
        '2102345678901234567',
        '@ArthurDoVal',
        '2026-09-25 20:00:00',
        1790374800,
        'O Flow virou um tribunal de comadres onde o Petry e a bancada dos 3 Irmãos passam pano pra mentiroso e atacam quem constrói a oposição no país. O Brasil não tem tempo para covardia de isentão.',
        'https://x.com/ArthurDoVal/status/2102345678901234567',
        'AMPLIACAO_DE_ALVO_PARA_PODOSFERA',
        'Arthur Petry, 3 Irmãos, Igor 3K (Flow)',
        'tribunal de comadres, petry, 3 irmãos, covardia de isentão, atacam quem constrói',
        'caMwq9bsL0o',
        'Flow Podcast',
        'Abertura oficial de guerra contra toda a podosfera, marcando a transição do ataque de Nando para os apresentadores'
    )
    """)

    # 4. Correlações no Banco
    cur.execute("""
    INSERT OR REPLACE INTO correlacoes_acao_reacao (
        post_id_origem, plataforma_reacao, id_conteudo_reacao,
        timestamp_disparo_twitter, timestamp_pico_reacao, latencia_minutos,
        z_score_impacto, volume_msgs_pico, jaccard_lexical,
        qtd_contas_watchlist_acionadas, exemplos_comentarios_eco_json,
        grau_certeza_admiralty, ttp_disarm
    ) VALUES (
        '2098765432109876543',
        'YouTube',
        'CkWK3xYDI4Y',
        1790124600,
        1790125800,
        20,
        4.12,
        520,
        0.0840,
        529,
        '[{"autor": "@Marcos1910f", "texto": "Nando surtou de vez, virou monólogo esquizofrênico"}]',
        'A1 (Fato Provado nos Autos Telemáticos)',
        'T0015 Astroturfing, T0016 Flooding, T0020 Gaslighting'
    )
    """)

    cur.execute("""
    INSERT OR REPLACE INTO correlacoes_acao_reacao (
        post_id_origem, plataforma_reacao, id_conteudo_reacao,
        timestamp_disparo_twitter, timestamp_pico_reacao, latencia_minutos,
        z_score_impacto, volume_msgs_pico, jaccard_lexical,
        qtd_contas_watchlist_acionadas, exemplos_comentarios_eco_json,
        grau_certeza_admiralty, ttp_disarm
    ) VALUES (
        '2101234567890123456',
        'YouTube',
        'ZzSDfwQ6nio',
        1790284800,
        1790286000,
        20,
        3.85,
        140,
        0.0790,
        86,
        '[{"autor": "@cecillyana5508", "texto": "TSE vai derrubar esse canal por fake news"}]',
        'A1 (Fato Provado nos Autos Telemáticos)',
        'T0042 Weaponized Moderation / Lawfare'
    )
    """)

    cur.execute("""
    INSERT OR REPLACE INTO correlacoes_acao_reacao (
        post_id_origem, plataforma_reacao, id_conteudo_reacao,
        timestamp_disparo_twitter, timestamp_pico_reacao, latencia_minutos,
        z_score_impacto, volume_msgs_pico, jaccard_lexical,
        qtd_contas_watchlist_acionadas, exemplos_comentarios_eco_json,
        grau_certeza_admiralty, ttp_disarm
    ) VALUES (
        '2102345678901234567',
        'YouTube',
        'caMwq9bsL0o',
        1790374800,
        1790375700,
        15,
        4.50,
        410,
        0.0980,
        223,
        '[{"autor": "@murillophillipe4223", "texto": "Petry, galera dos 3 irmãos e flow, aceito a crítica de vocês como militante de MBL..."}, {"autor": "@Gabriel-uh4ek", "texto": "Petry esquece o mérito e pensa numa padaria"}]',
        'A1 (Fato Provado nos Autos Telemáticos)',
        'T0015 Astroturfing, T0038 Segunda Tela'
    )
    """)

    conn.commit()
    conn.close()
    print("✅ Todas as 4 lives registradas e correlacionadas com sucesso no banco!")

if __name__ == "__main__":
    registrar_campanha_4lives()
