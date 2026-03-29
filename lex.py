import ply.lex as lex
import sys

# -------------------------------------------------------
# Liste des tokens (exercices 1, 2, 4)
# -------------------------------------------------------
tokens = (
    'NUMBER',
    'ADD_OP',   # exercice 1 : + et - regroupés
    'MUL_OP',   # exercice 2 : * et /
    'LPAREN',   # exercice 4
    'RPAREN',   # exercice 4
)

# -------------------------------------------------------
# Règles des tokens simples
# -------------------------------------------------------

# Exercice 1 : ADD_OP regroupe + et -
def t_ADD_OP(t):
    r'[+\-]'
    return t

# Exercice 2 : MUL_OP regroupe * et /
def t_MUL_OP(t):
    r'[*/]'
    return t

# Exercice 4 : parenthèses
t_LPAREN = r'\('
t_RPAREN = r'\)'

# Exercice 3 : NUMBER accepte les entiers ET les flottants (ex: 13.478)
def t_NUMBER(t):
    r'\d+(\.\d+)?'
    t.value = float(t.value) if '.' in t.value else int(t.value)
    return t

# -------------------------------------------------------
# Caractères ignorés et gestion des lignes
# -------------------------------------------------------
t_ignore = ' \t'

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    print(f'Illegal character {t.value[0]}')
    t.lexer.skip(1)

# -------------------------------------------------------
# Construction du lexer
# -------------------------------------------------------
lexer = lex.lex()

# -------------------------------------------------------
# Lecture du fichier et tokenisation
# -------------------------------------------------------
def read_file(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        return file.read()

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Warning: no file argument provided, defaulting to 'test1.txt'")
        filename = 'test1.txt'
    else:
        filename = sys.argv[1]
    prog = read_file(filename)
    print("Programme lu :")
    print(prog)

    lexer.input(prog)
    print("\nTokens produits :")
    while True:
        tok = lexer.token()
        if not tok:
            break
        print(tok)
