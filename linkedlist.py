import random
# TODO change random to binary

# ~ stole some code from geeksforgeeks

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# * gets x and creates ll size of x
def createList(x):
    if x <= 0:
        return None

    head = cur = Node(random.random())
    for i in range(x - 1):
        nNode = Node(random.random())
        cur.next = nNode
        cur = nNode

    return head

# * test function
def traverse(head):
    current = head
    while current:
        print(current.data, end=" -> ")
        current = current.next
    print("None")

#heady = createList(6)
#traverse(heady)

