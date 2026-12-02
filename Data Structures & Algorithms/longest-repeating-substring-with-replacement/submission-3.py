class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        count = {}

        res = 0

        l = 0

        max_char = 0

        for r in range(len(s)):
            count[s[r]] = 1 + count.get(s[r] , 0)

            max_char = max(max_char , count[s[r]])

            if (r -l + 1) - max_char > k:
                count[s[l]] -=1
                l += 1


            window_length = r -l + 1

            res = max(res , window_length)

        return res
    