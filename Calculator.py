import math

class Calculator:
    def __init__(self):
        self._memory = 0
    
    def __str__(self):
        return f"Calculator with memory {self._memory}"
    
    @property
    def memory(self):
         return self._memory
    
    @memory.setter
    def memory(self, value):
        raise AttributeError("memory is read-only")
     
    def add(self, n):
        self._memory += n
        return self._memory

    def substract(self, n):
        self._memory -= n
        return self._memory

    def multiply(self, n):
        self._memory*=n
        return self._memory

    def division(self,n):
        if n == 0:
            raise ZeroDivisionError("division by zero")
        else:
            self._memory/=n
        return self._memory
    
    def sqrt(self, n):
         if n <0:
            raise ValueError("Cannot take square root of negative number")
         self._memory += math.sqrt(n)
         return self._memory
    
    def memory_reset(self):
        self._memory = 0
        return self._memory

def main():
        c = Calculator()
        c.add(4)
        print(c.memory)
        print(c)
        c.memory = 0
        print(c)

if __name__ == "__main__":
        main()