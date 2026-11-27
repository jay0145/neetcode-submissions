class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        
        fast = slow = 0

        while True: # we want to have a do while loop i.e. execute once then go into while
            slow = nums[slow]
            fast = nums[nums[fast]] # linked list approach -> going ahead two spaces
            if slow == fast:
                break
        slow2 = 0

        while True:
            slow = nums[slow]
            slow2 = nums[slow2]

            if slow2 == slow:
                break

        return slow