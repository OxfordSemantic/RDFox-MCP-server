class PrefixService:

    def __init__(self, client):
        self.client = client

    def list(self, datastore):
        return self.client.get(f"/datastores/{datastore}/prefixes")

    def set(self, datastore, prefix_name, prefix_iri):
        return self.client.patch(
            f"/datastores/{datastore}/prefixes",
            params={
                "operation": "set",
                "prefix-name": prefix_name,
                "prefix-iri": prefix_iri,
            },
        )

    def remove(self, datastore, prefix_name):
        return self.client.patch(
            f"/datastores/{datastore}/prefixes",
            params={
                "operation": "unset",
                "prefix-name": prefix_name,
            },
        )

    def replace(self, datastore, prefixes):
        # PUT replaces the ENTIRE prefix set (including the RDFox-provided
        # defaults like rdf:/rdfs:/owl:/xsd:), so callers must include any
        # of those they still want to keep.
        return self.client.put(
            f"/datastores/{datastore}/prefixes",
            data=prefixes,
            headers={
                "Content-Type": "text/turtle",
            },
        )
