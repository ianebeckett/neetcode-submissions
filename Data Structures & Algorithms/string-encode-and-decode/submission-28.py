class Solution:
    delimiter = '#'

    def encode(self, strs: List[str]) -> str:
        encoded = ''
        for s in strs:
            encoded = ''.join([encoded, f'{len(s)}', self.delimiter, s])
        return encoded

    def decode(self, s: str) -> List[str]: 
        decoded = []
        i, j = 0, 0
        while j < len(s):
            word = ''
            while s[j] != self.delimiter:
                j += 1
            length = int(s[i:j])
            i = j + 1
            j += length + 1
            word = s[i:j]
            decoded.append(word) 
            i = j
        return decoded