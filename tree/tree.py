"""
Declaration of Binary Search Tree (BST) class.
"""


class BST:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def add(self, val: int) -> None:
        """
        Add 'val' to the tree.
        Note: a BST cannot contains repeated values.
        """
        if val is None:
            return
        elif self.val is None:
            self.val = val
            return
        elif val == self.val:
            raise ValueError("BST cannot contains repeated values")
        elif val < self.val:
            if self.left is None:
                self.left = BST(val)
            else:
                self.left.add(val)
        else:
            if self.right is None:
                self.right = BST(val)
            else:
                self.right.add(val)

    def traverse(self, method="in") -> list:
        """
        Traverse the tree by in-order, pre-order, or post-order.
        """
        if method not in ("in", "pre", "post"):
            raise ValueError("Method must be `in` or `pre` or `post`")

        res = []

        def in_order(node):
            if node is None:
                return

            in_order(node.left)
            res.append(node.val)
            in_order(node.right)

        def pre_order(node):
            if node is None:
                return

            res.append(node.val)
            pre_order(node.left)
            pre_order(node.right)

        def post_order(node):
            if node is None:
                return

            post_order(node.left)
            post_order(node.right)
            res.append(node.val)

        methods = {
            "in": in_order,
            "pre": pre_order,
            "post": post_order,
        }

        methods[method](self)
        return res
