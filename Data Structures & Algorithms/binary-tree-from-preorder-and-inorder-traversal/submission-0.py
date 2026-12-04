from typing import List, Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Map value -> index in inorder for O(1) lookup
        inorder_map = {val: idx for idx, val in enumerate(inorder)}
        
        def helper(pre_left: int, pre_right: int, in_left: int, in_right: int) -> Optional[TreeNode]:
            if pre_left > pre_right:
                return None
            
            # Root is the first element in the current preorder range
            root_val = preorder[pre_left]
            root = TreeNode(root_val)
            
            # Find root position in inorder
            in_root = inorder_map[root_val]
            
            # Number of nodes in left subtree
            left_size = in_root - in_left
            
            # Recursively build left and right subtrees
            root.left = helper(
                pre_left + 1,
                pre_left + left_size,
                in_left,
                in_root - 1
            )
            root.right = helper(
                pre_left + left_size + 1,
                pre_right,
                in_root + 1,
                in_right
            )
            
            return root
        
        return helper(0, len(preorder) - 1, 0, len(inorder) - 1)