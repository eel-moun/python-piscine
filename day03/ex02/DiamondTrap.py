from S1E7 import Baratheon, Lannister

class King(Baratheon, Lannister):
    """
    The King class inherits from both families (Diamond Problem).
    We use properties to manage the physical traits securely.
    """
    
    def __init__(self, first_name):
        """# We initialize using super() to handle the Multiple Inheritance chain"""
        super().__init__(first_name)

    @property
    def eyes(self):
        """ get eyes using property """
        return self._eyes

    @eyes.setter
    def eyes(self, value):
        """ set eyes using property """
        self._eyes = value

    @property
    def hairs(self):
        """ get hairs using property """
        return self._hairs

    @hairs.setter
    def hairs(self, value):
        """ hairs setter using property """
        self._hairs = value
    
    def set_eyes(self, color):
        """ eyes setter """
        self.eyes = color

    def set_hairs(self, color):
        """ hairs setter """
        self.hairs = color

    def get_eyes(self):
        """ eyes getter """
        return self.eyes

    def get_hairs(self):
        """ hairs getter """
        return self.hairs