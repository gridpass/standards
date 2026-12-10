> Šis ir GP-FCC izdevuma 0.2.1 (angļu valodā) mašīnpalīdzībā veikts tulkojums, ko vēl nav pārskatījis dzimtā valoda runājošs inženieris. Vienīgā autoritatīvā versija ir angļu valodas teksts. Labojumi ir laipni gaidīti: https://github.com/gridpass/standards.

# Objekta profila aizpildīšanas un pieņemšanas kontrolsaraksts

Informatīva aizpildīšanas veidlapa SITE profilam. Nekopējiet sintētiskās LAB vērtības reālā uzstādījumā. Katram ierakstam ir jābūt avota atsaucei, redakcijai, atbildīgajam un pārbaudes rezultātam. Vietturis vai aplēse nav apstiprināta pilnvara.

| Postenis | Nepieciešamais ieraksts | Pieņemšanu veic |
|---|---|---|
| Pieslēguma robeža un tiesības | PoC vienlīniju shēma, pieslēguma identifikators, līguma turētājs, operators, spriegums, maksimālās/rezerves robežas, tiesību apjoms un ilgums | Operators un pieslēguma turētājs |
| Citi elektriskie ierobežojumi | Piemērojamie aizsardzības, strāvas, pilnās jaudas, reaktīvās jaudas, ievadīšanas tīklā, fāžu un barošanas ierobežojumi un mijiedarbības novērtējums | Objekta elektrosistēmu projektētājs un operators |
| Pilnvara un laiks | Apstiprināta televadības kartēšana, izcelsmes validācijas darbības joma, nodošanas ekspluatācijā laikposma/secības numura procedūra, UTC kvalitātes robeža, veselības datu vecums un pulksteņa zuduma politika | Operators/saskarnes īpašnieks |
| Mērīšana | Neatkarīgs references mērinstruments, precizitāte/nenoteiktība, strāvas/sprieguma transformatoru attiecības, laika izlīdzināšana, intervāls, latentums, pārklājums un kvalitātes politika | Mērījumu speciālists / novērtētājs |
| Pārejas līgums | Saskaņota pieļaujamā aploksne, absolūtā augšējā robeža, atklāšanas un pilnās reakcijas laika budžeti, references notikums un atjaunošanas ātruma ierobežojums | Operators un objekta inženieris |
| Ilgtspējīga rezerves robeža | Faktiskā neierobežojamā slodze, izmantojamie uzkrājēji/rezerves, aktīvu pilnvara, ilgtspējīgs ilgums, zuduma scenāriji un ilgtspējīgs gala stāvoklis | Objekta ekspluatācija un elektrosistēmu projektētājs |
| Aizsardzība un piederība | Nepieciešamā neatkarīgā funkcija, atkarības, apstiprinātā gala darbība, vadības piederība, nodošana un kritisko slodžu aizsardzība | Objekta elektrosistēmu/aizsardzības projektētājs |
| Izmaiņu kontrole | Novērtētās versijas, pieļaujamie parametru diapazoni, izmaiņas, kam nepieciešama regresijas pārbaude vai atkārtota novērtēšana, kontrolpārbaudes intervāls, reģistrēšanas politika | Piegādātājs, operators un novērtēšanas struktūra |
| Novērtēšana | Pārbaužu plāns, instrumentu ieraksti, novērtētāja identitāte un akreditācijas/pilnvarojuma joma, ja piemērojams, FAT un SAT apstiprinājums | Neatkarīga novērtēšanas struktūra un operators |
| Vērtība klientam (atsevišķi) | Saskaņotā izmantojamā papildu jauda pa intervāliem, pārtraukumi, ierobežojumi, rezerves un atjaunošanas izmaksas; bāzes līnija un komerciālās pieņemšanas nosacījumi | Klients un piegādātājs |

Katru posteni ierakstiet kā VERIFIED, OPEN, REJECTED vai NOT APPLICABLE, pievienojot pamatojumu. Pirms lauka ieslēgšanas ir jāpārbauda obligātie SITE profila lauki, apstiprinātie drošības un ekspluatācijas nosacījumi un piemērojamie novērtēšanas pierādījumi. Profila shēma un semantiskais validators nepārbauda norādīto dokumentu juridisko vai inženiertehnisko patiesumu.
