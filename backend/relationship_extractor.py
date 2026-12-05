import pandas as pd
import os

entities_file = "data/processed/news_entities.csv"
output_file = "data/processed/news_relationships.csv"

df = pd.read_csv(entities_file)

relationships = []

for _, row in df.iterrows():
    entity = row["Entity"]
    entity_type = row["Type"]

    if entity_type == "ORG":
        relationships.append({
            "Source": entity,
            "Relationship": "ASSOCIATED_WITH",
            "Target": "Germany"
        })

    elif entity_type == "GPE":
        relationships.append({
            "Source": entity,
            "Relationship": "LOCATION_ENTITY",
            "Target": "Supply Chain"
        })

result = pd.DataFrame(relationships)

result = result.drop_duplicates()

os.makedirs("data/processed", exist_ok=True)
result.to_csv(output_file, index=False)

print("Relationship extraction completed!")
print(result)
print("\nTotal relationships:", len(result))