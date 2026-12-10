> Това е машинно подпомогнат превод на GP-FCC, издание 0.2.1 (английски), който все още не е прегледан от инженер – носител на езика. Единствено английският текст е автентичен; поправки се приемат с благодарност на https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (Управление на гъвкавото свързване)

**Отворена спецификация, която позволява на държава да премине от изцяло гарантирани мрежови връзки към споразумения за гъвкаво свързване.**

Издание 0.2.1 · Публичен работен проект, искане за коментари · 10 декември 2026 г.

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Защо съществува

Заводи, центрове за данни, зарядни станции и системи за съхранение чакат години за мрежов капацитет. Споразумението за гъвкаво свързване позволява на обекта да се свърже още сега, ако ограничава мощността си, когато мрежата е натоварена. Правото на ЕС изисква от всяка държава членка рамка за такива споразумения и изисква свързаният обект да инсталира „система за контрол на електрозахранването, която е сертифицирана от оправомощен сертифициращ орган“ (Директива (ЕС) 2019/944, член 6а).

Никой закон не определя какво трябва да прави тази система за контрол. GP-FCC го определя. Той дава на регулаторите и системните оператори един текст, към който да препращат, на производителите — едно поведение, което да реализират, а на оценителите — един метод за изпитване.

## Какво съдържа пакетът

| Документ | За кого | Съдържание |
|---|---|---|
| [Ръководство за прехода](ADOPTION.md) | Министерства, регулатори, системни оператори | Стъпките от изцяло гарантирани връзки към гъвкави споразумения, примерен референтен текст и къде се намират 12 европейски системи |
| [Шаблон на национално приложение](NATIONAL_ANNEX_TEMPLATE.md) | Регулатори, системни оператори | 29-те решения, които взема държава или оператор: стойности, интерфейс, оценители |
| [GP-FCC 01](GP-FCC-01.md) | Производители, инженери на обекти | Функционална спецификация: 25 изисквания за ограничения, резервно ограничаване, повреди, рестартиране и доказателства |
| [GP-FCC 02](GP-FCC-02.md) | Органи за оценяване, лаборатории | Нива на оценяване от L0 до L3, правило за вземане на решение при измерване и 7 референтни процедури |
| [Контролен списък за профила на обекта](SITE_PROFILE_CHECKLIST.md) | Оператори, собственици на обекти | Какво трябва да бъде известно и одобрено, преди да бъде разрешена работата на обекта |
| [Схеми](https://github.com/gridpass/standards/tree/main/schemas), [изпитвания](https://github.com/gridpass/standards/tree/main/tests), [профили](https://github.com/gridpass/standards/tree/main/profiles) | Разработчици на реализации | 3 JSON Schema, офлайн референтен модел и 36 изпитвателни сценария |

## Как работи, в пет правила

1. Обектът има резервна горна граница, която може да изтегля винаги, и максимум, който може да изтегля само с разрешение.
2. Разрешението е позволение от оператора: горна граница, начало и край. Новото разрешение заменя старото.
3. Без валидно разрешение, или когато връзката, часовникът, електромерът или изпълнителните механизми не са изправни, ограничението е резервната горна граница.
4. След повреда нищо не се връща от само себе си. Необходими са ново разрешение и разрешено повторно взвеждане.
5. Съответствието се преценява по независим електромер в точката на свързване, а неопределеността на измерването се отчита във вреда на обекта.

Държавата определя числата (колко бързо, колко точно, кой интерфейс) в своето национално приложение. Правилата остават еднакви навсякъде, така че контролер, оценен в една държава, може да бъде приет в друга.

## Статус

Това е работен проект, публикуван за преглед. Той не е европейски стандарт, сертификат, мрежов кодекс или разрешение за работа.

- Период за коментари: от 9 декември 2026 г. до 8 януари 2027 г. Коментирайте чрез [GitHub issues](https://github.com/gridpass/standards/issues).
- 36-те референтни сценария преминават успешно. Те са офлайн и синтетични.
- Не е оценено никакво оборудване и никакъв инсталиран обект. Все още не съществува независима реализация.
- Издание 0.2.1 добавя ръководството за прехода, шаблона на националното приложение, документите за управление и преводите. Нормативният текст, схемите и изпитванията са непроменени спрямо 0.2.
- Първият профил, S1, обхваща една точка на свързване, изтегляне на активна мощност, едно разрешение в даден момент и фиксирано резервно ограничение.

## Използване

Ако изготвяте правила, започнете с [ръководството за прехода](ADOPTION.md), а ако изграждате оборудване — с [GP-FCC 01](GP-FCC-01.md).

Изпълнете референтните проверки с Python 3.10 или по-нов:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Референтният модел е еталон за изпитване. Той не бива да се използва за управление на оборудване.

## Участие

Всеки може да коментира, да предлага промени и да участва във вземането на решения при равни условия. Вж. [управлението](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) и [приноса](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Всеки коментар получава публикуван отговор в [дневника на разглеждането](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Преводите са машинно подпомогнати и все още не са прегледани от инженери – носители на езика. Предимство има английският текст. Вж. [политиката за преводите](https://github.com/gridpass/standards/blob/main/translations/README.md), за да поправите или прегледате превод.

## Лиценз

Текст на спецификацията, схеми и примери: CC BY 4.0. Референтен код за изпитване: Apache-2.0. Вж. [лицензиране](https://github.com/gridpass/standards/blob/main/LICENSE.md).
