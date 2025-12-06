'''
Implement the count_marketers function.
It should accept a list of strings (job titles) and return the number of users who've set their title to "marketer".
'''
def count_marketers(job_titles):
    count = 0
    for t in job_titles:
        if t.lower() == "marketer":
            count += 1
    return count
