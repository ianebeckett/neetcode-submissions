class Solution:
    delimiter = '#'

    def encode(self, strs: List[str]) -> str:
        encoded = []
        for s in strs:
            encoded.append(f'{len(s)}{self.delimiter}{s}')
        return ''.join(encoded)

    def decode(self, s: str) -> List[str]:
        decoded = []
        i, j = 0, 0
        while j < len(s):
            while j < len(s) and s[j] != self.delimiter:
                j += 1
            length = int(s[i:j])
            i = j + 1
            j = i + length
            decoded.append(s[i:j])
            i = j
        return decoded