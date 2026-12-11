class SparqlService:

    def __init__(self, client):
        self.client = client

    def select(self, datastore, query):

        return self.client.post(
            f"/datastores/{datastore}/sparql",
            data={"query": query},
            headers={
                "Accept":
                "application/sparql-results+json"
            }
        )

    def construct(self, datastore, query):

        return self.client.post(
            f"/datastores/{datastore}/sparql",
            data={"query": query},
            headers={
                "Accept": "text/turtle"
            }
        )

    def update(self, datastore, update):

        return self.client.post(
            f"/datastores/{datastore}/sparql",
            data=update,
            headers={
                "Content-Type": "application/sparql-update",
            },
        )
