# rb_tree.py

RED = "red"
BLACK = "black"


class RBNode:
    def __init__(self, key):
        self.key = key
        self.color = RED
        self.left = None
        self.right = None
        self.parent = None


class RBTree:
    def __init__(self):
        self.root = None

    def left_rotate(self, x):
        y = x.right
        x.right = y.left

        if y.left is not None:
            y.left.parent = x

        y.parent = x.parent

        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y

        y.left = x
        x.parent = y

    def right_rotate(self, x):
        y = x.left
        x.left = y.right

        if y.right is not None:
            y.right.parent = x

        y.parent = x.parent

        if x.parent is None:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y

        y.right = x
        x.parent = y

    def insert(self, key):
        new_node = RBNode(key)

        parent = None
        current = self.root

        while current is not None:
            parent = current
            if key < current.key:
                current = current.left
            else:
                current = current.right

        new_node.parent = parent

        if parent is None:
            self.root = new_node
        elif key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node

        self.fix_insert(new_node)

    def fix_insert(self, node):
        while node != self.root and node.parent.color == RED:
            gp = node.parent.parent

            if node.parent == gp.left:
                uncle = gp.right

                if uncle is not None and uncle.color == RED:
                    node.parent.color = BLACK
                    uncle.color = BLACK
                    gp.color = RED
                    node = gp
                else:
                    if node == node.parent.right:
                        node = node.parent
                        self.left_rotate(node)

                    node.parent.color = BLACK
                    gp.color = RED
                    self.right_rotate(gp)

            else:
                uncle = gp.left

                if uncle is not None and uncle.color == RED:
                    node.parent.color = BLACK
                    uncle.color = BLACK
                    gp.color = RED
                    node = gp
                else:
                    if node == node.parent.left:
                        node = node.parent
                        self.right_rotate(node)

                    node.parent.color = BLACK
                    gp.color = RED
                    self.left_rotate(gp)

        self.root.color = BLACK

    def print_tree(self, node):
        if node is not None:
            self.print_tree(node.left)
            print(f"{node.key} {node.color}")
            self.print_tree(node.right)
tree = RBTree()

for n in [4, 5, 7, 2, 1, 3, 6]:
    tree.insert(n)

print("Красно-чёрное дерево:")
tree.print_tree(tree.root)