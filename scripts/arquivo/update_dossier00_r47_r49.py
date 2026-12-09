import re

dossier_path = "relatorios/consolidados/00_RELATORIO_GERAL_CONSOLIDADO_CENARIO_BRASIL_2026.md"

with open(dossier_path, "r", encoding="utf-8") as f:
    text = f.read()

# 1. Update closing line
text = text.replace(
    "Data de Fechamento:** 08/09/2026 (Atualização Geral Consolidada — R01 a R46 Políticos Centrais + Pasta Especial de Entretenimento)",
    "Data de Fechamento:** 08/09/2026 (Atualização Geral Consolidada — R01 a R49 Políticos Centrais + Especiais de Entretenimento 01 e 02)"
)

# 2. Update STF item in Sumario Executivo to include APCF (R49)
old_stf = """3. **A Guerra Fratricida no Judiciário e o "Dia D do STF":** O Supremo Tribunal Federal enfrenta a mais aguda crise interna de sua história recente. O confronto entre o ministro Alexandre de Moraes e o ministro André Mendonça atingiu o ponto de fratura formal: Mendonça liberou para pauta do plenário o pedido de abertura de investigação criminal contra Moraes decorrente das mensagens periciadas com Daniel Vorcaro (Banco Master) e contratos de Viviane Barci (R39). O presidente Edson Fachin abriu prazo improrrogável até 11/09/2026 para manifestações de Moraes, Mendonça, PGR (Paulo Gonet) e PF (Andrei Rodrigues), prevendo o julgamento a partir de 14/09/2026, no qual o desempate caberá a Cármen Lúcia (*in dubio pro reo* favorecendo Moraes em caso de empate 4 a 4). Concomitantemente, Fachin pauta como metas o encerramento do Inquérito das Fake News (Inq 4781) e o Código de Ética da magistratura."""

new_stf = """3. **A Guerra Fratricida no Judiciário, a Reação da Perícia da PF e o "Dia D do STF" (R39, R40, R49):** O Supremo Tribunal Federal enfrenta a mais aguda crise interna de sua história recente. O confronto entre Alexandre de Moraes e André Mendonça atingiu o ponto de fratura formal: Mendonça liberou para o plenário a apuração sobre as mensagens de Daniel Vorcaro (Banco Master) e contratos de Viviane Barci (R39). Em reação imediata à decisão monocrática de Mendonça e às ameaças de afastamento do diretor-geral Andrei Rodrigues, a **Associação Nacional dos Peritos Criminais Federais (APCF)** emitiu nota oficial de gravidade máxima (R49), exigindo a submissão urgente do caso ao **Plenário do STF** para proteger a independência técnica dos laudos periciais da corporação. O presidente Edson Fachin estabeleceu prazo improrrogável até 11/09/2026 para manifestações formais, prevendo o julgamento colegiado decisivo a partir de 14/09/2026."""

text = text.replace(old_stf, new_stf)

# 3. Add point 7 to Sumário Executivo: A Batalha das Redes, Pânico Moral e a Crise do Diálogo (R47 e R48)
insertion_marker = "36: 5. **A Fadiga da Polarização & O Eleitor Despolarizado:**"
# Let's find point 5 or point 6
old_point5 = """5. **A Fadiga da Polarização & O Eleitor Despolarizado:** Pesquisas do *PoderData* e *Quaest* indicam que **17% do eleitorado vota exclusivamente pelo critério da rejeição**, enquanto uma fatia de 30% a 35% do país busca alternativas de desradicalização e governança técnica (representadas por **Ronaldo Caiado** e **Augusto Cury**)."""

new_points = """5. **A Fadiga da Polarização & O Eleitor Despolarizado:** Pesquisas do *PoderData* e *Quaest* indicam que **17% do eleitorado vota exclusivamente pelo critério da rejeição**, enquanto uma fatia de 30% a 35% do país busca alternativas de desradicalização e governança técnica (representadas por **Ronaldo Caiado** e **Augusto Cury**).
7. **A Batalha das Redes, o Teatro do Pânico Moral e os Limites da Interdição (R47 e R48):**  
   * *O Efeito Monark e a Armadilha da Censura (R47):* A análise de Breno Altman (*Opera Mundi*) e Gustavo Gaiofato (*História Cabeluda*) aponta que a terceirização do combate político para ordens judiciais de exceção é ineficaz; Monark é diagnosticado como sintoma do atraso educacional e civilizatório, cuja interdição em vez de conter, alimenta o martírio digital da extrema-direita.
   * *A Fábrica de Votos do Pânico Moral Paulistano (R48):* Arthur Petry disseca a estética de influenciadores como Lucas Pavanatto (MBL/PL), demonstrando como a paródia de masculinidade frágil e a atribuição de violências reais à "cultura woke/feminismo" transformam-se em votações recordes em São Paulo, servindo de modelo para a bancada jovem que disputará o Congresso em 2026."""

text = text.replace(old_point5, new_points)

with open(dossier_path, "w", encoding="utf-8") as f:
    f.write(text)

print(f"Dossie 00 atualizado com sucesso!")
