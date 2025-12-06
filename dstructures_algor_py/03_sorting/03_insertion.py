'''
    Insertion sort builds a sorted list one item at a time. 
    It's much less efficient on large lists than merge sort because it's O(n^2),
    but it's actually faster (not in Big O terms, but due to smaller constants) than merge sort on small lists.

Assignment

Complete the insertion_sort function according to the given pseudocode:

    For each index in the input list, starting with the second element:
        Set a j variable to the current index
        While j is greater than 0 and the element at index j-1 is greater than the element at index j:
            Swap the elements at indices j and j-1
            Decrement j by 1
    Return the list
'''

def insertion_sort(nums):
    for i in range(1, len(nums)):
        j = i
        while j > 0 and nums[j-1] > nums[j]:
            temp = nums[j]
            nums[j] = nums[j-1]
            nums[j-1] = temp
            j -= 1
    return nums

