> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.


# Plantilla de anexo nacional de GP-FCC

**Informativa | Edición 0.2.1 | 10 de diciembre de 2026**

GP-FCC 01 fija el comportamiento de un controlador de conexión flexible y deja las cifras a un perfil (GP-FCC 01, 4.2: «No existen límites universales de tiempo de respuesta ni de desviación para S1»). Un anexo nacional es el lugar donde un regulador, un gestor de red o un comité nacional de normalización fija esas cifras y designa las normas nacionales aplicables. Un anexo por país, o por gestor de red cuando las normas nacionales dejan la elección a los gestores.

Copie este archivo en `national/<country code>/ANNEX.md`, cumplimente todas las filas y envíelo como solicitud de incorporación de cambios (pull request) o publíquelo usted mismo. Una fila vacía significa «no decidido»; un perfil de instalación no puede basarse en un parámetro no decidido.

## A. Identidad

| Elemento | Entrada |
|---|---|
| País y, cuando proceda, gestor de red o región | |
| Organismo emisor y su competencia para emitir este anexo | |
| Edición y perfil de GP-FCC a los que se remite (por ejemplo, 0.2, S1) | |
| Versión, fecha y estado del anexo (borrador, consulta, en vigor) | |
| Contacto para comentarios | |
| Lengua del texto vinculante | |

## B. Base jurídica y alcance

| ID | Decisión | Entrada |
|---|---|---|
| NA-01 | Instrumento nacional que permite los acuerdos de conexión flexible (ley, código de red, decisión tarifaria, norma del gestor de red), con su referencia | |
| NA-02 | Clases de cliente, niveles de tensión y capacidades de conexión a los que se aplica el anexo | |
| NA-03 | Quién es el «gestor de red» y la «autoridad» de GP-FCC 01 FCC-004 (gestor de la red de distribución, gestor de la red de transporte, una plataforma delegada) | |
| NA-04 | Normas nacionales que prevalecen sobre GP-FCC (GP-FCC 01, 2.3), enumeradas por referencia | |
| NA-05 | Funciones ajenas a S1 que las normas nacionales exigen además (limitación de la exportación, potencia reactiva, corriente de fase; GP-FCC 01, 1.3) y los documentos que las regulan | |

## C. Parámetros determinados a escala nacional

Cada parámetro es un campo del perfil de instalación (`schemas/profile.schema.json`). Indique un valor fijo, un intervalo permitido o la regla con la que el gestor de red lo fija para una instalación. Indique la fuente de la regla.

| ID | Campo del perfil | Significado | Valor, intervalo o regla nacional |
|---|---|---|---|
| NA-10 | `fallback_w` | Cómo se obtiene el límite de respaldo F (por ejemplo, la capacidad firme del acuerdo de conexión) | |
| NA-11 | `max_import_w` | Cómo se obtiene el límite máximo M | |
| NA-12 | `max_allowance_ms` | Validez máxima de una habilitación | |
| NA-13 | `detection_budget_ms` | Tiempo máximo para detectar la pérdida de una condición de disponibilidad operativa | |
| NA-14 | `response_budget_ms` | Tiempo máximo desde el evento hasta una importación igual o inferior al límite reducido, incluida la detección | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Si la importación puede mantenerse por encima del límite reducido durante el presupuesto de respuesta, y el techo que se aplica entonces | |
| NA-16 | `measurement_interval_ms` | Intervalo de promediado de la medida de referencia | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Incertidumbre de medida permitida y margen mínimo de control | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Periodo de evaluación y edades máximas de la medida y del estado de salud de la vía hacia el gestor de red | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Calidad del tiempo | |
| NA-20 | `max_recovery_ramp_w_per_s` | Mayor aumento permitido de la importación tras el fin de una restricción | |

## D. Interfaz, medida y protección

| ID | Decisión | Entrada |
|---|---|---|
| NA-30 | Interfaz de telecontrol que transmite la habilitación (protocolo, edición, perfil del gestor de red) y su correspondencia con la orden canónica (`schemas/command.schema.json`) | |
| NA-31 | Cómo se valida el origen de una orden y qué requisitos de seguridad se aplican (FCC-004) | |
| NA-32 | Fuentes de tiempo aceptadas y política en caso de pérdida del reloj (FCC-007) | |
| NA-33 | Instrumento de referencia: clase de exactitud exigida, titularidad y si puede servir el contador de facturación (FCC-016) | |
| NA-34 | Cuándo se exige una función de protección independiente y qué acciones finales se permiten (FCC-011, FCC-017) | |
| NA-35 | Rearme: quién puede autorizarlo y por qué medios (FCC-009, FCC-012) | |

## E. Evaluación y ciclo de vida

| ID | Decisión | Entrada |
|---|---|---|
| NA-40 | Niveles de evaluación de GP-FCC 02 (L0 a L3) exigidos antes de la operación, por clase de cliente | |
| NA-41 | Organismos reconocidos para evaluar y fundamento de ese reconocimiento | |
| NA-42 | Si se acepta una evaluación de tipo (L2) realizada por un organismo reconocido de otro país | |
| NA-43 | Intervalo de verificación periódica y qué motiva una nueva evaluación (FCC-024) | |
| NA-44 | Periodo de conservación de las evidencias, quién puede acceder a los registros y fundamento de protección de datos (FCC-019, FCC-021) | |
| NA-45 | Notificación de incidentes y de intervalos no conformes: a quién y con qué rapidez (FCC-025) | |
| NA-46 | Consecuencia de un intervalo no conforme conforme al acuerdo de conexión (solo referencia; las condiciones comerciales quedan fuera de GP-FCC) | |

## F. Lo que un anexo no puede cambiar

Un anexo fija valores y designa autoridades. No altera el comportamiento que hace intercambiables dos implementaciones. Lo siguiente se cumple en todos los países (GP-FCC 01, 2.3):

1. Una orden inválida, tardía, repetida o no autenticada nunca relaja un límite (FCC-005).
2. Una nueva habilitación aceptada sustituye por completo a la anterior (FCC-006).
3. Sin una habilitación válida y activa y sin plena disponibilidad operativa, el límite es el límite de respaldo F (FCC-007, FCC-010).
4. La pérdida de una condición de disponibilidad operativa desarma el controlador y descarta la habilitación (FCC-011).
5. Nada se restablece automáticamente: hacen falta una orden nueva y un rearme autorizado (FCC-012).
6. El cumplimiento se juzga a partir de una medida independiente en el punto de conexión, con la incertidumbre contando en contra de la instalación (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. El veredicto del ensayo, el estado eléctrico y la calidad de las evidencias se registran por separado (FCC-022).

Una necesidad nacional que contradiga alguna de ellas es un comentario a la especificación, no una entrada del anexo. Plantéela como incidencia para que la próxima edición pueda resolverla para todos.

## G. Desviaciones y puntos abiertos

| Cláusula o campo | Desviación nacional o cuestión abierta | Motivo | Planteada a origen (enlace a la incidencia) |
|---|---|---|---|
| | | | |
