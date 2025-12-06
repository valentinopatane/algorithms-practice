'''
    Complete the get_influencer_score function. An influencer score is their average engagement percentage multiplied by log base 2 of their follower count.
'''

import math
def get_influencer_score(num_followers, average_engagement_percentage):
    return average_engagement_percentage * math.log(num_followers, 2)
