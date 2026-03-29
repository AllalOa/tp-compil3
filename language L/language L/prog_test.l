# Programme de test - langage L
# Ce fichier est le programme d'entree. Ne le modifiez pas.


fonction main()
{
    # Test 1: Opérateurs combinés vs simples
    entier x = 5;
    x += 3;          # PLUSEQ ou PLUS NUMBER(=3) ?
    x -=-2;          # MINUSEQ MINUS NUMBER(2) ou MINUSEQ NUMBER(-2) ?
    
    # Test 2: Comparaisons chaînées 
    si 0<=x<10 alors {   # LE puis LT, ou erreur ?
        ecrire(x);
    }
    
    # Test 3: Hexadécimaux 
    entier h1 = 0xFF;    # HEXNUMBER(255)
    entier h2 = 0x12+3;  # HEXNUMBER(18) PLUS NUMBER(3) ?
    
    # Test 4: Identifiants avec tirets 
    entier val-max;      # ID("val-max") ou ID(val) MINUS ID(max) ?
    val-max = 10;        # Assignation ou soustraction ?
    
    # Test 5: Chaînes avec échappement et newlines
    chaine s1 = "ligne1\nligne2";  # \n est-il échappé ou vrai newline ?
    chaine s2 = 'c\'est l\'heure'; # Quotes échappées
    
    # Test 6: Commentaires complexes
    /* Ceci est un commentaire
       multi-ligne avec # dedans */
    entier y; # commentaire ligne
    
    /* Commentaire non fermé ci-dessous (test erreur) ?
    entier z;
    
    # Test 7: Préprocesseur
    @define MAX 100
    @ifdef DEBUG
        ecrire("debug");
    @endif
    
    # Test 8: Opérateurs logiques
    si x&&y||!z alors {  # AND OR NOT — espaces optionnels
        retour 0;
    }
    
    # Test 9: Underscore seul et dans identifiants
    entier _;
    entier _privé;
    _ = _privé + 1;
    
    # Test 10: Nombre suivi d'identifiant (comme avant)
    entier n = 123abc;   # NUMBER(123) ID(abc) — doit être deux tokens
    
    retour 0;
}
