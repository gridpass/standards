> Detta är en maskinassisterad översättning av GP-FCC utgåva 0.2.1 (engelska) som ännu inte har granskats av en ingenjör med svenska som modersmål. Den engelska texten är den enda auktoritativa versionen. Rättelser är välkomna på https://github.com/gridpass/standards.

# Checklista för komplettering och acceptans av anläggningsprofil

Informativt kompletteringsformulär för SITE-profilen. Kopiera inte de syntetiska LAB-värdena till en verklig installation. Varje post måste ha en källhänvisning, revision, ansvarig och verifieringsresultat. En platshållare eller en uppskattning är inte en godkänd behörighet.

| Post | Nödvändig registrering | Ansvarig för acceptans |
|---|---|---|
| Anslutningsgräns och rättigheter | Enlinjeschema för PoC, anslutningsidentifierare, avtalsinnehavare, operatör, spänning, högsta tak och reservtak, rättigheternas omfattning och varaktighet | Operatör och anslutningshavare |
| Övriga elektriska begränsningar | Tillämpliga begränsningar för skydd, ström, skenbar effekt, reaktiv effekt, export, fas och matning samt bedömning av samverkan | Anläggningens elprojektör och operatör |
| Behörighet och tid | Godkänd fjärrstyrningskoppling, omfattning av ursprungsvalidering, procedur för idrifttagningsepok och sekvens, gräns för UTC-kvalitet, hälsoålder och policy vid klockbortfall | Operatör och gränssnittsägare |
| Mätning | Oberoende referensinstrument, noggrannhet och osäkerhet, CT/VT-omsättningar, tidsjustering, intervall, latens, täckning och kvalitetspolicy | Mätspecialist och bedömare |
| Övergångskontrakt | Överenskommet tillåtet gränsområde, absolut tak, detekteringsbudget och full responsbudget, referenshändelse och återgångsramp | Operatör och anläggningsingenjör |
| Hållbar reserv | Faktisk last som inte kan kapas, användbart lager och reserver, tillgångsbehörighet, uthållig varaktighet, förlustscenarier och hållbart slutläge | Anläggningens driftorganisation och elprojektör |
| Skydd och styrningsansvar | Nödvändig oberoende funktion, beroenden, godkänd slutlig åtgärd, styrningsansvar, överföring och skydd för kritisk last | Anläggningens el- och skyddsprojektör |
| Ändringskontroll | Bedömda versioner, tillåtna parameterintervall, ändringar som kräver regressionsprov eller ny bedömning, intervall för funktionskontroll, loggningspolicy | Leverantör, operatör och bedömningsorgan |
| Bedömning | Provplan, instrumentregister, bedömarens identitet och ackrediterings- eller behörighetsomfattning i tillämpliga fall, godkännande av FAT och SAT | Oberoende bedömningsorgan och operatör |
| Kundvärde (separat) | Överenskommen användbar ytterligare kapacitet per intervall, avbrott, begränsningar, reserver och återställningskostnad; utgångsnivå och kommersiella acceptansvillkor | Kund och leverantör |

Registrera varje post som VERIFIED, OPEN, REJECTED eller NOT APPLICABLE med motivering. Nödvändiga fält i SITE-profilen, godkända säkerhets- och driftvillkor och tillämpligt bedömningsunderlag måste verifieras före aktivering i fält. Profilschemat och den semantiska valideraren verifierar inte att de refererade dokumenten är riktiga rättsligt eller tekniskt.
