# Getting Started with RDFox MCP Server and Codex in VS Code

This guide walks you through setting up Codex in VS Code to work with the RDFox MCP Server. By the end, you will have a running RDFox instance, the MCP server configured with its dependencies and connection details, and Codex connected to RDFox through MCP.

This guide uses a sample family dataset. If you're already familiar with RDFox and using your own data, you don't need to follow Step 1 exactly, and you can ask questions relevant to your data instead.

---

## What can you do with the RDFox MCP Server?

The RDFox MCP Server allows you to interact with RDFox through Codex in VS Code using natural-language instructions. Once connected, you can ask Codex to retrieve information, query data, manage datastores, and work with rules in your RDFox instance.

The available capabilities include:

- **Datastore management:** List available datastores, create or delete datastores, and retrieve datastore information.
- **Data management:** Import data and delete data.
- **SPARQL queries:** Execute SELECT and CONSTRUCT queries, as well as SPARQL UPDATE operations.
- **Rule management:** Add, remove, replace, and clear rules, list rules, and check rule statistics.
- **Reasoning and explanations:** Ask for explanations of facts derived by rules.
- **Prefix management:** List, set, remove, and replace prefixes.

For example, once the server is configured, you could ask Codex:

- "List all available datastores in RDFox."
- "How many triples are in the family datastore?"
- "List the rules in the family datastore."
- "Explain why this fact is inferred in RDFox."

---

## Prerequisites

Before you begin, make sure you have the following:

- The RDFox MCP Server GitHub repository cloned locally.
- Codex extension installed in VS Code.
- Python 3.11 or later installed.
- `uv` installed.
- RDFox executable.
- RDFox license.

You can [download RDFox](https://www.oxfordsemantic.tech/download) and [request a license key](https://www.oxfordsemantic.tech/free-trial) if you don't have them yet. Place the license key in the same folder as the RDFox executable.

---

## Step 1. Start RDFox

Copy the full path to the RDFox executable.

From the directory where you cloned the RDFox MCP Server repository, there is a `start.rdfox` script that contains the commands to create a datastore named `family` and load the required data.

Open a terminal in the repository directory and run:

```bash
{RDFox executable path} sandbox . start
```

This will set up RDFox with a `family` datastore, import the required data, and start the endpoint needed to provide REST access to the RDFox server.

To learn more about getting started with RDFox, check out the video [How to run RDFox on Windows and Mac using VS Code](https://www.oxfordsemantic.tech/blog/how-to-run-rdfox-on-windows-and-mac-using-vs-code), or follow the [getting started guide](https://docs.oxfordsemantic.tech/getting-started.html) in the documentation.

---

## Step 2. Install project dependencies

Next, install the dependencies required by the RDFox MCP Server.

From the directory where you cloned the RDFox MCP Server repository, run:

```bash
uv sync
```

This creates the project's virtual environment and installs all required dependencies.

If the project's dependencies change after you pull new updates from the repository, run `uv sync` again to update the environment.

---

## Step 3. Configure the MCP server in Codex in VS Code

In VS Code:

1. Open **Codex Settings**.
2. Select **MCP servers**.
3. Click **+ Add server**.

<img src="images/mcp-codex-1.png" alt="Codex Settings with MCP servers selected and the Add server button outlined in red" width="800">

*Figure 1: Click Add server under MCP servers.*

---

## Step 4. Add the RDFox MCP Server configuration

Fill in the server form with the following values:

| Field | Value |
| --- | --- |
| Name | `RDFox` |
| Command to launch | `uv` |
| Arguments | `--directory`, `C:\\Users\\yourName\\Desktop\\RDFox-MCP-server`, `run`, `src\\rdfox_mcp_server\\server.py` |
<br>

<img src="images/mcp-codex-2.png" alt="RDFox MCP server configuration form in Codex with the name, command, and arguments outlined in red" width="800">

*Figure 2: Enter the RDFox server details.*

A few notes on these values:

- `RDFox` is the name of the MCP server.
- **Command to launch** specifies the executable used to start the MCP server. In this example, `uv` is used.
- **Arguments** contains two paths. Update the first path, after `--directory`, to the location of your cloned RDFox-MCP-server repository. Leave the second path, which points to `server.py`, unchanged.

> **Note:** The paths shown are examples. Use the path format for your operating system.

---

## Step 5. Refresh and verify

Click **Save**, then refresh the extension using the refresh icon next to **+ Add server**.

<img src="images/mcp-codex-3.png" alt="Codex MCP servers page with the refresh button outlined in red and the rdfox server listed and enabled" width="800">

*Figure 3: Click refresh, then verify that RDFox is listed and enabled.*

---

## Step 6. Configure RDFox connection details

The RDFox MCP Server needs the connection details for your RDFox instance.

From the RDFox MCP Server repository, make a copy of `.env_template` and name it `.env`.

Then in the `.env` file, configure:

```env
RDFOX_URL=http://localhost:12110
RDFOX_USERNAME=
RDFOX_PASSWORD=
```

If you have followed the steps in this guide, you can use these values as they are. If your RDFox setup is different, update them to match your RDFox connection details.

Leave `RDFOX_USERNAME` and `RDFOX_PASSWORD` empty if you have not set them in the RDFox server.

> **Important:** Do not commit the `.env` file or any credentials to the repository.

---

## Step 7. Test the MCP server

Once you have saved the MCP server configuration, you can test the connection by asking Codex a question that requires access to RDFox.

For example:

- "List the available datastores in RDFox."
- "How many triples are in the datastore?"

If the MCP server is configured correctly, Codex will use the RDFox MCP tools to retrieve the requested information from your RDFox instance.

Once that's working, try something a bit more interesting. The repository includes a sample rule in `rule.dlog`. Ask Codex to import it into the `family` datastore, then ask why one of the new facts was derived.


---

## Conclusion

Congratulations! If Codex successfully retrieves the requested information from RDFox, you have connected Codex in VS Code to the RDFox MCP Server.

You can now start exploring the integration's capabilities using natural-language instructions. Try querying your own data, managing datastores, inspecting rules, or asking Codex to explain facts derived by rules.