class RuleService:

    def __init__(self, client):
            self.client = client

    def add(self, datastore, rule):

        return self.client.patch(
            f"/datastores/{datastore}/content",
            params={"operation": "add-content"},
            data=rule,
            headers={
                "Content-Type": "application/x.datalog"
            }
        )

    def remove(self, datastore, rule):

        return self.client.patch(
            f"/datastores/{datastore}/content",
            params={"operation": "delete-content"},
            data=rule,
        )

    def replace(self, datastore, rules):
        # PUT /content?rules is scoped to the rules part of the data store:
        # it is equivalent to DELETE ?rules followed by importing the given
        # content, so existing facts and axioms are left untouched.
        return self.client.put(
            f"/datastores/{datastore}/content",
            params={"rules": ""},
            data=rules,
            headers={
                "Content-Type": "application/x.datalog"
            }
        )

    def clear(self, datastore):
        # PUT /content?rules with no rules deletes all existing rules (same
        # DELETE-then-import semantics as replace), leaving facts and axioms
        # untouched. RDFox rejects a truly empty body ("A body is required
        # in this request"), so a whitespace-only body is sent instead.
        return self.client.put(
            f"/datastores/{datastore}/content",
            params={"rules": ""},
            data="\n",
            headers={
                "Content-Type": "application/x.datalog"
            }
        )

    def list(self, datastore):
        body = f"active {datastore}\ninfo rulestats print-rules"

        return self.client.post(
            "/commands",
            data=body,
            headers={
                "Content-Type": "text/plain",
            },
        )

    def stats(self, datastore):
        body = f"active {datastore}\ninfo rulestats"

        return self.client.post(
            "/commands",
            data=body,
            headers={
                "Content-Type": "text/plain",
            },
        )