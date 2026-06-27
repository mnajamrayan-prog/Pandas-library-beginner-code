import pandas as pd

# Create a small dataset (a dictionary)
data = {
            "Name": ["Alice", "Bob", "Charlie"],
                "Score": [85, 92, 78]
                }

# Turn it into a Pandas DataFrame (spreadsheet)
df = pd.DataFrame(data)

print("--- My Pandas DataFrame ---")
print(df)
print("\nThe average score is:", df["Score"].mean())
