def register(mcp, service):

    @mcp.tool()
    def list_datastores():
        """
        List the datastores that exist on the connected RDFox server.
        """

        return service.list_datastores()

    @mcp.tool()
    def create_datastore(name: str):
        """
        Create a new, empty RDFox datastore with the given name and default
        settings. Fails if a datastore with that name already exists.
        """

        return service.create_datastore(name)

    @mcp.tool()
    def delete_datastore(name: str):
        """
        Permanently delete an RDFox datastore and all of its data (facts and
        rules). This cannot be undone.
        """
        return service.delete_datastore(name)

    @mcp.tool()
    def datastore_info(name: str):
        """
        Show detailed information about a datastore, as returned by RDFox's
        "info" shell command: store parameters, properties, prefixes, and
        fact/rule statistics. Returns plain text, not structured data.
        """
        return service.datastore_info(name)