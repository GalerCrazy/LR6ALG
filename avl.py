class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


def height(node):
    if node is None:
        return 0
    return node.height


def update_height(node):
    node.height = max(height(node.left), height(node.right)) + 1


def balance(node):
    if node is None:
        return 0
    return height(node.left) - height(node.right)


def right_rotate(y):
    x = y.left
    temp = x.right

    x.right = y
    y.left = temp

    update_height(y)
    update_height(x)

    return x


def left_rotate(x):
    y = x.right
    temp = y.left

    y.left = x
    x.right = temp

    update_height(x)
    update_height(y)

    return y


def insert_avl(root, key):
    if root is None:
        return AVLNode(key)

    if key < root.key:
        root.left = insert_avl(root.left, key)
    elif key > root.key:
        root.right = insert_avl(root.right, key)
    else:
        return root

    update_height(root)

    b = balance(root)

    if b > 1 and key < root.left.key:
        return right_rotate(root)

    if b < -1 and key > root.right.key:
        return left_rotate(root)

    if b > 1 and key > root.left.key:
        root.left = left_rotate(root.left)
        return right_rotate(root)

    if b < -1 and key < root.right.key:
        root.right = right_rotate(root.right)
        return left_rotate(root)

    return root


def print_avl(root):
    if root:
        print_avl(root.left)
        print(root.key, end=" ")
        print_avl(root.right)


root = None
nums = [4, 5, 7, 2, 1, 3, 6]

for n in nums:
    root = insert_avl(root, n)

print("АВЛ дерево:")
print_avl(root)