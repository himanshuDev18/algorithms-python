class Node :
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None

class bst:
    def __init__(self,root=None):
        self.root=root

    def inorder(self,root):
        if root is None:
            return
        
        self.inorder(root.left)
        print(root.data,end="->")
        self.inorder(root.right)

    def inordersuccessor(self,root):
        while root.left:
            root = root.left

        return root.data


    def insert(self,data,root):
        if root is None: 
            return Node(data)

        if data<root.data:
            root.left=self.insert(data,root.left)

        elif data>root.data:
            root.right=self.insert(data,root.right)

        return root

    def delete(self,key,root):
        if root is None:
            return

        if root.data == key:
            if root.left is None and root.right is None:
                root=None

            elif root.left is None:
                root=root.right

            elif root.right is None:
                root=root.left

            else:
                successor=self.inordersuccessor(root.right)
                root.data=successor
                root.right=self.delete(successor,root.right)

            return root



        elif root.data > key:
            root.left= self.delete(key,root.left)

        else:
            root.right = self.delete(key,root.right)

        return root

        
        


if __name__=="__main__":
    tree=bst()
    tree.root=tree.insert(5,tree.root)
    tree.root=tree.insert(6,tree.root)
    tree.root=tree.insert(4,tree.root)
    tree.root=tree.insert(2,tree.root)
    tree.root=tree.insert(7,tree.root)
    tree.root=tree.insert(5.5,tree.root)

    tree.inorder(tree.root)
    print()

    tree.root=tree.delete(6,tree.root)

    tree.inorder(tree.root)














