'''
Assignment

Quicksort is fast on large datasets just like merge sort, but is also lighter on memory usage. Let's use quick sort for both follower count and influencer revenue sorting!

Complete the quick_sort and partition functions according to the given algorithms.

The process is started with quick_sort(A, 0, len(A)-1).

quick_sort(nums, low, high):

    If low is less than high:
        Partition the input list using the partition function and store the returned "middle" index
        Recursively call quick_sort on the left side of the partition
        Recursively call quick_sort on the right side of the partition

partition(nums, low, high):

    Set pivot to the element at index high
    Set i to the index before low
    For each index (j) from low to high:
        If the element at index j is less than the pivot:
            Increment i by 1
            Swap the element at index i with the element at index j
    Swap the element to the right of i with the element at index high (the pivot's position)
    Return the new index of the pivot element (the item in the "middle" of the partition)
'''
def quick_sort(nums, low, high):
    if low < high:
        middle_index = partition(nums, low, high)
        quick_sort(nums, low, middle_index - 1)
        quick_sort(nums, middle_index + 1, high)
    
def partition(nums, low, high):
    pivot = nums[high] # 3
    i = low - 1 # -1

    for j in range(low,high): # del 0 al 2
        if nums[j] < pivot: # 2 < 3 // 1 < 3
            i += 1 # 0 // 1
            nums[i], nums[j] = nums[j], nums[i]

    # i = 1
    nums[i + 1], nums[high] = nums[high], nums[i + 1]

    return i + 1
