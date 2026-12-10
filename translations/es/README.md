> Esta es una traducción asistida por máquina de la edición 0.2.1 de GP-FCC (inglés), que todavía no ha sido revisada por un ingeniero hablante nativo. El texto inglés es la única versión auténtica. Se agradecen las correcciones en https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (control de la conexión flexible)

**Una especificación abierta que permite a un país pasar de las conexiones a la red exclusivamente firmes a los acuerdos de conexión flexible.**

Edición 0.2.1 · Borrador de trabajo público, solicitud de comentarios · 10 de diciembre de 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Por qué existe

Las fábricas, los centros de datos, los puntos de recarga y el almacenamiento esperan años a que haya capacidad en la red. Un acuerdo de conexión flexible permite que una instalación se conecte ya, a condición de que limite su potencia cuando la red esté congestionada. El Derecho de la Unión pide a cada Estado miembro un marco para esos acuerdos y exige que la instalación conectada instale «un sistema de control de la potencia certificado por un certificador autorizado» (Directiva (UE) 2019/944, artículo 6 bis).

Ninguna norma jurídica dice qué debe hacer ese sistema de control. GP-FCC sí lo dice. Ofrece a los reguladores y a los gestores de red un único texto al que remitirse, a los fabricantes un único comportamiento que desarrollar y a los evaluadores un único método de ensayo.

## Contenido del paquete

| Documento | Destinatarios | Contenido |
|---|---|---|
| [Guía de transición](ADOPTION.md) | Ministerios, reguladores, gestores de red | Los pasos para pasar de las conexiones exclusivamente firmes a los acuerdos flexibles, un texto de referencia modelo y la situación de 12 sistemas europeos |
| [Plantilla de anexo nacional](NATIONAL_ANNEX_TEMPLATE.md) | Reguladores, gestores de red | Las 29 decisiones que adopta un país o un gestor: valores, interfaz, evaluadores |
| [GP-FCC 01](GP-FCC-01.md) | Fabricantes, ingenieros de instalaciones | Especificación funcional: 25 requisitos sobre límites, respaldo, fallos, rearranque y evidencias |
| [GP-FCC 02](GP-FCC-02.md) | Organismos de evaluación, laboratorios | Niveles de evaluación L0 a L3, la regla de decisión de medida y 7 procedimientos de referencia |
| [Lista de comprobación del perfil de instalación](SITE_PROFILE_CHECKLIST.md) | Gestores, propietarios de instalaciones | Lo que debe conocerse y aprobarse antes de habilitar una instalación |
| [Esquemas](https://github.com/gridpass/standards/tree/main/schemas), [ensayos](https://github.com/gridpass/standards/tree/main/tests), [perfiles](https://github.com/gridpass/standards/tree/main/profiles) | Implementadores | 3 esquemas JSON, un modelo de referencia sin conexión y 36 escenarios de ensayo |

## Cómo funciona, en cinco reglas

1. La instalación dispone de un límite de respaldo que puede importar siempre y de un máximo que solo puede importar con permiso.
2. El permiso es una habilitación del gestor de red: un límite, un inicio y un fin. Una nueva habilitación sustituye a la anterior.
3. Sin una habilitación válida, o cuando el enlace, el reloj, el contador o los actuadores no están en buen estado, el límite es el límite de respaldo.
4. Tras un fallo nada se restablece por sí solo. Hacen falta una habilitación nueva y un rearme autorizado.
5. El cumplimiento se juzga a partir de un contador independiente en el punto de conexión, y la incertidumbre de medida cuenta en contra de la instalación.

Cada país fija las cifras (con qué rapidez, con qué exactitud, mediante qué interfaz) en su anexo nacional. Las reglas son las mismas en todas partes, de modo que un controlador evaluado en un país puede aceptarse en otro.

## Estado

Este es un borrador de trabajo publicado para su revisión. No es una norma europea, un certificado, un código de red ni una autorización para operar.

- Periodo de comentarios: del 9 de diciembre de 2026 al 8 de enero de 2027. Los comentarios se envían mediante las [incidencias de GitHub](https://github.com/gridpass/standards/issues).
- Los 36 escenarios de referencia se superan. Se ejecutan sin conexión y son sintéticos.
- No se ha evaluado ningún equipo ni ninguna instalación real. Todavía no existe ninguna implementación independiente.
- La edición 0.2.1 añade la guía de transición, la plantilla de anexo nacional, los documentos de gobernanza y las traducciones. El texto normativo, los esquemas y los ensayos no cambian respecto de la 0.2.
- El primer perfil, S1, abarca un punto de conexión, la importación de potencia activa, una habilitación cada vez y un límite de respaldo fijo.

## Cómo usarla

Si redacta normas, lea primero la [guía de transición](ADOPTION.md); si fabrica equipos, lea primero [GP-FCC 01](GP-FCC-01.md).

Ejecute las comprobaciones de referencia con Python 3.10 o posterior:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

El modelo de referencia es un oráculo de ensayo. No debe utilizarse para controlar equipos.

## Participar

Cualquier persona puede comentar, proponer cambios y participar en las decisiones en pie de igualdad. Véanse la [gobernanza](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) y las [normas de contribución](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Cada comentario recibe una respuesta publicada en el [registro de disposiciones](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Las traducciones son asistidas por máquina y todavía no han sido revisadas por ingenieros hablantes nativos. Prevalece el texto inglés. Consulte la [política de traducción](https://github.com/gridpass/standards/blob/main/translations/README.md) para corregir o revisar una.

## Licencia

Texto de la especificación, esquemas y ejemplos: CC BY 4.0. Código de ensayo de referencia: Apache-2.0. Véase la [información sobre licencias](https://github.com/gridpass/standards/blob/main/LICENSE.md).
