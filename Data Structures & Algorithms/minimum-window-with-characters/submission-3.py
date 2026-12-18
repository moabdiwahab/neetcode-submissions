
class Solution:
    def minWindow(self, s: str, t: str) -> str:

        required = {}

        for char in t:

            required[char] = 1 + required.get(char , 0)

        
        window = {}

        left = 0

        best_length = float("inf")

        best_left = 0

        have = 0

        need = len(required)

        for right in range(len(s)):
            char = s[right]
            
            window[char] = 1 + window.get(char , 0 )

            if char in required and window[char] == required[char]:

                have +=1

            
            while have == need:

                current_length = right - left + 1

                if current_length < best_length:
                    best_length = current_length

                    best_left = left

                
                left_char = s[left]

                window[left_char] -=1

                if (left_char in required and window[left_char] < required[left_char]):
                    have -=1

                left +=1

        

        if best_length == float("inf"):
            return ""
        
        return s[best_left:best_left + best_length]



