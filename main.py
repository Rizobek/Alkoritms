import matplotlib.pyplot as plt
import random
from collections import deque
import math
import sys

sys.setrecursionlimit(50000)

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None
    
    def add(self, val):
        self.root = self._add_node(self.root, val)
    
    def _add_node(self, node, val):
        if node is None:
            return TreeNode(val)
        
        if val < node.value:
            node.left = self._add_node(node.left, val)
        elif val > node.value:
            node.right = self._add_node(node.right, val)
        
        return node
    
    def find(self, val):
        return self._find_node(self.root, val)
    
    def _find_node(self, node, val):
        if node is None:
            return False
        if val == node.value:
            return True
        elif val < node.value:
            return self._find_node(node.left, val)
        else:
            return self._find_node(node.right, val)
    
    def remove(self, val):
        self.root = self._remove_node(self.root, val)
    
    def _remove_node(self, node, val):
        if node is None:
            return node
        
        if val < node.value:
            node.left = self._remove_node(node.left, val)
        elif val > node.value:
            node.right = self._remove_node(node.right, val)
        else:
            if node.left is None and node.right is None:
                return None
            elif node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            else:
                min_node = self._get_min_node(node.right)
                node.value = min_node.value
                node.right = self._remove_node(node.right, min_node.value)
        
        return node

    def get_min(self):
        if self.root is None:
            return None
        return self._get_min_node(self.root).value
    
    def get_max(self):
        if self.root is None:
            return None
        node = self.root
        while node and node.right:
            node = node.right
        return node.value if node else None
    
    def _get_min_node(self, node):
        while node and node.left:
            node = node.left
        return node
    
    def inorder(self):
        result = []
        self._inorder_traversal(self.root, result)
        return result
    
    def _inorder_traversal(self, node, result):
        if node is not None:
            self._inorder_traversal(node.left, result)
            result.append(node.value)
            self._inorder_traversal(node.right, result)
    
    def preorder(self):
        result = []
        self._preorder_traversal(self.root, result)
        return result
    
    def _preorder_traversal(self, node, result):
        if node is not None:
            result.append(node.value)
            self._preorder_traversal(node.left, result)
            self._preorder_traversal(node.right, result)
    
    def postorder(self):
        result = []
        self._postorder_traversal(self.root, result)
        return result
    
    def _postorder_traversal(self, node, result):
        if node is not None:
            self._postorder_traversal(node.left, result)
            self._postorder_traversal(node.right, result)
            result.append(node.value)
    
    def levelorder(self):
        if self.root is None:
            return []
        
        result = []
        queue = deque([self.root])
        
        while queue:
            node = queue.popleft()
            result.append(node.value)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        
        return result
    
    def get_height(self):
        return self._calculate_height(self.root)
    
    def _calculate_height(self, node):
        if node is None:
            return 0
        return 1 + max(self._calculate_height(node.left), 
                       self._calculate_height(node.right))

class AVLTreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1

class AVLTree:
    def __init__(self):
        self.root = None
    
    def add(self, val):
        self.root = self._add_node(self.root, val)
    
    def _add_node(self, node, val):
        if node is None:
            return AVLTreeNode(val)
        
        if val < node.value:
            node.left = self._add_node(node.left, val)
        elif val > node.value:
            node.right = self._add_node(node.right, val)
        else:
            return node
        
        node.height = 1 + max(self._get_node_height(node.left), 
                               self._get_node_height(node.right))
        
        balance = self._get_balance(node)
        
        if balance > 1 and val < node.left.value:
            return self._right_rotation(node)
        
        if balance < -1 and val > node.right.value:
            return self._left_rotation(node)
        
        if balance > 1 and val > node.left.value:
            node.left = self._left_rotation(node.left)
            return self._right_rotation(node)
        
        if balance < -1 and val < node.right.value:
            node.right = self._right_rotation(node.right)
            return self._left_rotation(node)
        
        return node
    
    def remove(self, val):
        self.root = self._remove_node(self.root, val)
    
    def _remove_node(self, node, val):
        if node is None:
            return node
        
        if val < node.value:
            node.left = self._remove_node(node.left, val)
        elif val > node.value:
            node.right = self._remove_node(node.right, val)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            else:
                min_node = self._get_min_node(node.right)
                node.value = min_node.value
                node.right = self._remove_node(node.right, min_node.value)
        
        if node is None:
            return node
        
        node.height = 1 + max(self._get_node_height(node.left), 
                               self._get_node_height(node.right))
        
        balance = self._get_balance(node)
        
        if balance > 1 and self._get_balance(node.left) >= 0:
            return self._right_rotation(node)
        
        if balance > 1 and self._get_balance(node.left) < 0:
            node.left = self._left_rotation(node.left)
            return self._right_rotation(node)
        
        if balance < -1 and self._get_balance(node.right) <= 0:
            return self._left_rotation(node)
        
        if balance < -1 and self._get_balance(node.right) > 0:
            node.right = self._right_rotation(node.right)
            return self._left_rotation(node)
        
        return node
    
    def _get_node_height(self, node):
        if node is None:
            return 0
        return node.height
    
    def _get_balance(self, node):
        if node is None:
            return 0
        return self._get_node_height(node.left) - self._get_node_height(node.right)
    
    def _right_rotation(self, z):
        y = z.left
        T2 = y.right
        
        y.right = z
        z.left = T2
        
        z.height = 1 + max(self._get_node_height(z.left), self._get_node_height(z.right))
        y.height = 1 + max(self._get_node_height(y.left), self._get_node_height(y.right))
        
        return y
    
    def _left_rotation(self, x):
        y = x.right
        T2 = y.left
        
        y.left = x
        x.right = T2
        
        x.height = 1 + max(self._get_node_height(x.left), self._get_node_height(x.right))
        y.height = 1 + max(self._get_node_height(y.left), self._get_node_height(y.right))
        
        return y
    
    def _get_min_node(self, node):
        while node.left is not None:
            node = node.left
        return node
    
    def get_height(self):
        return self._get_node_height(self.root)
    
    def find(self, val):
        return self._find_node(self.root, val)
    
    def _find_node(self, node, val):
        if node is None:
            return False
        if val == node.value:
            return True
        elif val < node.value:
            return self._find_node(node.left, val)
        else:
            return self._find_node(node.right, val)

class RBTreeNode:
    def __init__(self, value, color='RED'):
        self.value = value
        self.color = color
        self.left = None
        self.right = None
        self.parent = None

class RBTree:
    def __init__(self):
        self.NIL = RBTreeNode(None, 'BLACK')
        self.root = self.NIL
    
    def add(self, val):
        new_node = RBTreeNode(val, 'RED')
        new_node.left = self.NIL
        new_node.right = self.NIL
        
        parent = None
        current = self.root
        
        while current != self.NIL:
            parent = current
            if new_node.value < current.value:
                current = current.left
            elif new_node.value > current.value:
                current = current.right
            else:
                return
        
        new_node.parent = parent
        
        if parent is None:
            self.root = new_node
        elif new_node.value < parent.value:
            parent.left = new_node
        else:
            parent.right = new_node
        
        self._fix_insert(new_node)
    
    def _fix_insert(self, node):
        while node != self.root and node.parent.color == 'RED':
            if node.parent == node.parent.parent.left:
                uncle = node.parent.parent.right
                
                if uncle.color == 'RED':
                    node.parent.color = 'BLACK'
                    uncle.color = 'BLACK'
                    node.parent.parent.color = 'RED'
                    node = node.parent.parent
                else:
                    if node == node.parent.right:
                        node = node.parent
                        self._left_rotation(node)
                    
                    node.parent.color = 'BLACK'
                    node.parent.parent.color = 'RED'
                    self._right_rotation(node.parent.parent)
            else:
                uncle = node.parent.parent.left
                
                if uncle.color == 'RED':
                    node.parent.color = 'BLACK'
                    uncle.color = 'BLACK'
                    node.parent.parent.color = 'RED'
                    node = node.parent.parent
                else:
                    if node == node.parent.left:
                        node = node.parent
                        self._right_rotation(node)
                    
                    node.parent.color = 'BLACK'
                    node.parent.parent.color = 'RED'
                    self._left_rotation(node.parent.parent)
        
        self.root.color = 'BLACK'
    
    def _left_rotation(self, x):
        y = x.right
        x.right = y.left
        
        if y.left != self.NIL:
            y.left.parent = x
        
        y.parent = x.parent
        
        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        
        y.left = x
        x.parent = y
    
    def _right_rotation(self, x):
        y = x.left
        x.left = y.right
        
        if y.right != self.NIL:
            y.right.parent = x
        
        y.parent = x.parent
        
        if x.parent is None:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        
        y.right = x
        x.parent = y
    
    def remove(self, val):
        node = self._find_node(self.root, val)
        if node != self.NIL:
            self._delete_node(node)
    
    def _delete_node(self, node):
        original_color = node.color
        node_to_fix = None
        
        if node.left == self.NIL:
            node_to_fix = node.right
            self._transplant(node, node.right)
        elif node.right == self.NIL:
            node_to_fix = node.left
            self._transplant(node, node.left)
        else:
            successor = self._get_min_node(node.right)
            original_color = successor.color
            node_to_fix = successor.right
            
            if successor.parent == node:
                node_to_fix.parent = successor
            else:
                self._transplant(successor, successor.right)
                successor.right = node.right
                successor.right.parent = successor
            
            self._transplant(node, successor)
            successor.left = node.left
            successor.left.parent = successor
            successor.color = node.color
        
        if original_color == 'BLACK':
            self._fix_delete(node_to_fix)
    
    def _fix_delete(self, node):
        while node != self.root and node.color == 'BLACK':
            if node == node.parent.left:
                sibling = node.parent.right
                
                if sibling.color == 'RED':
                    sibling.color = 'BLACK'
                    node.parent.color = 'RED'
                    self._left_rotation(node.parent)
                    sibling = node.parent.right
                
                if sibling.left.color == 'BLACK' and sibling.right.color == 'BLACK':
                    sibling.color = 'RED'
                    node = node.parent
                else:
                    if sibling.right.color == 'BLACK':
                        sibling.left.color = 'BLACK'
                        sibling.color = 'RED'
                        self._right_rotation(sibling)
                        sibling = node.parent.right
                    
                    sibling.color = node.parent.color
                    node.parent.color = 'BLACK'
                    sibling.right.color = 'BLACK'
                    self._left_rotation(node.parent)
                    node = self.root
            else:
                sibling = node.parent.left
                
                if sibling.color == 'RED':
                    sibling.color = 'BLACK'
                    node.parent.color = 'RED'
                    self._right_rotation(node.parent)
                    sibling = node.parent.left
                
                if sibling.right.color == 'BLACK' and sibling.left.color == 'BLACK':
                    sibling.color = 'RED'
                    node = node.parent
                else:
                    if sibling.left.color == 'BLACK':
                        sibling.right.color = 'BLACK'
                        sibling.color = 'RED'
                        self._left_rotation(sibling)
                        sibling = node.parent.left
                    
                    sibling.color = node.parent.color
                    node.parent.color = 'BLACK'
                    sibling.left.color = 'BLACK'
                    self._right_rotation(node.parent)
                    node = self.root
        
        node.color = 'BLACK'
    
    def _transplant(self, u, v):
        if u.parent is None:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent
    
    def _get_min_node(self, node):
        while node.left != self.NIL:
            node = node.left
        return node
    
    def _find_node(self, node, val):
        while node != self.NIL and node.value != val:
            if val < node.value:
                node = node.left
            else:
                node = node.right
        return node
    
    def get_height(self):
        return self._calculate_height(self.root)
    
    def _calculate_height(self, node):
        if node == self.NIL:
            return 0
        return 1 + max(self._calculate_height(node.left), 
                       self._calculate_height(node.right))
    
    def find(self, val):
        node = self._find_node(self.root, val)
        return node != self.NIL

def create_random_unique_values(n, max_multiplier=10):
    if n <= 0:
        return []
    
    max_val = n * max_multiplier
    all_values = list(range(max_val))
    random.shuffle(all_values)
    return all_values[:n]

def create_sorted_values(n):
    return list(range(1, n + 1))

def test_bst_operations():
    print("Testing BST operations...")
    tree = BST()
    
    values = [50, 30, 70, 20, 40, 60, 80, 35, 65]
    
    for val in values:
        tree.add(val)
    
    print(f"In-order: {tree.inorder()}")
    print(f"Pre-order: {tree.preorder()}")
    print(f"Post-order: {tree.postorder()}")
    print(f"Level-order: {tree.levelorder()}")
    print(f"Height: {tree.get_height()}")
    print(f"Min: {tree.get_min()}, Max: {tree.get_max()}")
    print(f"Find 35: {tree.find(35)}, Find 100: {tree.find(100)}")
    
    tree.remove(40)
    print(f"After removing 40, in-order: {tree.inorder()}")
    print(f"Find 40: {tree.find(40)}")

def analyze_bst_height():
    sizes = list(range(100, 5001, 200))
    
    bst_heights = []
    
    for n in sizes:
        values = create_random_unique_values(n, 10)
        
        tree = BST()
        for val in values:
            tree.add(val)
        
        bst_heights.append(tree.get_height())
    
    log_values = [math.log2(n) for n in sizes]
    
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, bst_heights, 'b-', linewidth=2, label='BST Height (experiment)')
    plt.plot(sizes, log_values, 'g--', linewidth=1.5, label='log₂(n)')
    
    plt.title('BST Height vs Number of Keys (Random Values)')
    plt.xlabel('Number of Keys (n)')
    plt.ylabel('Tree Height (h)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
    
    print(f"\nFor BST with random keys:")
    print(f"Experimental h(n) grows as O(log n) on average")
    print(f"Worst case: O(n) when tree degenerates")
    print(f"Average case: O(log n)")

def analyze_avl_rb_height_random():
    sizes = list(range(100, 5001, 200))
    
    avl_heights = []
    rb_heights = []
    
    for n in sizes:
        values = create_random_unique_values(n, 10)
        
        avl_tree = AVLTree()
        rb_tree = RBTree()
        
        for val in values:
            avl_tree.add(val)
            rb_tree.add(val)
        
        avl_heights.append(avl_tree.get_height())
        rb_heights.append(rb_tree.get_height())
    
    log_values = [math.log2(n) for n in sizes]
    avl_upper_bound = [1.44 * math.log2(n + 2) - 0.328 for n in sizes]
    rb_upper_bound = [2 * math.log2(n + 1) for n in sizes]
    
    plt.figure(figsize=(10, 6))
    
    plt.plot(sizes, avl_heights, 'g-', linewidth=2, label='AVL (experiment)')
    plt.plot(sizes, rb_heights, 'r-', linewidth=2, label='RB (experiment)')
    plt.plot(sizes, avl_upper_bound, 'g--', linewidth=1.5, alpha=0.7, label='AVL upper bound')
    plt.plot(sizes, rb_upper_bound, 'r--', linewidth=1.5, alpha=0.7, label='RB upper bound')
    plt.plot(sizes, log_values, 'k:', linewidth=1, alpha=0.5, label='log₂(n)')
    
    plt.title('AVL and RB Tree Heights vs Number of Keys (Random Values)')
    plt.xlabel('Number of Keys (n)')
    plt.ylabel('Tree Height (h)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.ylim(0, max(max(avl_heights), max(rb_heights)) * 1.2)
    plt.tight_layout()
    plt.show()

def analyze_avl_rb_height_sorted():
    sizes = list(range(100, 5001, 200))
    
    avl_heights = []
    rb_heights = []
    
    for n in sizes:
        values = create_sorted_values(n)
        
        avl_tree = AVLTree()
        rb_tree = RBTree()
        
        for val in values:
            avl_tree.add(val)
            rb_tree.add(val)
        
        avl_heights.append(avl_tree.get_height())
        rb_heights.append(rb_tree.get_height())
    
    log_values = [math.log2(n) for n in sizes]
    avl_upper_bound = [1.44 * math.log2(n + 2) - 0.328 for n in sizes]
    rb_upper_bound = [2 * math.log2(n + 1) for n in sizes]
    
    plt.figure(figsize=(10, 6))
    
    plt.plot(sizes, avl_heights, 'g-', linewidth=2, label='AVL (sorted values)')
    plt.plot(sizes, rb_heights, 'r-', linewidth=2, label='RB (sorted values)')
    plt.plot(sizes, avl_upper_bound, 'g--', linewidth=1.5, alpha=0.7, label='AVL upper bound')
    plt.plot(sizes, rb_upper_bound, 'r--', linewidth=1.5, alpha=0.7, label='RB upper bound')
    plt.plot(sizes, log_values, 'k:', linewidth=1, alpha=0.5, label='log₂(n)')
    
    plt.title('AVL and RB Tree Heights vs Number of Keys (Sorted Values)')
    plt.xlabel('Number of Keys (n)')
    plt.ylabel('Tree Height (h)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.ylim(0, max(max(avl_heights), max(rb_heights)) * 1.2)
    plt.tight_layout()
    plt.show()
    
    print(f"\nFor sorted values:")
    print(f"AVL maintains O(log n) height due to balancing")
    print(f"RB maintains O(log n) height due to balancing")
    print(f"Both trees prevent degeneration")

def run_comparison():
    sizes = [1000, 2000, 3000, 4000, 5000]
    
    print("\nHeight Comparison for n = 5000:")
    print("=" * 50)
    
    values_random = create_random_unique_values(5000, 10)
    values_sorted = create_sorted_values(5000)
    
    bst_random = BST()
    avl_random = AVLTree()
    rb_random = RBTree()
    
    avl_sorted = AVLTree()
    rb_sorted = RBTree()
    
    for val in values_random:
        bst_random.add(val)
        avl_random.add(val)
        rb_random.add(val)
    
    for val in values_sorted:
        avl_sorted.add(val)
        rb_sorted.add(val)
    
    print(f"BST (random): {bst_random.get_height()}")
    print(f"AVL (random): {avl_random.get_height()}")
    print(f"RB  (random): {rb_random.get_height()}")
    print(f"AVL (sorted): {avl_sorted.get_height()}")
    print(f"RB  (sorted): {rb_sorted.get_height()}")
    print(f"log₂(5000): {math.log2(5000):.2f}")

if __name__ == "__main__":
    test_bst_operations()
    analyze_bst_height()
    analyze_avl_rb_height_random()
    analyze_avl_rb_height_sorted()
    run_comparison()