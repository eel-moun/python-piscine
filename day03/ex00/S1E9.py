from abc import ABC, abstractmethod


class Character(ABC):
    """Character abstract class"""
    @abstractmethod
    def __init__(self,  first_name, is_alive = True):
        """
        character class constructor
        
        :param self: the class
        :param first_name: the first name of the character
        :param is_alive: state of the character ,Default alive true
        """
        self.first_name = first_name
        self.is_alive = is_alive
        
    
    @abstractmethod
    def die(self):
        """
        this method should kill the character
        
        :param self: Description
        """
        self.is_alive = False
    

    #your code here
class Stark(Character):
    """Stark class inheriting from charac abstract class"""
    def __init__(self, first_name, is_alive=True):
        """
        Stark character constructor
        
        :param self: the class it self
        :param first_name: firstname
        :param is_alive: character state , default true
        """
        super().__init__(first_name, is_alive)

    def die(self):
        """
        die method, kills the character
        
        :param self: the class itself
        """
        super().die()
    #your code here