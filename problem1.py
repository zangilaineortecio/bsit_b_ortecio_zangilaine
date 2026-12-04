from collections import deque

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def inorder(node):
    if node is None:
        return []
    return inorder(node.left) + [node.data] + inorder(node.right)

def preorder(node):
    if node is None:
        return []
    return [node.data] + preorder(node.left) + preorder(node.right)

def postorder(node):
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.data]

def level_order(root):
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(node.data)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result

if _name_ == "_main_":
    # Constructing the binary tree:
    #         15
    #       /    \
    #     10      25
    #    /  \    /  \
    #   4   12  20  30
    #  / \
    # 2   6
    root = Node(15)
    root.left = Node(10)
    root.right = Node(25)
    root.left.left = Node(4)
    root.left.right = Node(12)
    root.right.left = Node(20)
    root.right.right = Node(30)
    root.left.left.left = Node(2)
    root.left.left.right = Node(6)

    print("Inorder: " + " ".join(map(str, inorder(root))))
    print("Preorder: " + " ".join(map(str, preorder(root))))
    print("Postorder: " + " ".join(map(str, postorder(root))))
    print("Level-order: " + " ".join(map(str, level_order(root))))
