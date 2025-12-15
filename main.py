# Step1: Install and import pandas
import pandas as pd

# Step2: Load the dataframe
df = pd.read_csv('bestsellers.csv')

# Step3: Explore the dataset
# print(df.head()) # Prints the first 5 rows

# print(df.shape) # Prints number of rows and number of columns in format - (rows, columns)

# print(df.columns) # Prints column names

# print(df.describe()) # Prints summary statistics for each column - count, mean, max, min, std deviation, 25%, 50%, 75%

# Step4: Clean the data
df.drop_duplicates(inplace = True) # Drop duplicates. Inplace is set to True so it can make changes directly to the dataframe, not dataset

df.rename(columns = {"Name": "Title", "Year": "Publication Year", "User Rating": "Rating"}, inplace = True)# Renames the column names in dataframe, not dataset

df["Price"] = df["Price"].astype(float) # Converting int to float datatype for Price column

# Step5: Analysis
author_counts = df['Author'].value_counts() # Author Popularity - count number of times author's name appeared
print(author_counts)

avg_rating_by_genre = df.groupby("Genre")["Rating"].mean() # Avg rating by genre - fiction and non - fiction
print(avg_rating_by_genre)

# Step6: Export the results - convert the results to csv
author_counts.head(10).to_csv("top_authors.csv")

avg_rating_by_genre.to_csv("avg_rating_by_genre.csv")