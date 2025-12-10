import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """
    genere une chaine aleatoire de 15 lettres minuscules.
    """
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """
    Classe Student definie comme une dataclass.
    """
    name: str
    surname: str
    active: bool = True
    login: str = field(init=False)
    id: str = field(init=False, default_factory=generate_id)

    def __post_init__(self):
        """
        Post Init method s'execute apres init
        """
        first_letter = self.name[0].upper() if self.name else ""
        formatted_surname = self.surname.lower() if self.surname else ""
        self.login = first_letter + formatted_surname