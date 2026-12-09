import sys 
VOID ={"br","hr","img","meta","link","input"}

class Stack:
    def __init__(self):
        self.items=[]
    
    def push(self,tag,line):
        self.items.append((tag,line))
    
    def pop(self):
        return self.items.pop() if self.items else None

    def peek(self):
        return slf.items[-1] if self.items else None
    def is_empty(self):
        return len(self.items == 0)

def tokenize(text):







