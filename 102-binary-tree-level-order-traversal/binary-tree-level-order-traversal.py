# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        queue = deque()

        if root:
            queue.append(root)

        level = 0
        res = []
        while len(queue) > 0:
            inner_res = []
            for _ in range(len(queue)):
                curr = queue.popleft()
                print(curr.val, level)
                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)
                inner_res.append(curr.val)
            level += 1
            res.append(inner_res)
        return res
        
