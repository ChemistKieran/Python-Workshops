
import json
from pathlib import Path

# Find the folder containing this script
folder = Path(__file__).resolve().parent


# ==========================================
# LEVEL 1 — WHERE'S WALLY?
# ==========================================

with open(folder / "level_1.json", encoding="utf-8") as file:
    data = json.load(file)

# The data contains a dictionary of locations.
# Each location contains a list of strings
# representing an ASCII picture.

# TASK 1:
# Explore the data using print(), type() and .keys().

# TASK 2:
# Use a for loop and .items() to iterate over
# the locations and their pictures.

# TASK 3:
# Use another for loop to print each row of
# each picture.

# TASK 4:
# Find Wally (he has an @ for a head)!
# At which location is he hiding in? What are his coordinates (x, y)?


# ==========================================
# LEVEL 2 — THE GREAT WALLY HUNT
# ==========================================

with open(folder / "level_2.json", encoding="utf-8") as file:
    data2 = json.load(file)

# This dataset is more complicated!
# It contains countries, cities, locations
# and multiple pictures.

# TASK 1:
# Explore the structure of the data.
# Hint: start with print(data.keys()).

# TASK 2:
# Use nested for loops to navigate through:
#
# Country -> City -> Location -> Picture -> Row
#
# You will need to work with both dictionaries
# and lists.

# TASK 3:
# Print every picture, including its:
# - Country
# - City
# - Location
# - Picture number
#
# The coordinate axes are already included
# in the pictures.

# TASK 4:
# Find Wally (@) and report:
#
# Country:
# City:
# Location:
# Picture number:
# Coordinates (x, y):


# ==========================================
# BONUS CHALLENGE
# ==========================================

# Can you modify your code to automatically
# identify which picture contains Wally?
#
# Hint: You can check whether a character
# appears in a string using:
#
# if "@" in row:
#     print("Found him!")

