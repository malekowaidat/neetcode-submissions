class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for string in strs:
            encoded_string += str(len(string)) + "#" + string
        return encoded_string
    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i = 0
        start = 0
        temp_str = ""
        str_len = 0
        while i < len(s):
            if s[i] == "#":
                str_len = s[start : i]
                temp_str = s[i + 1 : i + 1 + int(str_len)]
                i += int(str_len)
                start = i + 1
                decoded_strs.append(temp_str)
                str_len = 0
                temp_str = ""
            i += 1
        return decoded_strs