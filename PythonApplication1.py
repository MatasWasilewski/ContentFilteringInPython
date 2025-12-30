#0 - ACTION SCORE
#1 - COMEDY SCORE

#REPRESENTATION AND SIMULATION OF CONTENT FILTERING - CONTENT RECOMMENDATION ALGORITHM, SHOWING WHAT CONTENT SOMEONE MAY ENJOY WITH DIFFERENT LIKES / DISLIKES

import pandas as pd

df = pd.read_excel(r"C:\Users\kasza\Documents\UiPath\MovieDatabase\files\Book1.xlsx")
row = 0

movies = {
    
    "Laugh Track Disaster":        [5, 0],
    "Explosive Silence":           [0, 5],
    "Punchlines & Bullets":        [4, 4],
    "The Awkward Heist":           [5, 2],
    "Midnight Pursuit":            [1, 5],
    "Office Pranks Gone Wrong":    [5, 1],
    "Steel Alley":                 [0, 4],
    "Stand-Up Samurai":            [4, 3],
    "Barely Serious":              [3, 0],
    "Final Countdown":             [0, 5],
    "Jokes Under Fire":            [3, 5],
    "Quiet Explosion":             [1, 4],
    "Slapstick Showdown":          [5, 3],
    "Broken Knuckles":             [0, 3],
    "Timing Is Everything":        [4, 1],
    "Laughing Through the Chaos":  [4, 5],
    "Minimal Damage":              [2, 2],
    "Zero Punchlines":             [0, 0],
    "Full Send Comedy":            [5, 4],
    "Deadpan Driver":              [1, 3]
    
    }

users = {}

while row < len(df) and pd.notna(df.loc[row, "Name"]):
    name = df.loc[row, "Name"]

    comedy = int(df.loc[row, "Comedy"])
    action = int(df.loc[row, "Action"])

    total_movie_watchlist = []

    for i in movies:
        total_movie_watchlist.append(-1)

    users[name] = [[comedy, action], total_movie_watchlist]

    row += 1

"""
users = {
    
    "user 1": [[4,2],[2, -1, 4, -1, -1]],
    "user 2": [[1,5],[4, 5, 2, -1, -1]],
    "user 3": [[1,5],[-1, -1, 2, 0, -1]],
    "user 4": [[3,2],[-1, -1, -1, -1, -1]],
    "user 5": [[5,0],[-1, -1, -1, -1, -1]],
    "user 6": [[2,3],[5, 2, -1, -1, -1]],

    }
"""

for i in users:
    pos = 0
    print(i + ":")
    for j in users.get(i)[1]:
        pos += 1
        if j == -1:
            movie_keys = list(movies.keys())
            score = ((movies.get(movie_keys[pos-1])[0] * users.get(i)[0][0]) + (movies.get(movie_keys[pos-1])[1] * users.get(i)[0][1])) / 5
            print(movie_keys[pos-1] + ": " + str(score))