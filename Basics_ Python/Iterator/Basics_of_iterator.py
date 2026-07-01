class RemoteControler:
    def __init__(self):
        self.channel = ['BBC', 'SONY', 'CN', 'COLOR', 'HT']
        self.index = -1

    def __iter__(self):#=============Iterator is a object that traverse(allow to travel each element one by one) through a collection of element one element at a time.
        return self
    
    def __next__(self):
        self.index += 1
        if self.index == len(self.channel):
            raise StopIteration
        
        return self.channel[self.index]
    
    def __reversed__(self):
        self.index = len(self.channel)
        while self.index > 0 :
            self.index -= 1
            yield self.channel[self.index]

    
if __name__ == '__main__':
    r = RemoteControler()
    print("Forward iteration")
    for channel in r:
        print(channel)
    
    print("Reversed iteration")
    for channel in reversed(r):
        print(channel)