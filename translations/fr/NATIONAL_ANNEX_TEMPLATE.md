> Traduction assistée par machine de l'édition 0.2.1 (anglais) de GP-FCC, non encore relue par un ingénieur de langue maternelle française. Le texte anglais est la seule version faisant foi. Les corrections sont les bienvenues à l'adresse https://github.com/gridpass/standards.

# Modèle d'annexe nationale GP-FCC

**Informatif | Édition 0.2.1 | 10 décembre 2026**

GP-FCC 01 fixe le comportement d'un contrôleur de raccordement flexible et laisse les valeurs chiffrées à un profil (GP-FCC 01, 4.2 : « il n'existe pas de limite universelle de temps de réponse ni de dépassement pour S1 »). Une annexe nationale est le document dans lequel une autorité de régulation, un gestionnaire de réseau ou un comité national de normalisation fixe ces valeurs et désigne les règles nationales applicables. Une annexe par pays, ou par gestionnaire lorsque les règles nationales laissent le choix aux gestionnaires.

Copier ce fichier vers `national/<country code>/ANNEX.md`, renseigner chaque ligne, puis le transmettre sous forme de demande de fusion (pull request) ou le publier soi-même. Une ligne vide signifie « non décidé » ; un profil de site ne peut pas s'appuyer sur un paramètre non décidé.

## A. Identité

| Élément | Entrée |
|---|---|
| Pays et, le cas échéant, gestionnaire ou région | |
| Organisme émetteur et son pouvoir d'émettre la présente annexe | |
| Édition et profil de GP-FCC référencés (par exemple 0.2, S1) | |
| Version, date et statut de l'annexe (projet, consultation, en vigueur) | |
| Contact pour les commentaires | |
| Langue du texte faisant foi | |

## B. Base juridique et champ d'application

| ID | Décision | Entrée |
|---|---|---|
| NA-01 | Instrument national qui autorise les conventions de raccordement flexible (loi, code de réseau, décision tarifaire, règle du gestionnaire), avec référence | |
| NA-02 | Catégories de clients, niveaux de tension et capacités de raccordement auxquels l'annexe s'applique | |
| NA-03 | Qui est le « gestionnaire » et l'« autorité » de GP-FCC 01 FCC-004 (gestionnaire de réseau de distribution, gestionnaire de réseau de transport, plateforme déléguée) | |
| NA-04 | Règles nationales qui prévalent sur GP-FCC (GP-FCC 01, 2.3), énumérées par référence | |
| NA-05 | Fonctions extérieures à S1 que les règles nationales exigent en complément (limitation de l'injection, puissance réactive, courant de phase ; GP-FCC 01, 1.3) et documents qui les régissent | |

## C. Paramètres déterminés au niveau national

Chaque paramètre est un champ du profil de site (`schemas/profile.schema.json`). Indiquer une valeur fixe, une plage admise, ou la règle selon laquelle le gestionnaire la fixe pour un site. Préciser la source de la règle.

| ID | Champ du profil | Signification | Valeur, plage ou règle nationale |
|---|---|---|---|
| NA-10 | `fallback_w` | Comment le plafond de repli F est déterminé (par exemple la capacité ferme de la convention de raccordement) | |
| NA-11 | `max_import_w` | Comment le plafond maximal M est déterminé | |
| NA-12 | `max_allowance_ms` | Durée de validité maximale d'une autorisation | |
| NA-13 | `detection_budget_ms` | Délai maximal de détection de la perte d'une condition de disponibilité opérationnelle | |
| NA-14 | `response_budget_ms` | Délai maximal entre l'événement et un soutirage au plus égal à la limite réduite, détection comprise | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Si le soutirage peut rester au-dessus de la limite réduite pendant le budget de réponse, et le plafond qui s'applique alors | |
| NA-16 | `measurement_interval_ms` | Intervalle de moyennage de la mesure de référence | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Incertitude de mesure admise et marge de réglage minimale | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Période d'évaluation et âges maximaux de la mesure et de l'état de santé de la voie du gestionnaire | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Qualité temporelle | |
| NA-20 | `max_recovery_ramp_w_per_s` | Augmentation la plus rapide admise du soutirage après la fin d'une restriction | |

## D. Interface, mesure et protection

| ID | Décision | Entrée |
|---|---|---|
| NA-30 | Interface de télécommande qui transporte l'autorisation (protocole, édition, profil du gestionnaire) et sa correspondance avec la commande canonique (`schemas/command.schema.json`) | |
| NA-31 | Comment l'origine d'une commande est validée et quelles exigences de sécurité s'appliquent (FCC-004) | |
| NA-32 | Sources de temps acceptées et politique en cas de perte d'horloge (FCC-007) | |
| NA-33 | Instrument de référence : classe d'exactitude requise, propriété, et possibilité d'utiliser le compteur de facturation (FCC-016) | |
| NA-34 | Cas où une fonction de protection indépendante est requise, et actions finales admises (FCC-011, FCC-017) | |
| NA-35 | Réarmement : qui peut l'autoriser et par quel moyen (FCC-009, FCC-012) | |

## E. Évaluation et cycle de vie

| ID | Décision | Entrée |
|---|---|---|
| NA-40 | Niveaux d'évaluation de GP-FCC 02 (L0 à L3) requis avant l'exploitation, par catégorie de clients | |
| NA-41 | Organismes reconnus pour évaluer, et fondement de cette reconnaissance | |
| NA-42 | Si une évaluation de type (L2) réalisée par un organisme reconnu dans un autre pays est acceptée | |
| NA-43 | Intervalle de vérification périodique et événements qui déclenchent une réévaluation (FCC-024) | |
| NA-44 | Durée de conservation des preuves, personnes pouvant accéder aux enregistrements, et base de la protection des données (FCC-019, FCC-021) | |
| NA-45 | Signalement des incidents et des intervalles non conformes : à qui, dans quel délai (FCC-025) | |
| NA-46 | Conséquence d'un intervalle non conforme au regard de la convention de raccordement (référence seulement ; les conditions commerciales restent hors de GP-FCC) | |

## F. Ce qu'une annexe ne peut pas modifier

Une annexe fixe des valeurs et désigne des autorités. Elle ne modifie pas le comportement qui rend deux mises en œuvre interchangeables. Les points suivants valent dans tous les pays (GP-FCC 01, 2.3) :

1. Une commande invalide, tardive, rejouée ou non authentifiée ne relâche jamais une limite (FCC-005).
2. Une nouvelle autorisation acceptée remplace entièrement la précédente (FCC-006).
3. En l'absence d'une autorisation valide et active et d'une disponibilité opérationnelle complète, la limite est le plafond de repli F (FCC-007, FCC-010).
4. La perte d'une condition de disponibilité opérationnelle désarme le contrôleur et supprime l'autorisation (FCC-011).
5. Rien n'est rétabli automatiquement : une nouvelle commande et un réarmement autorisé sont nécessaires (FCC-012).
6. La conformité est jugée à partir d'une mesure indépendante au point de raccordement, l'incertitude étant comptée au détriment du site (FCC-016, FCC-020 ; GP-FCC 02, 2.3).
7. Le verdict d'essai, l'état électrique et la qualité des preuves sont consignés séparément (FCC-022).

Un besoin national qui entre en conflit avec l'un de ces points est un commentaire sur la spécification, non une entrée d'annexe. Le soumettre sous forme de ticket (issue) afin que l'édition suivante puisse le trancher pour tous.

## G. Écarts et points ouverts

| Clause ou champ | Écart national ou question ouverte | Motif | Remonté en amont (lien du ticket) |
|---|---|---|---|
| | | | |
