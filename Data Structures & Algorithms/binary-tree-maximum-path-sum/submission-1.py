# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
'''
1. keep max value in list, beginning w/ root node
2. dfs on the root
3. if root is null, return 0 which will be added to the split sums
4. recursively traverse left to find the leftMax
5. recursively traverse right to find the rightMax
6. find max of leftmax and 0 to ensure we arent going into negatives
7. repeat 6 but for the right side
8. add the current root and its left and right values and find max of that and the global max value, updating the global max if its better
9. return the root + the max of the rightMax and leftMax to find if its a greater number without the split the value 
    9.1. example being the right subtree sum w/o splits is greater than the left + root + right vals
10. return global max

'''

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = [root.val]

        def dfs(root):
            if root is None:
                return 0

            lM = dfs(root.left)
            rM = dfs(root.right)

            lM = max(lM, 0)
            rM = max(rM, 0)

            res[0] = max(res[0], root.val + lM + rM)
            return root.val + max(lM, rM)

        dfs(root)
        return res[0]