"""Demo entry point for the BST module."""

from bst.binary_search_tree import BST
from bst.utils.build_tree import in_post, in_pre, pre_post


def main() -> None:
    """Run sample demonstrations of BST operations and tree reconstruction."""
    print("\n===== [BST Insertion & Traversals] =====")
    bst = BST()
    for value in (10, 8, 11, 6, 9, 15):
        bst.add(value)

    in_order = bst.traverse("in")
    pre_order = bst.traverse("pre")
    post_order = bst.traverse("post")
    print(f"In-order:   {in_order}")
    print(f"Pre-order:  {pre_order}")
    print(f"Post-order: {post_order}")

    print("\n===== [BST Reconstruction] =====")
    from_in_pre = in_pre(in_order, pre_order)
    from_in_post = in_post(in_order, post_order)
    from_pre_post = pre_post(pre_order, post_order)

    if from_in_pre is not None:
        print(f"From (in, pre)   -> post-order: {from_in_pre.traverse('post')}")
    if from_in_post is not None:
        print(f"From (in, post)  -> pre-order:  {from_in_post.traverse('pre')}")
    if from_pre_post is not None:
        print(f"From (pre, post) -> in-order:   {from_pre_post.traverse('in')}")


if __name__ == "__main__":
    main()
