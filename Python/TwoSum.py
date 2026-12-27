class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        # Initialize dictionary
        prev_Sum = {}

        # Iterate through list, getting each index and value
        for i, n in enumerate(nums):

            # Finds the difference between target num and substracts it from indexed value
            diff = target - n

            # if the difference is in the dictionary
            if diff in prev_Sum:

                # Returns the indexes
                return [prev_Sum[diff], i]

            # Stores current number and index
            prev_Sum[n] = i