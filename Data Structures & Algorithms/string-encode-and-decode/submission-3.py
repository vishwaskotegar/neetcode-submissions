class Solution:

    def encode(self,s: list[str]):
        encoded_string = ''
        for i in range(len(s)):
            encoded_string += str(len(s[i]))+'#'+s[i]
        # print(encoded_string)
        return encoded_string

    def decode(self, s: str):
        i = 0
        numtext = ''
        decoded_strs = []
        while i < len(s):
            if s[i] != '#':
                numtext += s[i]
                
            else:
                
                num = int(numtext)
                text = ''
                for j in range(num):
                    text += s[i+j+1]
                decoded_strs.append(text)
                i = i + num
                numtext = ''
            i += 1
            print(numtext)
        return decoded_strs


