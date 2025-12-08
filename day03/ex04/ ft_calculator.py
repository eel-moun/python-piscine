class calculator:
    """
    this is a calculator that doesn't need instance
    and can calculate vectors operations
    """

    @staticmethod
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        """dot product of 2 vectors"""
        output = sum(a * b for a, b in zip(V1, V2))
        print("Dot Product is:", output)

    @staticmethod
    def add_vec(V1: list[float], V2: list[float]) -> None:
        """vectors addition"""
        output = [float(a + b) for a, b in zip(V1, V2)]
        print("Add Vector is :", output)

    @staticmethod
    def sous_vec(V1: list[float], V2: list[float]) -> None:
        """vectors soustraction"""
        output = [float(a - b) for a, b in zip(V1, V2)]
        print("Sous Vector is :", output)
