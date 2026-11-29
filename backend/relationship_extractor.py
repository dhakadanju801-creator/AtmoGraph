import pandas as pd
from pathlib import Path

input_file = Path("data/processed/news_entities.csv")
output_file = Path("data/processed/news_relationships.csv")

df = pd.read_csv(input_file)

organizations = df[df["Type"] == "ORG"]["Entity"].unique()
locations = df[df["Type"] == "GPE"]["Entity"].unique()

relationships = []

for org in organizations:
    for location in locations:
        relationships.append({
            "Source": org,
            "Relationship": "ASSOCIATED_WITH",
            "Target": location
        })

result = pd.DataFrame(
    relationships,
    columns=["Source", "Relationship", "Target"]
)

output_file.parent.mkdir(parents=True, exist_ok=True)

result.to_csv(output_file, index=False)

print("Relationship extraction completed!")
print("Total relationships:", len(result))
print(result)