from tree.tree import BST

if __name__ == "__main__":
    bst = BST()
    bst.add(10)
    bst.add(8)
    bst.add(11)

    print(f"In-order:   {bst.traverse('in')}")
    print(f"Pre-order:  {bst.traverse('pre')}")
    print(f"Post-order: {bst.traverse('post')}")
