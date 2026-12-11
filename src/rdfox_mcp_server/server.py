from mcp.server.fastmcp import FastMCP

from rdfox_mcp_server.services.rdfox_http_client import RDFoxClient
from rdfox_mcp_server.services.sparql_service import SparqlService
from rdfox_mcp_server.services.admin_service import AdminService
from rdfox_mcp_server.services.rule_service import RuleService
from rdfox_mcp_server.services.data_service import DataService
from rdfox_mcp_server.services.prefix_service import PrefixService
from rdfox_mcp_server.services.explain_service import ExplainService

from rdfox_mcp_server.tools.sparql_tools import register as register_sparql_tools
from rdfox_mcp_server.tools.admin_tools import register as register_admin_tools
from rdfox_mcp_server.tools.rule_tools import register as register_rule_tools
from rdfox_mcp_server.tools.data_tools import register as register_data_tools
from rdfox_mcp_server.tools.prefix_tools import register as register_prefix_tools
from rdfox_mcp_server.tools.explain_tools import register as register_explain_tools

def create_server() -> FastMCP:
    """Create and configure the RDFox MCP server."""

    mcp = FastMCP(name="RDFox MCP server")

    # Shared RDFox client
    client = RDFoxClient()

    # Services
    query = SparqlService(client)
    admin = AdminService(client)
    rule = RuleService(client)
    data = DataService(client)
    prefix = PrefixService(client)
    explain = ExplainService(client)

    # Register all tools
    register_sparql_tools(mcp, query)
    register_admin_tools(mcp, admin)
    register_rule_tools(mcp, rule)
    register_data_tools(mcp, data)
    register_prefix_tools(mcp, prefix)
    register_explain_tools(mcp, explain)

    return mcp


def main():
    server = create_server()
    server.run()

if __name__ == "__main__":
    main()