class Solution:
    def isPalindrome(self, s: str) -> bool:
        #remove spaces
        #remove not alphanumeric
        #flip
        #compare
        string = re.sub(r'[^a-zA-Z0-9]', '', s.replace(" ", "")).lower()
        if string == string[::-1]:
            return True
        return False