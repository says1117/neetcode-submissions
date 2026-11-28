# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

'''
current thoughs: may need to subtract somehow, since right trees are always going to be higher numbers than the parent and left trees

1. initialize count variable and ans
    1.1. keeps count of what number we are on in our recursion. ans is the answer val from the node
2. dfs, inorder traversal
    2.1. check if node null or if the ans var is not null, if it is, return
    2.2. if left, traverse left
    2.3. add 1 to count
    2.4. check for count == k, if it is, set node val to ans, return and break recursion, go to 3
    2.5. if right, traverse right
3. loop breaks and return count

'''
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 0
        ans = None
        def dfs(node):
            #nonlocal testing for first time
            nonlocal count, ans
            if not node or ans is not None:
                return
            if node.left:
                dfs(node.left)
            count += 1
            if count == k:
                ans = node.val
                return
            if node.right:
                dfs(node.right)

        dfs(root)
        return ans
