def register(mcp, service):

    @mcp.tool()
    def explain_fact(
        datastore: str,
        fact: str,
        type: str = "shortest",
        max_distance_from_root: int | None = None,
        max_rule_instances_per_fact: int | None = None,
    ):
        """
        Explain why a fact holds (or doesn't) in a datastore, as RDFox's
        "explanation" endpoint returns it: JSON with a "facts" object keyed
        by index. Each entry has a "fact", a "type" ("explicit", "derived",
        or "false"), and for derived facts, "rule-instances" (the grounded
        rule(s) that derived it, each referencing its body facts by index
        into the same "facts" object) — following those references traces
        the full derivation back to explicit facts.

        `fact` must use RDFox's Datalog bracket-atom syntax, not Turtle:
        e.g. "<https://example.com/Father>[<https://example.com/peter>]" for
        a unary (class) atom, or
        "<https://example.com/hasParent>[<https://example.com/meg>, <https://example.com/peter>]"
        for a binary one.

        `type` selects how much of the derivation to explore:
        - "shortest" (default): one shortest way to derive the fact.
        - "to-explicit": every way to derive the fact down to explicit
          facts (explicit facts are not explained further).
        - "exhaustive": every way to derive the fact, including explaining
          explicit facts that are ALSO derivable by rules.

        `max_distance_from_root` and `max_rule_instances_per_fact` cap the
        size of the explanation (unlimited if omitted): the former limits
        how many rule-application steps are explored from the target fact,
        the latter caps how many alternative derivations are explored per
        fact. When either cuts the explanation short, the affected facts'
        "rule-instances-complete" is false and "proof-height" is
        "undefined".
        """

        return service.explain(
            datastore,
            fact,
            type,
            max_distance_from_root,
            max_rule_instances_per_fact,
        )
