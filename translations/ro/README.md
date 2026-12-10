> Aceasta este o traducere asistată automat a ediției 0.2.1 (în limba engleză) a GP-FCC, care nu a fost încă revizuită de un inginer vorbitor nativ de limbă română. Singura versiune autorizată este textul în limba engleză. Corecturile sunt binevenite la https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (Controlul racordării flexibile)

**O specificație deschisă care permite unei țări să treacă de la racordările exclusiv ferme la acorduri flexibile de racordare.**

Ediția 0.2.1 · Proiect de lucru public, cerere de comentarii · 10 decembrie 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## De ce există

Fabricile, centrele de date, stațiile de încărcare și instalațiile de stocare așteaptă ani de zile capacitate de rețea. Un acord flexibil de racordare permite unui amplasament să se racordeze acum, cu condiția să își limiteze puterea atunci când rețeaua este congestionată. Dreptul Uniunii cere fiecărui stat membru un cadru pentru astfel de acorduri și impune amplasamentului racordat să instaleze „un sistem de control al puterii certificat de un organism de certificare autorizat” (Directiva (UE) 2019/944, articolul 6a).

Nicio lege nu spune ce trebuie să facă acest sistem de control. GP-FCC spune. El oferă autorităților de reglementare și operatorilor de sistem un singur text de referință, producătorilor un singur comportament de realizat, iar evaluatorilor o singură metodă de încercare.

## Ce conține pachetul

| Document | Pentru cine | Conținut |
|---|---|---|
| [Ghid de tranziție](ADOPTION.md) | Ministere, autorități de reglementare, operatori de sistem | Etapele de la racordări exclusiv ferme la acorduri flexibile, text de referință model și situația a 12 sisteme europene |
| [Șablon de anexă națională](NATIONAL_ANNEX_TEMPLATE.md) | Autorități de reglementare, operatori de sistem | Cele 29 de decizii pe care le ia o țară sau un operator: valori, interfață, evaluatori |
| [GP-FCC 01](GP-FCC-01.md) | Producători, ingineri de amplasament | Specificație funcțională: 25 de cerințe privind limitele, regimul de rezervă, defectele, repornirea și dovezile |
| [GP-FCC 02](GP-FCC-02.md) | Organisme de evaluare, laboratoare | Nivelurile de evaluare L0 până la L3, regula de decizie pentru măsurare și 7 proceduri de referință |
| [Listă de verificare a profilului de amplasament](SITE_PROFILE_CHECKLIST.md) | Operatori, proprietari de amplasamente | Ce trebuie cunoscut și aprobat înainte ca un amplasament să fie activat |
| [Scheme](https://github.com/gridpass/standards/tree/main/schemas), [teste](https://github.com/gridpass/standards/tree/main/tests), [profiluri](https://github.com/gridpass/standards/tree/main/profiles) | Implementatori | 3 scheme JSON, un model de referință offline și 36 de scenarii de încercare |

## Cum funcționează, în cinci reguli

1. Amplasamentul are un plafon de rezervă pe care îl poate importa oricând și un maxim pe care îl poate importa numai cu permisiune.
2. Permisiunea este o alocare din partea operatorului: un plafon, un început și un sfârșit. O permisiune nouă o înlocuiește pe cea veche.
3. Fără o permisiune valabilă, sau când legătura, ceasul, contorul ori elementele de execuție nu sunt în stare bună, limita este plafonul de rezervă.
4. După un defect nimic nu revine de la sine. Sunt necesare o permisiune nouă și o rearmare autorizată.
5. Conformitatea se apreciază pe baza unui contor independent la punctul de racordare, iar incertitudinea de măsurare se ia în dezavantajul amplasamentului.

O țară stabilește valorile numerice (cât de repede, cu ce precizie, prin ce interfață) în anexa sa națională. Regulile rămân aceleași peste tot, astfel încât un controler evaluat într-o țară poate fi acceptat în alta.

## Statut

Acesta este un proiect de lucru publicat pentru analiză. Nu este un standard european, un certificat, un cod de rețea sau o permisiune de funcționare.

- Perioada de comentarii: 9 decembrie 2026 – 8 ianuarie 2027. Comentați prin [GitHub issues](https://github.com/gridpass/standards/issues).
- Cele 36 de scenarii de referință sunt trecute cu succes. Ele sunt offline și sintetice.
- Niciun echipament și niciun amplasament instalat nu a fost evaluat. Nu există încă nicio implementare independentă.
- Ediția 0.2.1 adaugă ghidul de tranziție, șablonul de anexă națională, documentele de guvernanță și traducerile. Textul normativ, schemele și testele sunt neschimbate față de 0.2.
- Primul profil, S1, acoperă un punct de racordare, importul de putere activă, o singură permisiune la un moment dat și un plafon de rezervă fix.

## Utilizare

Citiți mai întâi [ghidul de tranziție](ADOPTION.md) dacă redactați reglementări și [GP-FCC 01](GP-FCC-01.md) dacă construiți echipamente.

Rulați verificările de referință cu Python 3.10 sau o versiune ulterioară:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Modelul de referință este un etalon de încercare. Nu trebuie utilizat pentru comanda echipamentelor.

## Participare

Oricine poate comenta, propune modificări și participa la decizii în condiții egale. Consultați [guvernanța](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) și [ghidul de contribuție](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Fiecare comentariu primește un răspuns publicat în [registrul de soluționare](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Traducerile sunt asistate automat și nu au fost încă revizuite de ingineri vorbitori nativi. Textul în limba engleză prevalează. Consultați [politica de traducere](https://github.com/gridpass/standards/blob/main/translations/README.md) pentru a corecta sau a revizui o traducere.

## Licență

Textul specificației, schemele și exemplele: CC BY 4.0. Codul de încercare de referință: Apache-2.0. Consultați [informațiile de licențiere](https://github.com/gridpass/standards/blob/main/LICENSE.md).
