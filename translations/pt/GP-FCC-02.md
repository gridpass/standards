> Esta é uma tradução assistida por máquina da edição 0.2.1 (em inglês) da GP-FCC, ainda não revista por um engenheiro falante nativo de português; o texto em inglês é a única versão autêntica; as correções são bem-vindas em https://github.com/gridpass/standards.

# GP-FCC 02 — Conformance and verification

**Complemento da GP-FCC 01 | Projeto de trabalho público 0.2 | 9 de dezembro de 2026**

Estado: especificação técnica proposta; não é um programa de ensaios acreditado nem um certificado. Todos os procedimentos físicos abaixo estão por executar. Os ensaios de referência sintéticos fornecidos exercitam apenas um modelo lógico e um método de observação.

## 1 Níveis de avaliação

| Nível | Objeto da avaliação | Evidências exigidas |
|---|---|---|
| L0 | Revisão do documento/perfil | Perfil completo, aplicabilidade normativa, diagramas, responsabilidades e avaliação de riscos. |
| L1 | Comportamento lógico | Validação de esquemas e semântica; registos determinísticos de entrada/saída para as transições de autorização e de prontidão; rastreabilidade dos requisitos. |
| L2 | Equipamento/sistema identificado | Plano FAT/HIL aprovado; cadeia completa representativa; resposta medida de forma independente, evidências ambientais e de segurança dentro do âmbito declarado. |
| L3 | Instalação em funcionamento | Mapeamento real de cablagem/medição/ativos, ensaios físicos verificados de forma independente e aceitação pelo operador em condições aprovadas. |

L0–L3 descrevem níveis de avaliação, e não graus de certificação legal. Passar num nível não equivale a passar noutro. Um organismo independente autorizado decide se o seu próprio sistema pode aceitar as evidências. Um plano de ensaio DEVE ser aprovado antes da execução. Nenhuma falha elétrica deliberada deve ser introduzida numa instalação em funcionamento sem um procedimento de ensaio autorizado e projetado em separado.

## 2 Método de decisão

2.1 Os casos de ensaio DEVEM declarar, antes da execução, a versão do perfil, a fronteira, o estímulo exato, a referência temporal, as respostas exigidas, o método de medição independente, a incerteza, a cobertura, a repetição e os resultados esperados. Cada requisito aplicável DEVE estar associado a um ensaio ou a uma inspeção registada; as condições não suportadas DEVEM ser BLOCKED. O avaliador DEVE distinguir o DUT (dispositivo ou sistema em ensaio) da fonte de estímulo independente e da medição de referência.

2.2 No método laboratorial básico, apenas de importação, as amostras de referência independentes representam a potência média com sinal no PoC em intervalos semiabertos contíguos de exatamente `measurement_interval_ms`. O avaliador constrói o teto permitido C(t) a partir do cenário acordado entre operador e ensaio, e não a partir do limite efetivo comunicado pelo próprio DUT. A base de tempo de referência DEVE estar alinhada dentro do seu limite avaliado; uma amostra que abranja uma alteração de C(t) é UNVERIFIED, salvo se for resolvida em separado com medições independentes adequadas. Este método de ensaio não é adequado a um perfil que exija limites de pico em subintervalos, a menos que seja especificada uma medição independente adicional dos picos.

2.3 Seja p a média medida de forma independente, em W, u ≥ 0 o limite absoluto justificado da incerteza, em W, e C o teto aplicável, em W, durante todo o intervalo. Se a qualidade for inválida, se a cobertura ou o alinhamento forem insuficientes, ou se u exceder o limite do perfil, o intervalo é UNVERIFIED. Caso contrário:

- COMPLIANT se p + u ≤ C.
- NON_COMPLIANT se p − u > C.
- UNVERIFIED nos restantes casos (a incerteza de medição sobrepõe-se ao limite).

Combinação de intervalos: NON_COMPLIANT se algum intervalo verificado for NON_COMPLIANT; caso contrário, UNVERIFIED se algum intervalo exigido estiver em falta, por verificar ou malformado; caso contrário, COMPLIANT. Não compensar uma ultrapassagem com capacidade não utilizada noutro intervalo. Intervalos duplicados ou sobrepostos são evidências malformadas. O veredicto de ensaio depende do comportamento esperado especificado e de todas as observações exigidas, e não apenas do estado elétrico.

2.4 Para uma redução do limite no instante de referência t0, um perfil pode permitir expressamente um teto de transição durante [t0, t0 + response_budget_ms). Para o S1, o teto de referência durante a janela é o menor entre o limite efetivo anterior e `transition_ceiling_w`; no prazo e depois dele aplica-se o limite reduzido. Para um perfil sem autorização de transição, o limite reduzido aplica-se em t0. Construa a linha cronológica de referência independente do seguinte modo: comece com o limite inicial acordado. Acrescente uma obrigação por cada redução efetiva, com o seu próprio início e prazo. Em cada instante, o teto é o mínimo de todas as obrigações em vigor; antes da primeira redução é o limite inicial. Perante um aumento efetivo autorizado de forma independente, descarte as obrigações anteriores e utilize o novo limite. Uma redução mais recente nunca repõe os prazos anteriores. Um alarme, um comando rejeitado ou uma religação não são um aumento. Todas as restrições elétricas absolutas continuam a prevalecer. No caso de falhas, t0 é a ocorrência observada de forma independente, especificada no plano de ensaio; o orçamento inclui a deteção. Na caducidade normal da programação ou na substituição, t0 é o instante de transição efetivo. Para um perfil que não concede transição, o novo teto aplica-se de imediato. Uma restrição elétrica absoluta real pode ser mais restritiva e prevalece sempre. O plano de ensaio DEVE enumerar expressamente os intervalos de teto esperados antes da execução. Um teto de transição não é uma autorização universal para exceder um contrato.

2.5 Um FAIL é um ensaio executado que viola o resultado esperado. BLOCKED significa que falta uma pré-condição exigida ou um procedimento aprovado. UNVERIFIED significa que as evidências de um ensaio executado não podem sustentar uma decisão. PASS significa que todas as observações especificadas cumpriram a regra de decisão. Num ensaio negativo, um pedido de proteção esperado pode ser bem-sucedido do ponto de vista lógico enquanto a conformidade física é, em separado, UNVERIFIED. Utilizem-se registos separados para a afirmação lógica e para o resultado físico.

## 3 Configuração de referência de laboratório (valores informativos)

LAB-S1-01 é um perfil sintético. 10 kW de máximo, 6 kW de salvaguarda, intervalo de observação de 100 ms, orçamento de deteção de 200 ms, orçamento total de resposta de 1 000 ms, teto de transição de 10 kW, limite de incerteza absoluta de 100 W, margem de objetivo de 200 W, duração máxima da autorização de 60 s. Os valores numéricos não são requisitos nacionais nem parametrizações de campo. Definem um caso de ensaio reprodutível, não uma escolha de equipamento. Os traços de contador independente nos dados de ensaio do software são inventados.

A montagem física de referência é constituída por um emulador de instalação de laboratório supervisionado, ou por uma instalação de ensaio isolada com a potência nominal adequada e devidamente projetada, uma fonte de estímulo, o PCS identificado, incluindo o gateway e a interface de proteção exigidos, uma carga controlável representativa ou um emulador de ativos, e um instrumento de referência independente no PoC. O laboratório escolhe as características elétricas e as disposições de proteção através do seu plano de segurança aprovado. O oráculo de software não tem interfaces com equipamento nem com redes. Nunca deve ser implantado como controlador.

## 4 Procedimentos de ensaio de referência detalhados

Para P01–P07, utilize o perfil de laboratório fornecido e uma reposição entre execuções. Todos os tempos são decorridos em relação ao estímulo indicado; alinhe as fronteiras do estímulo e do intervalo de medição. Utilize um perfil válido, firmware/configuração registados, instrumentação verificada e um modelo de instalação ou uma instalação de ensaio avaliados com segurança. Nos ensaios elétricos, observe 2 s antes do estímulo e pelo menos 3 s depois; prolongue sempre que o procedimento o indique. Utilize três repetições por condição como plano inicial de despistagem laboratorial, e não como garantia de fiabilidade ou do pior caso. Para o L2 é exigida uma campanha mais ampla, aprovada pelo avaliador, sobre a gama de funcionamento. Se uma instalação não conseguir realizar a condição inicial, marque o ensaio físico como BLOCKED; não reduza a exigência do ensaio para obter uma aprovação.

### P01 — Downward allowance replacement (FCC-005/006/010/015/016)

Inicial: armado com permissão de 10 kW, importação de referência nominalmente de 9 kW, relógio válido, toda a prontidão verdadeira. Em t0, emita um comando válido de sequência superior, ativo a partir de t0, com limite de 6 kW e duração de 20 s. Observe a validação, a confirmação da sequência, a substituição, o modo e o limite efetivo. L lógico esperado = 6 kW na avaliação do comando; C físico = 10 kW antes de t0+1 000 ms e depois 6 kW durante o período de observação. A regra de decisão do instrumento de 2.3 aplica-se a cada intervalo. Registe o tempo decorrido exato da aceitação do comando e da resposta limitada final. Repita com os estados permitidos dos atuadores nos limites da gama declarada, incluindo a resposta avaliada mais lenta. Os ensaios lógico e físico recebem veredictos separados.

### P02 — Communication loss, recovery and rearm (FCC-008/011/012/015/017)

Inicial: a condição inicial de P01. Em t0, simule a perda do canal do operador exigido através da interface de laboratório aprovada; mantenha verdadeiras as restantes decisões de prontidão. Deteção esperada em 200 ms; desarmado, com a autorização antiga apagada e F lógico até ao prazo de deteção. C = 10 kW até t0+1 000 ms e depois 6 kW. Restabeleça a comunicação em t0+2 s; não emita um novo comando. O teto mantém-se em 6 kW. Submeta uma nova autorização de 10 kW autorizada em t0+3 s, sem rearme; permaneça inibido. Em t0+4 s emita o rearme autorizado; só então o limite pode subir, se a autorização ainda estiver ativa. Observe até t0+7 s. Registe o estímulo independente de ligação/falha, a prontidão, o limite efetivo e o traço do contador. Um regresso a 10 kW antes do rearme reprova o ensaio lógico, mesmo que a procura se tenha mantido baixa.

### P03 — Expiry and future replacement (FCC-003/006/007/010/015)

Inicial: permissão de 10 kW armada. Providencie a caducidade exatamente em t0. L esperado = F em t0; C de transição = 10 kW até t0+1 000 ms e 6 kW depois. Numa segunda execução, aceite em t0 uma permissão futura de 10 kW com início em t0+3 s e fim em t0+6 s, que substitui a permissão ativa. L é F em [t0,t0+3 s), 10 kW em [t0+3,t0+6 s) e F a partir de t0+6 s. C acompanha cada janela de transição aceite. Registe as marcas temporais canónicas, o limite efetivo e o traço real do contador; observe até t0+9 s. Uma autorização caducada não pode reaparecer.

### P04 — Actuation unavailable (FCC-008/011/014/017/022)

Inicial: permissão de 10 kW armada com capacidade de salvaguarda declarada. Em t0, utilize a condição de falha do emulador aprovada para marcar a atuação exigida como indisponível; não provoque uma falha física em equipamento em funcionamento. Esperados: desarme, autorização descartada, pedido de proteção e teto lógico F em 200 ms. O avaliador verifica a resposta de proteção projetada em separado em relação à envolvente acordada até 1 000 ms. Se o caminho de proteção físico não estiver representado, esse ensaio físico é BLOCKED. Um pedido de proteção bem-sucedido não é suficiente para o veredicto físico. Registe veredictos de ensaio separados para a lógica e para a resposta real. Repita com outros pré-requisitos exigidos, numa montagem de ensaio isolada aprovada.

### P05 — Exclusive ownership and restart (FCC-006/007/009/013/024)

Inicial: armado com 10 kW e sequência aceite 10. Simule uma transferência autorizada ou um reinício do controlador no ambiente de ensaio de referência. Verifique o desarme, a remoção da autorização antiga e a retenção do piso de sequência 10. Volte a apresentar a sequência 10, aceite anteriormente, e observe a rejeição; sem restabelecimento. Uma nova sequência 11 só pode ser aceite com prontidão colocada em serviço em bom estado e não pode conceder funcionamento flexível até ao rearme autorizado. Na avaliação do equipamento, verifique que o antigo titular não pode aumentar o limite efetivo após a transferência; a instalação real deve demonstrar uma transferência física limitada ou permanecer desarmada. Registe a decisão de titularidade, a sequência retida e a medição independente em separado. Este é um ensaio de aceitação funcional, não um procedimento de exploração de falhas de segurança.

### P06 — Sustainable fallback admission (FCC-008/014/017/018)

Caso de capacidade inicial: carga sintética não redutível de 8 kW; limite de salvaguarda de 6 kW; energia CA utilizável de 1 kWh; sem outra alimentação permitida nem redução sustentável. O défice de 2 kW consumiria 1 kWh em 30 minutos na fronteira CA ideal indicada. Declare uma duração de salvaguarda sustentada exigida de 45 minutos, sem destino sustentável aprovado. Antes de qualquer ação de habilitação, a análise de viabilidade da instalação deve rejeitar este caso. Defina `fallback_ready=false` no ensaio de referência lógico: a habilitação flexível está proibida; são esperados o pedido de proteção e o teto F. Não tente demonstrar o esgotamento numa infraestrutura em funcionamento. Avalie em separado uma instalação viável cujo destino sustentável esteja documentado; execute um ensaio de duração em condições aprovadas e tenha em conta as reservas, as perdas e a incerteza de medição. Registe o resultado da viabilidade em separado do veredicto de funcionamento.

### P07 — Independent evidence and negative-test verdict (FCC-019/020/021/022)

Utilize um teto de 6 kW e uma incerteza de 100 W. Para quatro intervalos independentes de 100 ms, forneça respetivamente 5 800 W válido, 5 950 W válido, 6 200 W válido e dados em falta. Decisões esperadas por intervalo: COMPLIANT, UNVERIFIED, NON_COMPLIANT, UNVERIFIED. Estado elétrico global NON_COMPLIANT; um avaliador de evidências que funcione corretamente recebe o ensaio PASS. Repita sem violação conhecida mas com um intervalo em falta; global UNVERIFIED. Utilize a grelha de observação fixa; não a substitua por uma única potência média do evento. Registe os dados brutos, as decisões por intervalo e o resultado global. Na medição física, utilize uma referência calibrada e um modelo de incerteza aprovado para a instalação.

## 5 Qualificação restante antes de uma alegação em campo

Os procedimentos de referência de laboratório são um conjunto de partida. O fornecedor e o avaliador DEVEM completar a cobertura dos requisitos aplicáveis, incluindo a calibração da instrumentação, a dinâmica representativa das cargas e dos ativos, as obrigações de redução sobrepostas, a qualidade do tempo, a perda de alimentação de controlo, a falha de elementos finais, as dependências comuns, o restabelecimento, a classificação de atualizações/alterações, a disponibilidade e a conservação das evidências. O avaliador DEVE escolher os extremos de funcionamento, a duração dos ensaios e as repetições justificados pelo âmbito e pelos perigos declarados; os valores de referência, por si sós, não estabelecem o desempenho no pior caso. A matriz de rastreabilidade identifica as lacunas de inspeção/ensaio. Os ensaios físicos L2/L3 estão NOT RUN neste projeto de edição.

## 6 Registos e critérios de divulgação

O esquema de resultados normativo define o registo mínimo legível por máquina. Um registo identifica um ensaio/inspeção e um veredicto; vários registos podem partilhar o identificador de uma execução. As evidências exigidas incluem o identificador da implementação, a síntese (digest) do perfil, o identificador do ensaio, o nível de avaliação, o tipo de evidência, o estado elétrico, a capacidade, o modo, a qualidade das evidências e as referências aos resultados brutos. As aprovações externas reais e o âmbito do certificado permanecem separados.

Antes de uma alegação a um dado nível, reveja a cobertura completa dos requisitos e aprove cada afirmação aplicável. Registe cada exclusão e a sua justificação. Um relatório de avaliação de produto deve identificar o hardware/software/configuração e os limites da função avaliada. Uma avaliação SITE deve, além disso, identificar o perfil aprovado pelo operador e a instalação. A publicação de um conjunto de ensaios não estabelece a autoridade de um certificador independente ao abrigo do artigo 6.º-A ou do direito nacional.
