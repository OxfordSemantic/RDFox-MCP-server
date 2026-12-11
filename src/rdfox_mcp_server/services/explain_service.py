class ExplainService:

    def __init__(self, client):
        self.client = client

    def explain(
        self,
        datastore,
        fact,
        type=None,
        max_distance_from_root=None,
        max_rule_instances_per_fact=None,
    ):
        params = {"fact": fact}

        if type:
            params["type"] = type
        if max_distance_from_root is not None:
            params["max-distance-from-root"] = max_distance_from_root
        if max_rule_instances_per_fact is not None:
            params["max-rule-instances-per-fact"] = max_rule_instances_per_fact

        return self.client.get(
            f"/datastores/{datastore}/explanation",
            params=params,
        )
