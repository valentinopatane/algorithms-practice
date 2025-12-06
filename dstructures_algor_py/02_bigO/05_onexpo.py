'''
Algorithms that grow at an exponential rate become impossible to compute after so few iterations that they are almost worthless in practicality




Assignment

A power set consists of all possible subsets (combinations) of elements in a given collection, include an empty subset and the original set itself. For example, the power set of [1, 2, 3] is:

[
  [], # empty subset
  [1],
  [2],
  [3],
  [1, 2],
  [1, 3],
  [2, 3],
  [1, 2, 3], # original set
]

Complete the power_set function using the following algorithm. It takes a list of numbers and returns a list of lists of numbers.

    If the input list is empty, return the powerset of an empty set (a list containing an empty list)
    Otherwise, create a list named all_subsets. This will hold the result.
    Ensure all_subsets contains an empty list to start. You will not do anything else with this empty list.
    For each element in the input list:
        Create an empty list named new_subsets.
        For each subset in all_subsets:
            Add the current element to the existing subset to create a new subset.
            Append the new_subset to new_subsets.
        After the inner loop, use extend to add new_subsets to all_subsets
'''

def power_set(input):
    if len(input) == 0:
        return [[]]
    else:
        all_subsets = [[]]
        for i in input:
            new_subsets = []
            for s in all_subsets:
                n_list = []
                n_list.extend(s)
                n_list.append(i)
                subset = [n_list]
                new_subsets.extend(subset)
                all_subsets.extend(new_subsets)
        return all_subsets
