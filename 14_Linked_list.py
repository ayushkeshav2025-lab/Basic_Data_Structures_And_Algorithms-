class Node:
   def __init__(self,data):
       self.data = data
       self.next = None
def traverseAndprint(head):
    CurrentNode = head
    while CurrentNode:
        print(CurrentNode.data,end=" -> ")
        CurrentNode = CurrentNode.next
    print("null")
node1 = Node(15)
node2 = Node(25)
node3 = Node(35)            
node4 = Node(45)
node5 = Node(55)

node1.next = node2
node2.next = node3
node3.next = node4      
node4.next = node5
traverseAndprint(node1)