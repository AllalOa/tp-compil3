import ply.yacc as yacc
import sys
import os

from lex import tokens  # Modifié "from lex import tokens" en "from lex import tokens" pour correspondre au fichier tp02.py

# -------------------------------------------------------
# Priorités (exercice 3 : UMINUS ajouté)
# -------------------------------------------------------
precedence = (
    ('left', 'ADD_OP'),
    ('left', 'MUL_OP'),
    ('right', 'UMINUS'),  # exercice 3 : priorité maximale pour l'unaire
)

# -------------------------------------------------------
# Dictionnaire des opérations
# -------------------------------------------------------
operations = {
    '+': lambda x, y: x + y,
    '-': lambda x, y: x - y,
    '*': lambda x, y: x * y,
    '/': lambda x, y: x / y,
}

# -------------------------------------------------------
# Règles de grammaire
# -------------------------------------------------------

def p_expression_num(p):
    '''expression : NUMBER'''
    p[0] = p[1]

def p_expression_op(p):
    '''expression : expression ADD_OP expression
                  | expression MUL_OP expression'''
    p[0] = operations[p[2]](p[1], p[3])

# Exercice 1 : parenthèses
def p_expression_paren(p):

    '''expression : LPAREN expression RPAREN'''
    p[0] = p[2]

# Exercice 3 : unaire (+3, -7)
def p_expression_uminus(p):
    '''expression : ADD_OP expression %prec UMINUS'''
    if p[1] == '-':
        p[0] = -p[2]
    else:
        p[0] = p[2]

def p_error(p):
    if p:
        print("Syntax error in line %d" % p.lineno)
    else:
        print("Syntax error at end of input")

# -------------------------------------------------------
# Construction du parser
# -------------------------------------------------------
os.makedirs('generated', exist_ok=True)
yacc.yacc(outputdir='generated')

def read_file(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        return f.read()

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Warning: no file argument provided, defaulting to 'test1.txt'")
        filename = 'test1.txt'
    else:
        filename = sys.argv[1]
    prog = read_file(filename)
    print("Programme lu :", prog)

    # Exercice 2 : décommenter la ligne suivante pour voir les étapes shift/reduce
    # result = yacc.parse(prog, debug=1)
    result = yacc.parse(prog)
    print("Résultat :", result)
