def register(mcp, service):

    @mcp.tool()
    def sparql_select(
        datastore: str,
        query: str,
    ):
        """
        Run a SPARQL SELECT or ASK query against a datastore and return the
        variable bindings as SPARQL 1.1 Query Results JSON.
        """

        return service.select(
            datastore,
            query,
        )

    @mcp.tool()
    def sparql_construct(
        datastore: str,
        query: str,
    ):
        """
        Run a SPARQL CONSTRUCT query against a datastore and return the
        resulting RDF graph serialised as Turtle.
        """

        return service.construct(
            datastore,
            query,
        )

    @mcp.tool()
    def sparql_update(
        datastore: str,
        query: str,
    ):
        """
        Run a SPARQL 1.1 Update operation (e.g. INSERT DATA, DELETE DATA,
        DELETE/INSERT WHERE) against a datastore. `query` is the full update
        string, including any needed PREFIX declarations.
        """

        return service.update(
            datastore,
            query,
        )
