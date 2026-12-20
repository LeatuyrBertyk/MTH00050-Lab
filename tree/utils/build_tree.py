"""
This file contains functions to re-construct a tree when exactly two methods in in_order, pre_order, post_order are given.
"""

from tree.tree import BST


def in_pre(in_order: list, pre_order: list):
    """
    When given in_order and pre_order
    """
    if not in_order or not pre_order:
        raise ValueError("in_order and pre_order must not be empty")
    elif len(in_order) != len(pre_order):
        raise ValueError("in_order and pre_order have the different sizes")

    in_order_map = {val: idx for idx, val in enumerate(in_order)}
    pre_idx = 0

    def recursive(left: int, right: int):
        nonlocal pre_idx

        if left > right:
            return None

        root_val = pre_order[pre_idx]
        root = BST(root_val)
        pre_idx += 1

        mid = in_order_map[root_val]
        root.left = recursive(left, mid - 1)
        root.right = recursive(mid + 1, right)

        return root

    return recursive(0, len(in_order) - 1)


def in_post(in_order: list, post_order: list):
    """
    When given in_order and post_order
    """
    if not in_order or not post_order:
        raise ValueError("in_order and post_order must not be empty")
    elif len(in_order) != len(post_order):
        raise ValueError("in_order and post_order have the different sizes")

    in_order_map = {val: idx for idx, val in enumerate(in_order)}
    post_idx = len(post_order) - 1

    def recursive(left: int, right: int):
        nonlocal post_idx

        if left > right:
            return None

        root_val = post_order[post_idx]
        root = BST(root_val)
        post_idx -= 1

        mid = in_order_map[root_val]
        root.right = recursive(mid + 1, right)
        root.left = recursive(left, mid - 1)

        return root

    return recursive(0, len(in_order) - 1)


def pre_post(pre_order: list, post_order: list):
    """
    When given pre_order and post_order
    """
    if not pre_order or not post_order:
        raise ValueError("pre_order and post_order must not be empty")
    elif len(pre_order) != len(post_order):
        raise ValueError("pre_order and post_order have the different sizes")

    in_order = sorted(pre_order, key=lambda x: x)
    return in_post(in_order, post_order)


if __name__ == "__main__":
    pre_order = [10, 9, 11]
    post_order = [9, 11, 10]

    bst = pre_post(pre_order, post_order)

    if bst is not None:
        in_order = bst.traverse()
        print(in_order)
