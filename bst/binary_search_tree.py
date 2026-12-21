"""Binary Search Tree (BST) data structure."""

from __future__ import annotations

from typing import Any, Literal


class BST:
    """Node-based Binary Search Tree storing unique comparable values.

    Attributes:
        val: Value stored at the current node (``None`` for an empty tree).
        left: Left subtree containing values strictly less than ``val``.
        right: Right subtree containing values strictly greater than ``val``.
    """

    def __init__(
        self,
        val: Any = None,
        left: BST | None = None,
        right: BST | None = None,
    ) -> None:
        """Initialize a BST node.

        Args:
            val: Node value, or ``None`` for an empty tree.
            left: Optional left child subtree.
            right: Optional right child subtree.
        """
        self.val: Any = val
        self.left: BST | None = left
        self.right: BST | None = right

    def add(self, val: Any) -> None:
        """Insert ``val`` into the BST while preserving the BST invariant.

        Args:
            val: Comparable value to insert. ``None`` values are ignored.

        Raises:
            ValueError: If ``val`` already exists in the BST.
        """
        if val is None:
            return
        if self.val is None:
            self.val = val
            return
        if val == self.val:
            raise ValueError("BST cannot contain duplicate values")
        if val < self.val:
            if self.left is None:
                self.left = BST(val)
            else:
                self.left.add(val)
        else:
            if self.right is None:
                self.right = BST(val)
            else:
                self.right.add(val)

    def traverse(self, method: Literal["in", "pre", "post"] = "in") -> list[Any]:
        """Traverse the BST in-order, pre-order, or post-order.

        Args:
            method: Traversal order — ``"in"`` (Left-Root-Right),
                ``"pre"`` (Root-Left-Right), or ``"post"`` (Left-Right-Root).

        Returns:
            List of visited node values (empty list for an empty tree).

        Raises:
            ValueError: If ``method`` is not one of ``"in"``, ``"pre"``, ``"post"``.
        """
        if method not in ("in", "pre", "post"):
            raise ValueError("Method must be 'in', 'pre', or 'post'")

        if self.val is None:
            return []

        res: list[Any] = []

        def in_order(node: BST | None) -> None:
            if node is None or node.val is None:
                return
            in_order(node.left)
            res.append(node.val)
            in_order(node.right)

        def pre_order(node: BST | None) -> None:
            if node is None or node.val is None:
                return
            res.append(node.val)
            pre_order(node.left)
            pre_order(node.right)

        def post_order(node: BST | None) -> None:
            if node is None or node.val is None:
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
