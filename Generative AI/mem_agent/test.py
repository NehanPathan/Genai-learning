from neo4j import GraphDatabase

uri = "Add_your_neo4j_URI"  # 'ssc' = self-signed cert, skips strict verification
username = "neo4j"
password = "Add_your_ne04j_password"

driver = GraphDatabase.driver(uri, auth=(username, password))
with driver.session() as session:
    print(session.run("RETURN 1 AS test").single())
