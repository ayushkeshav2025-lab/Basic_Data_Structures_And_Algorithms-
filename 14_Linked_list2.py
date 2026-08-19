class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
def findinglowestvalue(head):
    min_value = head.data
    currentnode = head.next
    while currentnode:
        if currentnode.data < min_value:
            min_value = currentnode.data 
        currentnode = currentnode.next
    return min_value
node1 = Node(55)
node2 = Node(25)
node3 = Node(35)
node4 = Node(45)
node5 = Node(61)

node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5
print("Lowest value in the linked list:")
print(findinglowestvalue(node1))