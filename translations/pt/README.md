> Esta é uma tradução assistida por máquina da edição 0.2.1 (em inglês) da GP-FCC, ainda não revista por um engenheiro falante nativo de português; o texto em inglês é a única versão autêntica; as correções são bem-vindas em https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (Controlo de Ligação Flexível)

**Uma especificação aberta que permite a um país passar de ligações à rede exclusivamente firmes para acordos de ligação flexíveis.**

Edição 0.2.1 · Projeto de trabalho público, pedido de comentários · 10 de dezembro de 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Porque existe

Fábricas, centros de dados, carregadores e sistemas de armazenamento esperam anos por capacidade de rede. Um acordo de ligação flexível permite que uma instalação se ligue de imediato, se limitar a sua potência quando a rede está congestionada. O direito da União exige a cada Estado-Membro um quadro para estes acordos e impõe que a instalação ligada instale "um sistema de controlo de potência certificado por um certificador autorizado" (Diretiva (UE) 2019/944, artigo 6.º-A).

Nenhuma lei define o que esse sistema de controlo deve fazer. A GP-FCC fá-lo. Oferece aos reguladores e aos operadores da rede um único texto de referência, aos fabricantes um único comportamento a construir e aos avaliadores um único método de ensaio.

## O que contém o pacote

| Documento | Para quem | Conteúdo |
|---|---|---|
| [Guia de transição](ADOPTION.md) | Ministérios, reguladores, operadores da rede | Os passos desde as ligações exclusivamente firmes até aos acordos flexíveis, texto de referência modelo e a situação de 12 sistemas europeus |
| [Modelo de anexo nacional](NATIONAL_ANNEX_TEMPLATE.md) | Reguladores, operadores da rede | As 29 decisões que um país ou um operador toma: valores, interface, avaliadores |
| [GP-FCC 01](GP-FCC-01.md) | Fabricantes, engenheiros de instalações | Especificação funcional: 25 requisitos sobre limites, salvaguarda, falhas, reinício e evidências |
| [GP-FCC 02](GP-FCC-02.md) | Organismos de avaliação, laboratórios | Níveis de avaliação L0 a L3, a regra de decisão de medição e 7 procedimentos de referência |
| [Lista de verificação do perfil de instalação](SITE_PROFILE_CHECKLIST.md) | Operadores, proprietários de instalações | O que deve ser conhecido e aprovado antes de uma instalação ser habilitada |
| [Esquemas](https://github.com/gridpass/standards/tree/main/schemas), [ensaios](https://github.com/gridpass/standards/tree/main/tests), [perfis](https://github.com/gridpass/standards/tree/main/profiles) | Implementadores | 3 esquemas JSON, um modelo de referência offline e 36 cenários de ensaio |

## Como funciona, em cinco regras

1. A instalação tem um limite de salvaguarda que pode importar sempre e um máximo que só pode importar com permissão.
2. A permissão é uma autorização do operador: um limite, um início e um fim. Uma nova autorização substitui a anterior.
3. Sem uma autorização válida, ou quando a ligação, o relógio, o contador ou os atuadores não estão em bom estado, o limite é o limite de salvaguarda.
4. Após uma falha, nada regressa por si só. São necessárias uma nova autorização e um rearme autorizado.
5. A conformidade é avaliada a partir de um contador independente no ponto de ligação, e a incerteza de medição conta contra a instalação.

Cada país fixa os valores numéricos (com que rapidez, com que exatidão, através de que interface) no seu anexo nacional. As regras mantêm-se iguais em toda a parte, pelo que um controlador avaliado num país pode ser aceite noutro.

## Estado

Este é um projeto de trabalho publicado para revisão. Não é uma norma europeia, um certificado, um código de rede nem uma autorização de exploração.

- Período de comentários: de 9 de dezembro de 2026 a 8 de janeiro de 2027. Comente através das [questões do GitHub](https://github.com/gridpass/standards/issues).
- Os 36 cenários de referência passam. São offline e sintéticos.
- Nenhum equipamento nem instalação em funcionamento foi avaliado. Ainda não existe nenhuma implementação independente.
- A edição 0.2.1 acrescenta o guia de transição, o modelo de anexo nacional, os documentos de governação e as traduções. O texto normativo, os esquemas e os ensaios mantêm-se inalterados em relação à edição 0.2.
- O primeiro perfil, S1, abrange um ponto de ligação, a importação de potência ativa, uma autorização de cada vez e uma salvaguarda fixa.

## Utilização

Se redige regras, leia primeiro o [guia de transição](ADOPTION.md); se constrói equipamento, leia primeiro a [GP-FCC 01](GP-FCC-01.md).

Execute as verificações de referência com Python 3.10 ou posterior:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

O modelo de referência é um oráculo de ensaio. Não deve ser utilizado para controlar equipamento.

## Participar

Qualquer pessoa pode comentar, propor alterações e participar nas decisões em condições de igualdade. Consulte a [governação](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) e as [regras de contribuição](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Cada comentário recebe uma resposta publicada no [registo de disposições](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

As traduções são assistidas por máquina e ainda não foram revistas por engenheiros falantes nativos. O texto em inglês prevalece. Consulte a [política de tradução](https://github.com/gridpass/standards/blob/main/translations/README.md) para corrigir ou rever uma tradução.

## Licença

Texto da especificação, esquemas e exemplos: CC BY 4.0. Código de ensaio de referência: Apache-2.0. Consulte o [licenciamento](https://github.com/gridpass/standards/blob/main/LICENSE.md).
