class TrieNode():
    def __init__(self):
        self.children = {}
        self.isWord = False
    
    def addWord(self,word):
        curr = self
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.isWord = True

class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        root = TrieNode()
        for w in words:
            root.addWord(w)
        ROW = len(board)
        COL= len(board[0])
        res, visit = set(),set()

        def dfs(r,c,node,word):
            if (r<0 or c<0  or r == ROW or c == COL or (r,c) in visit or board[r][c] not in node.children):
                return 
            visit.add((r,c))
            node = node.children[board[r][c]]
            word+=board[r][c]
            if node.isWord:
                res.add(word)
            dfs(r+1,c,node,word)
            dfs(r-1,c,node,word)
            dfs(r,c-1,node,word)
            dfs(r,c+1,node,word)
            visit.remove((r,c))
        for r in range(ROW):
            for c in range(COL):
                dfs(r,c,root,"")
        return list(res)
