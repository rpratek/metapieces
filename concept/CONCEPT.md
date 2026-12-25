# La Métapièce

*[English version](CONCEPT_EN.md)*

## Aucune pièce ne mate seule.

Sur 1 864 mats de haut niveau (archives The Week in Chess), la pièce isolée n'en signe que **2,1 %**, et même alors ce sont les pièces adverses qui murent leur propre Roi. Le mat est toujours une œuvre collective : près de **huit mats sur dix** reposent sur deux ou trois pièces unies, une **Métapièce**.

**Le moteur vous donne un chiffre. La Métapièce y ajoute le pourquoi.**

## La Métapièce en cinq phrases

| Angle | Phrase |
|---|---|
| Le fait | Aucune pièce ne mate seule. |
| La méthode | Le moteur vous donne un chiffre. La Métapièce y ajoute le pourquoi. |
| L'exemple | Votre Dame seule ne gagne pas la partie. L'alliance de votre Dame et de votre Tour, si. |
| La rupture | On compte les pièces. Les mats, eux, recensent les alliances. |
| L'image | Une pièce seule éclaire un secteur. Une Métapièce éclaire un territoire. |

## Ce que disent les mats

Sur les 1 864 mats mesurés, en comptant toutes les unités du camp qui mate (pièces, pions et Roi) qui visent le Roi maté ou l'une de ses cases voisines :

| Métapièce | Unités | Part des mats |
|---|---|---|
| Monôme | 1 | 2,1 % |
| **Binôme** | 2 | **47,6 %** |
| Trinôme | 3 | 30,8 % |
| Quadrinôme | 4 | 12,1 % |
| Pentanôme | 5 | 5,7 % |
| Six unités et plus | 6+ | 1,6 % |

Le Binôme, et non la pièce seule, est l'unité de base du mat. La seule association Dame + Tour conclut **13,4 %** des mats.

Ces chiffres se refont en quelques minutes avec l'extracteur du dépôt (`outils/metapieces_extracteur.py`). Sur d'autres archives (TWIC 1669 à 1673 : 39 031 parties, 5 370 mats), il retrouve les mêmes proportions à un point près : 2,1 % de Monômes, 48,5 % de Binômes, 30,1 % de Trinômes.

## Quatre degrés d'union

![De la pièce seule à la coalition : quatre degrés d'union pour un même Plan](degres_union.png)

Coexister n'est pas coopérer. La Métapièce commence au troisième degré, la **collaboration** : les pièces accomplissent ensemble ce qu'aucune n'accomplirait seule. L'exemple type est la partie de l'Opéra (Morphy, Paris, 1858) : la Dame se sacrifie en b8 pour que la Tour mate en d8.

## Extrait du livre : la définition

> **DÉFINITION**
>
> Une Métapièce est un ensemble de pièces dont les actions sont coordonnées dans l'espace et dans le temps en vue d'un objectif commun.
>
> Ce n'est pas une configuration figée, c'est une chorégraphie : elle n'existe que par le mouvement qu'elle menace de réaliser. Si la pièce est le corps, la Métapièce est l'élan.
>
> — Richard Pratek, 2026

*Extrait de* Les Métapièces *(§ 2.2), © Richard Pratek, 2026. Tous droits réservés. Reproduction interdite sans autorisation, hors courte citation avec mention de la source.*

## Essayer par vous-même

| Outil | Ce qu'on y fait |
|---|---|
| **Salle d'entraînement** (`entrainement/salle_metapieces.html`) | Deux volets : trouver, dans des parties réelles, le coup qui unit deux pièces sur la boîte du Roi, puis la regarder grandir jusqu'au mat ; et résoudre environ 9 000 puzzles de mat Lichess, étiquetés par Métapièce. |
| **Atelier du répertoire** (`atelier/atelier_repertoire.html`) | Construire un répertoire d'ouvertures en lisant ce que chaque coup construit ou empêche ; un parcours guidé pour débutant. |
| **Salle de Bal** (`salle_de_bal/salle_de_bal.html`) | Suivre une partie coup par coup : Territoire, Roi traqué, Métapièces nommées. |
| **Extracteur** (`outils/metapieces_extracteur.py`) | Tirer d'une archive PGN tous les mats, leur Métapièce et le coup qui unit, puis s'y exercer dans la salle. |

Les pages s'ouvrent d'un double-clic, sans installation.

## Le livre

**Les Métapièces**, de Richard Pratek (nom de plume) : environ 568 pages en trois livres (les origines, le traité, la Métapiècité). Manuscrit achevé, en recherche d'éditeur.
