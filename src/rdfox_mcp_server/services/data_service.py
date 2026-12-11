class DataService:

    def __init__(self, client):
        self.client = client

    def import_data(self, datastore, data, content_type=None, register_prefixes=True):
        headers = {"Content-Type": content_type} if content_type else {}
        operation = "add-content-update-prefixes" if register_prefixes else "add-content"

        return self.client.patch(
            f"/datastores/{datastore}/content",
            params={"operation": operation},
            data=data,
            headers=headers,
        )

    def delete_data(self, datastore, data, content_type=None):
        headers = {"Content-Type": content_type} if content_type else {}

        return self.client.patch(
            f"/datastores/{datastore}/content",
            params={"operation": "delete-content"},
            data=data,
            headers=headers,
        )
