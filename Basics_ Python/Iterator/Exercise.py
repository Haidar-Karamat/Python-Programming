class Fibbonacci:
    def __init__(self, limit):
        self.previous = 0
        self.current = 1
        self.n = 1
        self.limit = limit


    def __iter__(self):
        return self
    
    def __next__(self):
        if self.n < self.limit:
            result = self.previous + self.current
            self.previous = self.current
            self.current = result
            self.n += 1
            return result
        else :
            raise StopIteration

 
if __name__ == '__main__':
    fib_iterator = iter(Fibbonacci(10))
    while True:
        try:
            print(next(fib_iterator))
        except StopIteration:
            break
