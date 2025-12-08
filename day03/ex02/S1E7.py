from S1E9 import Character


class Baratheon(Character):
    """
    Representing the Baratheon family.
    """
    def __init__(self, first_name, is_alive=True, family_name = "Baratheon", eyes = "brown", hairs="dark"):
        """Baratheon Family constructor"""
        super().__init__(first_name, is_alive)
        self.family_name = family_name
        self.eyes = eyes
        self.hairs = hairs
    
    @property
    def __str__(self):
        """Baratheon Family __str__ method"""
        return f"<bound method {type(self).__name__}.__str__ of Vector: \
('{self.first_name}', '{self.eyes}', '{self.hairs}')>"
    
    @property
    def __repr__(self):
        """Baratheon Family __repr__ method"""
        return f"<bound method {type(self).__name__}.__repr__ of Vector: \
('{self.first_name}', '{self.eyes}', '{self.hairs}')>"
    
    def die(self):
        """kills Baratheon"""
        return super().die()
    
    @classmethod
    def create_baratheon(cls, firstname, is_alive=True):
        """this method is factory of Baratheon family classes"""
        return cls(firstname, is_alive)

class Lannister(Character):
    """
    Representing the Lannister family.
    """

    def __init__(self, first_name, is_alive=True):
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"
    
    @property
    def __str__(self):
        """Lanister Family __str__ method"""
        return f"<bound method {type(self).__name__}.__str__ of Vector: \
('{self.first_name}', '{self.eyes}', '{self.hairs}')>"
    
    @property
    def __repr__(self):
        """Lannister Family __repr__ method"""
        return f"<bound method {type(self).__name__}.__repr__ of Vector: \
('{self.first_name}', '{self.eyes}', '{self.hairs}')>"
    
    def die(self):
        """kills Lannister"""
        return super().die()
    
    @classmethod
    def create_lannister(cls, firstname, is_alive=True):
        """this method is factory of lanister family classes"""
        return cls(firstname, is_alive)
