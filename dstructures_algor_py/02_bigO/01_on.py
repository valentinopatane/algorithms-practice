
'''
Assignment

LockedIn users want to know which of their followers has the highest engagement score.

Complete the find_max function. It should take a list of integers and return the largest value in the list.

The "runtime complexity" (aka Big O) of this function should be O(n).

Don't exclude negative values from the result.
'''
def find_max(nums):
    curr = 0
    for n in nums:
        if n > curr:
            curr = n
        elif n == -1:
            curr = -1
    return curr
