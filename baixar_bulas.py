"""
Popula a base local com bulários dos remédios mais comuns no Brasil.
Execute UMA VEZ antes de rodar o app:  python baixar_bulas.py
"""
import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "data", "pdfs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

BULAS = {

"nimesulida.txt": """
NIMESULIDA 100mg comprimidos
PRINCÍPIO ATIVO: Nimesulida
CLASSE: Anti-inflamatório não esteroidal (AINE)
INDICAÇÕES: Dor aguda, dismenorreia primária, osteoartrite.
POSOLOGIA: Adultos 100mg 2x/dia após refeições. Máx 15 dias. Não usar em menores de 12 anos.
CONTRAINDICAÇÕES: Úlcera ativa, insuficiência hepática/renal grave, gestantes 3º trimestre, alergia a AINEs.
EFEITOS ADVERSOS: Náusea, diarreia, dor abdominal, elevação de enzimas hepáticas.
INTERAÇÕES: Anticoagulantes (aumenta sangramento), lítio, outros AINEs.
JEJUM: Não recomendado. ÁLCOOL: Proibido.
""",

"dipirona.txt": """
DIPIRONA MONOIDRATADA 500mg comprimidos
PRINCÍPIO ATIVO: Dipirona (Metamizol sódico)
CLASSE: Analgésico, antitérmico, antiespasmódico
INDICAÇÕES: Dor moderada a intensa, febre alta, cólicas renais/biliares.
POSOLOGIA: Adultos 500mg–1g até 4x/dia. Intervalo mínimo 6h. Máx 4g/dia.
CONTRAINDICAÇÕES: Alergia a pirazolonas, porfiria, G6PD, grávidas 1º e 3º trimestres, menores de 3 meses.
EFEITOS ADVERSOS: Reações alérgicas, agranulocitose (raro), hipotensão IV.
JEJUM: Sim. ÁLCOOL: Não recomendado.
""",

"paracetamol.txt": """
PARACETAMOL 750mg comprimidos
PRINCÍPIO ATIVO: Paracetamol (Acetaminofeno)
CLASSE: Analgésico e antitérmico
INDICAÇÕES: Dores leves a moderadas, febre, pós-operatório leve.
POSOLOGIA: Adultos 750mg–1g a cada 6–8h. Máx 4g/dia (saudáveis), 2g/dia (idosos ou etilistas).
CONTRAINDICAÇÕES: Doença hepática grave, uso concomitante com outros produtos com paracetamol.
EFEITOS ADVERSOS: Raros em doses terapêuticas. Hepatotoxicidade em overdose.
JEJUM: Sim. ÁLCOOL: PROIBIDO — risco grave de lesão hepática.
""",

"ibuprofeno.txt": """
IBUPROFENO 600mg comprimidos revestidos
PRINCÍPIO ATIVO: Ibuprofeno
CLASSE: Anti-inflamatório não esteroidal (AINE)
INDICAÇÕES: Dor leve a moderada, febre, artrite, tendinite, dismenorreia.
POSOLOGIA: Adultos 400–600mg a cada 6–8h. Máx 2400mg/dia. Tomar com alimentos.
CONTRAINDICAÇÕES: Úlcera ativa, insuficiência cardíaca/renal/hepática grave, 3º trimestre gestação, alergia a AINEs.
EFEITOS ADVERSOS: Náusea, dor abdominal, úlcera (uso prolongado), retenção de líquidos.
JEJUM: Não — sempre com alimentos. ÁLCOOL: Proibido.
""",

"amoxicilina.txt": """
AMOXICILINA 500mg cápsulas
PRINCÍPIO ATIVO: Amoxicilina triidratada
CLASSE: Antibiótico penicilínico
INDICAÇÕES: Infecções bacterianas — respiratórias, urinárias, pele, otite média, amigdalite, sinusite.
POSOLOGIA: Adultos 500mg–1g a cada 8h por 7–10 dias. Crianças 25–50mg/kg/dia. Completar o ciclo.
CONTRAINDICAÇÕES: Alergia a penicilinas ou cefalosporinas, mononucleose infecciosa.
EFEITOS ADVERSOS: Diarreia, náusea, candidíase, rash cutâneo, anafilaxia (raro).
JEJUM: Sim (pode tomar com alimentos para reduzir náusea). ÁLCOOL: Não recomendado.
""",

"azitromicina.txt": """
AZITROMICINA 500mg comprimidos
PRINCÍPIO ATIVO: Azitromicina di-hidratada
CLASSE: Antibiótico macrolídeo
INDICAÇÕES: Infecções respiratórias, sinusite, faringite, pneumonia atípica, infecções de pele.
POSOLOGIA: Adultos 500mg 1x/dia por 3–5 dias. Tomar 1h antes ou 2h após refeições.
CONTRAINDICAÇÕES: Alergia a macrolídeos, arritmias cardíacas graves (prolongamento QT).
EFEITOS ADVERSOS: Náusea, diarreia, dor abdominal, alterações hepáticas raras.
INTERAÇÕES: Antiácidos com alumínio/magnésio reduzem absorção. Varfarina.
JEJUM: Preferencialmente jejum. ÁLCOOL: Não recomendado.
""",

"omeprazol.txt": """
OMEPRAZOL 20mg cápsulas
PRINCÍPIO ATIVO: Omeprazol
CLASSE: Inibidor de bomba de prótons (IBP)
INDICAÇÕES: Úlcera gástrica e duodenal, DRGE (refluxo), síndrome de Zollinger-Ellison, proteção gástrica com AINEs.
POSOLOGIA: 20–40mg 1x/dia antes do café da manhã. Duração conforme indicação médica.
CONTRAINDICAÇÕES: Hipersensibilidade ao omeprazol ou benzimidazóis.
EFEITOS ADVERSOS: Cefaleia, diarreia, náusea, dor abdominal. Uso prolongado: deficiência de Mg e B12.
JEJUM: Tomar em jejum, 30min antes da refeição. ÁLCOOL: Não recomendado.
""",

"loratadina.txt": """
LORATADINA 10mg comprimidos
PRINCÍPIO ATIVO: Loratadina
CLASSE: Anti-histamínico não sedativo
INDICAÇÕES: Rinite alérgica, urticária, prurido alérgico, conjuntivite alérgica.
POSOLOGIA: Adultos e crianças >12 anos: 10mg 1x/dia. Crianças 2–12 anos: 5mg/dia se <30kg.
CONTRAINDICAÇÕES: Hipersensibilidade à loratadina. Ajuste em insuficiência hepática.
EFEITOS ADVERSOS: Cefaleia, boca seca, sonolência leve (raro).
JEJUM: Indiferente. ÁLCOOL: Evitar (pode potencializar sedação).
""",

"cetirizina.txt": """
CETIRIZINA 10mg comprimidos
PRINCÍPIO ATIVO: Cloridrato de cetirizina
CLASSE: Anti-histamínico de 2ª geração
INDICAÇÕES: Rinite alérgica sazonal e perene, urticária crônica, prurido.
POSOLOGIA: Adultos 10mg 1x/dia. Crianças 6–11 anos: 5mg 2x/dia.
CONTRAINDICAÇÕES: Insuficiência renal grave (ajuste de dose), hipersensibilidade.
EFEITOS ADVERSOS: Sonolência, boca seca, cefaleia, fadiga.
JEJUM: Indiferente. ÁLCOOL: Evitar — aumenta sonolência.
""",

"metformina.txt": """
METFORMINA 850mg comprimidos
PRINCÍPIO ATIVO: Cloridrato de metformina
CLASSE: Antidiabético biguanida
INDICAÇÕES: Diabetes mellitus tipo 2, síndrome do ovário policístico (off-label).
POSOLOGIA: Iniciar 500–850mg 1–2x/dia com refeições. Ajuste gradual conforme resposta.
CONTRAINDICAÇÕES: Insuficiência renal (ClCr <30), hepática grave, alcoolismo, exames com contraste iodado.
EFEITOS ADVERSOS: Náusea, diarreia, dor abdominal (geralmente transitório), acidose lática (raro).
JEJUM: Não — sempre com refeições. ÁLCOOL: Proibido — risco de acidose lática.
""",

"atenolol.txt": """
ATENOLOL 50mg comprimidos
PRINCÍPIO ATIVO: Atenolol
CLASSE: Betabloqueador cardiosseletivo
INDICAÇÕES: Hipertensão arterial, angina, arritmias cardíacas, pós-infarto.
POSOLOGIA: 25–100mg 1x/dia. Não suspender abruptamente.
CONTRAINDICAÇÕES: Bradicardia, bloqueio AV de 2º/3º grau, insuficiência cardíaca descompensada, asma grave.
EFEITOS ADVERSOS: Bradicardia, fadiga, extremidades frias, impotência, broncoespasmo.
JEJUM: Indiferente. ÁLCOOL: Evitar — potencializa hipotensão.
""",

"losartana.txt": """
LOSARTANA POTÁSSICA 50mg comprimidos
PRINCÍPIO ATIVO: Losartana potássica
CLASSE: Antagonista do receptor de angiotensina II (ARA II)
INDICAÇÕES: Hipertensão arterial, nefropatia diabética, insuficiência cardíaca.
POSOLOGIA: 50mg 1x/dia. Pode aumentar para 100mg/dia.
CONTRAINDICAÇÕES: Gravidez (2º e 3º trimestres), hiperpotassemia grave, estenose bilateral de artéria renal.
EFEITOS ADVERSOS: Tontura, hipotensão, hiperpotassemia, tosse (menos que IECA).
JEJUM: Indiferente. ÁLCOOL: Evitar.
""",

"sinvastatina.txt": """
SINVASTATINA 20mg comprimidos
PRINCÍPIO ATIVO: Sinvastatina
CLASSE: Hipolipemiante — inibidor da HMG-CoA redutase (estatina)
INDICAÇÕES: Hipercolesterolemia, prevenção de eventos cardiovasculares.
POSOLOGIA: 10–40mg 1x/dia à noite (após jantar).
CONTRAINDICAÇÕES: Doença hepática ativa, gravidez, amamentação. Evitar suco de grapefruit.
EFEITOS ADVERSOS: Mialgia, miopatia, rabdomiólise (raro), elevação de transaminases.
INTERAÇÕES: Amiodarona, diltiazem, verapamil aumentam risco de miopatia.
JEJUM: Não — tomar à noite com refeição. ÁLCOOL: Evitar — hepatotoxicidade.
""",

"captopril.txt": """
CAPTOPRIL 25mg comprimidos
PRINCÍPIO ATIVO: Captopril
CLASSE: Inibidor da ECA (IECA)
INDICAÇÕES: Hipertensão arterial, insuficiência cardíaca, nefropatia diabética, pós-infarto.
POSOLOGIA: 12,5–50mg 2–3x/dia em jejum (1h antes das refeições).
CONTRAINDICAÇÕES: Gravidez, angioedema por IECA, estenose bilateral de artéria renal.
EFEITOS ADVERSOS: Tosse seca persistente, hipotensão, hiperpotassemia, angioedema (raro).
JEJUM: Sim — 1h antes das refeições. ÁLCOOL: Evitar.
""",

"dexametasona.txt": """
DEXAMETASONA 4mg comprimidos
PRINCÍPIO ATIVO: Dexametasona
CLASSE: Corticosteroide
INDICAÇÕES: Processos inflamatórios e alérgicos graves, edema cerebral, tratamento de choque, doenças autoimunes.
POSOLOGIA: Variável conforme indicação. Uso curto — não suspender abruptamente em uso prolongado.
CONTRAINDICAÇÕES: Infecções fúngicas sistêmicas, vacinação com vírus vivos durante tratamento.
EFEITOS ADVERSOS: Hiperglicemia, retenção de líquidos, osteoporose, imunossupressão, síndrome de Cushing.
JEJUM: Não — tomar com alimentos. ÁLCOOL: Proibido.
""",

"prednisolona.txt": """
PREDNISOLONA 20mg comprimidos
PRINCÍPIO ATIVO: Prednisolona
CLASSE: Corticosteroide
INDICAÇÕES: Asma grave, rinite alérgica intensa, doenças inflamatórias, autoimunes.
POSOLOGIA: Variável — 5–60mg/dia conforme indicação. Redução gradual obrigatória.
CONTRAINDICAÇÕES: Infecções não tratadas, úlcera péptica ativa, tuberculose ativa.
EFEITOS ADVERSOS: Ganho de peso, retenção hídrica, hiperglicemia, osteoporose, imunossupressão.
JEJUM: Não — tomar com leite ou alimentos. ÁLCOOL: Proibido.
""",

"ciprofloxacino.txt": """
CIPROFLOXACINO 500mg comprimidos
PRINCÍPIO ATIVO: Ciprofloxacino
CLASSE: Antibiótico fluoroquinolona
INDICAÇÕES: Infecções urinárias, respiratórias, gastrointestinais, ósseas, pele.
POSOLOGIA: 500mg 2x/dia por 7–14 dias. Beber bastante água.
CONTRAINDICAÇÕES: Menores de 18 anos (em geral), gravidez, epilepsia não controlada, hipersensibilidade a quinolonas.
EFEITOS ADVERSOS: Náusea, diarreia, tendinite/ruptura de tendão, fotossensibilidade, convulsões (raro).
INTERAÇÕES: Antiácidos, leite e derivados reduzem absorção — tomar 2h antes ou 6h depois.
JEJUM: Preferencialmente jejum. ÁLCOOL: Não recomendado.
""",

"clonazepam.txt": """
CLONAZEPAM 2mg comprimidos
PRINCÍPIO ATIVO: Clonazepam
CLASSE: Benzodiazepínico — anticonvulsivante e ansiolítico
INDICAÇÕES: Epilepsia, transtorno do pânico, ansiedade, síndrome das pernas inquietas.
POSOLOGIA: 0,5–2mg 2–3x/dia. Ajuste individual. Não suspender abruptamente.
CONTRAINDICAÇÕES: Miastenia grave, insuficiência respiratória grave, glaucoma de ângulo fechado.
EFEITOS ADVERSOS: Sonolência, tontura, dependência, prejuízo cognitivo, depressão respiratória.
ATENÇÃO: Substância controlada — uso apenas com prescrição médica.
JEJUM: Indiferente. ÁLCOOL: PROIBIDO — risco de depressão respiratória fatal.
""",

"fluoxetina.txt": """
FLUOXETINA 20mg cápsulas
PRINCÍPIO ATIVO: Cloridrato de fluoxetina
CLASSE: Antidepressivo ISRS (Inibidor Seletivo da Recaptação de Serotonina)
INDICAÇÕES: Depressão, TOC, bulimia nervosa, transtorno do pânico, TPMP.
POSOLOGIA: 20mg 1x/dia pela manhã. Efeito pleno em 4–6 semanas. Não suspender abruptamente.
CONTRAINDICAÇÕES: Uso simultâneo com IMAO (intervalo mínimo 14 dias), hipersensibilidade.
EFEITOS ADVERSOS: Náusea, insônia, cefaleia, disfunção sexual, agitação inicial.
JEJUM: Indiferente. ÁLCOOL: Evitar — potencializa efeitos no SNC.
""",

"sertralina.txt": """
SERTRALINA 50mg comprimidos
PRINCÍPIO ATIVO: Cloridrato de sertralina
CLASSE: Antidepressivo ISRS
INDICAÇÕES: Depressão, TOC, transtorno do pânico, TEPT, ansiedade social.
POSOLOGIA: 50mg 1x/dia. Pode aumentar até 200mg/dia. Efeito em 2–4 semanas.
CONTRAINDICAÇÕES: IMAO (intervalo 14 dias), pimozida, hipersensibilidade.
EFEITOS ADVERSOS: Náusea, diarreia, insônia, disfunção sexual, boca seca.
JEJUM: Indiferente (com alimentos reduz náusea). ÁLCOOL: Evitar.
""",

"metoclopramida.txt": """
METOCLOPRAMIDA 10mg comprimidos
PRINCÍPIO ATIVO: Cloridrato de metoclopramida
CLASSE: Antiemético e procinético
INDICAÇÕES: Náusea, vômito, refluxo gastroesofágico, gastroparesia.
POSOLOGIA: 10mg até 3x/dia 30min antes das refeições. Máx 5 dias contínuos.
CONTRAINDICAÇÕES: Hemorragia GI ativa, obstrução mecânica, epilepsia, feocromocitoma.
EFEITOS ADVERSOS: Sonolência, sintomas extrapiramidais (uso prolongado), hiperprolactinemia.
JEJUM: Não — tomar 30min antes das refeições. ÁLCOOL: Proibido.
""",

"ondansetrona.txt": """
ONDANSETRONA 8mg comprimidos
PRINCÍPIO ATIVO: Cloridrato de ondansetrona
CLASSE: Antiemético — antagonista 5-HT3
INDICAÇÕES: Náusea e vômito induzidos por quimioterapia, radioterapia ou pós-operatório.
POSOLOGIA: 8mg 2–3x/dia. Pode ser tomado sublingual (deixar dissolver na boca).
CONTRAINDICAÇÕES: Síndrome congênita do QT longo, hipersensibilidade.
EFEITOS ADVERSOS: Cefaleia, constipação, rubor, prolongamento QT (doses altas).
JEJUM: Indiferente. ÁLCOOL: Não recomendado.
""",

"dorflex.txt": """
DORFLEX comprimidos (medicamento combinado)
COMPOSIÇÃO: Dipirona 300mg + Cafeína 30mg + Citrato de orfenadrina 35mg
CLASSE: Analgésico + relaxante muscular + estimulante
INDICAÇÕES: Dores musculares, cefaleias tensionais, lombalgias, torcicolo.
POSOLOGIA: Adultos 1–2 comprimidos até 3x/dia. Não exceder 8 comprimidos/dia.
CONTRAINDICAÇÕES: Glaucoma, prostatismo, miastenia grave, taquiarritmias, crianças <15 anos.
EFEITOS ADVERSOS: Sonolência, boca seca, taquicardia, tontura.
JEJUM: Indiferente. ÁLCOOL: Evitar — potencializa sedação.
""",

"buscopan.txt": """
BUSCOPAN comprimidos / BUSCOPAN COMPOSTO
PRINCÍPIO ATIVO: Butilbrometo de escopolamina (10mg) ± Dipirona 250mg (composto)
CLASSE: Antiespasmódico
INDICAÇÕES: Cólicas intestinais, cólicas renais/biliares, espasmos do trato GI e urinário.
POSOLOGIA: 1–2 comprimidos até 5x/dia.
CONTRAINDICAÇÕES: Megacólon, glaucoma de ângulo fechado, miastenia grave, taquiarritmias.
EFEITOS ADVERSOS: Boca seca, visão turva, taquicardia, retenção urinária.
JEJUM: Indiferente. ÁLCOOL: Evitar.
""",

"esomeprazol.txt": """
ESOMEPRAZOL 40mg cápsulas
PRINCÍPIO ATIVO: Esomeprazol magnésico tri-hidratado
CLASSE: Inibidor de bomba de prótons (IBP)
INDICAÇÕES: DRGE, úlcera péptica, erradicação H. pylori, proteção com AINEs.
POSOLOGIA: 20–40mg 1x/dia em jejum, 30–60min antes do café.
CONTRAINDICAÇÕES: Hipersensibilidade a benzimidazóis. Ajuste em insuficiência hepática grave.
EFEITOS ADVERSOS: Cefaleia, náusea, diarreia, flatulência. Uso prolongado: deficiência de Mg e B12.
JEJUM: Sim — tomar antes das refeições. ÁLCOOL: Não recomendado.
""",

"pantoprazol.txt": """
PANTOPRAZOL 40mg comprimidos revestidos
PRINCÍPIO ATIVO: Pantoprazol sódico sesqui-hidratado
CLASSE: Inibidor de bomba de prótons (IBP)
INDICAÇÕES: DRGE, úlcera gástrica/duodenal, síndrome de Zollinger-Ellison.
POSOLOGIA: 40mg 1x/dia em jejum. Engolir inteiro — não mastigar/triturar.
CONTRAINDICAÇÕES: Hipersensibilidade, uso concomitante com atazanavir.
EFEITOS ADVERSOS: Cefaleia, diarreia, náusea, dor abdominal.
JEJUM: Sim. ÁLCOOL: Não recomendado.
""",

"ranitidina_alternativa.txt": """
FAMOTIDINA 40mg comprimidos
PRINCÍPIO ATIVO: Famotidina
CLASSE: Bloqueador H2 (antagonista do receptor H2 da histamina)
INDICAÇÕES: Úlcera péptica, DRGE leve, hiperacidez gástrica.
POSOLOGIA: 20–40mg à noite. Ou 20mg 2x/dia.
CONTRAINDICAÇÕES: Hipersensibilidade. Ajuste em insuficiência renal.
EFEITOS ADVERSOS: Cefaleia, constipação, diarreia, tontura.
JEJUM: Indiferente. ÁLCOOL: Evitar.
""",

"levotiroxina.txt": """
LEVOTIROXINA SÓDICA 50mcg / 100mcg comprimidos
PRINCÍPIO ATIVO: Levotiroxina sódica (T4)
CLASSE: Hormônio tireoidiano
INDICAÇÕES: Hipotireoidismo, bócio, tireoidite de Hashimoto, supressão de TSH em câncer de tireoide.
POSOLOGIA: Dose individualizada. Tomar em jejum, 30–60min antes do café.
CONTRAINDICAÇÕES: Tireotoxicose não tratada, infarto agudo do miocárdio recente.
EFEITOS ADVERSOS (superdosagem): Palpitações, taquicardia, insônia, perda de peso, sudorese.
INTERAÇÕES: Cálcio, ferro, antiácidos reduzem absorção — espaçar 4h.
JEJUM: OBRIGATÓRIO — 30–60min antes do café. ÁLCOOL: Evitar.
""",

"insulina_nph.txt": """
INSULINA NPH HUMANA 100UI/mL suspensão injetável
PRINCÍPIO ATIVO: Insulina isofana humana (NPH)
CLASSE: Antidiabético — insulina de ação intermediária
INDICAÇÕES: Diabetes mellitus tipo 1 e tipo 2 com necessidade de insulina.
POSOLOGIA: Dose individualizada pelo médico. Aplicação subcutânea. Homogeneizar antes de usar.
LOCAIS DE APLICAÇÃO: Abdômen, coxas, braços, glúteos. Rodiziar os pontos.
CONTRAINDICAÇÕES: Hipoglicemia em curso.
EFEITOS ADVERSOS: Hipoglicemia, lipodistrofia no local da aplicação.
ARMAZENAMENTO: Frasco em uso pode ficar à temperatura ambiente por 30 dias. Não congelar.
JEJUM: Aplicar conforme orientação médica. ÁLCOOL: Proibido — risco de hipoglicemia grave.
""",

"alprazolam.txt": """
ALPRAZOLAM 0,5mg comprimidos
PRINCÍPIO ATIVO: Alprazolam
CLASSE: Benzodiazepínico — ansiolítico
INDICAÇÕES: Transtorno de ansiedade generalizada, transtorno do pânico, ansiedade associada à depressão.
POSOLOGIA: 0,25–0,5mg 3x/dia. Ajuste gradual. Não suspender abruptamente.
CONTRAINDICAÇÕES: Miastenia grave, glaucoma de ângulo fechado, insuficiência respiratória grave.
EFEITOS ADVERSOS: Sonolência, tontura, dependência, prejuízo de memória e coordenação.
ATENÇÃO: Substância controlada — risco de dependência física e psíquica.
JEJUM: Indiferente. ÁLCOOL: PROIBIDO — depressão do SNC potencialmente fatal.
""",

"zolpidem.txt": """
ZOLPIDEM 10mg comprimidos
PRINCÍPIO ATIVO: Tartarato de zolpidem
CLASSE: Hipnótico não benzodiazepínico
INDICAÇÕES: Insônia de curto prazo (máx 4 semanas).
POSOLOGIA: 10mg (5mg em idosos) imediatamente antes de dormir. Garantir 7–8h de sono.
CONTRAINDICAÇÕES: Apneia do sono grave, miastenia grave, insuficiência hepática grave.
EFEITOS ADVERSOS: Sonolência residual, amnésia, comportamentos durante sono (sonambulismo).
ATENÇÃO: Substância controlada. Não dirigir após uso.
JEJUM: Tomar em jejum ou refeição leve. ÁLCOOL: PROIBIDO.
""",

"amiodarona.txt": """
AMIODARONA 200mg comprimidos
PRINCÍPIO ATIVO: Cloridrato de amiodarona
CLASSE: Antiarrítmico classe III
INDICAÇÕES: Taquiarritmias graves (fibrilação atrial, flutter, taquicardia ventricular).
POSOLOGIA: Dose de ataque e manutenção individualizadas pelo cardiologista.
CONTRAINDICAÇÕES: Bradicardia sinusal grave, bloqueio AV 2º/3º grau, disfunção tireoidiana, gravidez.
EFEITOS ADVERSOS: Disfunção tireoidiana (hipo/hipertireoidismo), fotossensibilidade, toxicidade pulmonar, depósitos corneanos.
INTERAÇÕES: Varfarina (aumenta muito o efeito), digoxina, estatinas — muitas interações importantes.
JEJUM: Indiferente (com refeição). ÁLCOOL: Evitar.
""",

"varfarina.txt": """
VARFARINA SÓDICA 5mg comprimidos
PRINCÍPIO ATIVO: Varfarina sódica
CLASSE: Anticoagulante oral — antagonista da vitamina K
INDICAÇÕES: Prevenção e tratamento de TVP, embolia pulmonar, fibrilação atrial, próteses valvares.
POSOLOGIA: Dose ajustada pelo INR — monitoramento regular obrigatório.
CONTRAINDICAÇÕES: Sangramento ativo, gravidez, hipertensão não controlada, cirurgia recente do SNC.
EFEITOS ADVERSOS: Sangramento (principal risco), necrose cutânea (raro).
INTERAÇÕES: MUITAS — AINEs, antibióticos, antifúngicos, suplementos (alho, ginkgo, ômega-3) alteram efeito.
ALIMENTOS: Manter consumo constante de vitamina K (folhas verdes). Variações bruscas afetam o INR.
JEJUM: Indiferente. ÁLCOOL: Evitar — altera metabolismo e INR.
""",

"acido_acetilsalicilico.txt": """
ÁCIDO ACETILSALICÍLICO (AAS) 100mg / 500mg comprimidos
PRINCÍPIO ATIVO: Ácido acetilsalicílico (Aspirina)
CLASSE: AINE / antiplaquetário (dose baixa)
INDICAÇÕES: 100mg — prevenção de trombose, infarto, AVC. 500mg — analgésico, antitérmico, anti-inflamatório.
POSOLOGIA: Antiplaquetário 100mg 1x/dia. Analgésico/antitérmico 500mg–1g a cada 6h.
CONTRAINDICAÇÕES: Úlcera ativa, hemofilia, gravidez (especialmente 3º trimestre), crianças <12 anos com vírus (risco de Síndrome de Reye), alergia a AINEs.
EFEITOS ADVERSOS: Irritação gástrica, sangramento, zumbido (salicilismo em doses altas).
JEJUM: Não — tomar com alimentos. ÁLCOOL: Proibido.
""",

"diclofenaco.txt": """
DICLOFENACO SÓDICO 50mg comprimidos / gel tópico
PRINCÍPIO ATIVO: Diclofenaco sódico / potássico
CLASSE: Anti-inflamatório não esteroidal (AINE)
INDICAÇÕES: Artrite, lesões musculoesqueléticas, dismenorreia, dor pós-operatória, gota.
POSOLOGIA: Oral 50mg 2–3x/dia com alimentos. Gel: aplicar 3–4x/dia na área afetada.
CONTRAINDICAÇÕES: Úlcera ativa, insuficiência renal/hepática/cardíaca grave, 3º trimestre gestação.
EFEITOS ADVERSOS: Gastrite, úlcera, edema, elevação da PA, hepatotoxicidade.
JEJUM: Não — sempre com alimentos. ÁLCOOL: Proibido.
""",

"prednisona.txt": """
PREDNISONA 20mg comprimidos
PRINCÍPIO ATIVO: Prednisona
CLASSE: Corticosteroide oral
INDICAÇÕES: Doenças inflamatórias e autoimunes, asma, alergias graves, artrite reumatoide.
POSOLOGIA: Variável — 5–60mg/dia. Tomar pela manhã com alimentos. Redução gradual obrigatória.
CONTRAINDICAÇÕES: Infecções sistêmicas não controladas, tuberculose ativa, fungos sistêmicos.
EFEITOS ADVERSOS: Ganho de peso, hiperglicemia, osteoporose, hipertensão, imunossupressão, úlcera.
JEJUM: Não — tomar com alimentos ou leite. ÁLCOOL: Proibido.
""",

"cefalexina.txt": """
CEFALEXINA 500mg cápsulas
PRINCÍPIO ATIVO: Cefalexina monoidratada
CLASSE: Antibiótico cefalosporina de 1ª geração
INDICAÇÕES: Infecções de pele e tecidos moles, infecções do trato urinário, faringite estreptocócica.
POSOLOGIA: 500mg a cada 6h por 7–10 dias. Completar o ciclo.
CONTRAINDICAÇÕES: Alergia a cefalosporinas (cautela em alérgicos a penicilinas — reação cruzada 1–10%).
EFEITOS ADVERSOS: Diarreia, náusea, rash cutâneo, colite pseudomembranosa (raro).
JEJUM: Indiferente (com alimentos reduz desconforto GI). ÁLCOOL: Não recomendado.
""",

"metronidazol.txt": """
METRONIDAZOL 400mg comprimidos
PRINCÍPIO ATIVO: Metronidazol
CLASSE: Antibiótico e antiprotozoário nitroimidazol
INDICAÇÕES: Tricomoníase, giardíase, amebíase, infecções anaeróbias, H. pylori, vaginose bacteriana.
POSOLOGIA: Variável — 400mg 2–3x/dia por 5–10 dias conforme indicação.
CONTRAINDICAÇÕES: 1º trimestre de gravidez, hipersensibilidade a nitroimidazóis.
EFEITOS ADVERSOS: Náusea, gosto metálico, tontura, neuropatia periférica (uso prolongado).
JEJUM: Não — tomar com alimentos. ÁLCOOL: PROIBIDO — reação dissulfiram (vômitos, taquicardia, colapso).
""",

"rivotril.txt": """
RIVOTRIL (Clonazepam) 2mg comprimidos
PRINCÍPIO ATIVO: Clonazepam
CLASSE: Benzodiazepínico — anticonvulsivante
INDICAÇÕES: Epilepsia, transtorno do pânico, síndrome de pernas inquietas, ansiedade.
POSOLOGIA: Individualizada. Iniciar com doses baixas. Não suspender abruptamente.
CONTRAINDICAÇÕES: Miastenia grave, insuficiência respiratória grave, glaucoma de ângulo fechado.
EFEITOS ADVERSOS: Sonolência, ataxia, dependência, déficit cognitivo.
ATENÇÃO: Nome comercial do clonazepam. Receita especial controlada.
JEJUM: Indiferente. ÁLCOOL: PROIBIDO.
""",

"viagra_sildenafila.txt": """
SILDENAFILA 50mg comprimidos revestidos (Viagra e genéricos)
PRINCÍPIO ATIVO: Citrato de sildenafila
CLASSE: Inibidor da fosfodiesterase tipo 5 (IPDE-5)
INDICAÇÕES: Disfunção erétil, hipertensão arterial pulmonar.
POSOLOGIA: 50mg 1h antes da atividade sexual. Pode ajustar para 25–100mg. Máx 1x/dia.
CONTRAINDICAÇÕES: Uso de nitratos (nitroglicerina, isossorbida) — queda grave da PA. Hipotensão grave.
EFEITOS ADVERSOS: Cefaleia, rubor, dispepsia, congestão nasal, alteração visual (azul).
JEJUM: Refeições pesadas ou álcool reduzem a absorção. Prefira jejum ou refeição leve.
ÁLCOOL: Evitar — aumenta hipotensão.
""",

"anticoncepcional_generico.txt": """
ANTICONCEPCIONAL ORAL COMBINADO (ex: Diane 35, Yasmin, Microvlar)
COMPOSIÇÃO TÍPICA: Etinilestradiol + Progestágeno (varia conforme marca)
CLASSE: Contraceptivo hormonal combinado
INDICAÇÕES: Contracepção, acne, dismenorreia, endometriose (conforme fórmula).
POSOLOGIA: 1 comprimido/dia no mesmo horário. Iniciar no 1º dia do ciclo. Respeitar pausa de 7 dias (ou cartela contínua conforme produto).
CONTRAINDICAÇÕES: Tabagismo >35 anos, tromboembolismo prévio, enxaqueca com aura, hipertensão grave, doença hepática ativa, amamentação <6 semanas pós-parto.
EFEITOS ADVERSOS: Náusea, cefaleia, sensibilidade mamária, spotting, alteração do humor, risco aumentado de TVP.
JEJUM: Indiferente. ÁLCOOL: Não interfere na eficácia, mas evitar excessos.
""",

"dexclorfeniramina.txt": """
DEXCLORFENIRAMINA 2mg comprimidos / xarope
PRINCÍPIO ATIVO: Maleato de dexclorfeniramina
CLASSE: Anti-histamínico de 1ª geração
INDICAÇÕES: Rinite alérgica, urticária, prurido, reações alérgicas.
POSOLOGIA: Adultos 2mg até 3x/dia. Crianças: dose por peso.
CONTRAINDICAÇÕES: Glaucoma de ângulo fechado, retenção urinária, uso de IMAO.
EFEITOS ADVERSOS: Sonolência intensa, boca seca, retenção urinária, visão turva.
ATENÇÃO: Não dirigir ou operar máquinas. Muito sedativo.
JEJUM: Indiferente. ÁLCOOL: PROIBIDO — sedação excessiva.
""",

"vitamina_d.txt": """
VITAMINA D3 (Colecalciferol) 1000UI / 2000UI / 7000UI cápsulas
PRINCÍPIO ATIVO: Colecalciferol (Vitamina D3)
CLASSE: Suplemento vitamínico / hormônio esteroidal
INDICAÇÕES: Deficiência de vitamina D, osteoporose, raquitismo, suplementação em grupos de risco.
POSOLOGIA: Conforme dosagem sérica de 25(OH)D. Doses comuns: 1000–4000UI/dia ou 50.000UI/semana.
CONTRAINDICAÇÕES: Hipercalcemia, hipervitaminose D, nefrolitíase.
EFEITOS ADVERSOS (excesso): Hipercalcemia, náusea, fraqueza, cálculos renais.
JEJUM: Tomar com refeição que contenha gordura — melhora absorção. ÁLCOOL: Indiferente.
""",

"omeprazol_20mg.txt": """
OMEPRAZOL 20mg cápsulas de liberação retardada
(Ver também entrada completa em omeprazol.txt)
DOSES DISPONÍVEIS: 10mg, 20mg, 40mg
DIFERENÇA: 20mg para manutenção/prevenção, 40mg para tratamento ativo.
POSOLOGIA: 20mg 1x/dia em jejum, 30min antes do café. Engolir cápsula inteira.
""",

"maleato_enalapril.txt": """
ENALAPRIL 10mg comprimidos
PRINCÍPIO ATIVO: Maleato de enalapril
CLASSE: Inibidor da ECA (IECA)
INDICAÇÕES: Hipertensão arterial, insuficiência cardíaca, nefropatia diabética.
POSOLOGIA: 5–40mg/dia em 1–2 tomadas. Iniciar com dose baixa.
CONTRAINDICAÇÕES: Gravidez (2º e 3º trimestres), angioedema por IECA, estenose de artéria renal bilateral.
EFEITOS ADVERSOS: Tosse seca persistente (principal queixa), hipotensão 1ª dose, hiperpotassemia, angioedema.
JEJUM: Indiferente. ÁLCOOL: Evitar.
""",

}

def salvar_bulas():
    print(f"📥 Salvando {len(BULAS)} bulários em {OUTPUT_DIR}...\n")
    for nome, conteudo in BULAS.items():
        caminho = os.path.join(OUTPUT_DIR, nome)
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(conteudo.strip())
        print(f"  ✅ {nome}")
    print(f"\n✅ {len(BULAS)} bulários salvos!")
    print("⚠️  Se o banco já existia, delete a pasta data/chroma_db/ e reinicie o app.")
    print("👉 Execute agora:  streamlit run app.py")

if __name__ == "__main__":
    salvar_bulas()
