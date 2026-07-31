class Stack:
    def __init__(self):
         self.stack = []
    def push(self,element):
         self.stack.append(element)
         print(f"{element} pushed into stack" )
    def is_empty(self):
        return len(self.stack)==0
    def pop(self):
        if self.is_empty():
            print("stack underflow ! cannot pop")
        else:
            popped_element = self.stack.pop()
            print(f"popped element:{popped_element}")
    def peek (self):
        if self.is_empty():
            print("stack is empty, No top element")
        else:
            print(f"Top elment : {self.stack[-1]}")
    def display(self):
        if self.is_empty():
            print("stack is empty")
        else:
            print("stack elements {top to bottom}:")
            for element in reversed(self.stack):
                print(element)
                