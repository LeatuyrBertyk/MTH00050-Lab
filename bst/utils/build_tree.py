"""Reconstruct a Binary Search Tree (BST) from pairs of traversal orders."""

from __future__ import annotations

from typing import Any

from bst.binary_search_tree import BST


def _validate_traversals(
    first: list[Any], second: list[Any], first_name: str, second_name: str
) -> None:
    """Validate that two traversal lists are non-empty, same length, and match."""
    if not first or not second:
        raise ValueError(f"{first_name} and {second_name} must not be empty")
    if len(first) != len(second):
        raise ValueError(f"{first_name} and {second_name} must have the same length")
    if len(set(first)) != len(first) or set(first) != set(second):
        raise ValueError(
            f"{first_name} and {second_name} must contain the same unique elements"
        )


def in_pre(in_order: list[Any], pre_order: list[Any]) -> BST | None:
    """Reconstruct a BST from its in-order and pre-order traversals.

    Args:
        in_order: In-order traversal sequence of unique node values.
        pre_order: Pre-order traversal sequence of the same node values.

    Returns:
        Root ``BST`` node of the reconstructed tree.

    Raises:
        ValueError: If sequences are empty, differ in length, or contain
            mismatched/duplicate elements.
    """
    _validate_traversals(in_order, pre_order, "in_order", "pre_order")

    in_order_map = {val: idx for idx, val in enumerate(in_order)}
    pre_idx = 0

    def recursive(left: int, right: int) -> BST | None:
        nonlocal pre_idx
        if left > right:
            return None

        root_val = pre_order[pre_idx]
        pre_idx += 1
        root = BST(root_val)

        mid = in_order_map[root_val]
        root.left = recursive(left, mid - 1)
        root.right = recursive(mid + 1, right)
        return root

    return recursive(0, len(in_order) - 1)


def in_post(in_order: list[Any], post_order: list[Any]) -> BST | None:
    """Reconstruct a BST from its in-order and post-order traversals.

    Args:
        in_order: In-order traversal sequence of unique node values.
        post_order: Post-order traversal sequence of the same node values.

    Returns:
        Root ``BST`` node of the reconstructed tree.

    Raises:
        ValueError: If sequences are empty, differ in length, or contain
            mismatched/duplicate elements.
    """
    _validate_traversals(in_order, post_order, "in_order", "post_order")

    in_order_map = {val: idx for idx, val in enumerate(in_order)}
    post_idx = len(post_order) - 1

    def recursive(left: int, right: int) -> BST | None:
        nonlocal post_idx
        if left > right:
            return None

        root_val = post_order[post_idx]
        post_idx -= 1
        root = BST(root_val)

        mid = in_order_map[root_val]
        root.right = recursive(mid + 1, right)
        root.left = recursive(left, mid - 1)
        return root

    return recursive(0, len(in_order) - 1)


def pre_post(pre_order: list[Any], post_order: list[Any]) -> BST | None:
    """Reconstruct a BST from its pre-order and post-order traversals.

    Exploits the BST property that the in-order traversal is uniquely the
    sorted order of all keys, then delegates to :func:`in_post`.

    Args:
        pre_order: Pre-order traversal sequence of unique comparable values.
        post_order: Post-order traversal sequence of the same node values.

    Returns:
        Root ``BST`` node of the reconstructed tree.

    Raises:
        ValueError: If sequences are empty, differ in length, or contain
            mismatched/duplicate elements.
    """
    _validate_traversals(pre_order, post_order, "pre_order", "post_order")

    in_order = sorted(pre_order)
    return in_post(in_order, post_order)


if __name__ == "__main__":
    sample_pre = [10, 9, 11]
    sample_post = [9, 11, 10]
    tree = pre_post(sample_pre, sample_post)
    if tree is not None:
        print(f"Reconstructed in-order: {tree.traverse('in')}")
