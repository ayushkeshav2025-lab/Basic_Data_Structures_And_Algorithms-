class Node:
    def __init__(self,data):
        self.data = data
        self.next = None 
def traversal (head):
    currentnode = head
    while currentnode:
        print(currentnode.data, end = '->')
        currentnode = currentnode.next 
    print("Null")
a1 = Node(7)
a2 = Node(8)
a3 = Node(5)
a4 = Node(9) 
a5 = Node(3)

a1.next = a2
a2.next = a3
a3.next = a4
a4.next = a5
