'''
Assignment

Complete the get_avg_brand_followers function. It takes two inputs:

    all_handles: a 2-dimensional list, or "list of lists" of strings representing user handles on a per-influencer basis.
    brand_name: a string.

get_avg_brand_followers returns the average number of handles that contain the brand_name across all the lists. 
Each list represents the audience of a single influencer.
Example Input/Output

Input:

all_handles = [
    ["cosmofan1010", "cosmogirl", "billjane321"],
    ["cosmokiller", "gr8", "cosmojane3"],
    ["iloveboots", "paperthin"]
]
brand_name = "cosmo"

Expected output: 1.33 (handles per influencer, because 4 handles contained "cosmo" and there are 3 lists)

Observe
Regarding Big O, the number of influencers (the number of lists) matters. That's our n.
However, the average number of followers of each influencer (the average length of the lists) is just as important. 
That's our m.
'''
def get_avg_brand_followers(all_handles, brand_name):
    acum = 0
    for list in all_handles:
        for user in list:
            if brand_name in user:
                acum += 1
    return acum / len(all_handles)
