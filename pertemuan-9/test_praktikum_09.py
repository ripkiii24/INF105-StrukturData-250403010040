import unittest
from praktikum_09 import BinaryTree, TreeNode, build_tree_from_traversal


class TestBinaryTree(unittest.TestCase):
    def setUp(self):
        self.tree = BinaryTree("A")
        self.tree.root.left = TreeNode("B")
        self.tree.root.right = TreeNode("C")
        self.tree.root.left.left = TreeNode("D")
        self.tree.root.left.right = TreeNode("E")
        self.tree.root.right.right = TreeNode("F")

    def test_structural_properties(self):
        self.assertEqual(self.tree.get_height(self.tree.root), 2)
        self.assertEqual(self.tree.count_nodes(self.tree.root), 6)
        self.assertEqual(self.tree.count_leaves(self.tree.root), 3)