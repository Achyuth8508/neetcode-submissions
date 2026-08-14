class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        count1 = [0] * 26
        count2 = [0] * 26

        # Frequency of characters in s1
        for c in s1:
            count1[ord(c) - ord('a')] += 1

        window = len(s1)

        # First window
        for c in s2[:window]:
            count2[ord(c) - ord('a')] += 1

        if count1 == count2:
            return True

        # Slide the window
        for right in range(window, len(s2)):
            # Add new character
            count2[ord(s2[right]) - ord('a')] += 1

            # Remove leftmost character
            left = right - window
            count2[ord(s2[left]) - ord('a')] -= 1

            if count1 == count2:
                return True

        return False