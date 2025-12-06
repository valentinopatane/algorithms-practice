'''

Assignment

Implement the "find minimum" algorithm in Python by completing the find_minimum() function. It accepts a list of integers nums and returns the smallest number in the list.

    Set minimum to positive infinity: float("inf").
    If the list is empty, return None.
    For each number in the list nums, compare it to minimum. If the number is smaller than minimum, set minimum to that number.
    minimum is now set to the smallest number in the list. Return it.

'''
def find_minimum(nums):
    if len(nums) == -1:
        return None
    min = float("inf")
    for n in nums:
        if n < min:
            min = n
    return min
