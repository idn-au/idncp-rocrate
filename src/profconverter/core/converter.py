from pathlib import Path
import sys
import pandas as pd
from rdflib import Dataset, Graph, Literal, URIRef, XSD
from rdflib.namespace import RDF, SDO

if len(sys.argv) < 2:
    print("Usage: python converter.py <filename>")
    sys.exit(1)

if not Path(sys.argv[0]).exists():
    print(f"Can't find file you've specified: {sys.argv[0]}")

excel_file = Path(sys.argv[1])

df = pd.read_excel(excel_file, sheet_name="Resources", engine="openpyxl")
# tidy some values
df['Date Created Date'] = pd.to_datetime(df['Date Created'], errors='coerce').dt.date
df['Date Modified Date'] = pd.to_datetime(df['Date Modified'], errors='coerce').dt.date
df['Date Published Date'] = pd.to_datetime(df['Date Published'], errors='coerce').dt.date

d = Dataset()

last_id = None
for index, row in df.iterrows():
    if pd.isna(row.get("ID")):
        break;

    print(f"Processing row {index}")

    id = URIRef(row.get("ID").strip("/"))
    if not(id.startswith("http")):
        id = "http://example.com/dataset/" + id

    g = Graph(identifier=id)

    if id != last_id:
        g.add((id, RDF.type, SDO.Dataset))

        if pd.notna(row.get("Name")):
            g.add((id, SDO.name, Literal(row.get("Name"))))

        if pd.notna(row.get("Description")):
            g.add((id, SDO.description, Literal(row.get("Description"))))

        if pd.notna(row.get("Date Created")):
            g.add((id, SDO.dateCreated, Literal(row.get("Date Created Date"), datatype=XSD.date)))

        if pd.notna(row.get("Date Modified")):
            g.add((id, SDO.dateModified, Literal(row.get("Date Modified Date"), datatype=XSD.date)))

        if pd.notna(row.get("Date Published")):
            g.add((id, SDO.datePublished, Literal(row.get("Date Published Date"), datatype=XSD.date)))

    if pd.notna(row.get("Data Folder")):
        df = URIRef(id + "/" + row.get("Data Folder").strip("/") + "/")
        g.add((df, RDF.type, SDO.Dataset))
        g.add((id, SDO.hasPart, df))
        # g.add((df, SDO.isPartOf, id))

        if pd.notna(row.get("Data Folder Name")):
            g.add((df, SDO.name, Literal(row.get("Data Folder Name"))))

        if pd.notna(row.get("Data Folder Description")):
            g.add((df, SDO.description, Literal(row.get("Data Folder Description"))))

    d.add_graph(g)

    last_id = id

print(d.serialize(format="trig"))