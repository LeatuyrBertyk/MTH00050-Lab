"""Unit tests for the bst package (BST and tree reconstruction)."""

import pytest

from bst import BST, in_post, in_pre, pre_post


class TestBST:
    """Tests for BST insertion and traversals."""

    def test_empty_bst(self) -> None:
        tree = BST()
        assert tree.traverse("in") == []
        assert tree.traverse("pre") == []
        assert tree.traverse("post") == []

    def test_insert_and_traversals(self) -> None:
        tree = BST()
        for val in (10, 8, 11, 6, 9, 15):
            tree.add(val)

        assert tree.traverse("in") == [6, 8, 9, 10, 11, 15]
        assert tree.traverse("pre") == [10, 8, 6, 9, 11, 15]
        assert tree.traverse("post") == [6, 9, 8, 15, 11, 10]

    def test_duplicate_and_invalid_method_errors(self) -> None:
        tree = BST(10)
        with pytest.raises(ValueError, match="duplicate"):
            tree.add(10)

        with pytest.raises(ValueError, match="Method"):
            tree.traverse("invalid")  # type: ignore[arg-type]


class TestBuildTree:
    """Tests for reconstructing BST from traversal pairs."""

    def test_reconstruct_all_pairs(self) -> None:
        in_ord = [6, 8, 9, 10, 11, 15]
        pre_ord = [10, 8, 6, 9, 11, 15]
        post_ord = [6, 9, 8, 15, 11, 10]

        t1 = in_pre(in_ord, pre_ord)
        assert t1 is not None
        assert t1.traverse("post") == post_ord

        t2 = in_post(in_ord, post_ord)
        assert t2 is not None
        assert t2.traverse("pre") == pre_ord

        t3 = pre_post(pre_ord, post_ord)
        assert t3 is not None
        assert t3.traverse("in") == in_ord
        assert t3.traverse("pre") == pre_ord
        assert t3.traverse("post") == post_ord

    def test_validation_errors(self) -> None:
        with pytest.raises(ValueError):
            in_pre([], [1])
        with pytest.raises(ValueError):
            in_post([1, 2], [1])
        with pytest.raises(ValueError):
            pre_post([1, 2], [1, 3])
