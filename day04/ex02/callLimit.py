from typing import Any


def callLimit(limit: int):
    """
    Décorateur factory : prend un argument 'limit' (int) et retourne
    le décorateur réel (callLimiter).
    Initialise le compteur 'count' dans sa closure.
    """
    count = 0

    def callLimiter(function):
        """
        Le décorateur qui prend la fonction cible en argument.
        """
        def limit_function(*args: Any, **kwds: Any):
            """
            Le wrapper (l'enveloppe) qui remplace la fonction originale.
            Il vérifie le compteur avant d'exécuter la fonction.
            """
            nonlocal count
            
            if count < limit:
                count += 1
                return function(*args, **kwds)
            else:
                print(f"Error: {function} call too many times")
                # On ne retourne rien (None) si la limite est atteinte.

        return limit_function

    return callLimiter