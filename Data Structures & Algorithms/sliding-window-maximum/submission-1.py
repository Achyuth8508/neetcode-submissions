from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq = deque()
        output = []

        for i in range(len(nums)):

            # Remove elements outside the window
            if dq and dq[0] <= i - k:
                dq.popleft()

            # Remove smaller elements
            while dq and nums[dq[-1]] <= nums[i]:
                dq.pop()

            dq.append(i)

            # Start recording answers once the first window is complete
            if i >= k - 1:
                output.append(nums[dq[0]])

        return output