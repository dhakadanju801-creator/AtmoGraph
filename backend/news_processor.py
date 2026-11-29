import spacy
import csv
from pathlib import Path

nlp = spacy.load("en_core_web_sm")

news = """
A major port strike in Germany has disrupted automobile
supply chains. BMW reported delays in receiving raw materials
from China. The disruption may affect European production.
"""

doc = nlp(news)

output = Path("data/processed")
output.mkdir(parents=True, exist_ok=True)

file_path = output / "news_entities.csv"

with open(file_path, "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow(["Entity", "Type"])

    for entity in doc.ents:
        writer.writerow([entity.text, entity.label_])

print("News processing completed!")
print(f"Entities extracted: {len(doc.ents)}")
print(f"Saved at: {file_path}")