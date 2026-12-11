def register(mcp, service):

    @mcp.tool()
    def list_prefixes(
        datastore: str,
    ):
        """
        List the prefix-name to IRI mappings registered on a datastore
        (including RDFox's built-in defaults like rdf:, rdfs:, owl:, xsd:),
        as tab-separated ?PrefixName/?PrefixIRI rows.
        """

        return service.list(
            datastore,
        )

    @mcp.tool()
    def set_prefix(
        datastore: str,
        prefix_name: str,
        prefix_iri: str,
    ):
        """
        Add or update a single prefix on a datastore. `prefix_name` must
        include the trailing colon (e.g. "ex:"), and `prefix_iri` is the
        full IRI it expands to (e.g. "http://example.com/"). Other prefixes
        are left untouched.
        """

        return service.set(
            datastore,
            prefix_name,
            prefix_iri,
        )

    @mcp.tool()
    def remove_prefix(
        datastore: str,
        prefix_name: str,
    ):
        """
        Remove a single prefix (e.g. "ex:") from a datastore. Other
        prefixes are left untouched; removing a prefix that is not
        registered is a no-op.
        """

        return service.remove(
            datastore,
            prefix_name,
        )

    @mcp.tool()
    def replace_prefixes(
        datastore: str,
        prefixes: str,
    ):
        """
        Replace ALL prefixes on a datastore with `prefixes`, given as
        Turtle "@prefix name: <iri> ." declarations (one or more, newline
        separated). This also removes RDFox's built-in defaults (rdf:,
        rdfs:, owl:, xsd:, etc.) unless they are included in `prefixes`.
        """

        return service.replace(
            datastore,
            prefixes,
        )
