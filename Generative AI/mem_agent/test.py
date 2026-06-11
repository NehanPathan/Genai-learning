from neo4j import GraphDatabase

uri = "neo4j+ssc://6e6db856.databases.neo4j.io"  # 'ssc' = self-signed cert, skips strict verification
username = "neo4j"
password = "rm9taY12uuz_bLSYLA5xqdFdy2lZwsCTfR8dq8dBXBs"

driver = GraphDatabase.driver(uri, auth=(username, password))
with driver.session() as session:
    print(session.run("RETURN 1 AS test").single())
