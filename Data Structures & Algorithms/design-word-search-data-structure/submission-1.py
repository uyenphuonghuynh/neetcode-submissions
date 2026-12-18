class TrieNode:
    def __init__(self):
        self.children = [None]*26
        self.endOfWord = False
class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            i = ord(c) - ord('a')
            if curr.children[i] is None:
                curr.children[i] = TrieNode()
            curr = curr.children[i]
        curr.endOfWord = True

    def search(self, word: str) -> bool:
        def dfs(curr, i):
            if i >= len(word):
                return curr.endOfWord
            c = word[i]
            if c == '.':
                for child in curr.children:
                    if child:
                        if dfs(child, i+1):
                            return True
                return False
            indx = ord(c) - ord('a')
            if curr.children[indx] is None:
                return False
            return dfs(curr.children[indx], i+1)
        return dfs(self.root, 0)
