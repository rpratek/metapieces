# The Metapiece

*[Version française](CONCEPT.md)*

## No piece can mate alone.

Out of 1,864 high-level checkmates (The Week in Chess archives), a lone piece accounts for only **2.1%**, and even then it is the opponent's own pieces that wall in their king. Mate is always a collective work: nearly **eight mates out of ten** rest on two or three united pieces, a **Metapiece**.

**The engine gives you a number. The Metapiece adds the why.**

## The Metapiece in five sentences

| Angle | Sentence |
|---|---|
| The fact | No piece can mate alone. |
| The method | The engine gives you a number. The Metapiece adds the why. |
| The example | Your queen alone does not win the game. The alliance of your queen and your rook does. |
| The shift | We count pieces. Mates take a census of alliances. |
| The image | A lone piece lights a sector. A Metapiece lights a territory. |

## What the mates say

Over the 1,864 mates measured, counting every unit of the mating side (pieces, pawns and king) that targets the mated king or one of its neighbouring squares:

| Metapiece | Units | Share of mates |
|---|---|---|
| Monomial | 1 | 2.1% |
| **Binomial** | 2 | **47.6%** |
| Trinomial | 3 | 30.8% |
| Quadrinomial | 4 | 12.1% |
| Pentanomial | 5 | 5.7% |
| Six units or more | 6+ | 1.6% |

The pair, not the lone piece, is the basic unit of mate. Queen + rook alone delivers **13.4%** of all mates.

These figures can be reproduced in minutes with the repository's extractor (`outils/metapieces_extracteur.py`). On other archives (TWIC 1669 to 1673: 39,031 games, 5,370 mates) it finds the same proportions within one point: 2.1% monomials, 48.5% binomials, 30.1% trinomials.

## Four degrees of union

![From the lone piece to the coalition: four degrees of union for one Plan (diagram in French)](degres_union.png)

*Diagram labels, left to right: Coexistence (the lone piece), Cooperation, Collaboration (Morphy, Paris Opera, 1858), Coalition (the Metapiece serving the Plan).*

Coexisting is not cooperating. The Metapiece begins at the third degree, **collaboration**: the pieces achieve together what none could achieve alone. The model example is the Opera Game (Morphy, Paris, 1858): the queen sacrifices itself on b8 so that the rook mates on d8.

## From the book: the definition

> **DEFINITION**
>
> A Metapiece is a set of pieces whose actions are coordinated in space and time towards a common aim.
>
> It is not a fixed configuration but a choreography: it exists only through the movement it threatens to carry out. If the piece is the body, the Metapiece is the impetus.
>
> — Richard Pratek, 2026

*From* Les Métapièces *(§ 2.2), © Richard Pratek, 2026. All rights reserved. No reproduction without permission, except short quotation with acknowledgement of the source.*

## Try it yourself

| Tool | What you do |
|---|---|
| **Training room** (`entrainement/salle_metapieces.html`) | Two parts: in real games, find the move that unites two pieces on the king's box, then watch the Metapiece grow until mate; and solve about 9,000 Lichess mate puzzles, labelled by Metapiece. |
| **Repertoire workshop** (`atelier/atelier_repertoire.html`) | Build an opening repertoire by reading what each move builds or prevents; a guided tour for beginners. |
| **Ballroom** (`salle_de_bal/salle_de_bal.html`) | Follow a game move by move: territory, hunted king, named Metapieces. |
| **Extractor** (`outils/metapieces_extracteur.py`) | Pull every mate from a PGN archive, with its Metapiece and the move that unites, then practise it in the training room. |

The pages open with a double click, no installation needed. Their interface is in French.

## The book

**Les Métapièces**, by Richard Pratek (pen name), a French author, a retired IT professional and former competitive player (peak French rating 2190, FIDE 2007): about 568 pages in three books (the origins, the treatise, Metapiece thinking beyond chess). Manuscript complete; currently seeking a publisher.
