class Solution:
    delim = '#'

    def encode(self, strs: List[str]) -> str:
        message = ''
        for s in strs:
            # print(f'{len(s)}#{s}')
            message = ''.join([message,f'{len(s)}{self.delim}{s}'])
        return message

    def decode(self, s: str) -> List[str]:
        message = []
        i = 0
        while i < len(s):
            j = i + 1
            while j < len(s) and s[j] != self.delim:
                j += 1
            word_length = int(s[i:j])
            i = j + 1
            message.append(s[i:i + word_length])
            i += word_length
        return message