> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.


# Cómo llevar a un país a los acuerdos de conexión flexible

**Una guía para ministerios, reguladores y gestores de red | Informativa | Edición 0.2.1 | 10 de diciembre de 2026**

Esta guía no constituye asesoramiento jurídico. Los hechos jurídicos y nacionales se leyeron en las fuentes citadas el 10 de diciembre de 2026 y pueden cambiar; compruebe la fuente antes de basarse en una fila.

## 1 La laguna que cubre esta especificación

La capacidad de la red para nuevas fábricas, centros de datos, puntos de recarga y almacenamiento escasea en buena parte de Europa. Un acuerdo de conexión flexible permite que una instalación se conecte ya, a condición de que limite su potencia cuando la red esté congestionada.

El Derecho de la Unión ya lo pide. La Directiva (UE) 2024/1711 añadió el artículo 6 bis a la Directiva (UE) 2019/944. La autoridad reguladora, u otra autoridad competente, «elaborará un marco para que los gestores de redes de transporte y los gestores de redes de distribución ofrezcan la posibilidad de establecer acuerdos de conexión flexible en zonas en las que la disponibilidad de capacidad de red sea limitada o inexistente para nuevas conexiones». El mismo artículo termina con una frase técnica:

> «Al usuario de la red que se conecte a esta mediante una conexión flexible se le exigirá que instale un sistema de control de la potencia certificado por un certificador autorizado.»

La Directiva no define ni «sistema de control de la potencia» ni «certificador autorizado». En los textos nacionales que hemos leído, solo el proyecto de ley neerlandés de transposición y la orden danesa sobre acuerdos de conexión flexible repiten la exigencia de un controlador certificado, y ninguno dice qué debe hacer el controlador, con qué rapidez, qué ocurre cuando falla el enlace con el gestor de red ni cómo se mide el cumplimiento. Por eso cada gestor redacta su propia respuesta, cada fabricante desarrolla para varias y un certificado de un país no significa nada en el siguiente.

GP-FCC es una respuesta ya preparada a esa frase: un contrato de comportamiento para el sistema de control de la potencia (GP-FCC 01) y un método para evaluarlo (GP-FCC 02). Es abierto, de uso libre y no depende de ningún proveedor ni protocolo.

## 2 Quién decide qué

| Pregunta | Decide | Dónde se escribe |
|---|---|---|
| ¿Pueden los gestores ofrecer conexiones flexibles, a quién, y cuándo pasan a ser firmes? | Legislador y regulador | Marco nacional con arreglo al artículo 6 bis |
| ¿Qué parte de la capacidad es firme y cuál flexible, en qué bloques de tiempo y con qué tarifa de red? | Gestor de red y cliente, dentro del marco | Acuerdo de conexión |
| ¿Qué debe hacer el controlador del cliente cuando recibe un límite, pierde el enlace, se rearranca o falla? | **GP-FCC 01** | Requisitos FCC-001 a FCC-025 |
| ¿Con qué rapidez, con qué exactitud, mediante qué interfaz y con qué contador? | Regulador o gestor de red | Anexo nacional (véase `NATIONAL_ANNEX_TEMPLATE.md`) |
| ¿Cómo se evalúa un controlador y qué evidencias demuestran que se respetó un límite? | **GP-FCC 02** | Niveles L0 a L3, procedimientos P01 a P07 |
| ¿Quién puede evaluar y certificar? | Estado miembro | Anexo nacional, entradas NA-41 y NA-42 |
| ¿Cuánto cuesta un incumplimiento? | Gestor de red y cliente | Acuerdo de conexión, fuera de GP-FCC |

A propósito, la especificación no entra en la asignación de capacidad, las tarifas ni los mercados. Un país puede adoptarla sin cambiar nada de eso.

## 3 La transición en seis pasos

1. **Fijar el marco.** Transponer el artículo 6 bis: a quién puede ofrecerse una conexión flexible, los criterios para su conversión en firme y cuándo puede ser permanente un acuerdo flexible.
2. **Remitir a una especificación de comportamiento.** En el marco o en las condiciones de conexión de los gestores, designar la especificación técnica que debe cumplir el sistema de control de la potencia. La sección 4 ofrece una redacción modelo.
3. **Cumplimentar el anexo nacional.** Fijar los valores determinados a escala nacional: tiempo de respuesta, exactitud de medida, interfaz que transmite el límite y regla de respaldo. La plantilla enumera todas las decisiones, 29 en total. Una primera versión puede abarcar una clase de cliente en un nivel de tensión.
4. **Designar a los evaluadores.** Decidir qué organismos pueden evaluar un controlador y si se acepta una evaluación de otro Estado miembro. La aceptación mutua de la evaluación de tipo (nivel L2) es lo que hace que merezca la pena una especificación común.
5. **Realizar un piloto.** Poner en marcha un número reducido de conexiones reales con uno o dos gestores. Publicar el anexo nacional, los resultados de la evaluación y los problemas encontrados. Enviar los problemas a origen como comentarios a la especificación.
6. **Convertirla en la opción por defecto.** Incluir la referencia en las condiciones de conexión estándar, fijar una fecha a partir de la cual las nuevas conexiones flexibles la sigan y revisar el anexo cada año.

Los pasos 2 a 4 no necesitan nueva legislación en la mayoría de los sistemas; se sitúan en condiciones de los gestores aprobadas por el regulador.

## 4 Texto de referencia modelo

Redacción ilustrativa para el marco de un regulador o las condiciones de conexión de un gestor de red. Adáptela a la práctica de redacción nacional.

> **Sistema de control de la potencia.** (1) El usuario de la red conectado en virtud de un acuerdo de conexión flexible deberá instalar y mantener un sistema de control de la potencia conforme con GP-FCC, edición [edición], perfil [perfil], completado por el anexo nacional [referencia].
>
> (2) La conformidad deberá demostrarse mediante una evaluación en los niveles exigidos por el anexo nacional, realizada por un organismo reconocido con arreglo a [norma nacional]. Una evaluación de tipo emitida en otro Estado miembro con la misma edición y el mismo perfil deberá aceptarse para las partes que el anexo nacional no modifique.
>
> (3) El gestor de red deberá indicar el límite, su periodo de validez y la capacidad de respaldo en la forma definida por GP-FCC. El cumplimiento de un límite deberá determinarse a partir de la medida en el punto de conexión, con el método de GP-FCC 02.
>
> (4) Esta cláusula no sustituye a los requisitos de protección, de seguridad y de calidad de la potencia que se aplican a la conexión.

Una referencia debe designar una edición exacta. GP-FCC es hoy un borrador de trabajo; un piloto puede remitirse a él, pero las condiciones generales vinculantes deberían esperar a una edición estable (sección 7).

## 5 Dónde se sitúa Europa

La orientación de la Comisión sobre conexiones a la red eficientes y oportunas (C/2025/6703, diciembre de 2025) cuenta 15 Estados miembros con alguna forma de acuerdo de conexión flexible, en funcionamiento o en preparación. El cuadro muestra lo que se exige a los equipos del cliente, para las conexiones de demanda, en los textos que pudimos abrir. Los requisitos difieren en su naturaleza, no solo en su valor.

| País | Instrumento | Lo que debe hacer el equipo del cliente | Fuente |
|---|---|---|---|
| Países Bajos | Decisiones del regulador sobre el código relativas a derechos de transporte no firmes; proyecto de ley de transposición 36 990 | Proyecto de ley: un sistema de control de la potencia certificado tras el punto de transferencia. Práctica actual: derecho de transporte durante al menos el 85% de las horas, restricción anunciada con un día de antelación, sin especificación del dispositivo | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Alemania | Ley de la Industria Energética, artículo 17(2b), acuerdo de conexión flexible a la red; artículo 14a para pequeñas cargas controlables | El acuerdo contiene requisitos técnicos para limitar la extracción o la inyección, fijados por cada gestor de red | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Austria | Ley de la Industria Eléctrica 2025, artículos 103 y 104 | Consigna estática o dinámica de la potencia neta en el punto de conexión, señalizada por el gestor de red | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Bélgica, Flandes | Producto del gestor de red para conexiones de media tensión a partir de 100 kVA | Armario de telecontrol, señal de reducción en tiempo real, respuesta en 3 minutos, relé de mínima tensión, ensayo anual | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Bélgica, Valonia | Contratos tipo de media tensión aprobados en junio de 2026 | Capacidad firme más flexible; la parte flexible permanece inactiva hasta que los gestores dispongan de control en tiempo real | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Dinamarca | Orden 890/2026 sobre acuerdos de conexión flexible; condiciones del gestor de red para la conexión con acceso limitado a la red | Orden: un sistema de control de la potencia certificado, cuyas propiedades y prestaciones se fijan en los métodos de los gestores de red. Condiciones del gestor de red: el gestor de red puede desconectar o reducir la instalación; la pérdida de la señal remota la desconecta; medida separada. Método notificado del gestor de la red de transporte para el consumo en redes de distribución: reducción en 12,5 minutos, un ensayo como máximo una vez por año natural | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Polonia | Ley de Energía modificada en 2026, acuerdo de conexión flexible | No se especifica en la ley; se deja a las condiciones de conexión | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Francia | Oferta de conexión optimizada del gestor de la red de transporte | Un calendario estacional de horas en las que no se permite la inyección ni la extracción; sin señal en directo | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Finlandia | Acuerdo de conexión condicional del gestor de la red de transporte, en preparación | Señales de control del gestor de red, enlace de control directo, medidas en tiempo real | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Irlanda | Política de conexión de grandes consumidores de energía, diciembre de 2025 | Los gestores de red pueden reducir la capacidad de importación o pasarla a régimen no firme; sin especificación del controlador | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Suecia | Estudio del gestor de la red de transporte sobre acuerdos condicionales, junio de 2025 | Reducción de la carga cuando amenaza una sobrecarga; sin especificación de señal ni de dispositivo | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Gran Bretaña (fuera de la UE) | Recomendación de Ingeniería G100, esquemas de limitación de la importación y de la exportación | Desviación corregida en 1 minuto por defecto; estado seguro en 15 s tras un fallo; ensayos de tipo | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

España, Italia, Portugal y Hungría también tienen o preparan instrumentos; todavía no hemos leído sus textos primarios para las conexiones de demanda y los dejamos fuera. Se agradecen correcciones y adiciones en forma de incidencias.

## 6 Relación con las normas existentes

GP-FCC no sustituye a un código de red, a una norma de protección ni a un protocolo de comunicación. Define el comportamiento entre ellos.

- **Los protocolos de comunicación** (IEC 60870-5-104, IEC 61850, OpenADR 3, interfaces nacionales en tiempo real) transmiten el límite. El anexo nacional designa el protocolo y lo hace corresponder con la habilitación de GP-FCC (entrada NA-30).
- **prEN 50763** (CENELEC, en encuesta en 2026) abarca la evaluación de los servicios de flexibilidad desde la perspectiva de la red. Se refiere a servicios, no al controlador de una conexión flexible. Una comparación cláusula por cláusula es trabajo pendiente.
- **CLC/prTS 50783-1** (requisitos para cargas despachables, nuevo proyecto) es el elemento de trabajo europeo más próximo sobre el control del lado de la carga. Su texto todavía no es público.
- **ENA EREC G100** es la norma nacional existente más completa sobre limitación de la importación. GP-FCC adopta su separación de los estados de funcionamiento, la verificación de tipo y la verificación de la instalación.

No hemos encontrado ningún elemento de trabajo europeo ni internacional sobre el sistema de control de la potencia del artículo 6 bis ni sobre su certificación. Si existe alguno, comuníquenoslo.

## 7 Del borrador a la norma

Un gobierno no debería tener que depender del documento de una sola empresa. La vía prevista:

1. **Revisión pública** de este borrador, abierta hasta el 8 de enero de 2027, con la publicación de todos los comentarios y de su disposición.
2. **Pilotos e implementaciones independientes.** Una edición posterior solo se considera estable tras al menos dos implementaciones desarrolladas de forma independiente y una instalación evaluada.
3. **Un Acuerdo de Taller del CENELEC (CWA).** Un taller está abierto a cualquier parte interesada, lo dirige un comité nacional y produce un documento con una validez de 3 años que más adelante puede convertirse en una Especificación Técnica o en una Norma Europea. Debe acogerlo un comité nacional; los gestores y reguladores que deseen esta vía pueden manifestarlo en una incidencia.
4. **Traspaso.** Cuando un organismo reconocido asuma el trabajo, prevalecerá el texto de ese organismo y este repositorio pasará a ser su conjunto de ensayos.

## 8 Lo que este borrador todavía no ofrece

- El primer perfil, S1, abarca un punto de conexión, la importación de potencia activa, una habilitación limitada en el tiempo cada vez y un límite de respaldo fijo. Las programaciones por bloques de tiempo para todo un año, los límites de exportación y varias alimentaciones requieren un perfil posterior.
- No se ha evaluado ningún equipo ni instalación conforme a él. Los 36 ensayos de referencia se ejecutan sin conexión y son sintéticos.
- Ningún organismo de evaluación ha aceptado certificar conforme a él.
- Las traducciones son asistidas por máquina y todavía no han sido revisadas por ingenieros hablantes nativos. Prevalece el texto inglés.
