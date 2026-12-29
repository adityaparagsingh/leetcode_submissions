class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isEnd = False


class Trie:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        curr = self.root

        for char in word:
            index = ord(char) - ord('a')

            if not curr.children[index]:
                curr.children[index] = TrieNode()

            curr = curr.children[index]

        curr.isEnd = True

    def search(self, word):
        curr = self.root

        for char in word:
            index = ord(char) - ord('a')

            if not curr.children[index]:
                return False

            curr = curr.children[index]

        return curr.isEnd

    def startsWith(self, prefix):
        curr = self.root

        for char in prefix:
            index = ord(char) - ord('a')

            if not curr.children[index]:
                return False

            curr = curr.children[index]

        return True

    def delete(self, word):
        def remove(node, depth):
            if depth == len(word):
                if not node.isEnd:
                    return False

                node.isEnd = False
                return all(child is None for child in node.children)

            index = ord(word[depth]) - ord('a')
            child = node.children[index]

            if not child:
                return False

            should_delete = remove(child, depth + 1)

            if should_delete:
                node.children[index] = None

            return not node.isEnd and all(
                child is None for child in node.children
            )

        remove(self.root, 0)