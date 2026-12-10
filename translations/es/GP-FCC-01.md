> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.


# GP-FCC 01 — Flexible Connection Control (control de la conexión flexible)

**Especificación funcional y de conformidad | Borrador de trabajo público 0.2 | 9 de diciembre de 2026**

Estado: especificación técnica de GridPass propuesta. No es una norma EN, un código de red nacional, un esquema de certificación reconocido, una aprobación de instalación ni una declaración de conformidad. Este documento no certifica ningún equipo. Se publica para su revisión técnica pública. La revisión externa sigue abierta. El texto normativo figura en las cláusulas 1–11 y en los esquemas enumerados en la cláusula 2; los antecedentes y los ejemplos son informativos, salvo que se designen expresamente de otro modo.

## 1 Alcance

1.1 Esta especificación define el comportamiento observable de un sistema de control de la potencia (PCS) del lado del cliente que aplica límites flexibles a la importación de potencia activa en un punto de conexión (PoC) declarado. Define un contrato de control común, un modelo de datos del perfil de instalación y un método de evidencias de conformidad. Un PCS puede utilizar distintos controladores locales, controles de carga o almacenamiento, siempre que el sistema evaluado proporcione el comportamiento exigido.

1.2 El primer perfil, **S1**, admite un límite de importación de respaldo fijo y una única habilitación de importación, limitada en el tiempo y autorizada por el gestor de red. Este perfil solo controla la importación neta positiva de potencia activa. Una nueva habilitación aceptada sustituye de forma atómica a la habilitación anterior. Un perfil futuro puede implementar programaciones más complejas; esta versión no declara interoperabilidad con ningún protocolo de comunicación concreto.

1.3 S1 NO DEBE utilizarse como única función de control cuando una conexión exija limitación de la exportación, limitación de la corriente de fase o de la potencia aparente, regulación de la tensión o de la potencia reactiva, varias alimentaciones con restricciones independientes o límites de emergencia inferiores al límite de respaldo declarado. Dichas restricciones DEBEN quedar cubiertas por funciones aceptadas por separado, y su interacción DEBE evaluarse en la instalación. Las protecciones eléctricas y de las personas independientes quedan fuera del protocolo y siguen siendo efectivas. Este documento no asigna capacidad, no define la liquidación del mercado ni autoriza la operación en servicio.

## 2 Documentos normativos y lenguaje

2.1 Los archivos siguientes pertenecen a esta edición: GP-FCC-01.md (comportamiento funcional); GP-FCC-02.md (método de ensayo y evaluación); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. El perfil de referencia, los vectores de ensayo y el oráculo sin conexión son ayudas explicativas de implementación, no una implementación normativa de un controlador. Si las ayudas contradicen las cláusulas normativas o los esquemas, debe notificarse la discrepancia; ninguna declaración de conformidad puede basarse en la parte contradictoria hasta que se resuelva. Si el texto contradice un esquema normativo, la afirmación afectada queda bloqueada hasta que se efectúe una corrección editorial.

2.2 DEBE (SHALL) significa obligatorio; NO DEBE (SHALL NOT) significa prohibido; DEBERÍA (SHOULD) significa recomendado, con registro del motivo de cualquier desviación; PUEDE (MAY) significa permitido. Estas palabras tienen fuerza normativa únicamente cuando se escriben en mayúsculas. Los identificadores numerados de los requisitos designan afirmaciones verificables mediante ensayo. La conformidad se declara respecto de esta edición exacta y de un perfil con nombre, no respecto de un documento sin versión ni de una marca.

2.3 Las referencias externas de la bibliografía informativa orientan la adopción. Prevalecen la legislación aplicable, los documentos de conexión del gestor de red y sus requisitos de seguridad vinculantes. Una incompatibilidad DEBE bloquear la declaración de una instalación S1 hasta que se resuelva; un perfil del gestor de red no puede anular en silencio un invariante.

## 3 Términos y magnitudes

| Término | Definición |
|---|---|
| PoC | El único límite eléctrico identificado en el perfil de instalación, que incluye el contador y todos los conductores dentro de su cobertura de medida evaluada. |
| Potencia de importación P | Potencia activa con signo en el PoC, positiva hacia la instalación del cliente; un valor negativo indica exportación. Unidad: W enteros para las órdenes. |
| F | Límite superior de importación de respaldo acordado, en W. Este límite no es una promesa de suministro ni un permiso para operar otros equipos eléctricos. |
| M | Límite superior de importación máximo contratado, en W, dentro de S1; F ≤ M. |
| Habilitación | Un límite validado, originado en el gestor de red, y un intervalo de validez UTC semiabierto [from, until). |
| Límite efectivo L | Límite superior lógico de importación calculado a partir de la habilitación aceptada, la disponibilidad operativa y el modo de funcionamiento. |
| Objetivo de control | Objetivo interno de control de los actuadores. Puede ser más restrictivo que L para tener en cuenta la incertidumbre y la dinámica. |
| Ventana de transición | Periodo acotado y aceptado de forma explícita para alcanzar un límite reducido, que nunca autoriza una desviación por encima del límite absoluto aplicable por separado. |
| Solicitud de protección | Solicitud dirigida a la función de protección evaluada por separado. No es evidencia de que se haya producido el aislamiento eléctrico ni un estado de importación acotado. |
| Disponibilidad operativa | Configuración verificada, medidas, capacidad de los activos, capacidad de respaldo, titularidad del control, disponibilidad de la salvaguarda y entradas de autoridad exigidas. |
| Veredicto del ensayo | PASS, FAIL, BLOCKED o UNVERIFIED para una afirmación designada en condiciones de ensayo establecidas. |
| Estado eléctrico | COMPLIANT, NON_COMPLIANT o UNVERIFIED respecto de una envolvente eléctrica definida de forma independiente. No equivale al veredicto del ensayo. |

## 4 Límite del sistema y perfil de instalación

**FCC-001 — Límite.** El suministrador DEBE identificar el PCS, la pasarela, el PoC medido, los elementos finales de control, las interfaces de protección, el firmware, la configuración y las dependencias externas. El perfil de instalación DEBE identificar al titular de la conexión, al gestor de red y al documento de conexión vinculante. El suministrador DEBE declarar las funciones evaluadas por separado que exige 1.3.

**FCC-002 — Validación del perfil.** Un perfil DEBE ajustarse al esquema de perfil y a las reglas semánticas de 4.1. Los campos obligatorios NO DEBEN inferirse de la ausencia de datos. Un perfil de laboratorio DEBE designarse LAB; NO DEBE utilizarse para autorizar una conexión instalada. Un perfil operativo DEBE designarse SITE e incluir registros de aprobación identificados. Una cadena de referencia de aprobación, por sí sola, no demuestra la aprobación.

**FCC-003 — Unidades y límite.** El PCS DEBE interpretar los límites como W enteros no negativos en el PoC designado, con signo positivo para la importación. Una pasarela DEBE convertir otras unidades de forma exacta o rechazar un valor no representable o ambiguo. MVA, corriente y potencia activa NO DEBEN tratarse como intercambiables. Todos los campos de tiempo de las órdenes DEBEN ser milisegundos Unix UTC enteros; el intervalo incluye su inicio y excluye su fin. Los temporizadores de duración DEBEN utilizar una base de tiempo monótona.

4.1 Las comprobaciones semánticas siguientes complementan el esquema JSON. `fallback_w` DEBE ser ≤ `max_import_w`. `margin_w` DEBE ser ≤ `fallback_w`. La incertidumbre máxima declarada DEBE ser ≤ `margin_w`. El intervalo de medida DEBE ser ≤ los presupuestos de detección y de respuesta. El periodo de evaluación y las edades máximas de la medida y del estado de salud del gestor de red DEBEN ser ≤ el presupuesto de detección. El error máximo de reloj y el error de alineación temporal DEBEN ser inferiores al intervalo de medida; el evaluador DEBE tenerlos en cuenta al resolver las muestras situadas en los límites. El presupuesto de detección DEBE ser ≤ el presupuesto de respuesta total. El techo absoluto de transición DEBE ser ≤ `max_import_w` y ≥ `fallback_w`. El identificador y la época de la autoridad DEBEN coincidir con el perfil puesto en servicio. Un perfil SITE DEBE especificar referencias documentales para la transición permitida, el método de medida, la viabilidad del respaldo, la coordinación de protecciones y el alcance de la evaluación independiente. Si alguna de estas condiciones queda sin resolver, la operación flexible DEBE permanecer inhibida.

4.2 Los perfiles establecen valores para un ensayo o una instalación determinados. No existen límites universales de tiempo de respuesta ni de desviación para S1. Los valores LAB-S1-01 suministrados son sintéticos y NO DEBEN tratarse como requisitos de un código de red.

## 5 Contrato de habilitación del gestor de red

**FCC-004 — Autoridad.** Un PCS DEBE aceptar una habilitación únicamente a través de la autoridad y la correspondencia de conexión puestas en servicio en su perfil. El adaptador de transporte DEBE suministrar un resultado de validación de origen justificado de forma independiente. Los campos JSON son identificadores, no autenticación. El suministrador DEBE documentar el establecimiento de la confianza, el ciclo de vida de la seguridad, la calidad del reloj y la detección de pérdidas para la interfaz real.

**FCC-005 — Orden válida.** La orden canónica DEBE satisfacer command.schema.json; coincidir con la conexión, la autoridad y la época del perfil; tener un número de secuencia superior a la marca de nivel máximo aceptada y conservada; cumplir from < until; cumplir until > UTC actual; tener una duración ≤ `max_allowance_ms`; y cumplir F ≤ límite ≤ M. Un PCS DEBE rechazar una orden que incumpla cualquiera de las comprobaciones y registrar el motivo. Ninguna orden inválida DEBE relajar un límite existente. Un cambio de perfil o de época de la autoridad DEBE seguir un proceso de puesta en servicio autorizado por separado mientras la operación flexible esté inhibida; una orden no puede solicitar un restablecimiento de época.

**FCC-006 — Sustitución atómica.** La aceptación DEBE registrar de forma duradera la marca de nivel máximo de la secuencia antes del uso flexible de la orden. La aceptación DEBE sustituir la habilitación anterior en su totalidad; no hay fusión, cola ni continuación implícita. Una orden que comienza en el futuro retira de inmediato el permiso flexible anterior; la instalación utiliza F hasta que comience el nuevo intervalo. Los emisores DEBEN tener en cuenta esta regla de sustitución. El rechazo DEBE dejar sin cambios la habilitación aceptada anterior, sujeta a sus propias reglas de expiración y de fallo.

**FCC-007 — Validez temporal.** En el instante exacto de inicio de un intervalo válido la habilitación pasa a ser elegible; en el instante exacto de su fin deja de serlo. Un permiso ausente, inválido, expirado o aún no activo NO DEBE implicar el acceso a M. El PCS DEBE inhibir el uso flexible cuando la calidad del reloj sea inválida y NO DEBE restablecer un permiso sustituido tras una corrección horaria. Un rearranque DEBE conservar el nivel mínimo de secuencia aceptado, pero DEBE descartar la habilitación anterior y exigir una orden nueva y un rearme. Si no puede establecerse el nivel mínimo de secuencia, el PCS DEBE inhibir el uso flexible hasta que se complete un nuevo proceso de puesta en servicio autorizado.

## 6 Comportamiento en servicio

**FCC-008 — Disponibilidad operativa.** El PCS DEBE vigilar y exponer las decisiones booleanas siguientes: perfil puesto en servicio y estado de secuencia duradero válidos; vía hacia el gestor de red en buen estado; reloj en buen estado; medida del PoC en buen estado; disponibilidad de actuadores suficiente; salvaguarda independiente preparada cuando se exija; titularidad exclusiva del control válida; respaldo sostenible viable. Cada decisión DEBE tener una fuente y un periodo de validez documentados. Una decisión exigida que falte, esté obsoleta o sea incierta DEBE tratarse como falsa. Las actualizaciones exigidas del estado de salud de la medida y de la vía hacia el gestor de red DEBEN producirse dentro de los límites de edad del perfil. El PCS DEBE evaluar la disponibilidad operativa exigida y el límite efectivo al menos una vez en cada periodo de evaluación declarado, incluido el límite de programación declarado dentro de su tolerancia temporal. La exactitud del reloj y del tiempo de medida debe evaluarse respecto de los límites declarados. Una salvaguarda exigida no se hace independiente por el mero hecho de ejecutar un segundo proceso.

**FCC-009 — Arranque y armado.** El arranque y el rearranque DEBEN comenzar desarmados, sin ninguna habilitación activa. Un rearme local autorizado y explícito DEBE aceptarse solo si todas las decisiones de disponibilidad operativa exigidas son verdaderas y se ha aceptado una habilitación válida y no expirada desde el arranque o desde el último fallo. El rearme NO DEBE ampliar por sí mismo el límite. Un rearme rechazado NO DEBE alterar el estado de armado existente. El PCS DEBE implementar únicamente las combinaciones de modo y límite de la Tabla 1.

**FCC-010 — Selección del límite.** Cuando todas las decisiones de disponibilidad operativa son verdaderas y el PCS está armado, L DEBE ser igual al límite de la habilitación vigente dentro de su intervalo de validez; en caso contrario, L DEBE ser igual a F. Si se exige una solicitud de protección, el techo lógico sigue siendo F, pero esa salida no establece el estado eléctrico. El PCS DEBE impedir que una solicitud de optimización, de supervisión o de un activo aumente L. El objetivo interno DEBE tener en cuenta el margen configurado y las restricciones de operación declaradas; el objetivo no es una prueba de cumplimiento.

**FCC-011 — Tratamiento de fallos.** La pérdida de cualquier decisión de disponibilidad operativa exigida DEBE desarmar el PCS y descartar la habilitación vigente antes de que pueda conceder más derechos flexibles. El PCS DEBE solicitar una respuesta de protección evaluada por separado si no están disponibles la validez de la configuración o de la secuencia, la medida, la capacidad de los actuadores, la salvaguarda, la titularidad del control o el respaldo sostenible. Cuando solo el enlace o el reloj no estén disponibles y se cumplan todos los requisitos previos del respaldo, el PCS DEBE solicitar la limitación al valor de respaldo. La detección de la pérdida DEBE cumplir el presupuesto de detección del perfil. La respuesta física independiente DEBE cumplir el presupuesto de respuesta completo, medido desde la aparición del fallo definida en el ensayo, y no solo desde la alarma del controlador.

**FCC-012 — Recuperación.** La recuperación de la comunicación, de la sincronización horaria o de otro requisito previo NO DEBE restablecer una habilitación descartada ni rearmar automáticamente el sistema. El PCS DEBE exigir una orden válida nueva y un rearme autorizado explícito una vez recuperada la disponibilidad operativa. La marca de nivel máximo DEBE sobrevivir al fallo. El PCS DEBE rechazar órdenes mientras cualquier decisión de disponibilidad operativa sea falsa. La expiración normal de una habilitación sin fallo no desarma el PCS; las habilitaciones válidas aceptadas posteriormente pueden pasar a ser elegibles mientras siga armado.

**FCC-013 — Titularidad y traspaso.** La instalación evaluada DEBE garantizar que solo la vía de control autorizada puede conceder o mantener la operación flexible. La transferencia del control, el mantenimiento programado y la parada DEBEN desarmar o transferir a una vía de imposición acotada verificada antes de ceder la autoridad; el receptor y su límite efectivo DEBEN verificarse. Las acciones diferidas del titular anterior NO DEBEN aumentar el límite aceptado. La instalación DEBE evaluar las dependencias comunes y la respuesta real de los elementos finales.

**Tabla 1 — Selección ordenada del modo en cada evaluación.** Evalúese de arriba abajo. Una función de protección más restrictiva sigue siendo la que prevalece, con independencia de estos modos. Un F fijo es un techo lógico aunque no esté disponible la imposición física.

| Condición | Modo | L | Armado / habilitación |
|---|---|---|---|
| Disponibilidad operativa de la configuración o secuencia, la medida, los actuadores, la salvaguarda, la titularidad o el respaldo falsa | PROTECTIVE_REQUESTED | F | Falso / borrada |
| En caso contrario, enlace o reloj falso | FALLBACK | F | Falso / borrada |
| Todo disponible; no armado | INHIBITED | F | Falso / conservada solo si se acaba de aceptar |
| Todo disponible; armado; habilitación activa | ENFORCING | Límite de la habilitación | Verdadero / conservada |
| Todo disponible; armado; sin habilitación activa | FALLBACK | F | Verdadero / conservada hasta su expiración |

6.1 En un único instante de evaluación se aplica primero el rearranque; después la disponibilidad operativa y la expiración; después la validación de la orden y la sustitución atómica; después el rearme autorizado; después la selección del modo y de L. Un fallo en ese instante prevalece sobre la orden o el rearme. La disponibilidad operativa se evalúa antes de habilitar cualquier carga flexible física. El modelo de referencia lógico consume decisiones de disponibilidad operativa validadas y marcas de tiempo sintéticas; no implementa una pasarela real, un perro guardián ni un actuador de protección.

## 7 Prestaciones físicas y admisión sostenible

**FCC-014 — Caso de admisión.** Antes de habilitar la operación flexible, la instalación DEBE demostrar una respuesta acotada viable durante la duración acordada y en las peores condiciones evaluadas, utilizando los activos controlables reales, la energía utilizable, la potencia, la respuesta y las reservas. El caso de respaldo DEBE identificar el estado final sostenible una vez agotado el almacenamiento finito. Una capacidad desconocida o insuficiente DEBE inhibir la operación flexible. Una potencia asignada de placa o una predicción de optimización por sí solas NO DEBEN contar como evidencia de capacidad.

**FCC-015 — Respuesta medida.** El PCS y sus funciones externas evaluadas DEBEN alcanzar la envolvente eléctrica establecida de forma independiente en GP-FCC-02. El tiempo de respuesta completo incluye la detección del fallo, la comunicación, el control, el movimiento del actuador y la estabilización. El perfil DEBE definir el evento de referencia, el presupuesto de detección, el presupuesto de respuesta completo y la envolvente de transición permitida. Cada reducción del límite DEBE tratarse de forma independiente; una reducción posterior NO DEBE prolongar el plazo de respuesta de una anterior. Un aumento autorizado puede sustituir únicamente la obligación anterior aplicable cuando el nuevo permiso pase efectivamente a ser válido. Si no se acepta explícitamente ninguna autorización de transición (`transition_allowed=false`), no se infiere ninguna.

**FCC-016 — Garantía de la medida.** La instalación DEBE proporcionar una medida de referencia independiente para la verificación en el PoC. La cobertura de la medida, el signo, las relaciones de los transformadores de intensidad y de tensión (CT/VT), la incertidumbre, la alineación temporal, el intervalo, la calidad y el tratamiento de los datos ausentes DEBEN verificarse. El acuse de recibo, la potencia solicitada al activo y la potencia calculada de la batería NO DEBEN sustituir a la importación medida en el PoC. No debe suponerse que el instrumento es exacto por el mero hecho de que dos procesos de software coincidan.

**FCC-017 — Acción final.** La instalación DEBE verificar la respuesta acotada completa, incluidos la actuación parcial o fallida, la pérdida de ejecución del controlador o de la alimentación de control, la pérdida de la medida exigida y las dependencias comunes pertinentes. Una solicitud de protección o una alarma NO DEBEN tratarse como cumplimiento eléctrico logrado. El diseño de la protección DEBE respetar los requisitos aplicables de seguridad de las personas, de protección eléctrica y de cargas críticas. Si no pueden conciliarse, la instalación no es elegible para este perfil.

**FCC-018 — Restablecimiento y calidad del servicio.** El PCS DEBE respetar el límite efectivo vigente durante el restablecimiento y la recarga. El perfil DEBE indicar la velocidad de restablecimiento permitida y la política de restablecimiento evaluada por separado. Un aumento ordenado del objetivo interno de potencia NO DEBE superar la rampa máxima de recuperación del perfil; una instalación con un método de recuperación distinto exigido debe documentar la interacción aprobada y mantenerse dentro de este límite. La instalación DEBE registrar por separado de la conformidad del límite eléctrico la capacidad adicional utilizable, la duración de la restricción, la disponibilidad, la reserva de energía y las interrupciones del cliente; una declaración de conformidad con S1 no implica ninguna capacidad útil mínima.

## 8 Evidencias y decisiones

**FCC-019 — Registros de eventos.** El PCS DEBE conservar o exportar un registro alineado en el tiempo de la identidad del perfil y de la configuración, la habilitación recibida y el resultado de su validación, las transiciones de disponibilidad operativa, el límite efectivo, el modo de funcionamiento, las acciones de las órdenes, la realimentación final, las muestras del contador y la calidad de los datos. Los datos de origen y los derivados DEBEN poder distinguirse. Las medidas de ensayo independientes DEBEN conservarse por separado de las medidas notificadas por el controlador.

**FCC-020 — Cobertura e incertidumbre.** El evaluador DEBE aplicar las reglas de observación de GP-FCC-02. Los datos ausentes, obsoletos, no alineados o inciertos NO DEBEN establecer el cumplimiento. Una infracción observada DEBE seguir siendo visible aunque otros intervalos no estén verificados. El promediado de las medidas NO DEBE ocultar infracciones dentro de la ventana de observación definida en el perfil.

**FCC-021 — Integridad y disponibilidad de las evidencias.** Las evidencias DEBEN vincularse a la implementación, la configuración, el estímulo, el instrumento y la base de tiempo exactos que se ensayaron. El evaluador DEBE registrar las sumas de comprobación y la custodia de los registros exportados. El fallo del registro DEBE declararse y NO DEBE desactivar la imposición exigida. La pérdida de evidencias exigidas DEBE tratarse conforme a la política de operación acordada; una suma de comprobación no establece la verdad física.

**FCC-022 — Veredictos separados.** El registro de resultados DEBE ajustarse a result.schema.json y distinguir el veredicto del ensayo, el estado eléctrico observado, la capacidad, el modo de funcionamiento y la calidad de las evidencias. Un ensayo negativo puede superarse porque un fallo se rechazó o se trató correctamente, aunque el estado eléctrico observado sea NON_COMPLIANT. Ninguna declaración de ensayo DEBE basarse en un ensayo no ejecutado o bloqueado.

## 9 Evaluación y ciclo de vida

**FCC-023 — Alcance de la declaración.** El suministrador DEBE declarar la edición y el perfil admitidos, el hardware, el software y la configuración ensayados, la interfaz, el límite de la instalación, las exclusiones y las evidencias. El resultado de un ensayo de conformidad lógico no es una evaluación de tipo física, una aceptación de la instalación ni un certificado legal. Una declaración DEBE identificar qué nivel de evaluación de GP-FCC-02 se ha completado.

**FCC-024 — Cambios.** El suministrador y el propietario de la instalación DEBEN mantener una clasificación de los cambios: A, parámetro dentro de un intervalo ya evaluado con validación documentada; B, cambio de comportamiento o de software que requiere regresión y los ensayos físicos afectados; C, cambio de instalación, de activo o de topología que requiere revisión de la instalación y los ensayos de puesta en servicio afectados; D, cambio del alcance de la evaluación que requiere la decisión del organismo independiente. Los cambios sin clasificar DEBEN suspender la habilitación flexible o la declaración afectada hasta su revisión. El gestor de red y cualquier certificador conservan su propia autoridad de aprobación de cambios.

**FCC-025 — Responsabilidad operativa.** El titular de la conexión DEBE conservar la responsabilidad de la conexión y del plan de operación de la instalación aceptado. El suministrador DEBE proporcionar procedimientos documentados de puesta en servicio, verificación periódica, notificación de incidentes, asistencia y recuperación de la configuración. El gestor de red aplicable y el organismo de evaluación independiente DEBEN determinar su propia aceptación y reconocimiento. La aprobación de una instalación queda fuera de la competencia del autor.

## 10 Adopción y ampliación

10.1 Las implementaciones pueden utilizar otras representaciones e interfaces internas si reproducen la semántica de S1 y proporcionan las evidencias exigidas. S1 no especifica un protocolo de comunicación, un nivel de integridad de seguridad, valores asignados de los equipos ni una marca de certificación. El perfil real de telecontrol y su evaluación de seguridad pertenecen al proceso de aprobación de la instalación. No se exige ningún servicio propietario de GridPass para implementar los registros canónicos.

10.2 Un perfil futuro para concesiones programadas de varios intervalos, potencia bidireccional, restricciones de varios PoC o respaldo dinámico debe definir su propio esquema, su semántica y sus ensayos. No debe presentarse como S1 bajo una versión sin cambios.

## 11 Declaración de conformidad

Una implementación DEBE indicar qué requisitos FCC aplicables se han evaluado. La declaración de conformidad DEBE enumerar cada requisito y su resultado de ensayo o de inspección, con las exclusiones y los bloqueos, e identificar el perfil exacto y el límite de la evaluación. Solo una evaluación aplicable completa puede sustentar una declaración de conformidad con ese alcance. Un borrador público, la validación de esquemas o un conjunto de ensayos del oráculo de referencia superado NO DEBEN describirse como un certificado de producto ni como una autorización de conexión.

## Bibliografía informativa

Estas fuentes inspiraron la separación entre requisitos, modelos de datos y verificación. No se adoptan en bloque y los derechos de autor siguen correspondiendo a sus respectivos titulares. No se declara conformidad EN cláusula por cláusula.

- ENA EREC G100 Issue 2 Amendment 2 (abril de 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification and https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Directive (EU) 2024/1711, amendment inserting Article 6a: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edición 1 (18 de noviembre de 2026), official public scope (North American reference only): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 and RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ and https://www.rfc-editor.org/info/rfc8174/
