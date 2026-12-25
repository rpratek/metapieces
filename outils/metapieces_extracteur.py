#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Extracteur de Métapièces — version 2
Richard Pratek, 2026. Outil libre, à code source ouvert.

Lit une archive de parties (fichier .pgn, ou archive .zip contenant des .pgn,
comme celles de TWIC), garde les parties qui se terminent par un mat, et pour
chacune :
  1. identifie la coalition du mat : les unités du camp qui mate (pièces, pions
     et Roi) qui visent le Roi maté ou l'une de ses huit cases voisines ;
  2. nomme son type (Monôme, Binôme, Trinôme...) et sa composition (D+T, F+C...) ;
  3. remonte la partie jusqu'au début de la coopération : la première position
     à partir de laquelle au moins deux membres de cette coalition visent la
     zone du Roi adverse sans interruption jusqu'au mat ;
  4. retient le coup qui unit : le coup du camp qui mate qui crée cette union,
     et donne la position juste avant, prête à servir d'exercice (« Quel coup
     unit la Métapièce ? »). Les parties où l'union vient d'un coup adverse, ou
     commence Roi en échec, ne donnent pas d'exercice.

Résultats :
  - un tableau .csv (s'ouvre dans Excel ou LibreOffice) ;
  - un fichier .pgn d'exercices (une position de départ par partie, importable
    dans Lichess, ChessBase ou l'Atelier) ;
  - un fichier _salle.json, à ouvrir dans la salle d'entraînement
    (bouton « Ouvrir mes exercices ») ;
  - un résumé à l'écran : la répartition des types de Métapièces.

Utilisation :
  python3 metapieces_extracteur.py  archive.pgn|archive.zip  [dossier_de_sortie]
  Sans argument, une fenêtre s'ouvre pour choisir le fichier.

Nécessite la bibliothèque python-chess :  pip install chess
"""

import csv
import io
import json
import os
import sys
import zipfile
from collections import Counter

try:
    import chess
    import chess.pgn
except ImportError:
    sys.exit("Il manque la bibliothèque python-chess. Installez-la avec :  pip install chess")

LETTRE = {chess.KING: "R", chess.QUEEN: "D", chess.ROOK: "T",
          chess.BISHOP: "F", chess.KNIGHT: "C", chess.PAWN: "P"}
ORDRE = "RDTFCP"   # ordre d'affichage : Roi, Dame, Tour, Fou, Cavalier, pion
TYPES = {1: "Monôme", 2: "Binôme", 3: "Trinôme", 4: "Quadrinôme", 5: "Pentanôme"}
MIN_UNIS = 2       # nombre minimal de membres unis pour parler de coopération


def nom_type(n):
    return TYPES.get(n, "Six unités et plus")


def zone_du_roi(board, couleur):
    """Case du Roi de cette couleur et ses cases voisines."""
    k = board.king(couleur)
    return chess.SquareSet(chess.BB_KING_ATTACKS[k]) | chess.SquareSet.from_square(k)


def membres_visant(board, couleur_attaque, zone, ident):
    """Identifiants des unités de couleur_attaque qui visent au moins une case de la zone."""
    out = set()
    for sq, piece in board.piece_map().items():
        if piece.color != couleur_attaque:
            continue
        if board.attacks(sq) & zone:
            out.add(ident[sq])
    return out


def suivre_partie(game):
    """Rejoue la partie en suivant chaque unité par un identifiant stable.
    Renvoie la liste des (board, ident, coup_san) après chaque demi-coup."""
    board = game.board()
    ident = {sq: f"{sq}" for sq in board.piece_map()}   # id = case de départ
    etats = [(board.copy(stack=False), dict(ident), None)]
    for move in game.mainline_moves():
        san = board.san(move)
        new = dict(ident)
        mover = new.pop(move.from_square)
        if board.is_en_passant(move):
            cap = move.to_square + (-8 if board.turn == chess.WHITE else 8)
            new.pop(cap, None)
        new.pop(move.to_square, None)
        new[move.to_square] = mover
        if board.is_castling(move):
            rang = chess.square_rank(move.from_square)
            if chess.square_file(move.to_square) > chess.square_file(move.from_square):
                rf, rt = chess.square(7, rang), chess.square(5, rang)
            else:
                rf, rt = chess.square(0, rang), chess.square(3, rang)
            # python-chess (échecs 960) peut coder le roque « Roi prend Tour »
            if rf in new and rf != move.to_square:
                new[rt] = new.pop(rf)
            elif move.to_square == rf:
                new[rt] = new.pop(rf)
                kto = chess.square(6 if rt == chess.square(5, rang) else 2, rang)
                new[kto] = mover
        board.push(move)
        ident = new
        # sécurité : réaligner les identifiants sur l'échiquier réel
        ident = {sq: ident.get(sq, f"n{sq}") for sq in board.piece_map()}
        etats.append((board.copy(stack=False), dict(ident), san))
    return etats


def composition(board, ident_set, ident):
    inv = {v: k for k, v in ident.items()}
    lettres = [LETTRE[board.piece_at(inv[i]).piece_type] for i in ident_set if i in inv]
    lettres.sort(key=ORDRE.index)
    return "+".join(lettres)


def numero(ply):
    """Numéro de coup lisible pour l'état atteint après `ply` demi-coups."""
    n = (ply + 1) // 2
    return f"{n}." if ply % 2 == 1 else f"{n}..."


def analyser(game):
    etats = suivre_partie(game)
    final, ident_f, san_mat = etats[-1]
    if not final.is_checkmate():
        return None
    mate = not final.turn            # camp qui mate
    mated = final.turn
    zone = zone_du_roi(final, mated)
    coalition = membres_visant(final, mate, zone, ident_f)

    # Remonter : dernière série ininterrompue où au moins MIN_UNIS membres visent la zone
    debut = len(etats) - 1
    for i in range(len(etats) - 1, -1, -1):
        b, ident, _ = etats[i]
        unis = membres_visant(b, mate, zone_du_roi(b, mated), ident) & coalition
        if len(unis) >= MIN_UNIS:
            debut = i
        else:
            break
    # Le coup qui unit : le coup du camp qui mate qui fait passer de une à deux
    # pièces de la coalition sur la boîte du Roi (début de la série).
    # L'exercice commence juste avant ce coup, s'il est joué par le camp qui mate
    # et si son Roi n'est pas en échec ; sinon la partie ne donne pas d'exercice.
    init_ok = (len(coalition) >= MIN_UNIS and debut > 0
               and etats[debut - 1][0].turn == mate
               and not etats[debut - 1][0].is_check())
    if init_ok:
        ex = debut - 1
    else:
        ex = debut
        while ex < len(etats) - 1 and etats[ex][0].turn != mate:
            ex += 1
        ex = min(ex, len(etats) - 2)
    b_ex, ident_ex, _ = etats[ex]
    unis_ex = membres_visant(b_ex, mate, zone_du_roi(b_ex, mated), ident_ex) & coalition

    h = game.headers
    return {
        "Blancs": h.get("White", "?"), "Noirs": h.get("Black", "?"),
        "Événement": h.get("Event", "?"), "Date": h.get("Date", "?"),
        "Camp qui mate": "Blancs" if mate == chess.WHITE else "Noirs",
        "Type": nom_type(len(coalition)),
        "Composition": composition(final, coalition, ident_f),
        "Coup du mat": numero(len(etats) - 1) + san_mat,
        "Coup qui unit": (numero(debut) + etats[debut][2]) if init_ok else "",
        "Exercice": "oui" if init_ok else "non (union créée par l'adversaire, Roi en échec ou Monôme)",
        "Demi-coups avant le mat": len(etats) - 1 - ex,
        "Déjà unis au début": composition(b_ex, unis_ex, ident_ex),
        "FEN début (camp qui mate au trait)": b_ex.fen(),
        "FEN du mat": final.fen(),
        "Coalition (cases au début)": " ".join(chess.square_name(sq) for sq, i in sorted(ident_ex.items()) if i in coalition),
        "_coups_restants": [s for _, _, s in etats[ex + 1:]],
        "_init_ok": init_ok,
        "_coalition": [chess.square_name(sq) for sq, i in sorted(ident_ex.items()) if i in coalition],
        "_unis": [chess.square_name(sq) for sq, i in sorted(ident_ex.items()) if i in unis_ex],
        "_zone": [chess.square_name(sq) for sq in zone],
    }


def lire_parties(chemin):
    """Produit les textes PGN d'un .pgn ou de tous les .pgn d'un .zip."""
    if chemin.lower().endswith(".zip"):
        with zipfile.ZipFile(chemin) as z:
            for nom in z.namelist():
                if nom.lower().endswith(".pgn"):
                    yield nom, io.TextIOWrapper(z.open(nom), encoding="latin-1", errors="replace")
    else:
        yield os.path.basename(chemin), open(chemin, encoding="latin-1", errors="replace")


def main():
    if len(sys.argv) >= 2:
        source = sys.argv[1]
    else:
        try:
            import tkinter as tk
            from tkinter import filedialog
            tk.Tk().withdraw()
            source = filedialog.askopenfilename(title="Choisir une archive de parties",
                                                filetypes=[("Parties", "*.pgn *.zip")])
        except Exception:
            source = ""
        if not source:
            sys.exit(__doc__)
    sortie = sys.argv[2] if len(sys.argv) >= 3 else os.path.dirname(os.path.abspath(source))
    base = os.path.splitext(os.path.basename(source))[0]
    f_csv = os.path.join(sortie, base + "_metapieces.csv")
    f_pgn = os.path.join(sortie, base + "_exercices.pgn")
    f_json = os.path.join(sortie, base + "_salle.json")

    vus, lignes, total = set(), [], 0
    for nom, flux in lire_parties(source):
        while True:
            try:
                game = chess.pgn.read_game(flux)
            except Exception:
                continue
            if game is None:
                break
            total += 1
            cle = " ".join(m.uci() for m in game.mainline_moves())
            if not cle or cle in vus:       # doublons exclus
                continue
            vus.add(cle)
            try:
                r = analyser(game)
            except Exception:
                r = None
            if r:
                lignes.append(r)

    champs = [k for k in (lignes[0] if lignes else {}) if not k.startswith("_")]
    with open(f_csv, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=champs, delimiter=";", extrasaction="ignore")
        w.writeheader()
        w.writerows(lignes)

    with open(f_pgn, "w", encoding="utf-8") as f:
        for i, r in enumerate([x for x in lignes if x["_init_ok"]], 1):
            f.write(f'[Event "Exercice {i} : quel coup unit la Métapièce ?"]\n')
            f.write(f'[White "{r["Blancs"]}"]\n[Black "{r["Noirs"]}"]\n[Date "{r["Date"]}"]\n')
            f.write(f'[Annotator "{r["Type"]} {r["Composition"]}"]\n')
            f.write(f'[SetUp "1"]\n[FEN "{r["FEN début (camp qui mate au trait)"]}"]\n\n')
            b = chess.Board(r["FEN début (camp qui mate au trait)"])
            jeu = chess.pgn.Game.from_board(b)
            node = jeu
            for san in r["_coups_restants"]:
                node = node.add_variation(b.parse_san(san)); b.push(node.move)
            f.write(str(jeu.mainline()).strip() + f" {{ {r['Type']} {r['Composition']} }} *\n\n")

    salle = [{"w": r["Blancs"], "b": r["Noirs"], "ev": r["Événement"], "d": r["Date"],
              "s": "w" if r["Camp qui mate"] == "Blancs" else "b", "t": r["Type"], "c": r["Composition"],
              "fen": r["FEN début (camp qui mate au trait)"], "mv": r["_coups_restants"],
              "co": r["_coalition"], "un": r["_unis"], "z": r["_zone"]}
             for r in lignes if r["_init_ok"] and len(r["_coups_restants"]) <= 25]
    with open(f_json, "w", encoding="utf-8") as f:
        json.dump(salle, f, ensure_ascii=False, separators=(",", ":"))

    c = Counter(r["Type"] for r in lignes)
    n = len(lignes)
    print(f"\nParties lues : {total}   uniques : {len(vus)}   terminées par un mat : {n}\n")
    for t in ["Monôme", "Binôme", "Trinôme", "Quadrinôme", "Pentanôme", "Six unités et plus"]:
        if n:
            print(f"  {t:<20} {c[t]:>5}   {100 * c[t] / n:5.1f} %")
    comp = Counter(r["Composition"] for r in lignes)
    print("\n  Compositions les plus fréquentes :")
    for k, v in comp.most_common(8):
        print(f"    {k:<12} {v:>5}   {100 * v / n:5.1f} %")
    if n:
        moy = sum(r["Demi-coups avant le mat"] for r in lignes) / n
        print(f"\n  La coopération commence en moyenne {moy:.1f} demi-coups avant le mat.")
    print(f"\nTableau   : {f_csv}\nExercices : {f_pgn}\nSalle     : {f_json}  ({len(salle)} exercices)\n")


if __name__ == "__main__":
    main()
