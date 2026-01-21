class Jar:
    def __init__(self, capacity=12):
        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError
        self.capacity = capacity
        self.n = 0      

    def __str__(self):
        return "🍪"*self.n
    
    def deposit(self, n):
        if self.n + n > self.capacity:
            raise ValueError
        self.n += n

    def withdraw(self, n):
        if self.n - n < 0:  
            raise ValueError
        self.n -= n

    @property
    def capacity(self):
        return self.capacity

    @property
    def size(self):
        return self.n