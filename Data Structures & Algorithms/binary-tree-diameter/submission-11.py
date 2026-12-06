# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

'''
1. check if root is null
2. init res value that is returned
3. call dfs
4. traverse left
5. traverse right
6. 1 + 

'''

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        res = 0
        def dfs(root):
            nonlocal res
            if not root:
                return 0

            L = dfs(root.left)
            R = dfs(root.right)

            res = max(res, L+R)
            return 1 + max(L,R)

        dfs(root)
        return res
        