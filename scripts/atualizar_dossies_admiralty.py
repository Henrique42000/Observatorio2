#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para sincronizar os Dossiês Consolidados com o Sistema Admiralty de Evidências:
1. CATALOGO_GERAL_E_ORGANIZACAO_DE_FONTES_OBSERVATORIO.md (Diretrizes Editoriais de Evidência)
2. MAPA_LIGACOES_ERRADAS_E_CONEXOES_COMPROMETEDORAS_2026.md (Qualificação Probatória de Vínculos)
"""

import os
import re

CATALOGO_PATH = r"c:\Users\Henrique\Documents\Observatório\relatorios\consolidados\CATALOGO_GERAL_E_ORGANIZACAO_DE_FONTES_OBSERVATORIO.md"
MAPA_PATH = r"c:\Users\Henrique\Documents\Observatório\relatorios\consolidados\MAPA_LIGACOES_ERRADAS_E_CONEXOES_COMPROMETEDORAS_2026.md"

def update_catalogo():
    with open(CATALOGO_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    if "Sistema Admiralty de Avaliação de Evidência" in content:
        print("Catálogo já contém o Sistema Admiralty.")
        return

    admiralty_guideline = """## ⚖️ 1.1. O Padrão Forense Admiralty de Avaliação de Evidência (Norma Editorial Mestre)

A partir de 09/09/2026, todo relatório, análise ou dossiê produzido pelo Observatório adota compulsoriamente a **Escala Admiralty de Inteligência**, extinguindo qualquer equiparação entre discurso retórico e fato material provado:

```mermaid
flowchart TD
    Declaracao["Declaração / Acusação Analisada"] --> Classificacao{"Matriz Forense de Checagem"}
    Classificacao -->|Comprovado em Laudos / Autos| Fato["🟢 [FATO PROVADO NOS AUTOS]<br/>Base: Documentos públicos, laudos periciais da PF, certidões oficiais"]
    Classificacao -->|Reportagem de Grande Imprensa| Apuracao["🔵 [APURAÇÃO JORNALÍSTICA]<br/>Base: CNN, Estadão, Folha, g1, UOL, repórteres credenciados"]
    Classificacao -->|Fala de YouTuber / Político| Alegacao["🟡 [ALEGAÇÃO RETÓRICA / DE PARTE]<br/>Base: Opinião, ataque partidário, ilação não corroborada judicialmente"]
    Classificacao -->|Desmentido Oficial / Inconstitucional| Desinformacao["🔴 [CONTRADITADO / DESINFORMAÇÃO]<br/>Base: Desmentido documental, laudo contrário ou vício formal patente"]
```

* **Exigência Obrigatória do Contraditório:** Nenhuma imputação de ilícito contra autoridade pública ou figura privada pode ser publicada sem o registro expresso da versão oficial da defesa, pareceres da AGU ou manifestações dos advogados constituídos.
* **Higienização Terminológica:** Veda-se terminantemente a adoção de vocabulário passional ou sensacionalista ("máfia", "canalha", "conluio escuso") fora de transcrições literais devidamente entreaspadas.
"""

    # Insert after section 1
    pattern = r"(## 🎯 1\. Diretrizes de Governança e Princípios de Curadoria.*?(?=## 📂 2\. Mapeamento Estratégico))"
    match = re.search(pattern, content, re.DOTALL)
    if match:
        new_content = content[:match.end()] + "\n" + admiralty_guideline.strip() + "\n\n---\n\n" + content[match.end():]
        with open(CATALOGO_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("Catálogo Geral atualizado com a Norma Editorial Admiralty!")
    else:
        print("Não encontrou o ponto de inserção no Catálogo Geral.")

def update_mapa():
    with open(MAPA_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    if "Qualificação Probatória de Vínculos (Padrão Admiralty)" in content:
        print("Mapa de Ligações já contém a Qualificação Probatória.")
        return

    admiralty_map_header = """---

## 🧭 Qualificação Probatória de Vínculos (Padrão Admiralty System)

Para assegurar rigor técnico e neutralidade jurídica, todas as ligações registradas neste dossiê recebem indexação probatória obrigatória:
* 🟢 **`[FATO PROVADO NOS AUTOS]`**: Vínculo documentalmente comprovado por laudos da PF, decisões judiciais, quebras de sigilo homologadas ou registros públicos no TSE/JUCESP.
* 🔵 **`[APURAÇÃO JORNALÍSTICA]`**: Vínculo noticiado e checado por veículos de grande imprensa com múltiplas fontes institucionais em off.
* 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`**: Imputação levantada por opositores políticos, sabatinas ou vídeos de criadores de conteúdo sem comprovação pericial definitiva.
* 🔴 **`[CONTRADITADO / DESINFORMAÇÃO]`**: Vínculo formalmente rechaçado por certidões negativas ou flagrantemente inconstitucional.
"""

    pattern = r"(## 🧭 Metodologia: Os 4 Tipos de Ligações Comprometedoras.*?(?=## 🕵️‍♂️ Mapeamento Detalhado))"
    match = re.search(pattern, content, re.DOTALL)
    if match:
        new_content = content[:match.end()] + "\n" + admiralty_map_header.strip() + "\n\n" + content[match.end():]
        with open(MAPA_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("Mapa de Ligações atualizado com a Qualificação Probatória Admiralty!")
    else:
        print("Não encontrou o ponto de inserção no Mapa de Ligações.")

if __name__ == "__main__":
    update_catalogo()
    update_mapa()
