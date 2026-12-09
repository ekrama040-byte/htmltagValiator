import sys 
VOID ={"br","hr","img","meta","link","input"}

class Stack:
    def __init__(self):
        self.items=[]
    
    def push(self,tag,line):
        self.items.append((tag,line))
    
    def pop(self):
        return self.items.pop() if self.items else None






