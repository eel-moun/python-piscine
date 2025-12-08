class calculator:
    """
    this is a calculator 
    it calculates vectors with scalar opperations
    """
#your code here
    def __init__(self, nums):
        """constructor"""
        self.nums = nums

    def __add__(self, object) -> None:
        """addition"""
        res = []
        for num in self.nums:
            res.append(num + object)
        self.nums = res
        print(self.nums)
    #your code here
    def __mul__(self, object) -> None:
        """multiplication"""
        res = []
        for num in self.nums:
            res.append(num * object)
        self.nums = res
        print(self.nums)
    #your code here
    def __sub__(self, object) -> None:
        """substraction"""
        res = []
        for num in self.nums:
            res.append(num - object)
        self.nums = res
        print(self.nums)
    #your code here
    def __truediv__(self, object) -> None:
        """division"""
        res = []
        if object != 0:
            for num in self.nums:
                res.append(num / object)
            self.nums = res
            print(self.nums)
        else:
            print("can't divide by 0")