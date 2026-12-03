# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

'''
1. keep track of the index states inside of the dfs
2. call dfs with a limit of infinite.
3. check if preIdx is greater or equal to length of preorder array. return None if it is, because there are no more values to add (this also keeps inIdx in range, since inIdx never passes preIdx)
4. check if inorder at inIdx == limit. if it is, we hit the boundary, so this subtree is empty. increment inIdx to consume the boundary (the parent) and return None so the parent can start its right side
5. make root from preorder[preIdx], then increment preIdx so the next call takes the next root
6. traverse left with root.val as limit, because everything before root in inorder is the left subtree
7. traverse right with limit as limit, because the right subtree ends where this whole subtree ends
8. return root
9. return dfs(inf) as the result

'''

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        preIdx = 0
        inIdx = 0

        def dfs(limit):
            # to be manipulated inside the function
            nonlocal preIdx, inIdx
            if preIdx >= len(preorder):
                return None

            if inorder[inIdx] == limit:
                inIdx += 1
                return None
            root = TreeNode(preorder[preIdx])
            preIdx += 1
            root.left = dfs(root.val)
            root.right = dfs(limit)

            return root


        return dfs(float('inf'))
        