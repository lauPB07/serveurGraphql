from flask import Flask
from flask_cors import CORS
from neo4j import GraphDatabase

app = Flask(__name__)
CORS(app)

# Configuration Neo4j
NEO4J_URI = "neo4j://localhost:7687"
NEO4J_USERNAME = "neo4j"
NEO4J_PASSWORD = "password"

driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USERNAME, NEO4J_PASSWORD))

@app.route('/test')
def hello():
    return "test api"

@app.route('/')
def test_neo4j():
    with driver.session() as session:
        result = session.run("RETURN 'Neo4j connection OK' AS message")
        message = result.single()["message"]
        return message

if __name__ == "__main__":
    app.run(debug=True)
