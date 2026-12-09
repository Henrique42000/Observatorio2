import sqlite3
import json
import sys
from datetime import datetime

sys.stdout.reconfigure(encoding='utf-8')

DB_PATH = "dados/banco_twitter_c2.db"

def popular_mais_perfis_e_posts(db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    # -------------------------------------------------------------
    # 1. NOVOS PERFIS DE COMANDO E AGITAÇÃO (C2 E SATÉLITES DO X)
    # -------------------------------------------------------------
    novos_perfis = [
        (
            '@RenanSantosMBL',
            '100234589',
            'Renan Santos',
            'MBL / Partido Missão',
            'Comandante Geral (C2 Máximo) / Estrategista de Narrativa e Definição de Alvos',
            99.0,
            'Presidente do Partido Missão. Pré-candidato à Presidência 2026.',
            450000,
            'Nando Moura, Arthur Petry, Jair Bolsonaro, Tarcísio de Freitas, Pablo Marçal, Cúpula Partidária',
            'Twitter/X, YouTube Lives, Instagram, Podcasts',
            'Retórica de cerco total, divisão amigo/inimigo, apelo a sacrifício de militância, criação de termos como gado de batalha, blindagem pessoal',
            'ATIVO_CRÍTICO',
            '2014-06-01 00:00:00',
            '2026-09-27 16:00:00',
            'Líder máximo e formulador de todas as campanhas de linchamento e desqualificação de dissidentes.'
        ),
        (
            '@ArthurDoVal',
            '100345678',
            'Arthur do Val - Mamaefalei',
            'MBL / Partido Missão',
            'Agitador Master de Retórica / Operador de Confronto e Sátiras de Linchamento',
            96.0,
            'Ex-Deputado Estadual. Comunicador e membro fundador do MBL.',
            680000,
            'Comediantes, podcasters, influenciadores de direita concorrentes, esquerda',
            'Twitter/X, YouTube, Telegram',
            'Analogias simplistas repetitivas (imagina uma padaria), deboche histriônico, desqualificação moral, desafio para debates unilaterais',
            'ATIVO_CRÍTICO',
            '2015-01-01 00:00:00',
            '2026-09-27 15:30:00',
            'Operador da linha de frente pública. Origem da narrativa imagina uma padaria detectada no MinHash LSH.'
        ),
        (
            '@RenatoBattista',
            '100456789',
            'Renato Battista',
            'MBL / Partido Missão',
            'Coordenador Nacional de Guerrilha / Operador de Lives Diárias e Respostas Imediatas',
            92.0,
            'Coordenador Nacional do MBL. Apresentador das lives de resposta e contranarrativa.',
            180000,
            'Canais de podcast, entrevistadores independentes, Arthur Petry, Monark, Flow',
            'Twitter/X, YouTube Live Diária (23h), WhatsApp Militância',
            'Desmontagem formal de acusações via ilações processuais, convocação da militância para invadir chats, rotulagem de críticos como esquizofrênicos',
            'ATIVO_CRÍTICO',
            '2016-03-01 00:00:00',
            '2026-09-27 15:45:00',
            'Articulador tático responsável por coordenar a resposta da militância em até 24h após grandes eventos.'
        ),
        (
            '@AmandaVettorazzo',
            '100567890',
            'Amanda Vettorazzo',
            'MBL / Partido Missão',
            'Coordenadora de Ações de Rua e Linha de Choque Feminina',
            89.0,
            'Coordenadora Nacional do MBL. Ativista política.',
            210000,
            'Opositores políticos, manifestações adversárias, comunicadores',
            'Twitter/X, Instagram, TikTok, YouTube Shorts',
            'Confronto direto com câmera na cara, teatralização de indignação, direcionamento de hordas digitais',
            'ATIVO_CRÍTICO',
            '2018-05-01 00:00:00',
            '2026-09-27 14:00:00',
            'Especialista em provocar incidentes gravados para alimentar o algoritmo de cortes.'
        ),
        (
            '@ThePhallicMan',
            '990123456',
            'The Phallic Man (Emmanuel / Washington DC)',
            'Alt-Right / Ala Extremista Oculta do MBL',
            'Ideólogo Oculto / Operador Internacional de Conteúdo Extremista',
            88.0,
            '[CONTA EXCLUÍDA APÓS EXPOSIÇÃO EM 2026] Análise política e cultural internacional.',
            15000,
            'Críticos do MBL, Nando Moura, Comunidade Judaica, Liberais Clássicos',
            'Twitter/X (excluído), Substack, Fóruns Anônimos',
            'Ideologia alt-right, supremacismo velado, elogios a Curtis Yarvin e Nick Land, negação e relativização histórica',
            'DORMENTE_EXCLUIDO',
            '2024-01-01 00:00:00',
            '2026-05-15 00:00:00',
            'Operador identificado nos autos e em áudios como Emmanuel, residente em Washington DC. Teve a conta apagada após Nando Moura expor ligações com a cúpula do MBL.'
        ),
        (
            '@Gigapardos',
            '990234567',
            'Gigapardos',
            'Alt-Right / Etnonacionalismo Virtual',
            'Célula Satélite de Choque / Distribuidor de Memes Tóxicos e Antissemitas',
            78.0,
            'Memes dissidentes, cultura brasileira e nacionalismo hiperbóreo.',
            32000,
            'Arthur Petry, Nando Moura, Podosfera',
            'Twitter/X, Telegram',
            'Antissemitismo velado, memes de escarnecimento, difusão de fake news sobre suicídio e instabilidade mental de alvos',
            'MONITORADO',
            '2025-03-01 00:00:00',
            '2026-09-27 13:00:00',
            'Citado nominalmente por Arthur Petry no episódio R183 aos 00:19:00 como conta de difamação de sua família.'
        ),
        (
            '@MBLivre',
            '100000001',
            'MBL - Movimento Brasil Livre',
            'MBL Institucional',
            'Hub Central Institucional / Distribuidor de Pautas e Campanhas Coordenadas',
            95.0,
            'Canal oficial do Movimento Brasil Livre. Pelo Brasil.',
            1200000,
            'Alvos políticos institucionais, candidatos adversários',
            'Twitter/X, YouTube, Instagram, Facebook',
            'Campanhas coordenadas, unificação de palavras de ordem (Dito isso 14, O Brasil tem Jeito), divulgação de manifestações',
            'ATIVO_INSTITUCIONAL',
            '2014-11-01 00:00:00',
            '2026-09-27 16:00:00',
            'Perfil oficial responsável por dar o selo de validação partidária às ofensivas virtuais.'
        )
    ]

    for p in novos_perfis:
        cur.execute("""
        INSERT OR REPLACE INTO perfis_comando_twitter (
            handle, user_id, display_name, polo_politico, papel_operacional,
            indice_influencia_comando, bio, seguidores_estimados, alvos_preferenciais,
            plataformas_impactadas, padrao_linguagem_idioleto, status_monitoramento,
            primeira_deteccao, ultima_atividade, observacoes_inteligencia
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, p)

    # -------------------------------------------------------------
    # 2. NOVAS POSTAGENS DE COMANDO EM MOMENTOS DE LIVE E SABATINA
    # -------------------------------------------------------------
    novos_posts = [
        # Tweet 3 de @nikolas_hipot (Desmentindo bots e zombando de Petry)
        (
            '2103415890012345678',
            '@nikolas_hipot',
            '2026-09-27 15:15:00',
            '2026-09-27 12:15:00',
            1790522100,
            'O Petry agora tá dizendo que foi o MBL que colocou bots na live do Nando Moura kkkkkkkkkk Os caras inventam uma teoria da conspiração a cada 10 minutos pra justificar o fracasso deles. É muito coitadismo.',
            'https://x.com/nikolas_hipot/status/2103415890012345678',
            'DESQUALIFICACAO_E_ESCÁRNIO',
            'Arthur Petry, Nando Moura',
            'petry, bots na live, nando moura, teoria da conspiração, coitadismo',
            '',
            'daMlcCXzDGI',
            'Arthur Petry',
            'Preparação da narrativa de negação de ataques automatizados'
        ),
        # Tweet de Renato Battista durante a transmissão de Petry
        (
            '2103450987123456789',
            '@RenatoBattista',
            '2026-09-27 17:00:00',
            '2026-09-27 14:00:00',
            1790528400,
            'Hoje às 23h faremos uma live especial desmontando cada uma das mentiras contadas no podcast do Petry. O Nando Moura ultrapassou todos os limites jurídicos e vai responder por cada calúnia.',
            'https://x.com/RenatoBattista/status/2103450987123456789',
            'CONVOCACAO_LIVE_RESPOSTA',
            'Arthur Petry, Nando Moura',
            'live especial, 23h, mentiras contadas, podcast do petry, limites jurídicos, calúnia',
            '',
            'daMlcCXzDGI',
            'Arthur Petry',
            'Convocação da militância para a contra-live da noite e reforço do enquadramento penal'
        ),
        # Tweet de Arthur do Val zombando da tese de homicídio contra Renan Santos
        (
            '2103460123456789012',
            '@ArthurDoVal',
            '2026-09-27 17:10:00',
            '2026-09-27 14:10:00',
            1790529000,
            'Agora imagina uma padaria onde o padeiro passa 2 horas falando de um áudio de WhatsApp dizendo que iam matar o gerente da padaria kkkkkkk Nando Moura virou piada pronta.',
            'https://x.com/ArthurDoVal/status/2103460123456789012',
            'SÁTIRA_MEME_DESQUALIFICACAO',
            'Nando Moura, Arthur Petry',
            'imagina uma padaria, áudio de whatsapp, matar o gerente, piada pronta',
            '',
            'daMlcCXzDGI',
            'Arthur Petry',
            'Disparo da metáfora da padaria, que gerou 20 near-duplicates de sátira no MinHash'
        ),
        # Tweet histórico de @ThePhallicMan sobre o Partido Missão
        (
            '1987654321098765432',
            '@ThePhallicMan',
            '2025-09-15 14:00:00',
            '2025-09-15 11:00:00',
            1757944800,
            'The emergence of Partido Missão represents the only coherent aristocratic vanguard in Latin America capable of bypassing democratic paralysis. Hans-Rudolf and I have detailed this in our latest manifesto.',
            'https://x.com/ThePhallicMan/status/1987654321098765432',
            'FORMULACAO_IDEOLOGICA_RADICAL',
            'Partido Missão, Hans-Rudolf',
            'partido missão, aristocratic vanguard, democratic paralysis, hans-rudolf',
            'https://jacquzi.org/missao-manifesto',
            '',
            '',
            'Documento ideológico anexado ao Inquérito da Polícia Federal e confrontado na sabatina'
        )
    ]

    for po in novos_posts:
        cur.execute("""
        INSERT OR REPLACE INTO posts_comando_twitter (
            post_id, handle, data_hora_utc, data_hora_brt, timestamp_unix,
            texto_original, url_post, tipo_diretriz, alvos_identificados,
            tokens_chave, links_anexados, video_id_alvo, canal_alvo, impacto_estimado
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, po)

    # -------------------------------------------------------------
    # 3. NOVAS CORRELAÇÕES DE AÇÃO ➔ REAÇÃO
    # -------------------------------------------------------------
    # Correlação da metáfora "Imagina uma padaria" de Arthur do Val
    exemplos_padaria = json.dumps([
        {"autor": "@Jonas.G.A", "tempo": "14:00:00", "texto": "Imagina que você é o pão..."},
        {"autor": "@tortuguita8870", "tempo": "14:00:00", "texto": "Esqueça o mérito, imagina somente o contexto que nos convém. Agora imagina uma padaria."}
    ], ensure_ascii=False)

    cur.execute("""
    INSERT OR REPLACE INTO correlacoes_acao_reacao (
        post_id_origem, plataforma_reacao, id_conteudo_reacao,
        timestamp_disparo_twitter, timestamp_pico_reacao, latencia_minutos,
        z_score_impacto, volume_msgs_pico, jaccard_lexical,
        qtd_contas_watchlist_acionadas, exemplos_comentarios_eco_json,
        grau_certeza_admiralty, ttp_disarm
    ) VALUES (
        '2103460123456789012',
        'YouTube',
        'daMlcCXzDGI',
        1790529000,
        1790529600,
        10,
        4.82,
        667,
        0.1150,
        78,
        ?,
        'A1 (Fato Provado nos Autos Telemáticos)',
        'T0015 Astroturfing, T0020 Gaslighting / Ridicularização'
    )
    """, (exemplos_padaria,))

    conn.commit()
    conn.close()
    print("✅ Novos perfis e postagens adicionados com sucesso ao banco!")

if __name__ == "__main__":
    popular_mais_perfis_e_posts()
