# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

'''
1. keep track of the index states inside of the dfs
2. call dfs with a limit of infinite.
    2.1. limit used for inorder array to check if the inIdx is == limit, if it is, then that means increment and return None

3. check if preIdx is greater or equal to length or preorder array. returning None if it is, because that means no more to add
4. check if inorder at inIdx == limit, increment inIdx and return None because that is when we have seen a value and it has gone right already
5. add root which is preorder[preIdx] then increment preIdx for recursive calls
6. traverse left with root.val as limit
7. traverse right with limit as limit, as that will be popped back up from and use previous
8. return root
9. return result

'''

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        preIdx = 0
        inIdx = 0

        def dfs(limit):
            # to be manipulated inside the function
            nonlocal preIdx, inIdx
            if len(preorder) <= preIdx:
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
        