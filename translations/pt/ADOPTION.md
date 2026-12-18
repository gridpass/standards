> Esta é uma tradução assistida por máquina da edição 0.2.1 (em inglês) da GP-FCC, ainda não revista por um engenheiro falante nativo de português; o texto em inglês é a única versão autêntica; as correções são bem-vindas em https://github.com/gridpass/standards.

# Levar um país para acordos de ligação flexíveis

**Um guia para ministérios, reguladores e operadores da rede | Informativo | Edição 0.2.1 | 10 de dezembro de 2026**

Este guia não constitui aconselhamento jurídico. Os factos jurídicos e nacionais foram lidos nas fontes citadas em 10 de dezembro de 2026 e podem mudar; verifique a fonte antes de se basear numa linha.

## 1 A lacuna que esta especificação preenche

A capacidade de rede para novas fábricas, centros de dados, carregadores e sistemas de armazenamento escasseia em grande parte da Europa. Um acordo de ligação flexível permite que uma instalação se ligue de imediato, com a condição de limitar a sua potência quando a rede está congestionada.

O direito da União já o prevê. A Diretiva (UE) 2024/1711 aditou o artigo 6.º-A à Diretiva (UE) 2019/944. A entidade reguladora, ou outra autoridade competente, "elabora um quadro para que os operadores das redes de transporte e os operadores das redes de distribuição ofereçam a possibilidade de celebrar acordos de ligação flexíveis em zonas em que a disponibilidade de capacidade de rede para novas ligações seja limitada ou inexistente". O mesmo artigo termina com uma frase técnica:

> "Os utilizadores da rede que se ligam à rede através de uma ligação flexível devem ser obrigados a instalar um sistema de controlo de potência certificado por um certificador autorizado."

A Diretiva não define "sistema de controlo de potência" nem "certificador autorizado". Nos textos nacionais que lemos, só o projeto de lei neerlandês de transposição e o decreto dinamarquês sobre acordos de ligação flexível repetem a exigência de um controlador certificado, e nenhum diz o que o controlador deve fazer, com que rapidez, o que acontece quando falha a ligação ao operador, ou como se mede a conformidade. Cada operador escreve por isso a sua própria resposta, cada fabricante constrói para várias e um certificado de um país nada vale no seguinte.

A GP-FCC é uma resposta pronta a essa frase: um contrato de comportamento para o sistema de controlo de potência (GP-FCC 01) e um método para o avaliar (GP-FCC 02). É aberta, de utilização gratuita e não está ligada a nenhum fabricante nem protocolo.

## 2 Quem decide o quê

| Questão | Decidido por | Onde está escrito |
|---|---|---|
| Podem os operadores oferecer ligações flexíveis, a quem, e quando passam a firmes? | Legislador e regulador | Quadro nacional ao abrigo do artigo 6.º-A |
| Que parte da capacidade é firme e que parte é flexível, em que blocos de tempo, a que tarifa de rede? | Operador e cliente, dentro do quadro | Acordo de ligação |
| O que deve fazer o controlador do cliente quando recebe um limite, perde a ligação, reinicia ou falha? | **GP-FCC 01** | Requisitos FCC-001 a FCC-025 |
| Com que rapidez, com que exatidão, através de que interface, com que contador? | Regulador ou operador | Anexo nacional (ver `NATIONAL_ANNEX_TEMPLATE.md`) |
| Como se avalia um controlador, e que evidências mostram que um limite foi respeitado? | **GP-FCC 02** | Níveis L0 a L3, procedimentos P01 a P07 |
| Quem pode avaliar e certificar? | Estado-Membro | Anexo nacional, entradas NA-41 e NA-42 |
| Quanto custa um incumprimento? | Operador e cliente | Acordo de ligação, fora da GP-FCC |

A especificação mantém-se deliberadamente fora da atribuição de capacidade, das tarifas e dos mercados. Um país pode adotá-la sem alterar nenhum destes aspetos.

## 3 A transição em seis passos

1. **Definir o quadro.** Transpor o artigo 6.º-A: a quem pode ser oferecida uma ligação flexível, os critérios para a conversão em firme e quando um acordo flexível pode ser permanente.
2. **Referenciar uma especificação de comportamento.** No quadro ou nas condições de ligação dos operadores, indicar a especificação técnica que o sistema de controlo de potência deve cumprir. A secção 4 apresenta uma redação modelo.
3. **Preencher o anexo nacional.** Fixar os valores determinados a nível nacional: tempo de resposta, exatidão da medição, a interface que transporta o limite, a regra de salvaguarda. O modelo enumera todas as decisões, 29 no total. Uma primeira versão pode abranger uma classe de clientes num nível de tensão.
4. **Designar os avaliadores.** Decidir que organismos podem avaliar um controlador e se é aceite uma avaliação proveniente de outro Estado-Membro. A aceitação mútua da avaliação de tipo (nível L2) é o que torna valiosa uma especificação comum.
5. **Piloto.** Realizar um pequeno número de ligações reais com um ou dois operadores. Publicar o anexo nacional, os resultados das avaliações e os problemas encontrados. Enviar os problemas a montante, como comentários à especificação.
6. **Torná-la a regra.** Incluir a referência nas condições de ligação normalizadas, fixar uma data a partir da qual as novas ligações flexíveis a seguem e rever o anexo todos os anos.

Os passos 2 a 4 não exigem nova legislação na maioria dos sistemas; inserem-se nas condições dos operadores aprovadas pelo regulador.

## 4 Texto de referência modelo

Redação ilustrativa para o quadro de um regulador ou para as condições de ligação de um operador. Adapte-a à prática de redação nacional.

> **Sistema de controlo de potência.** (1) O utilizador da rede ligado ao abrigo de um acordo de ligação flexível deve instalar e manter um sistema de controlo de potência conforme com a GP-FCC, edição [edição], perfil [perfil], tal como completada pelo anexo nacional [referência].
>
> (2) A conformidade deve ser demonstrada por uma avaliação nos níveis exigidos pelo anexo nacional, realizada por um organismo reconhecido ao abrigo de [regra nacional]. Uma avaliação de tipo emitida noutro Estado-Membro para a mesma edição e o mesmo perfil deve ser aceite quanto às partes que o anexo nacional não altere.
>
> (3) O operador da rede deve indicar o limite, o seu período de validade e a capacidade de salvaguarda na forma definida pela GP-FCC. O cumprimento de um limite deve ser determinado a partir da medição no ponto de ligação, pelo método da GP-FCC 02.
>
> (4) A presente cláusula não substitui os requisitos de proteção, de segurança e de qualidade da energia que se aplicam à ligação.

Uma referência deve indicar uma edição exata. A GP-FCC é hoje um projeto de trabalho; um piloto pode referenciá-la, mas as condições gerais vinculativas devem aguardar uma edição estável (secção 7).

## 5 Onde está a Europa

As orientações da Comissão sobre ligações à rede eficientes e atempadas (C/2025/6703, dezembro de 2025) contam 15 Estados-Membros com alguma forma de acordo de ligação flexível, em funcionamento ou em preparação. O quadro mostra o que se exige ao equipamento do cliente, para ligações de consumo, nos textos que conseguimos abrir. Os requisitos diferem em natureza, e não apenas em valor.

| País | Instrumento | O que o equipamento do cliente deve fazer | Fonte |
|---|---|---|---|
| Países Baixos | Decisões do regulador sobre direitos de transporte não firmes; projeto de lei de transposição 36 990 | Projeto de lei: um sistema de controlo de potência certificado a jusante do ponto de transferência. Prática atual: direito de transporte durante pelo menos 85% das horas, restrição anunciada com um dia de antecedência, sem especificação do equipamento | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Alemanha | Lei da Energia, artigo 17(2b), acordo de ligação flexível à rede; artigo 14a para pequenas cargas controláveis | O acordo contém requisitos técnicos para limitar a retirada ou a injeção, fixados por operador | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Áustria | Lei da Eletricidade de 2025, artigos 103 e 104 | Valor de consigna estático ou dinâmico para a potência líquida no ponto de ligação, sinalizado pelo operador | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Bélgica, Flandres | Produto do operador para ligações em média tensão a partir de 100 kVA | Armário de telecontrolo, sinal de redução em tempo real, resposta em 3 minutos, relé de subtensão, ensaio anual | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Bélgica, Valónia | Contratos-tipo de média tensão aprovados em junho de 2026 | Capacidade firme mais flexível; a parte flexível fica inativa até os operadores disporem de controlo em tempo real | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Dinamarca | Decreto 890/2026 sobre acordos de ligação flexível; condições do operador para ligação com acesso limitado à rede | Decreto: um sistema de controlo de potência certificado, cujas propriedades e desempenho são fixados nos métodos dos operadores. Condições do operador: o operador pode desligar ou reduzir a instalação; a perda do sinal remoto desliga-a; contagem separada. Método notificado do operador da rede de transporte para o consumo nas redes de distribuição: redução em 12,5 minutos, um ensaio no máximo uma vez por ano civil | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Polónia | Lei da Energia, com a redação de 2026, acordo de ligação flexível | Não especificado na lei; remetido para as condições de ligação | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| França | Oferta de ligação otimizada do operador da rede de transporte | Um calendário sazonal de horas em que a injeção ou a retirada não é permitida; sem sinal em tempo real | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Finlândia | Acordo de ligação condicional do operador da rede de transporte, em preparação | Sinais de controlo do operador, ligação de controlo direta, medições em tempo real | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Irlanda | Política de ligação de grandes consumidores de energia, dezembro de 2025 | Os operadores podem reduzir a capacidade de importação ou passá-la a estado não firme; sem especificação do controlador | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Suécia | Estudo do operador da rede de transporte sobre acordos condicionais, junho de 2025 | Redução da carga quando se prevê sobrecarga; sem especificação do sinal nem do equipamento | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Grã-Bretanha (fora da UE) | Recomendação de Engenharia G100, esquemas de limitação de importação e de exportação | Excursão corrigida em 1 minuto por defeito; estado de segurança em 15 s após uma falha; ensaios de tipo | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

A Espanha, a Itália, Portugal e a Hungria também dispõem de instrumentos ou estão a prepará-los; ainda não lemos os respetivos textos primários para ligações de consumo e deixamo-los de fora. Correções e aditamentos são bem-vindos como questões (issues).

## 6 Relação com as normas existentes

A GP-FCC não substitui um código de rede, uma norma de proteção nem um protocolo de comunicação. Define o comportamento entre eles.

- **Protocolos de comunicação** (IEC 60870-5-104, IEC 61850, OpenADR 3, interfaces nacionais em tempo real) transportam o limite. O anexo nacional indica o protocolo e mapeia-o para a autorização da GP-FCC (entrada NA-30).
- **prEN 50763** (CENELEC, em inquérito em 2026) abrange a avaliação dos serviços de flexibilidade na perspetiva da rede. Diz respeito a serviços, não ao controlador de uma ligação flexível. Uma comparação cláusula a cláusula é trabalho em aberto.
- **CLC/prTS 50783-1** (requisitos para cargas despacháveis, novo projeto) é o trabalho europeu mais próximo sobre controlo do lado da carga. O seu texto ainda não é público.
- **ENA EREC G100** é a regra nacional existente mais completa para a limitação da importação. A GP-FCC adota a sua separação entre estados de funcionamento, verificação de tipo e verificação da instalação.

Não encontrámos nenhum trabalho europeu ou internacional sobre o sistema de controlo de potência do artigo 6.º-A ou sobre a sua certificação. Se existir, diga-nos.

## 7 Do projeto à norma

Um governo não deve ter de depender do documento de uma única empresa. O percurso previsto:

1. **Revisão pública** deste projeto, aberta até 8 de janeiro de 2027, com todos os comentários e a respetiva disposição publicados.
2. **Pilotos e implementações independentes.** Uma edição posterior só é considerada estável após pelo menos duas implementações construídas de forma independente e uma instalação avaliada.
3. **Um Acordo de Workshop do CENELEC.** Um workshop está aberto a qualquer parte interessada, é conduzido por uma comissão nacional e produz um documento válido por 3 anos que pode vir a tornar-se uma Especificação Técnica ou uma Norma Europeia. Uma comissão nacional tem de o acolher; os operadores e reguladores que desejem este percurso podem dizê-lo numa questão (issue).
4. **Transferência.** Quando um organismo reconhecido assumir o trabalho, o texto desse organismo prevalece e este repositório passa a ser a sua bateria de ensaios.

## 8 O que este projeto ainda não oferece

- O primeiro perfil, S1, abrange um ponto de ligação, a importação de potência ativa, uma autorização limitada no tempo de cada vez e uma salvaguarda fixa. Programações por blocos de tempo para um ano inteiro, limites de exportação e vários pontos de alimentação exigem um perfil posterior.
- Nenhum equipamento nem instalação foi avaliado em relação a ele. Os 36 ensaios de referência são offline e sintéticos.
- Nenhum organismo de avaliação concordou em certificar com base nele.
- As traduções são assistidas por máquina e ainda não foram revistas por engenheiros falantes nativos. O texto em inglês prevalece.
