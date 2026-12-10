> Esta é uma tradução assistida por máquina da edição 0.2.1 (em inglês) da GP-FCC, ainda não revista por um engenheiro falante nativo de português; o texto em inglês é a única versão autêntica; as correções são bem-vindas em https://github.com/gridpass/standards.

# Modelo de anexo nacional da GP-FCC

**Informativo | Edição 0.2.1 | 10 de dezembro de 2026**

A GP-FCC 01 fixa o comportamento de um controlador de ligação flexível e deixa os valores numéricos para um perfil (GP-FCC 01, 4.2: "Não existem limites universais de tempo de resposta ou de excursão para o S1"). Um anexo nacional é o lugar onde um regulador, um operador da rede ou uma comissão nacional de normalização fixa esses valores e indica as regras nacionais aplicáveis. Um anexo por país, ou por operador quando as regras nacionais deixam a escolha aos operadores.

Copie este ficheiro para `national/<country code>/ANNEX.md`, preencha todas as linhas e envie-o como pedido de integração (pull request) ou publique-o por si. Uma linha vazia significa "não decidido"; um perfil de instalação não pode basear-se num parâmetro por decidir.

## A. Identificação

| Item | Entrada |
|---|---|
| País e, se aplicável, operador ou região | |
| Entidade emissora e a sua competência para emitir este anexo | |
| Edição e perfil da GP-FCC referenciados (por exemplo 0.2, S1) | |
| Versão, data e estado do anexo (projeto, consulta, em vigor) | |
| Contacto para comentários | |
| Língua do texto vinculativo | |

## B. Base jurídica e âmbito

| ID | Decisão | Entrada |
|---|---|---|
| NA-01 | Instrumento nacional que permite acordos de ligação flexíveis (lei, código de rede, decisão tarifária, regra do operador), com referência | |
| NA-02 | Classes de clientes, níveis de tensão e potências de ligação a que o anexo se aplica | |
| NA-03 | Quem é o "operador" e a "autoridade" da GP-FCC 01 FCC-004 (operador da rede de distribuição, operador da rede de transporte, uma plataforma delegada) | |
| NA-04 | Regras nacionais que prevalecem sobre a GP-FCC (GP-FCC 01, 2.3), indicadas por referência | |
| NA-05 | Funções fora do S1 que as regras nacionais exigem adicionalmente (limitação da exportação, potência reativa, corrente de fase; GP-FCC 01, 1.3) e os documentos que as regem | |

## C. Parâmetros determinados a nível nacional

Cada parâmetro é um campo do perfil de instalação (`schemas/profile.schema.json`). Indique um valor fixo, um intervalo permitido ou a regra segundo a qual o operador o define para uma instalação. Indique a fonte da regra.

| ID | Campo do perfil | Significado | Valor, intervalo ou regra nacional |
|---|---|---|---|
| NA-10 | `fallback_w` | Como se obtém o limite de salvaguarda F (por exemplo, a capacidade firme do acordo de ligação) | |
| NA-11 | `max_import_w` | Como se obtém o limite máximo M | |
| NA-12 | `max_allowance_ms` | Validade máxima de uma autorização | |
| NA-13 | `detection_budget_ms` | Tempo máximo para detetar a perda de uma condição de prontidão | |
| NA-14 | `response_budget_ms` | Tempo máximo desde o evento até uma importação igual ou inferior ao limite reduzido, incluindo a deteção | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Se a importação pode permanecer acima do limite reduzido durante o orçamento de resposta e o teto que então se aplica | |
| NA-16 | `measurement_interval_ms` | Intervalo de cálculo da média da medição de referência | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Incerteza de medição permitida e margem mínima de controlo | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Período de avaliação e idades máximas da medição e do estado de saúde do canal do operador | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Qualidade do tempo | |
| NA-20 | `max_recovery_ramp_w_per_s` | Aumento mais rápido permitido da importação depois de uma restrição terminar | |

## D. Interface, medição e proteção

| ID | Decisão | Entrada |
|---|---|---|
| NA-30 | Interface de telecontrolo que transporta a autorização (protocolo, edição, perfil do operador) e o seu mapeamento para o comando canónico (`schemas/command.schema.json`) | |
| NA-31 | Como se valida a origem de um comando e que requisitos de segurança se aplicam (FCC-004) | |
| NA-32 | Fontes de tempo aceites e política de perda de relógio (FCC-007) | |
| NA-33 | Instrumento de referência: classe de exatidão exigida, propriedade e se o contador de faturação pode servir (FCC-016) | |
| NA-34 | Quando é exigida uma função de proteção independente e que ações finais são permitidas (FCC-011, FCC-017) | |
| NA-35 | Rearme: quem o pode autorizar e por que meios (FCC-009, FCC-012) | |

## E. Avaliação e ciclo de vida

| ID | Decisão | Entrada |
|---|---|---|
| NA-40 | Níveis de avaliação da GP-FCC 02 (L0 a L3) exigidos antes da exploração, por classe de clientes | |
| NA-41 | Organismos reconhecidos para avaliar e fundamento desse reconhecimento | |
| NA-42 | Se é aceite uma avaliação de tipo (L2) realizada por um organismo reconhecido noutro país | |
| NA-43 | Intervalo de verificação periódica e o que desencadeia a reavaliação (FCC-024) | |
| NA-44 | Prazo de conservação das evidências, quem pode aceder aos registos e fundamento de proteção de dados (FCC-019, FCC-021) | |
| NA-45 | Comunicação de incidentes e de intervalos não conformes: a quem, com que rapidez (FCC-025) | |
| NA-46 | Consequência de um intervalo não conforme ao abrigo do acordo de ligação (apenas referência; as condições comerciais ficam fora da GP-FCC) | |

## F. O que um anexo não pode alterar

Um anexo fixa valores e designa autoridades. Não altera o comportamento que torna duas implementações intermutáveis. O que se segue vale em todos os países (GP-FCC 01, 2.3):

1. Um comando inválido, tardio, repetido ou não autenticado nunca relaxa um limite (FCC-005).
2. Uma nova autorização aceite substitui integralmente a anterior (FCC-006).
3. Sem uma autorização válida e ativa e sem prontidão completa, o limite é o limite de salvaguarda F (FCC-007, FCC-010).
4. A perda de uma condição de prontidão desarma o controlador e descarta a autorização (FCC-011).
5. Nada é restabelecido automaticamente: são necessários um novo comando e um rearme autorizado (FCC-012).
6. A conformidade é avaliada a partir de uma medição independente no ponto de ligação, com a incerteza a contar contra a instalação (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. O veredicto de ensaio, o estado elétrico e a qualidade das evidências são registados em separado (FCC-022).

Uma necessidade nacional que entre em conflito com um destes pontos é um comentário à especificação, não uma entrada do anexo. Apresente-a como questão (issue), para que a edição seguinte a possa resolver para todos.

## G. Desvios e pontos em aberto

| Cláusula ou campo | Desvio nacional ou questão em aberto | Motivo | Apresentado a montante (ligação da questão) |
|---|---|---|---|
| | | | |
