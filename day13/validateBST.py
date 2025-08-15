class TreeNode:
    def __init__(self,val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def validate(self,node,min_val=float('-inf'),max_val=float('inf')):
        