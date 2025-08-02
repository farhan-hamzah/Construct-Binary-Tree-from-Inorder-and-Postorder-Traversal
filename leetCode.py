class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        if not inorder or not postorder:
            return None

        # Ambil root dari postorder terakhir
        root_val = postorder.pop()
        root = TreeNode(root_val)

        # Cari index root di inorder
        idx = inorder.index(root_val)

        # Bangun tree kanan dulu karena pop dari belakang
        root.right = self.buildTree(inorder[idx+1:], postorder)
        root.left = self.buildTree(inorder[:idx], postorder)

        return root
