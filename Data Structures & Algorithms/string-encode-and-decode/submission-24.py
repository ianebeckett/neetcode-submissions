class Solution:

    def encode(self, strs: List[str]) -> str:
        message = ""
        for str in strs:
            encoded = f"{len(str)}#{str}"
            message = f"{message}{encoded}"
        return message

    def decode(self, s: str) -> List[str]:
        print(s)
        if len(s) == 0:
            return []
        message = []
        i, j = 0, 1
        while j < len(s):
            while s[j] != '#':
                j += 1
            # get length and word
            length = int(s[i:j])
            i = j + 1
            j = j + 1 + length
            word = s[i:j]
            i += length
            print(word)
            message.append(word)
        return message