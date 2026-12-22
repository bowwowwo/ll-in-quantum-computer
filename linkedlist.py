import random
# TODO change random to binary

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# * gets x and creates ll size of x with loop
def createList(x):
    if x <= 0:
        return None

    head = cur = Node(random.random())
    for i in range(x - 1):
        nNode = Node(random.random())
        cur.next = nNode
        cur = nNode

    if random.random() < 0.5:
        createLoop(head, cur, x)

    return head

# * randomly (from createList()) creates a loop in the ll
def createLoop(head, tail, x):
    loopFromNode = random.randrange(2, x)
    loop_start = head
    for i in range(loopFromNode):
        loop_start = loop_start.next

    tail.next = loop_start



# * test function
def traverse(head):
    current = head
    while current:
        print(current.data, end=" -> ")
        current = current.next
    print("None")

#heady = createList(7)
#traverse(heady)

