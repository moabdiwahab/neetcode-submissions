class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        "ab"
        count , window_count  = [0] * 26 , [0] * 26

        for char in s1:

            index = ord(char) - ord("a")

            count[index] += 1

        

        for i in range(len(s1)):
            index =  ord(s2[i]) - ord("a")

            window_count[index] +=1

        
        if window_count == count:
            return True

        left = 0

        for right in range(len(s1) , len(s2)):

            index = ord(s2[left]) - ord("a")

            window_count[index] -=1

            index = ord(s2[right]) - ord("a")
            
            window_count[index] += 1

            left +=1

            if window_count == count:
                return True

        return False


        
