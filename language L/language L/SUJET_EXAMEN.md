# TP2 — Scénario d'Examen : Débogage d'un Analyseur Lexical
**Durée : 30 MIN — Fichier à rendre : `lex.YourGroup.YourListNumber.py` uniquement**

---

## Contexte

Vous venez d'être recruté dans une équipe qui développe un compilateur pour le **langage L**
(inspiré du TP2). Votre prédécesseur a laissé un analyseur lexical partiellement écrit :
`lexer_broken.py`. Il compile sans erreur Python… mais produit une sortie incorrecte
sur l'entrée de test `prog_test.l`.

Votre mission en deux étapes :

1. **Déboguer** `lexer_broken.py` — trouvez et corrigez tous les bugs.
2. **Compléter** le lexer pour qu'il gère correctement tous les cas du fichier d'entrée.

Renommez votre fichier final **`lex.YourGroup.YourListNumber.py`**.

---

## Fichiers fournis

| Fichier | Description |
|---|---|
| `lexer_broken.py` | Le lexer à corriger (contient des bugs intentionnels) |
| `prog_test.l` | Le programme L utilisé comme entrée de test |

**Il n'y a pas de fichier de sortie de référence fourni.** Vous devez déduire la sortie
correcte par vous-même à partir de vos connaissances sur PLY et le langage L.

---

## Ce que votre `lex2.py` doit faire

Lancé avec :

```bash
python lex2.py prog_test.l