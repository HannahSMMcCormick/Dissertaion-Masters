from rdflib import Graph 


g = Graph()
g.parse('groceries.ttl',format="turtle")
query = """

PREFIX ex: <https://example.org/grocery/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?name ?brand ?price
WHERE {
    ?product ex:product_type "Baked Beans" ;
        rdfs:label ?name ;
        ex:hasBrand/rdfs:label ?brand ;
        ex:price ?price .
}
ORDER BY ?price
"""

for row in g.query(query):
    print(row.name, row.brand, row.price)