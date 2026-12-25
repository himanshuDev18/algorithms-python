
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:

    def height(self, root):
        if root is None:
            return 0
        return root.height

    def get_balance(self, root):
        if root is None:
            return 0
        return self.height(root.left) - self.height(root.right)

    def right_rotate(self, z):
        y = z.left
        T2 = y.right

        y.right = z
        z.left = T2

        z.height = 1 + max(self.height(z.left),
                           self.height(z.right))
        y.height = 1 + max(self.height(y.left),
                           self.height(y.right))

        return y

    def left_rotate(self, z):
        y = z.right
        T2 = y.left

        y.left = z
        z.right = T2

        z.height = 1 + max(self.height(z.left),
                           self.height(z.right))
        y.height = 1 + max(self.height(y.left),
                           self.height(y.right))

        return y

    def insert(self, root, key):
        if root is None:
            return Node(key)

        if key < root.data:
            root.left = self.insert(root.left, key)
        elif key > root.data:
            root.right = self.insert(root.right, key)
        else:
            return root

        root.height = 1 + max(self.height(root.left),
                              self.height(root.right))

        balance = self.get_balance(root)

        # LL Case
        if balance > 1 and key < root.left.data:
            return self.right_rotate(root)

        # LR Case
        if balance > 1 and key > root.left.data:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # RR Case
        if balance < -1 and key > root.right.data:
            return self.left_rotate(root)

        # RL Case
        if balance < -1 and key < root.right.data:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    def min_value_node(self, root):
        current = root
        while current.left is not None:
            current = current.left
        return current

    def delete(self, root, key):
        if root is None:
            return None

        # Normal BST deletion
        if key < root.data:
            root.left = self.delete(root.left, key)

        elif key > root.data:
            root.right = self.delete(root.right, key)

        else:
            # Node with zero or one child
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left

            # Node with two children
            successor = self.min_value_node(root.right)
            root.data = successor.data
            root.right = self.delete(root.right, successor.data)

        # Update height
        root.height = 1 + max(self.height(root.left),
                              self.height(root.right))

        # Calculate balance factor
        balance = self.get_balance(root)

        # LL Case
        if balance > 1 and self.get_balance(root.left) >= 0:
            return self.right_rotate(root)

        # LR Case
        if balance > 1 and self.get_balance(root.left) < 0:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # RR Case
        if balance < -1 and self.get_balance(root.right) <= 0:
            return self.left_rotate(root)

        # RL Case
        if balance < -1 and self.get_balance(root.right) > 0:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    def search(self, root, key):
        if root is None or root.data == key:
            return root

        if key < root.data:
            return self.search(root.left, key)

        return self.search(root.right, key)

    def inorder(self, root):
        if root is None:
            return

        self.inorder(root.left)
        print(root.data, end=" -> ")
        self.inorder(root.right)

    def preorder(self, root):
        if root is None:
            return

        print(root.data, end=" -> ")
        self.preorder(root.left)
        self.preorder(root.right)

    def postorder(self, root):
        if root is None:
            return

        self.postorder(root.left)
        self.postorder(root.right)
        print(root.data, end=" -> ")


# Main program
if __name__ == "__main__":
    tree = AVLTree()
    root = None

    values = [10, 20, 30, 40, 50, 25]

    for value in values:
        root = tree.insert(root, value)

    print("Inorder traversal:")
    tree.inorder(root)

    print("\n\nPreorder traversal:")
    tree.preorder(root)

    print("\n\nDeleting 40...")
    root = tree.delete(root, 40)

    print("\nInorder after deletion:")
    tree.inorder(root)

    print("\n\nSearching for 25:")
    result = tree.search(root, 25)
    print("Found" if result else "Not Found")
