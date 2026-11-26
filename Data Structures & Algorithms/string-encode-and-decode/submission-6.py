## "hi" 'i' 'am' '*' 'jay' -> 2*hi1*12*am1**3*jay

##"3*" "4*" "*" -> 2*3*2*4*1**
##a number followed by the delimiter -> skip that number of chars

#problem: delimiter may be a string character
#solution: involve the length of string with delimiter

class Solution:

    def encode(self, strs: List[str]) -> str:
        text = ""
        delimiter = '*'
        for i in strs:
            length = len(i)
            text+= f"{length}{delimiter}{i}"
        
        return text

    def decode(self, s: str) -> List[str]:
        delimiter = '*'
        text = []
        ptr = 0
        print(len(s))

        while ptr < len(s):
            j = ptr

            while s[j] != "*":
                j += 1
            
            length = int(s[ptr:j])

            ptr = j + 1
            j = ptr + length
            
            text.append(s[ptr: j])
            ptr = j
        
        return text
            


            

