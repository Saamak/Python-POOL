import sys


def test_element(x):
    """Test numbers and return True or False."""
    if x < 30:
        return True
    else:
        return False


def ft_filter(function, iterable):
    """filter(function, iterable) --> filter object

Return an iterator yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true."""
    for x in iterable:
        if function(x):
            yield x
# Quand une fonction contient le mot-clé yield, elle ne
# se comporte plus comme une fonction normale.
# Elle devient un générateur.
# Le mot-clé yield agit comme un return temporaire.
# Il produit une valeur et met la fonction en pause à cet endroit précis.
# Quand on demande la valeur suivante à l'itérateur
# (par exemple avec list() ou une boucle for),
# la fonction reprend là où elle s'était arrêtée, jusqu'au prochain yield.


def main():
    """
    Parse inputs convert string input to number if necessary.
    Then Create result list with the result iterator.
    """
    if len(sys.argv) < 2:
        print("AssertionError: at least one number is required")
        sys.exit(1)
    try:
        nombres = [int(arg) for arg in sys.argv[1:]]
        # les slice ":" est utilisé pour obtenir la liste de
        # tous les arguments de la ligne de commande, sauf le premier
    except ValueError:
        print("AssertionError: only integers are accepted")
        sys.exit(1)

    result = ft_filter(test_element, nombres)
    # crée un objet générateur (un type d'itérateur)
    print(list(result))  # filtrage en mettant en list
    # print(list(result)) #ensuite il est conssumed donc plus utilisable.


if __name__ == "__main__":
    main()

# pour tester la docstring de ft_filter :
# python3
# from ft_filter import ft_filter
# help(ft_filter)
