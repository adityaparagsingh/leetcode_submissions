class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        l = 0
        word = ''

        while l < len(words):
            word += words[l]

            if word == s:
                return True

            if len(word) > len(s):
                return False

            l += 1

        return False
        # l = 0
        # r = len(words)-1
        # while l <= r:
        #     if words[r] in s and words[l] in s:
        #         return True
        #     else:
        #         r-=1
        # return False  

        # word = "".join(words)
        # if s in word and s[0]==word[0]:
        #     return True
        # else:
        #     return False