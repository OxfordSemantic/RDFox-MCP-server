def register(mcp, service):

    @mcp.tool()
    def add_rule(
        datastore: str,
        rule: str,
    ):
        """
        Incrementally add one or more Datalog rules to a datastore, leaving
        existing rules and facts untouched. `rule` is the rule text (Datalog
        syntax, e.g. "[?x, :hasChild, ?y] :- [?y, :hasParent, ?x]."); multiple rules
        can be separated by newlines.
        """

        return service.add(
            datastore,
            rule,
        )

    @mcp.tool()
    def remove_rule(
        datastore: str,
        rule: str,
    ):
        """
        Incrementally remove one or more Datalog rules from a datastore.
        `rule` must contain the exact text of the rule(s) to remove, matching
        how they were added; rules not present in the datastore are ignored.
        Facts and other rules are left untouched.
        """

        return service.remove(
            datastore,
            rule,
        )

    @mcp.tool()
    def replace_rule(
        datastore: str,
        rule: str,
    ):
        """
        Replace ALL Datalog rules in a datastore with `rule` (one or more 
        Datalog rules), leaving facts and axioms untouched. Facts that were 
        only derived by the old rules simply stop being derived (they are 
        not made explicit).
        """

        return service.replace(
            datastore,
            rule,
        )

    @mcp.tool()
    def clear_rules(
        datastore: str,
    ):
        """
        Remove ALL Datalog rules from a datastore, leaving facts and axioms
        untouched. Facts that were only derived by the removed rules simply
        stop being derived (they are not made explicit).
        """

        return service.clear(
            datastore,
        )

    @mcp.tool()
    def list_rules(
        datastore: str,
    ):
        """
        List all Datalog rules currently active in a datastore, along with
        rule statistics, as returned by RDFox's "info rulestats print-rules"
        shell command. Returns plain text, not structured data.
        """

        return service.list(
            datastore,
        )

    @mcp.tool()
    def rule_stats(
        datastore: str,
    ):
        """
        Show Datalog rule statistics for a datastore (number of rules per
        dependency component, split into recursive/nonrecursive), as
        returned by RDFox's "info rulestats" shell command, without the
        rule text itself. Returns plain text, not structured data.
        """

        return service.stats(
            datastore,
        )
