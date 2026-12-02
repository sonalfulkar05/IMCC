# Binary Search Tree 
# Online Examination Result Management- An examination department stores student examination scores in a BST. Each score is inserted as a node.
# Tasks:
# 1.	Insert the following examination scores out of 100 into the BST. 
# 45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98
# 2.	Display scores in ascending order.
# 3.	Find the highest and lowest scores.
# 4.	Count the number of students scoring above 50.
# 5.	Search for a particular score.
# 6.	Delete the node 67
# 7.	Find the average of all scores.

class node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # 1. Insert scores
    def insert(self, root, data):
        if root is None:
            return node(data)

        if data < root.data:
            root.left = self.insert(root.left, data)
        else:
            root.right = self.insert(root.right, data)

        return root

    # 2. Display scores in ascending order
    def inorder(self, root):
        if root is not None:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    # 3. Find lowest score
    def minimum(self, root):
        if root is None:
            return None

        while root.left:
            root = root.left

        return root.data

    # Find highest score
    def maximum(self, root):
        if root is None:
            return None

        while root.right:
            root = root.right

        return root.data

    # 4. Count students scoring above 50
    def count_above(self, root):
        if root is None:
            return 0

        count = 0

        if root.data > 50:
            count = 1

        return count + self.count_above(root.left) + self.count_above(root.right)

    # 5. Search for a score
    def search(self, root, data):
        if root is None:
            return False

        if root.data == data:
            return True

        if data < root.data:
            return self.search(root.left, data)
        else:
            return self.search(root.right, data)

    # 6. Delete a node
    def delete(self, root, data):
        if root is None:
            return None

        if data < root.data:
            root.left = self.delete(root.left, data)

        elif data > root.data:
            root.right = self.delete(root.right, data)

        else:
            # No left child
            if root.left is None:
                return root.right

            # No right child
            if root.right is None:
                return root.left

            # Two children
            temp = self.minimum(root.right)
            root.data = temp
            root.right = self.delete(root.right, temp)

        return root

    # Find sum of all scores
    def total(self, root):
        if root is None:
            return 0

        return root.data + self.total(root.left) \
                         + self.total(root.right)

    # Count total number of students
    def count(self, root):
        if root is None:
            return 0

        return 1 + self.count(root.left) \
                 + self.count(root.right)

    # 7. Find average score
    def average(self, root):
        if root is None:
            return 0

        return self.total(root) / self.count(root)


# Main program

b1 = BST()

scores = [45, 78, 32, 89, 56, 92,
          67, 34, 85, 73, 61, 98]

for i in scores:
    b1.root = b1.insert(b1.root, i)

print("Scores in ascending order:")
b1.inorder(b1.root)

print("\nLowest score:", b1.minimum(b1.root))

print("Highest score:", b1.maximum(b1.root))

print("Students scoring above 50:",
      b1.count_above(b1.root))

print("Search score 73:", b1.search(b1.root, 73))

b1.root = b1.delete(b1.root, 67)

print("\nAfter deleting 67:")
b1.inorder(b1.root)

print("\nAverage score:",
      round(b1.average(b1.root), 2))
            