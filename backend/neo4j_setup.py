import csv
import os
from pathlib import Path
from getpass import getpass
from neo4j import GraphDatabase

ROOT = Path(__file__).resolve().parent.parent

ENTITIES_FILE = ROOT / "data/processed/news_entities.csv"
RELATIONSHIPS_FILE = ROOT / "data/processed/news_relationships.csv"


def read_csv(file_path):
    with open(file_path, "r", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def main():

    print("\n===== ATMOGRAPH NEO4J INTEGRATION =====\n")

    uri = input("Enter Neo4j URI: ").strip()
    username = input("Enter username: ").strip()
    password = getpass("Enter password: ")

    driver = None

    try:
        driver = GraphDatabase.driver(
            uri,
            auth=(username, password)
        )

        driver.verify_connectivity()
        print("\nConnected to Neo4j successfully!")

        entities = read_csv(ENTITIES_FILE)
        relationships = read_csv(RELATIONSHIPS_FILE)

        with driver.session() as session:

            session.run("""
                CREATE CONSTRAINT entity_name_unique IF NOT EXISTS
                FOR (e:Entity)
                REQUIRE e.name IS UNIQUE
            """)

            for row in entities:
                session.run("""
                    MERGE (e:Entity {name: $name})
                    SET e.type = $type
                """,
                name=row["Entity"],
                type=row["Type"])

            for row in relationships:
                session.run("""
                    MERGE (s:Entity {name: $source})
                    MERGE (t:Entity {name: $target})
                    MERGE (s)-[r:RELATED_TO {type: $relation}]->(t)
                """,
                source=row["Source"],
                target=row["Target"],
                relation=row["Relationship"])

            result = session.run("""
                MATCH (n:Entity)
                RETURN count(n) AS total
            """)

            nodes = result.single()["total"]

            result = session.run("""
                MATCH ()-[r:RELATED_TO]->()
                RETURN count(r) AS total
            """)

            edges = result.single()["total"]

        print("\n===== INTEGRATION SUCCESSFUL =====")
        print("Entities created:", nodes)
        print("Relationships created:", edges)
        print("Knowledge Graph stored successfully!")

    except Exception as error:
        print("\nIntegration failed:", error)

    finally:
        if driver:
            driver.close()


if __name__ == "__main__":
    main()