class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        need = {}

        for c in t:
            need[c] = need.get(c, 0) + 1

        window = {}
        have = 0
        required = len(need)

        left = 0
        min_len = float("inf")
        min_start = 0

        for right in range(len(s)):
            c = s[right]

            if c in need:
                window[c] = window.get(c, 0) + 1

                if window[c] == need[c]:
                    have += 1

            while have == required:
                # Current window is valid
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    min_start = left

                # Remove left character
                left_char = s[left]

                if left_char in need:
                    window[left_char] -= 1

                    if window[left_char] < need[left_char]:
                        have -= 1

                left += 1

        if min_len == float("inf"):
            return ""

        return s[min_start:min_start + min_len]