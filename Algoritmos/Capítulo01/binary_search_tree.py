class Node:
    def __init__(self, data: int) -> None:
        self.data = data
        self.left: Node | None = None
        self.right: Node | None = None

class BinarySearchTree:
    def __init__(self) -> None:
        self.root: Node | None = None

    def insert(self, value: int) -> None:
        new_node = Node(value)

        if self.root is None:
            self.root = new_node
            return

        current = self.root

        while True:
            if value < current.data:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right

tree = BinarySearchTree()
assert tree.root is None
print("Árvore criada; raiz inicialmente vazia.")

tree.insert(8)
tree.insert(3)
tree.insert(10)
tree.insert(55)

assert tree.root is not None
assert tree.root.data == 8
assert tree.root.left is not None and tree.root.left.data == 3
assert tree.root.right is not None and tree.root.right.data == 10
assert tree.root.right.right is not None
assert tree.root.right.right.data == 55

print("Inserções verificadas com sucesso.")
