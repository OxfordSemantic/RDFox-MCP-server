def register(mcp, service):

    @mcp.tool()
    def import_data(
        datastore: str,
        data: str,
        content_type: str = "",
        register_prefixes: bool = True,
    ):
        """
        Incrementally add RDF data (e.g. Turtle, N-Triples, N-Quads, TriG) to
        a datastore, leaving existing facts and rules untouched.

        If content_type is left empty, RDFox will auto-detect the format from
        the data. Otherwise, pass a supported MIME type such as "text/turtle".

        If register_prefixes is true (the default), any "@prefix name: <iri>."
        declarations embedded in `data` are also registered on the datastore
        (RDFox's native add-content-update-prefixes operation), so they
        remain available for later queries. Prefixes already on the
        datastore that aren't redeclared in `data` are left untouched;
        reusing an existing prefix name with a different IRI overwrites it.
        """

        return service.import_data(
            datastore,
            data,
            content_type or None,
            register_prefixes,
        )

    @mcp.tool()
    def delete_data(
        datastore: str,
        data: str,
        content_type: str = "",
    ):
        """
        Incrementally delete RDF data (e.g. Turtle, N-Triples, N-Quads, TriG)
        from a datastore. Only facts matching `data` exactly are removed;
        other facts and all rules are left untouched.

        If content_type is left empty, RDFox will auto-detect the format from
        the data. Otherwise, pass a supported MIME type such as "text/turtle".
        """

        return service.delete_data(
            datastore,
            data,
            content_type or None,
        )
