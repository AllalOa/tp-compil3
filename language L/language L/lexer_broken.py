
import ply.lex as lex
import sys

# ------------------------------------------------------------------
# Spécification du langage L
# ------------------------------------------------------------------
#
# NOUVEAUTÉS par rapport au langage L de base :
#
# 1. LITTÉRAUX CHAÎNES : "..." ou '...' (peuvent contenir l'autre quote)
#    Ex: "c'est l'heure" ou 'il dit "bonjour"'
#    ÉCHAPPEMENT : \" et \' et \\ et \n (vrai newline)
#
# 2. OPÉRATEURS COMBINÉS : +=, -=, *=, /=, <=, >=, ==, !=, &&, ||
#    
#
# 3. COMMENTAIRES : 
#    - Ligne : # jusqu'à fin de ligne
#    - Bloc : /* ... */ (peut être multi-ligne, peut être imbriqué ? NON)
#    
#
# 4. IDENTIFIANTS :
#    - Commencent par lettre ou underscore
#    - Peuvent contenir lettres, chiffres, underscore, TIRET
#    - SENSIBILITÉ : mots-clés en minuscules UNIQUEMENT
#    - CAS PARTICULIER : _ seul est un identifiant valide
#    
#
# 5. NOMBRES :
#    - Entiers : séquence de chiffres (décimal)
#    - Hexadécimaux : 0x[0-9a-fA-F]+
#    
#
# 6. PRÉPROCESSEUR :
#    - Lignes commençant par @ (ex: @define, @ifdef)
#    - DOIVENT être en début de ligne (optionnellement précédé d'espaces)
#    - Le reste de la ligne est tokenisé normalement ou ignoré ?
#

# ------------------------------------------------------------------

tokens = (
    # Littéraux
    'NUMBER', 'HEXNUMBER', 'STRING', 'CHAR',
    
    # Identifiants et mots-clés
    'ID', 'UNDERSCORE',
    
    # Opérateurs simples
    'PLUS', 'MINUS', 'TIMES', 'DIVIDE', 'ASSIGN',
    'LT', 'GT', 'NOT',
    
    # Opérateurs combinés (BUG POTENTIEL : ordre de définition)
    'LE', 'GE', 'EQ', 'NE',
    'PLUSEQ', 'MINUSEQ', 'TIMESEQ', 'DIVEQ',
    'AND', 'OR',
    
    # Ponctuation
    'LPAREN', 'RPAREN', 'LBRACE', 'RBRACE',
    'LBRACKET', 'RBRACKET', 'SEMICOLON', 'COMMA',
    'COLON', 'DOT',
    
    # Mots-clés (tous doivent être gérés)
    'SI', 'ALORS', 'SINON', 'TANTQUE', 'FAIRE',
    'RETOUR', 'ENTIER', 'LIRE', 'ECRIRE', 'MAIN',
    'POUR', 'DE', 'A', 'PAS', 'FONCTION', 'VAR',
    
    # Préprocesseur
    'PREPROC',
    
    # Commentaires (tokenisés ou ignorés ?)
    'LINECOMMENT', 'BLOCKCOMMENT',
)


reserved = {
    'si': 'SI', 'alors': 'ALORS', 'sinon': 'SINON',
    'tantque': 'TANTQUE', 'faire': 'FAIRE',
    'retour': 'RETOUR', 'entier': 'ENTIER',
    'lire': 'LIRE', 'ecrire': 'ECRIRE', 'main': 'MAIN',
    'pour': 'POUR', 'de': 'DE', 'a': 'A',
    'pas': 'PAS', 'fonction': 'FONCTION', 'var': 'VAR',
}

# ------------------------------------------------------------------
# BUG 1 — Ordre de priorité PLY mal compris
# Les variables sont réordonnées par longueur décroissante par PLY,
# mais les fonctions gardent leur ordre d'apparition.
# Ici, LE (2 chars) pourrait être pris avant LT (1 char) si fonction,
# mais si variable, l'ordre est automatique. Le mélange est dangereux.
# ------------------------------------------------------------------

# Variables simples — ATTENTION : ordre apparent ≠ ordre réel pour PLY
t_LE        = r'<='      # Devrait avoir priorité sur LT
t_LT        = r'<'       # Mais si LT est fonction et LE variable ?
t_GE        = r'>='
t_GT        = r'>'
t_EQ        = r'=='
t_NE        = r'!='
t_PLUSEQ    = r'\+='
t_MINUSEQ   = r'-='
t_TIMESEQ   = r'\*='
t_DIVEQ     = r'/='

# BUG 2 — Regex  pour opérateurs logiques
# && vs & — la regex r'&&' ne protège pas contre la tokenisation
# de '&' '&' si l'ordre est mauvais
t_AND       = r'&&'      # Doit avoir priorité sur t_OR ? Non, longueur.
t_OR        = r'\|\|'    # Même longueur que AND, ordre d'apparition compte.

t_PLUS      = r'\+'
t_MINUS     = r'-'
t_TIMES     = r'\*'
t_DIVIDE    = r'/'
t_ASSIGN    = r'='
t_NOT       = r'!'

t_LPAREN    = r'\('
t_RPAREN    = r'\)'
t_LBRACE    = r'\{'
t_RBRACE    = r'\}'
t_LBRACKET  = r'\['
t_RBRACKET  = r'\]'
t_SEMICOLON = r';'
t_COMMA     = r','
t_COLON     = r':'
t_DOT       = r'\.'

# ------------------------------------------------------------------
# BUG 3 — Gestion des chaînes avec échappement incorrecte
# La regex suivante échoue sur : "ligne 1\nligne 2" (véritable newline)
# ou sur : 'c\'est' (quote échappée)
# ------------------------------------------------------------------
def t_STRING(t):
    r'\"([^\\\n]|(\\.))*?\"|\'([^\\\n]|(\\.))*?\''
    # PROBLÈME : (\\.) capture \n comme deux caractères, pas newline
    # De plus, la gestion de l'incrémentation de lineno est absente
    # pour les \n à l'intérieur des chaînes
    t.value = t.value[1:-1]  # Enlève les délimiteurs
    return t

# ------------------------------------------------------------------
# BUG 4 — Nombres hexadécimaux vs identifiants
# Ordre : t_HEXNUMBER avant t_NUMBER ou après ?
# Si après : 0x12 sera NUMBER(0) puis ID(x12)
# Si avant : 0x12 sera HEXNUMBER(18), mais 0 sera HEXNUMBER(0) ?
# ------------------------------------------------------------------
def t_HEXNUMBER(t):
    r'0x[0-9a-fA-F]+'
    t.value = int(t.value, 16)
    return t

def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

# ------------------------------------------------------------------
# BUG 5 — Identifiants avec tirets : 
# Regex actuelle : [a-zA-Z_][a-zA-Z0-9_-]*
# Problème : a-b est-il un identifiant "a-b" ou ID(a) MINUS ID(b) ?
# Dans l'état actuel, "a-b" tokenise comme un seul ID ! (ERREUR)
# ------------------------------------------------------------------
def t_ID(t):
    r'[a-zA-Z_][a-zA-Z0-9_-]*'
   
    if t.value in reserved:
        t.type = reserved[t.value]
    elif t.value == '_':
        t.type = 'UNDERSCORE'
    else:
        t.type = 'ID'
    return t

# ------------------------------------------------------------------
# BUG 6 — Préprocesseur mal géré
# Doit être en début de ligne (après espaces éventuels)
# Mais ici, n'importe quel @ est capturé
# ------------------------------------------------------------------
def t_PREPROC(t):
    r'@\w+'
    return t

# ------------------------------------------------------------------
# BUG 7 — Commentaires 
# /* commentaire */ peut contenir # mais pas /* imbriqué
# Que se passe-t-il avec /* commentaire non fermé ?
# ------------------------------------------------------------------
def t_BLOCKCOMMENT(t):
    r'/\*([^*]|\*+[^/*])*\*/'
    # PROBLÈME : ne gère pas l'incrémentation de lineno pour les \n internes
    # De plus, si commentaire non fermé → erreur non gérée
    pass  # Ignoré silencieusement

def t_LINECOMMENT(t):
    r'\#.*'
    pass

# ------------------------------------------------------------------
# BUG 8 — Newline et comptage de lignes
# Les chaînes multi-lignes (avec \n échappé ou non) ne mettent pas
# à jour lineno correctement
# ------------------------------------------------------------------
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

t_ignore = ' \t\r'

# ------------------------------------------------------------------
# BUG 9 — t_error incomplet et silencieux sur certains cas
# ------------------------------------------------------------------
def t_error(t):
    # Silencieux pour certains caractères "communs" (stratégie douteuse)
    if t.value[0] in '@$':
        print(f"Warning: caractère suspect '{t.value[0]}' ignoré", file=sys.stderr)
        t.lexer.skip(1)
    else:
        print(f"Erreur: '{t.value[0]}'", file=sys.stderr)
        t.lexer.skip(1)

# ------------------------------------------------------------------
# Construction et exécution
# ------------------------------------------------------------------
def read_file(filename):
    with open(filename, 'r') as f:
        return f.read()

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python lex2_avance.py <fichier>")
        sys.exit(1)

    lexer = lex.lex()
    prog = read_file(sys.argv[1])
    lexer.input(prog)
    
    while True:
        tok = lexer.token()
        if not tok:
            break
        print(tok)
