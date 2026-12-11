class AdminService:

    def __init__(self, client):
        self.client = client

    def list_datastores(self):
        return self.client.get("/datastores")

    def create_datastore(self, name):
        return self.client.post(f"/datastores/{name}")

    def delete_datastore(self, name: str):
        return self.client.delete(f"/datastores/{name}")

    def datastore_info(self, name: str):
        body = f"active {name}\ninfo"

        return self.client.post(
            "/commands",
            data=body,
            headers={
                "Content-Type": "text/plain",
            },
        )
