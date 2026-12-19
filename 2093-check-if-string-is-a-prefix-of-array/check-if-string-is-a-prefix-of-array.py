class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        made = ""
        for word in words:
            made += word
            if made == s:
                return True
            if len(made) > len(s):
                return False
        return False