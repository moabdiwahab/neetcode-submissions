class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        count = {}

        max_f = 0

        res = 0

        left = 0

        for right in range(len(s)):
            count[s[right]] = 1 + count.get(s[right] , 0)

            max_f = max(max_f , count[s[right]])

            width = right - left + 1

            if width - max_f  > k :
                count[s[left]] -=1

                left +=1
                width -=1
                

            res = max(res , width)

        return res

        