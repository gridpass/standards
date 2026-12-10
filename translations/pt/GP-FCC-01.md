> Esta é uma tradução assistida por máquina da edição 0.2.1 (em inglês) da GP-FCC, ainda não revista por um engenheiro falante nativo de português; o texto em inglês é a única versão autêntica; as correções são bem-vindas em https://github.com/gridpass/standards.

# GP-FCC 01 — Flexible Connection Control

**Especificação funcional e de conformidade | Projeto de trabalho público 0.2 | 9 de dezembro de 2026**

Estado: especificação técnica GridPass proposta. Não é uma EN, um código de rede nacional, um sistema de certificação reconhecido, uma aprovação de instalação nem uma declaração de conformidade. Nenhum equipamento é certificado por este documento. Publicado para revisão técnica pública. A revisão externa permanece em aberto. O texto normativo consta das cláusulas 1–11 e dos esquemas enumerados na cláusula 2; os elementos de contexto e os exemplos são informativos, salvo indicação expressa em contrário.

## 1 Âmbito

1.1 Esta especificação define o comportamento observável de um sistema de controlo de potência (PCS) do lado do cliente que impõe limites flexíveis de importação de potência ativa num único ponto de ligação (PoC) declarado. Define um contrato de controlo comum, um modelo de dados do perfil de instalação e um método de evidências de conformidade. Um PCS pode utilizar diferentes controladores locais, comandos de carga ou armazenamento, desde que o sistema avaliado produza o comportamento exigido.

1.2 O primeiro perfil, **S1**, suporta um limite fixo de importação de salvaguarda e uma única autorização de importação, limitada no tempo e concedida pelo operador. Este perfil controla apenas a importação líquida positiva de potência ativa. Uma nova autorização aceite substitui a autorização anterior de forma atómica. Programações mais complexas podem ser implementadas por um perfil futuro; esta versão não declara interoperabilidade com nenhum protocolo de comunicação em particular.

1.3 O S1 NÃO DEVE ser utilizado como única função de controlo quando uma ligação exija limitação da exportação, limitação da corrente de fase ou da potência aparente, regulação da tensão ou da potência reativa, vários pontos de alimentação com restrições independentes, ou limites de emergência inferiores à salvaguarda declarada. Tais restrições DEVEM ser cobertas por funções aceites em separado e a sua interação DEVE ser avaliada na instalação. As proteções elétricas e de pessoas independentes ficam fora do protocolo e continuam em vigor. Este documento não atribui capacidade, não define a liquidação de mercado nem autoriza a exploração em tempo real.

## 2 Documentos normativos e língua

2.1 Os seguintes ficheiros pertencem a esta edição: GP-FCC-01.md (comportamento funcional); GP-FCC-02.md (método de ensaio e de avaliação); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. O perfil de referência, os vetores de ensaio e o oráculo offline são auxiliares explicativos de implementação, não uma implementação normativa de controlador. Se os auxiliares estiverem em conflito com as cláusulas normativas ou com os esquemas, comunique-se a discrepância; nenhuma alegação de conformidade pode apoiar-se na parte em conflito até à sua resolução. Se o texto e um esquema normativo estiverem em conflito, a afirmação afetada fica bloqueada até haver uma correção editorial.

2.2 DEVE (SHALL) significa obrigatório; NÃO DEVE (SHALL NOT) significa proibido; DEVERIA (SHOULD) significa recomendado, com registo do motivo de qualquer desvio; PODE (MAY) significa permitido. Estas palavras só têm força normativa quando escritas em maiúsculas. Os identificadores numerados dos requisitos identificam afirmações ensaiáveis. A conformidade é alegada em relação a esta edição exata e a um perfil designado, e não em relação a um documento sem versão nem a uma marca.

2.3 As referências externas da bibliografia informativa orientam a adoção. A lei aplicável, os documentos de ligação do operador e os respetivos requisitos de segurança vinculativos prevalecem. Uma incompatibilidade DEVE bloquear a alegação de instalação S1 até ser resolvida; um perfil de operador não pode anular silenciosamente um invariante.

## 3 Termos e grandezas

| Termo | Definição |
|---|---|
| PoC | A fronteira elétrica única identificada no perfil de instalação, incluindo o contador e todos os condutores abrangidos pela sua cobertura de medição avaliada. |
| Potência de importação P | Potência ativa com sinal no PoC, positiva para dentro da instalação do cliente; um valor negativo indica exportação. Unidade: W inteiros nos comandos. |
| F | Limite superior de importação de salvaguarda acordado, em W. Este limite não é uma promessa de fornecimento nem uma permissão para operar outro equipamento elétrico. |
| M | Limite superior máximo de importação contratado, em W, no âmbito do S1; F ≤ M. |
| Autorização | Um limite validado, de origem no operador, e um intervalo de validade UTC semiaberto [from, until). |
| Limite efetivo L | Limite superior lógico de importação calculado a partir da autorização aceite, da prontidão e do modo de funcionamento. |
| Objetivo de controlo | Objetivo interno de controlo dos atuadores. Pode ser mais restritivo do que L para ter em conta a incerteza e a dinâmica. |
| Janela de transição | Um período limitado, expressamente aceite, para atingir um limite reduzido, que nunca autoriza uma excursão acima do limite absoluto aplicável em separado. |
| Pedido de proteção | Pedido dirigido à função de proteção avaliada em separado. Não é prova de que tenha ocorrido o isolamento elétrico ou um estado de importação limitada. |
| Prontidão | Configuração, medições, capacidade dos ativos, capacidade de salvaguarda, titularidade do controlo, disponibilidade da guarda e entradas de autoridade exigidas, todas verificadas. |
| Veredicto de ensaio | PASS, FAIL, BLOCKED ou UNVERIFIED para uma afirmação designada, em condições de ensaio declaradas. |
| Estado elétrico | COMPLIANT, NON_COMPLIANT ou UNVERIFIED em relação a uma envolvente elétrica definida de forma independente. Não equivale ao veredicto de ensaio. |

## 4 Fronteira do sistema e perfil de instalação

**FCC-001 — Fronteira.** O fornecedor DEVE identificar o PCS, o gateway, o PoC medido, os elementos finais de controlo, as interfaces de proteção, o firmware, a configuração e as dependências externas. O perfil de instalação DEVE identificar o titular da ligação, o operador e o documento de ligação vinculativo. O fornecedor DEVE declarar em separado as funções avaliadas exigidas por 1.3.

**FCC-002 — Validação do perfil.** Um perfil DEVE estar em conformidade com o esquema do perfil e com as regras semânticas de 4.1. Os campos exigidos NÃO DEVEM ser inferidos de dados em falta. Um perfil de laboratório DEVE ser designado LAB; NÃO DEVE ser utilizado para autorizar uma ligação instalada. Um perfil operacional DEVE ser designado SITE e incluir registos de aprovação identificados. Uma cadeia de caracteres de referência de aprovação, por si só, não demonstra a aprovação.

**FCC-003 — Unidades e fronteira.** O PCS DEVE interpretar os limites como W inteiros não negativos no PoC designado, com sinal positivo para a importação. Um gateway DEVE converter exatamente outras unidades ou rejeitar um valor não representável ou ambíguo. MVA, corrente e potência ativa NÃO DEVEM ser tratados como intercambiáveis. Todos os campos de tempo nos comandos DEVEM ser milissegundos Unix UTC inteiros; o intervalo inclui o seu início e exclui o seu fim. Os temporizadores de duração DEVEM utilizar uma base de tempo monótona.

4.1 As verificações semânticas seguintes complementam o esquema JSON. `fallback_w` DEVE ser ≤ `max_import_w`. `margin_w` DEVE ser ≤ `fallback_w`. A incerteza máxima declarada DEVE ser ≤ `margin_w`. O intervalo de medição DEVE ser ≤ os orçamentos de deteção e de resposta. O período de avaliação e as idades máximas da medição e do estado de saúde do operador DEVEM ser ≤ o orçamento de deteção. O erro máximo do relógio e o erro de alinhamento temporal DEVEM ser inferiores ao intervalo de medição; o avaliador DEVE tê-los em conta ao resolver as amostras nas fronteiras. O orçamento de deteção DEVE ser ≤ o orçamento total de resposta. O teto absoluto de transição DEVE ser ≤ `max_import_w` e ≥ `fallback_w`. O identificador da autoridade e a época DEVEM corresponder ao perfil colocado em serviço. Um perfil SITE DEVE especificar referências documentais para a transição permitida, o método de medição, a viabilidade da salvaguarda, a coordenação das proteções e o âmbito da avaliação independente. Se alguma destas condições não estiver resolvida, o funcionamento flexível DEVE permanecer inibido.

4.2 Os perfis estabelecem valores para um ensaio ou uma instalação em particular. Não existem limites universais de tempo de resposta ou de excursão para o S1. Os valores LAB-S1-01 fornecidos são sintéticos e NÃO DEVEM ser tratados como requisitos de um código de rede.

## 5 Contrato de autorização do operador

**FCC-004 — Autoridade.** Um PCS DEVE aceitar uma autorização apenas através da autoridade e do mapeamento de ligação colocados em serviço no seu perfil. O adaptador de transporte DEVE fornecer um resultado de validação da origem justificado de forma independente. Os campos JSON são identificadores, não autenticação. O fornecedor DEVE documentar o estabelecimento de confiança, o ciclo de vida da segurança, a qualidade do relógio e a deteção de perdas para a interface real.

**FCC-005 — Comando válido.** O comando canónico DEVE satisfazer command.schema.json; corresponder à ligação, à autoridade e à época do perfil; ter uma sequência superior ao valor máximo de sequência aceite retido; ter from < until; ter until > UTC atual; ter duração ≤ `max_allowance_ms`; e ter F ≤ limite ≤ M. Um PCS DEVE rejeitar um comando que falhe qualquer verificação e registar o motivo. Um comando inválido NÃO DEVE relaxar um limite existente. Uma alteração de perfil ou da época da autoridade DEVE utilizar um processo de colocação em serviço autorizado em separado, enquanto o funcionamento flexível estiver inibido; um comando não pode solicitar a reposição da época.

**FCC-006 — Substituição atómica.** A aceitação DEVE confirmar de forma duradoura o valor máximo de sequência antes da utilização flexível do comando. A aceitação DEVE substituir integralmente a autorização anterior; não há fusão, fila de espera nem continuação implícita. Um comando que começa no futuro retira de imediato a permissão flexível anterior; a instalação utiliza F até ao início do novo intervalo. Os emissores DEVEM ter em conta esta regra de substituição. A rejeição DEVE deixar inalterada a autorização aceite anterior, sujeita às suas próprias regras de caducidade e de falha.

**FCC-007 — Validade temporal.** No instante exato do início de um intervalo válido, a autorização passa a ser elegível; no instante exato do fim, deixa de ser elegível. Uma permissão em falta, inválida, caducada ou ainda não ativa NÃO DEVE implicar acesso a M. O PCS DEVE inibir a utilização flexível quando a qualidade do relógio for inválida e NÃO DEVE restabelecer uma permissão substituída após uma correção de tempo. Um reinício DEVE preservar o piso de sequência aceite, mas DEVE descartar a autorização antiga e exigir um novo comando e um rearme. Se o piso de sequência não puder ser estabelecido, o PCS DEVE inibir a utilização flexível até que um novo processo de colocação em serviço autorizado esteja concluído.

## 6 Comportamento em funcionamento

**FCC-008 — Prontidão.** O PCS DEVE monitorizar e expor as seguintes decisões booleanas: perfil colocado em serviço e estado de sequência duradouro válidos; canal do operador em bom estado; relógio em bom estado; medição no PoC em bom estado; disponibilidade dos atuadores suficiente; guarda independente pronta quando exigida; titularidade exclusiva do controlo válida; salvaguarda sustentável viável. Cada decisão DEVE ter uma fonte documentada e um período de validade. Uma decisão exigida em falta, desatualizada ou incerta DEVE ser tratada como falsa. As atualizações exigidas do estado da medição e do canal do operador DEVEM respeitar os limites de idade do perfil. O PCS DEVE avaliar a prontidão exigida e o limite efetivo pelo menos uma vez em cada período de avaliação declarado, incluindo na fronteira da programação declarada, dentro da sua tolerância temporal. A exatidão do relógio e do tempo das medições deve ser avaliada em relação aos limites declarados. Uma guarda exigida não se torna independente apenas por executar um segundo processo.

**FCC-009 — Arranque e armamento.** O arranque e o reinício DEVEM começar desarmados, sem autorização ativa. Um rearme local autorizado e explícito DEVE ser aceite apenas se todas as decisões de prontidão exigidas forem verdadeiras e se tiver sido aceite uma autorização válida e não caducada desde o arranque ou desde a última falha. O rearme NÃO DEVE, por si só, aumentar o limite. Um rearme rejeitado NÃO DEVE alterar o estado armado existente. O PCS DEVE implementar apenas as combinações de modo e limite do Quadro 1.

**FCC-010 — Seleção do limite.** Quando todas as decisões de prontidão são verdadeiras e o PCS está armado, L DEVE ser igual ao limite da autorização corrente dentro do seu intervalo de validade; caso contrário, L DEVE ser igual a F. Se for exigido um pedido de proteção, o teto lógico mantém-se F, mas o estado elétrico não é estabelecido por essa saída. O PCS DEVE impedir que um pedido de otimização, de supervisão ou de um ativo aumente L. O objetivo interno DEVE ter em conta a margem configurada e as restrições de funcionamento declaradas; o objetivo não é prova de conformidade.

**FCC-011 — Tratamento de falhas.** A perda de qualquer decisão de prontidão exigida DEVE desarmar o PCS e descartar a autorização corrente antes de esta poder conceder mais direitos flexíveis. O PCS DEVE solicitar uma resposta de proteção avaliada em separado se a validade da configuração/sequência, a medição, a capacidade dos atuadores, a guarda, a titularidade do controlo ou a salvaguarda sustentável não estiverem disponíveis. Quando apenas a prontidão da ligação ou do relógio for falsa e todos os pré-requisitos da salvaguarda se verificarem, o PCS DEVE solicitar a limitação para a salvaguarda. A deteção da perda DEVE satisfazer o orçamento de deteção do perfil. A resposta física independente DEVE satisfazer o orçamento de resposta completo, medido desde a ocorrência da falha definida no ensaio, e não apenas desde o alarme do controlador.

**FCC-012 — Recuperação.** O restabelecimento da comunicação, da sincronização do tempo ou de outro pré-requisito NÃO DEVE repor uma autorização descartada nem rearmar automaticamente o sistema. O PCS DEVE exigir um novo comando válido e um rearme autorizado explícito depois de a prontidão ser reposta. O valor máximo de sequência DEVE sobreviver à falha. O PCS DEVE rejeitar comandos enquanto qualquer decisão de prontidão for falsa. A caducidade normal da autorização, sem falha, não desarma o PCS; autorizações válidas posteriores aceites podem tornar-se elegíveis enquanto este permanecer armado.

**FCC-013 — Titularidade e transferência.** A instalação avaliada DEVE assegurar que apenas o caminho de controlo autorizado pode conceder ou manter o funcionamento flexível. A transferência de controlo, a manutenção planeada e o encerramento DEVEM desarmar ou transferir para um caminho de imposição limitado verificado antes de libertar a autoridade; o destinatário e o seu limite efetivo DEVEM ser verificados. As ações diferidas do antigo titular NÃO DEVEM aumentar o limite aceite. A instalação DEVE avaliar as dependências comuns e a resposta real dos elementos finais.

**Quadro 1 — Seleção ordenada do modo em cada avaliação.** Avaliar de cima para baixo. Uma função de proteção mais restritiva continua a prevalecer, independentemente destes modos. Um F fixo é um teto lógico mesmo que a imposição física não esteja disponível.

| Condição | Modo | L | Armado / autorização |
|---|---|---|---|
| Prontidão de configuração/sequência, medição, atuadores, guarda, titularidade ou salvaguarda falsa | PROTECTIVE_REQUESTED | F | Falso / apagada |
| Caso contrário, ligação ou relógio falso | FALLBACK | F | Falso / apagada |
| Tudo pronto; não armado | INHIBITED | F | Falso / retida apenas se acabada de aceitar |
| Tudo pronto; armado; autorização ativa | ENFORCING | Limite da autorização | Verdadeiro / retida |
| Tudo pronto; armado; sem autorização ativa | FALLBACK | F | Verdadeiro / retida até caducar |

6.1 Num único instante de avaliação, aplica-se primeiro o reinício; depois a prontidão e a caducidade; depois a validação do comando e a substituição atómica; depois o rearme autorizado; depois a seleção do modo e de L. Uma falha nesse instante tem precedência sobre o comando ou o rearme. A prontidão é avaliada antes de ativar qualquer carga flexível física. O modelo de referência lógico consome decisões de prontidão validadas e marcas temporais sintéticas; não implementa um gateway real, um watchdog nem um atuador de proteção.

## 7 Desempenho físico e admissão sustentável

**FCC-014 — Caso de admissão.** Antes de habilitar o funcionamento flexível, a instalação DEVE demonstrar uma resposta limitada viável para a duração acordada e para as piores condições avaliadas, utilizando os ativos controláveis reais, a energia utilizável, a potência, a resposta e as reservas. O caso de salvaguarda DEVE identificar o estado final sustentável depois de esgotado o armazenamento finito. Uma capacidade desconhecida ou insuficiente DEVE inibir o funcionamento flexível. A potência nominal de placa ou uma previsão de otimização, por si só, NÃO DEVEM contar como evidência de capacidade.

**FCC-015 — Resposta medida.** O PCS e as suas funções externas avaliadas DEVEM atingir a envolvente elétrica estabelecida de forma independente na GP-FCC-02. O tempo de resposta completo inclui a deteção da falha, a comunicação, o controlo, o movimento dos atuadores e a estabilização. O perfil DEVE definir o evento de referência, o orçamento de deteção, o orçamento de resposta completo e a envolvente de transição permitida. Cada redução do limite DEVE ser tratada de forma independente; uma redução posterior NÃO DEVE prolongar o prazo de resposta anterior. Um aumento autorizado pode substituir apenas a obrigação anterior aplicável quando a nova permissão se tornar efetivamente válida. Se nenhuma autorização de transição for expressamente aceite (`transition_allowed=false`), nenhuma é inferida.

**FCC-016 — Garantia da medição.** A instalação DEVE fornecer uma medição de referência independente, para verificação, no PoC. A cobertura da medição, o sinal, as relações de TI/TT, a incerteza, o alinhamento temporal, o intervalo, a qualidade e o tratamento de dados em falta DEVEM ser verificados. O aviso de receção, a potência solicitada ao ativo e a potência calculada da bateria NÃO DEVEM substituir a importação medida no PoC. Não se deve presumir que o instrumento é exato apenas porque dois processos de software concordam.

**FCC-017 — Ação final.** A instalação DEVE verificar a resposta limitada completa, incluindo a atuação parcial ou falhada, a perda de execução do controlador ou da alimentação de controlo, a perda da medição exigida e as dependências comuns relevantes. Um pedido de proteção ou um alarme NÃO DEVE ser tratado como conformidade elétrica alcançada. A conceção da proteção DEVE respeitar os requisitos aplicáveis de segurança de pessoas, de proteção elétrica e de cargas críticas. Se não for possível conciliá-los, a instalação não é elegível para este perfil.

**FCC-018 — Restabelecimento e qualidade do serviço.** O PCS DEVE respeitar o limite efetivo corrente durante o restabelecimento e a recarga. O perfil DEVE indicar a taxa de restabelecimento permitida e a política de restabelecimento avaliada em separado. Um aumento comandado do objetivo interno de potência NÃO DEVE exceder a rampa máxima de recuperação do perfil; uma instalação com um método de recuperação exigido diferente deve documentar a interação aprovada e manter-se dentro deste limite. A instalação DEVE registar a capacidade adicional utilizável, a duração da restrição, a disponibilidade, a reserva de energia e as interrupções do cliente em separado da conformidade com o limite elétrico; uma alegação de conformidade S1 não implica nenhuma capacidade útil mínima.

## 8 Evidências e decisões

**FCC-019 — Registos de eventos.** O PCS DEVE conservar ou exportar um registo alinhado no tempo da identidade do perfil e da configuração, da autorização recebida e do resultado da validação, das transições de prontidão, do limite efetivo, do modo de funcionamento, das ações de comando, do retorno final, das amostras do contador e da qualidade dos dados. Os dados de origem e os dados derivados DEVEM ser distinguíveis. As medições de ensaio independentes DEVEM ser mantidas separadas das medições comunicadas pelo controlador.

**FCC-020 — Cobertura e incerteza.** O avaliador DEVE aplicar as regras de observação da GP-FCC-02. Dados em falta, desatualizados, não alinhados ou incertos NÃO DEVEM estabelecer a conformidade. Uma violação observada DEVE permanecer visível mesmo que outros intervalos não estejam verificados. O cálculo de médias da medição NÃO DEVE ocultar violações dentro da janela de observação definida no perfil.

**FCC-021 — Integridade e disponibilidade das evidências.** As evidências DEVEM estar associadas à implementação, à configuração, ao estímulo, ao instrumento e à base de tempo exatos que foram ensaiados. O avaliador DEVE registar as somas de controlo e a custódia dos registos exportados. A falha do registo DEVE ser declarada e NÃO DEVE desativar a imposição exigida. A perda de evidências exigidas DEVE ser tratada pela política de funcionamento acordada; uma soma de controlo não estabelece a verdade física.

**FCC-022 — Veredictos separados.** O registo de resultado DEVE estar em conformidade com result.schema.json e distinguir o veredicto de ensaio, o estado elétrico observado, a capacidade, o modo de funcionamento e a qualidade das evidências. Um ensaio negativo pode ser bem-sucedido porque uma falha foi corretamente rejeitada ou tratada, mesmo quando o estado elétrico observado é NON_COMPLIANT. Uma alegação de ensaio NÃO DEVE basear-se num ensaio não executado ou bloqueado.

## 9 Avaliação e ciclo de vida

**FCC-023 — Âmbito da alegação.** O fornecedor DEVE declarar a edição e o perfil suportados, o hardware/software/configuração ensaiados, a interface, a fronteira da instalação, as exclusões e as evidências. O resultado de um ensaio lógico de conformidade não é uma avaliação de tipo física, uma aceitação da instalação nem um certificado legal. Uma alegação DEVE identificar que nível de avaliação da GP-FCC-02 foi concluído.

**FCC-024 — Alterações.** O fornecedor e o proprietário da instalação DEVEM manter uma classificação das alterações: A, parâmetro dentro de um intervalo já avaliado, com validação documentada; B, alteração de comportamento/software que exige regressão e os ensaios físicos afetados; C, alteração da instalação, dos ativos ou da topologia que exige revisão da instalação e os ensaios de colocação em serviço afetados; D, alteração do âmbito da avaliação que exige a decisão do organismo independente. As alterações não classificadas DEVEM suspender a habilitação flexível ou a alegação afetada até serem revistas. O operador e qualquer certificador mantêm a sua própria competência de aprovação de alterações.

**FCC-025 — Responsabilidade operacional.** O titular da ligação DEVE manter a responsabilidade pela ligação e pelo plano de exploração da instalação aceite. O fornecedor DEVE fornecer procedimentos documentados de colocação em serviço, verificação periódica, comunicação de incidentes, apoio e recuperação da configuração. O operador aplicável e o organismo de avaliação independente DEVEM determinar a sua própria aceitação e reconhecimento. A aprovação da instalação está fora da competência do autor.

## 10 Adoção e extensão

10.1 As implementações podem utilizar outras representações e interfaces internas se reproduzirem a semântica do S1 e fornecerem as evidências exigidas. O S1 não especifica um protocolo de comunicação, um nível de integridade de segurança, características nominais de equipamento nem uma marca de certificação. O perfil de telecontrolo real e a sua avaliação de segurança pertencem ao processo de aprovação da instalação. Nenhum serviço proprietário da GridPass é necessário para implementar os registos canónicos.

10.2 Um perfil futuro para concessões programadas de vários intervalos, potência bidirecional, restrições de vários PoC ou salvaguarda dinâmica tem de definir o seu próprio esquema, semântica e ensaios. Não pode ser apresentado como S1 sob uma versão inalterada.

## 11 Declaração de conformidade

Uma implementação DEVE declarar que requisitos FCC aplicáveis foram avaliados. A declaração de conformidade DEVE enumerar cada requisito e o respetivo resultado de ensaio ou de inspeção, incluindo as exclusões e os bloqueios, e identificar o perfil exato e a fronteira da avaliação. Só uma avaliação aplicável completa pode sustentar uma alegação de conformidade com esse âmbito. Um projeto público, a validação de esquemas ou um conjunto de ensaios do oráculo de referência aprovado NÃO DEVEM ser descritos como um certificado de produto nem como uma permissão de ligação.

## Bibliografia informativa

Estas fontes inspiraram a separação entre requisitos, modelos de dados e verificação. Não são adotadas na íntegra e os seus direitos de autor pertencem aos respetivos titulares. Não se alega conformidade cláusula a cláusula com nenhuma EN.

- ENA EREC G100 Issue 2 Amendment 2 (abril de 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification e https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026, registo do projeto (projeto de norma): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Diretiva (UE) 2024/1711, alteração que insere o artigo 6.º-A: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edição 1 (18 de novembro de 2026), âmbito público oficial (apenas referência norte-americana): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (estrutura e redação): https://www.iso.org/directives-and-policies.html
- RFC 2119 e RFC 8174, terminologia dos níveis de requisito: https://www.rfc-editor.org/info/rfc2119/ e https://www.rfc-editor.org/info/rfc8174/
