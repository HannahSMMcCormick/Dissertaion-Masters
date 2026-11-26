import json
from pathlib import Path
from urllib.parse import quote

from rdflib import Graph, Literal, Namespace
from rdflib.namespace import RDF, RDFS


#Create Graph
g = Graph()

#Declare namesoace and abbreviate it
EX = Namespace('https://example.org/grocery/')
g.bind('ex', EX)

#Load the ontology
project_dir = Path(__file__).resolve().parent.parent
g.parse(project_dir / 'ontology' / 'grocery.ttl', format='turtle')
category_resources = {
    str(label): category
    for category in g.subjects(RDF.type, EX.Category)
    for label in g.objects(category, RDFS.label)
}

#Load the data 
with (project_dir / 'Data' / 'products.json').open() as f:
    products = json.load(f)

#Saves all the brand names
brands = {
    name: EX[f"brand/{quote(name, safe='')}"]
    for name in dict.fromkeys(p['brand'] for p in products)
}
for name, brand in brands.items():
    g.add((brand, RDF.type, EX.Brand))
    g.add((brand, RDFS.label, Literal(name)))
    
    
    

#Create a uri for each products and assigns it triples
for p in products:
    product = EX[f"product/{p['id']}"]
    brand = brands[p['brand']]

    g.add((product, RDF.type, EX.Product))
    g.add((product, RDFS.label, Literal(p['name'])))
    g.add((product, EX.hasBrand, brand))
    g.add((product, EX.price, Literal(p['price'])))
    g.add((product, EX.product_type, Literal(p['product_type'])))
    g.add((product, EX.category, category_resources[p['category']]))


#Serialises the graph and saves it
output_path = Path(__file__).resolve().parent / 'groceries.ttl'
g.serialize(destination=output_path, format='turtle')

print(g.serialize(format='turtle'))


