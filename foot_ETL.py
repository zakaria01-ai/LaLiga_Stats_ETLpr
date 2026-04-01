@author ZAKARIA BENKERROUM
@date 01-04-2026
@description This SIMPLE script is an ETL (Extract, Transform, Load) process that extracts data from an HTML file containing statistics of football teams in La Liga, transforms the data into a structured format, and loads it into a CSV file for further analysis.
@version 1.0

from bs4 import BeautifulSoup
import requests 
import pandas as pd


# url = "file:///C:/Users/Zakaria/OneDrive/Bureau/Proyecto_Moneyball/LaLiga_Stats.html"
with open("LaLiga_Stats.html", "r", encoding = "utf-8") as file:
    data = file.read()
    print("HTML file readed succefully.")

soup = BeautifulSoup(data, 'html.parser')


clubs_list = []     # This list will store the names of the clubs.
age_Avg_list = []   # This list will store the average ages of the clubs.
goals_list = []     # This list will store the number of goals of the clubs.
possesions_list = []  # This list will store the possession percentages of the clubs.
assists_list = []     # This list will store the number of assists of the clubs.
games_list = []      # This list will store the number of games played by the clubs.
yellow_cards_list = [] # This list will store the number of yellow cards of the clubs.
red_cards_list = []   # This list will store the number of red cards of the clubs

# We want to extract the stats of the teams in La Liga, so we need to find the table that contains this information.
table_stats = soup.find('table', {'id': 'stats_squads_standard_for'})

# Note: I will use .text.strip() to remove any extra whitespace from the text, which can help to clean the data.
# and also to capture the content of the tags, it does't metter the type... .text capture any type content, while .string only capture the text content,
#  and if there is any tag inside the tag, it will return None.
# Now we have the table, we need to extract the rows of the table, which contain the data of each team.
for row in table_stats.find('tbody').find_all('tr'): # We need to find the 'tbody' first, because the rows are inside the 'tbody' tag.
    name = row.find('th')   # The name of the team is in the 'th' tag, while the stats are in the 'td' tags.
    club = name.text.strip()        # We need to extract the text from the 'th' tag to get the name of the team.
    clubs_list.append(club)          # We add the name of the team to the clubs_list.
    print ("Club:" + club)
    columns = row.find_all('td')        # We need to find all the 'td' tags to get the stats of the team.
    age_Avg = columns[1].text.strip()   # The average age is in the second column (index 1) of the table, so we need to access it using the index.
    age_Avg_list.append(age_Avg)        # We add the average age to the age_Avg_list.
    possesions = columns[2].text.strip()  # The possession percentage is in the third column (index 2) of the table, so we need to access it using the index.
    possesions_list.append(possesions)    # We add the possession percentage to the possesions_list.
    games = columns[3].text.strip()        # The number of games is in the fourth column (index 3) of the table, so we need to access it using the index.
    games_list.append(games)              # We add the number of games to the games_list
    goals = columns[7].text.strip()     # The number of goals is in the eighth column (index 7) of the table, so we need to access it using the index.
    goals_list.append(goals)   
    assists = columns[8].text.strip()     # The number of assists is in the ninth column (index 8) of the table, so we need to access it using the index.
    assists_list.append(assists)           # We add the number of assists to the assists_list.
    yellow_cards = columns[13].text.strip() # The number of yellow cards is in the fourteenth column (index 13) of the table, so we need to access it using the index.
    yellow_cards_list.append(yellow_cards)   # We add the number of yellow cards to the yellow_cards_list.
    red_cards = columns[14].text.strip()     # The number of red cards is in the fifteenth column (index 14) of the table, so we need to access it using the index.
    red_cards_list.append(red_cards)         # We add the number of red cards to the red_cards_list.
    print("Average Age: "+ age_Avg + " | Games played: " + games + " | Goals: " + goals + " | Possesions: " + possesions + " | Assists: " + assists + " | Yellow Cards: " + yellow_cards + " | Red Cards: " + red_cards)  

df = pd.DataFrame({
    "Clubs": clubs_list,
    "AGE AVG": age_Avg_list,
    "Goals": goals_list,
    "Possesions": possesions_list,
    "Assists": assits_list,
    "Games": games_list,
    "Yellow Cards": yellow_cards_list,
    "Red Cards": red_cards_list
})

# We can save the data to a CSV file using the 'to_csv' method of the DataFrame.
df.to_csv("Laliga_Stats.csv", index = False)
print("DataFrame saved to CSV file successfully.")
print("Project completed!")

# we can also save the data to a SQL data base using the 'to_sql' method of the DataFrame, 
# but we need to have a SQL database set up and a connection to it.
# dont forget to import the necessary libraries for SQL database connection, such as 'sqlalchemy' or 'sqlite3', and to establish a connection to the database before using the 'to_sql' method.
# import sqlite3
# from sqlalchemy import create_engine