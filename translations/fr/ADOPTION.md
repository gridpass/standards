> Traduction assistée par machine de l'édition 0.2.1 (anglais) de GP-FCC, non encore relue par un ingénieur de langue maternelle française. Le texte anglais est la seule version faisant foi. Les corrections sont les bienvenues à l'adresse https://github.com/gridpass/standards.

# Faire passer un pays aux conventions de raccordement flexible

**Guide à l'intention des ministères, des autorités de régulation et des gestionnaires de réseau | Informatif | Édition 0.2.1 | 10 décembre 2026**

Le présent guide ne constitue pas un avis juridique. Les faits juridiques et nationaux ont été lus dans les sources citées le 10 décembre 2026 et peuvent évoluer ; vérifier la source avant de se fonder sur une ligne.

## 1 La lacune que comble la présente spécification

La capacité de réseau destinée aux nouvelles usines, aux centres de données, aux bornes de recharge et aux stockages est insuffisante dans une grande partie de l'Europe. Une convention de raccordement flexible permet à un site de se raccorder dès maintenant, à la condition qu'il limite sa puissance lorsque le réseau est contraint.

Le droit de l'Union le demande déjà. La directive (UE) 2024/1711 a inséré l'article 6 bis dans la directive (UE) 2019/944. L'autorité de régulation, ou une autre autorité compétente, « élabore un cadre pour les gestionnaires de réseaux de transport et les gestionnaires de réseaux de distribution visant à offrir la possibilité d'établir des conventions de raccordement flexible dans les zones où la capacité du réseau est limitée ou inexistante pour les nouveaux raccordements ». Le même article se termine par une phrase technique :

> « Il est exigé de l'utilisateur du système se raccordant au réseau au moyen d'un raccordement flexible qu'il installe un système de contrôle de l'alimentation qui est certifié par un organisme certificateur agréé. »

La directive ne définit ni « système de contrôle de l'alimentation » ni « organisme certificateur agréé ». Dans les textes nationaux que nous avons lus, seuls le projet de loi néerlandais de mise en œuvre et l'arrêté danois sur les conventions de raccordement flexible reprennent l'exigence d'un contrôleur certifié, et aucun ne dit ce que le contrôleur doit faire, avec quelle rapidité, ce qui se passe lorsque la liaison avec le gestionnaire de réseau est perdue, ni comment la conformité est mesurée. Chaque gestionnaire écrit donc sa propre réponse, chaque fabricant en réalise plusieurs, et un certificat délivré dans un pays ne vaut rien dans le suivant.

GP-FCC est une réponse prête à l'emploi à cette phrase : un contrat de comportement pour le système de contrôle de l'alimentation (GP-FCC 01) et une méthode pour l'évaluer (GP-FCC 02). Il est ouvert, libre d'utilisation et indépendant de tout fournisseur et de tout protocole.

## 2 Qui décide de quoi

| Question | Décidé par | Où c'est écrit |
|---|---|---|
| Les gestionnaires de réseau peuvent-ils proposer des raccordements flexibles, à qui, et quand deviennent-ils fermes ? | Législateur et autorité de régulation | Cadre national au titre de l'article 6 bis |
| Quelle part de la capacité est ferme et quelle part est flexible, dans quels blocs de temps, à quelle redevance de réseau ? | Gestionnaire de réseau et client, dans le cadre fixé | Convention de raccordement |
| Que doit faire le contrôleur du client lorsqu'il reçoit une limite, perd la liaison, redémarre ou tombe en panne ? | **GP-FCC 01** | Exigences FCC-001 à FCC-025 |
| Avec quelle rapidité, quelle exactitude, par quelle interface, avec quel compteur ? | Autorité de régulation ou gestionnaire de réseau | Annexe nationale (voir `NATIONAL_ANNEX_TEMPLATE.md`) |
| Comment un contrôleur est-il évalué, et quelles preuves montrent qu'une limite a été respectée ? | **GP-FCC 02** | Niveaux L0 à L3, procédures P01 à P07 |
| Qui peut évaluer et certifier ? | État membre | Annexe nationale, entrées NA-41 et NA-42 |
| Que coûte un manquement ? | Gestionnaire de réseau et client | Convention de raccordement, hors de GP-FCC |

La spécification reste volontairement à l'écart de l'attribution des capacités, des tarifs et des marchés. Un pays peut l'adopter sans rien changer à ces domaines.

## 3 La transition en six étapes

1. **Fixer le cadre.** Transposer l'article 6 bis : à qui un raccordement flexible peut être proposé, les critères de conversion en raccordement ferme, et dans quels cas une convention flexible peut être permanente.
2. **Se référer à une spécification de comportement.** Dans le cadre ou dans les conditions de raccordement des gestionnaires, désigner la spécification technique à laquelle le système de contrôle de l'alimentation doit satisfaire. La section 4 donne un modèle de rédaction.
3. **Renseigner l'annexe nationale.** Fixer les valeurs déterminées au niveau national : temps de réponse, exactitude de mesure, interface qui transporte la limite, règle de repli. Le modèle énumère chaque décision, soit 29 au total. Une première version peut couvrir une catégorie de clients à un niveau de tension.
4. **Désigner les évaluateurs.** Décider quels organismes peuvent évaluer un contrôleur et si une évaluation provenant d'un autre État membre est acceptée. C'est l'acceptation mutuelle de l'évaluation de type (niveau L2) qui donne tout son intérêt à une spécification commune.
5. **Expérimenter.** Conduire un petit nombre de raccordements réels avec un ou deux gestionnaires. Publier l'annexe nationale, les résultats d'évaluation et les problèmes rencontrés. Transmettre les problèmes en amont sous forme de commentaires sur la spécification.
6. **En faire la règle par défaut.** Insérer la référence dans les conditions de raccordement standard, fixer une date à partir de laquelle les nouveaux raccordements flexibles s'y conforment, et réexaminer l'annexe chaque année.

Les étapes 2 à 4 n'exigent pas de nouvelle loi dans la plupart des systèmes ; elles relèvent de conditions des gestionnaires approuvées par l'autorité de régulation.

## 4 Texte de référence type

Rédaction indicative pour le cadre d'une autorité de régulation ou pour les conditions de raccordement d'un gestionnaire. L'adapter à la pratique rédactionnelle nationale.

> **Système de contrôle de l'alimentation.** (1) L'utilisateur du système raccordé au titre d'une convention de raccordement flexible installe et entretient un système de contrôle de l'alimentation conforme à GP-FCC, édition [édition], profil [profil], tel que complété par l'annexe nationale [référence].
>
> (2) La conformité est démontrée par une évaluation aux niveaux exigés par l'annexe nationale, réalisée par un organisme reconnu en vertu de [règle nationale]. Une évaluation de type délivrée dans un autre État membre selon la même édition et le même profil est acceptée pour les parties que l'annexe nationale ne modifie pas.
>
> (3) Le gestionnaire de réseau indique la limite, sa période de validité et la capacité de repli sous la forme définie par GP-FCC. Le respect d'une limite est déterminé à partir de la mesure au point de raccordement, selon la méthode de GP-FCC 02.
>
> (4) La présente clause ne remplace pas les exigences de protection, de sécurité et de qualité de l'électricité qui s'appliquent au raccordement.

Une référence doit désigner une édition précise. GP-FCC est aujourd'hui un projet de travail ; une expérimentation peut s'y référer, et des conditions générales contraignantes devraient attendre une édition stable (section 7).

## 5 Où en est l'Europe

Les lignes directrices de la Commission sur les raccordements au réseau efficaces et rapides (C/2025/6703, décembre 2025) dénombrent 15 États membres disposant d'une forme de convention de raccordement flexible, en service ou en préparation. Le tableau montre ce que l'équipement du client doit faire, pour les raccordements de consommation, dans les textes que nous avons pu ouvrir. Les exigences diffèrent par nature, et pas seulement par leur valeur.

| Pays | Instrument | Ce que l'équipement du client doit faire | Source |
|---|---|---|---|
| Pays-Bas | Décisions de code de l'autorité de régulation sur les droits de transport non fermes ; projet de loi de mise en œuvre 36 990 | Projet de loi : un système de contrôle de l'alimentation certifié en aval du point de transfert. Pratique actuelle : droit de transport pour au moins 85% des heures, restriction annoncée la veille, aucune spécification d'appareil | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Allemagne | Loi sur l'industrie énergétique, article 17(2b), convention de raccordement flexible ; article 14a pour les petites charges pilotables | La convention contient des exigences techniques de limitation du soutirage ou de l'injection, fixées par gestionnaire | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Autriche | Loi de 2025 sur l'industrie électrique, articles 103 et 104 | Consigne statique ou dynamique de puissance nette au point de raccordement, signalée par le gestionnaire | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Belgique, Flandre | Produit du gestionnaire pour les raccordements moyenne tension à partir de 100 kVA | Armoire de télécommande, signal de réduction en temps réel, réponse en moins de 3 minutes, relais de minimum de tension, essai annuel | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Belgique, Wallonie | Contrats types moyenne tension approuvés en juin 2026 | Capacité ferme plus capacité flexible ; la part flexible reste inactive jusqu'à ce que les gestionnaires disposent d'une commande en temps réel | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Danemark | Arrêté 890/2026 sur les conventions de raccordement flexible ; conditions du gestionnaire pour le raccordement à accès au réseau limité | Arrêté : un système de contrôle de l'alimentation certifié, dont les propriétés et les performances sont fixées par les méthodes des gestionnaires. Conditions du gestionnaire : le gestionnaire peut déconnecter ou réduire l'installation ; la perte du signal à distance la déconnecte ; comptage séparé. Méthode notifiée du gestionnaire de réseau de transport pour la consommation dans les réseaux de distribution : réduction en moins de 12,5 minutes, un essai au plus une fois par année civile | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Pologne | Loi sur l'énergie telle que modifiée en 2026, convention de raccordement flexible | Non précisé dans la loi ; renvoyé aux conditions de raccordement | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| France | Offre de raccordement optimisée du gestionnaire du réseau de transport | Un calendrier saisonnier d'heures pendant lesquelles l'injection ou le soutirage n'est pas permis ; aucun signal en direct | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Finlande | Convention de raccordement conditionnelle du gestionnaire du réseau de transport, en préparation | Signaux de commande du gestionnaire, liaison de commande directe, mesures en temps réel | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Irlande | Politique de raccordement des grands consommateurs d'énergie, décembre 2025 | Les gestionnaires peuvent réduire la capacité de soutirage ou la faire passer au statut non ferme ; aucune spécification de contrôleur | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Suède | Étude du gestionnaire du réseau de transport sur les conventions conditionnelles, juin 2025 | Réduction de charge en cas de menace de surcharge ; aucune spécification de signal ni d'appareil | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Grande-Bretagne (hors de l'UE) | Recommandation technique G100, régimes de limitation du soutirage et de l'injection | Écart corrigé en 1 minute par défaut ; état de sécurité en 15 s après une défaillance ; essais de type | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

L'Espagne, l'Italie, le Portugal et la Hongrie disposent également d'instruments, ou en préparent ; nous n'avons pas encore lu leurs textes primaires relatifs aux raccordements de consommation et les laissons de côté. Les corrections et ajouts sont les bienvenus sous forme de tickets.

## 6 Relation avec les normes existantes

GP-FCC ne remplace ni un code de réseau, ni une norme de protection, ni un protocole de communication. Il définit le comportement entre eux.

- **Les protocoles de communication** (IEC 60870-5-104, IEC 61850, OpenADR 3, interfaces nationales en temps réel) transportent la limite. L'annexe nationale désigne le protocole et le met en correspondance avec l'autorisation de GP-FCC (entrée NA-30).
- **prEN 50763** (CENELEC, en enquête en 2026) couvre l'évaluation des services de flexibilité du point de vue du réseau. Il porte sur les services, non sur le contrôleur d'un raccordement flexible. Une comparaison clause par clause reste à faire.
- **CLC/prTS 50783-1** (exigences pour les charges pilotables, nouveau projet) est le travail européen le plus proche sur la commande côté charge. Son texte n'est pas encore public.
- **ENA EREC G100** est la règle nationale existante la plus complète pour la limitation du soutirage. GP-FCC reprend sa séparation des états de fonctionnement, de la vérification de type et de la vérification de l'installation.

Nous n'avons trouvé aucun travail européen ou international portant sur le système de contrôle de l'alimentation de l'article 6 bis ou sur sa certification. S'il en existe un, merci de nous le signaler.

## 7 Du projet à la norme

Un gouvernement ne devrait pas dépendre du document d'une seule entreprise. La voie prévue :

1. **Examen public** du présent projet, ouvert jusqu'au 8 janvier 2027, avec publication de chaque commentaire et de la suite qui lui est donnée.
2. **Expérimentations et mises en œuvre indépendantes.** Une édition ultérieure n'est dite stable qu'après au moins deux mises en œuvre construites indépendamment et une installation évaluée.
3. **Un accord d'atelier du CENELEC (CWA).** Un atelier est ouvert à toute partie intéressée, est conduit par un comité national, et aboutit à un document valable 3 ans qui peut ensuite devenir une spécification technique ou une norme européenne. Un comité national doit l'accueillir ; les gestionnaires et les autorités de régulation qui souhaitent cette voie peuvent le dire dans un ticket.
4. **Transfert.** Dès qu'un organisme reconnu prend le travail en charge, le texte de cet organisme prévaut et le présent dépôt devient sa suite d'essais.

## 8 Ce que le présent projet ne donne pas encore

- Le premier profil, S1, couvre un point de raccordement, le soutirage de puissance active, une seule autorisation limitée dans le temps à la fois et un repli fixe. Les programmes par blocs de temps pour une année entière, les limites d'injection et plusieurs départs exigent un profil ultérieur.
- Aucun matériel ni aucun site n'a été évalué par rapport à lui. Les 36 essais de référence sont hors ligne et synthétiques.
- Aucun organisme d'évaluation n'a accepté de certifier selon lui.
- Les traductions sont assistées par machine et n'ont pas encore été relues par des ingénieurs de langue maternelle. Le texte anglais prévaut.
