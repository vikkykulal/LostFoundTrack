class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
def balanced_binary_tree(root):
    is_Valid = True
    def depth(node):
        nonlocal is_Valid
        if node is None:return 0 
        left_depth = depth(node.left)
        right_depth = depth(node.right)
        if abs(left_depth-right_depth)>1:is_Valid = False
        return max(left_depth,right_depth) + 1
    depth(root)
    return is_Valid

def construct_tree(arr,i=0):
    if i>=len(arr) or arr[i] is None: return None
    parent = TreeNode(arr[i])
    parent.left = construct_tree(arr,i*2+1)
    parent.right = construct_tree(arr,i*2+2)


print(balanced_binary_tree(construct_tree([])))