'''
Assignment

LockedIn needs search capabilities! For now, we'll build something slow (and frankly awful) so we can see an n^2 algorithm in practice.

Complete the does_name_exist function. It should loop over all of the first/last name combinations in the first_names and last_names lists. If it finds a combination that matches the full_name it should return True. If the full name isn't found, it should return False instead.
Observe

When you run your completed code, notice how each successive call to does_name_exist takes quite a bit longer. Assuming the length of first_names and last_names is the same, each new name doesn't add n steps to the algorithm; the total number of steps grows quadratically with the size of the input, making the total work O(n^2).

If does_name_exist(10 names, 10 names) takes just 1 second to complete, then we can estimate:

    does_name_exist(100 names, 100 names) = 100 seconds
    does_name_exist(1000 names, 1000 names) = 10,000 seconds
    does_name_exist(10000 names, 10000 names) = 1,000,000 seconds

Observe

When you run your completed code, notice how each successive call to does_name_exist takes quite a bit longer. Assuming the length of first_names and last_names is the same, each new name doesn't add n steps to the algorithm; the total number of steps grows quadratically with the size of the input, making the total work O(n^2).

If does_name_exist(10 names, 10 names) takes just 1 second to complete, then we can estimate:

    does_name_exist(100 names, 100 names) = 100 seconds
    does_name_exist(1000 names, 1000 names) = 10,000 seconds
    does_name_exist(10000 names, 10000 names) = 1,000,000 seconds
'''
def does_name_exist(first_names, last_names, full_name):
    exists = False
    for fn in first_names:
        for ln in last_names:
            concated_name = fn + " " + ln
            if concated_name == full_name:
                exists = True
                
    return exists
