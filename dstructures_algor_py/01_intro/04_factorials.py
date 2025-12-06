'''
Complete the num_possible_orders function. It takes the number of posts an influencer has in their backlog as input and returns the total number of possible orders in which we could publish the posts.
'''

def num_possible_orders(num_posts):
    if num_posts > 0:
        return num_posts * num_possible_orders(num_posts - 1)
    else:
        return 1
