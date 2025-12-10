def square(x: int | float) -> int | float:
    """
    Retourne le carré de l'argument.
    """
    return x ** 2


def pow(x: int | float) -> int | float:
    """
    Retourne l'exponentiation de l'argument par lui-même (x^x).
    """
    return x ** x


def outer(x: int | float, function) -> object:
    """
    Retourne une fonction (inner) qui, lorsqu'elle est appelée, applique
    'function' au résultat précédent (commençant par x).
    """
    count = x

    def inner() -> float:
        # 'nonlocal' est essentiel ici. Il permet de modifier la variable 'count'
        # qui appartient à la portée de la fonction 'outer', sans la déclarer
        # comme globale. C'est le principe de la "closure".
        nonlocal count
        count = function(count)
        return count

    return inner