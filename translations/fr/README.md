> Traduction assistée par machine de l'édition 0.2.1 (anglais) de GP-FCC, non encore relue par un ingénieur de langue maternelle française. Le texte anglais est la seule version faisant foi. Les corrections sont les bienvenues à l'adresse https://github.com/gridpass/standards.

# GP-FCC : Flexible Connection Control (commande de raccordement flexible)

**Une spécification ouverte qui permet à un pays de passer des raccordements au réseau exclusivement fermes aux conventions de raccordement flexible.**

Édition 0.2.1 · Projet de travail public, appel à commentaires · 10 décembre 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Pourquoi elle existe

Les usines, les centres de données, les bornes de recharge et les stockages attendent des années une capacité de réseau. Une convention de raccordement flexible permet à un site de se raccorder dès maintenant, à condition qu'il limite sa puissance lorsque le réseau est contraint. Le droit de l'Union demande à chaque État membre un cadre pour de telles conventions, et exige que le site raccordé installe « un système de contrôle de l'alimentation qui est certifié par un organisme certificateur agréé » (directive (UE) 2019/944, article 6 bis).

Aucun texte ne dit ce que ce système de contrôle doit faire. GP-FCC le dit. Il donne aux autorités de régulation et aux gestionnaires de réseau un texte unique auquel se référer, aux fabricants un comportement unique à réaliser, et aux évaluateurs une méthode unique pour l'essayer.

## Contenu du paquet

| Document | Pour qui | Contenu |
|---|---|---|
| [Guide de transition](ADOPTION.md) | Ministères, autorités de régulation, gestionnaires de réseau | Les étapes pour passer des raccordements exclusivement fermes aux conventions flexibles, un modèle de texte de référence, et la situation de 12 systèmes européens |
| [Modèle d'annexe nationale](NATIONAL_ANNEX_TEMPLATE.md) | Autorités de régulation, gestionnaires de réseau | Les 29 décisions qu'un pays ou un gestionnaire prend : valeurs, interface, évaluateurs |
| [GP-FCC 01](GP-FCC-01.md) | Fabricants, ingénieurs de site | Spécification fonctionnelle : 25 exigences sur les limites, le repli, les défauts, le redémarrage et les preuves |
| [GP-FCC 02](GP-FCC-02.md) | Organismes d'évaluation, laboratoires | Niveaux d'évaluation L0 à L3, la règle de décision de mesure et 7 procédures de référence |
| [Liste de contrôle du profil de site](SITE_PROFILE_CHECKLIST.md) | Gestionnaires, propriétaires de sites | Ce qui doit être connu et approuvé avant qu'un site soit activé |
| [Schémas](https://github.com/gridpass/standards/tree/main/schemas), [essais](https://github.com/gridpass/standards/tree/main/tests), [profils](https://github.com/gridpass/standards/tree/main/profiles) | Développeurs | 3 schémas JSON, un modèle de référence hors ligne et 36 scénarios d'essai |

## Comment cela fonctionne, en cinq règles

1. Le site dispose d'un plafond de repli qu'il peut toujours soutirer, et d'un maximum qu'il ne peut soutirer qu'avec autorisation.
2. L'autorisation est une enveloppe accordée par le gestionnaire de réseau : un plafond, un début et une fin. Une nouvelle autorisation remplace l'ancienne.
3. Sans autorisation valide, ou lorsque la liaison, l'horloge, le compteur ou les actionneurs ne sont pas en bon état, la limite est le plafond de repli.
4. Après un défaut, rien ne revient de lui-même. Il faut une nouvelle autorisation et un réarmement autorisé.
5. La conformité est jugée à partir d'un compteur indépendant au point de raccordement, et l'incertitude de mesure est comptée au détriment du site.

Un pays fixe les valeurs (quelle rapidité, quelle exactitude, quelle interface) dans son annexe nationale. Les règles restent les mêmes partout, de sorte qu'un contrôleur évalué dans un pays peut être accepté dans un autre.

## Statut

Il s'agit d'un projet de travail publié pour examen. Ce n'est ni une norme européenne, ni un certificat, ni un code de réseau, ni une autorisation d'exploiter.

- Période de commentaires : du 9 décembre 2026 au 8 janvier 2027. Commenter par les [tickets GitHub](https://github.com/gridpass/standards/issues).
- Les 36 scénarios de référence sont réussis. Ils sont hors ligne et synthétiques.
- Aucun matériel ni aucun site installé n'a été évalué. Il n'existe encore aucune mise en œuvre indépendante.
- L'édition 0.2.1 ajoute le guide de transition, le modèle d'annexe nationale, les documents de gouvernance et les traductions. Le texte normatif, les schémas et les essais sont inchangés par rapport à 0.2.
- Le premier profil, S1, couvre un point de raccordement, le soutirage de puissance active, une seule autorisation à la fois et un repli fixe.

## L'utiliser

Lire d'abord le [guide de transition](ADOPTION.md) si l'on rédige des règles, et d'abord [GP-FCC 01](GP-FCC-01.md) si l'on construit des équipements.

Exécuter les vérifications de référence avec Python 3.10 ou une version ultérieure :

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Le modèle de référence est un oracle d'essai. Il ne doit pas être utilisé pour commander des équipements.

## Participer

Chacun peut commenter, proposer des modifications et participer aux décisions sur un pied d'égalité. Voir la [gouvernance](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) et les [contributions](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Chaque commentaire reçoit une réponse publiée dans le [journal des dispositions](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Les traductions sont assistées par machine et n'ont pas encore été relues par des ingénieurs de langue maternelle. Le texte anglais prévaut. Voir la [politique de traduction](https://github.com/gridpass/standards/blob/main/translations/README.md) pour en corriger ou en relire une.

## Licence

Texte de la spécification, schémas et exemples : CC BY 4.0. Code d'essai de référence : Apache-2.0. Voir les [licences](https://github.com/gridpass/standards/blob/main/LICENSE.md).
