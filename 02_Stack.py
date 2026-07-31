class Stack(object):
    def __init__(self, limit=10):
        self.stk = []          # underlying list
        self.limit = limit     # maximum size of stack

    def isEmpty(self):
        return len(self.stk) == 0

    def push(self, item):
        if len(self.stk) >= self.limit:
            print("Stack Overflow!")
        else:
            self.stk.append(item)
            print("Stack after Push:", self.stk)

    def pop(self):
        if len(self.stk) <= 0:
            print("Stack Underflow!")
            return None
        else:
            return self.stk.pop()

    def peek(self):
        if len(self.stk) <= 0:
            print("Stack Underflow!")
            return None
        else:
            return self.stk[-1]

    def size(self):
        return len(self.stk)


# Example usage
our_stack = Stack(5)   # stack with limit 5

our_stack.push("1")
our_stack.push("2")
our_stack.push("14")
our_stack.push("31")
our_stack.push("19")
our_stack.push("3")    # will trigger overflow

print("Peek:", our_stack.peek())   # shows top element
print("Pop:", our_stack.pop())     # removes top element
print("Peek after pop:", our_stack.peek())
print("Pop again:", our_stack.pop())