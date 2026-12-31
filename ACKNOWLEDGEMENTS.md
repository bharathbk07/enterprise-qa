# Acknowledgements and credits

Enterprise QA is an independent open-source quality-engineering toolkit maintained by **Bharath Kumar M** ([bharathbk07](https://github.com/bharathbk07)). The project is grateful to the developers, maintainers and documentation authors whose tools make these workflows possible.

## Direct technical foundations

- **NaveenKumar Namachivayam and the QAInsights community** — [Feather Wand](https://github.com/QAInsights/jmeter-ai), [upstream MIT license](https://github.com/QAInsights/jmeter-ai/blob/main/LICENSE). Feather Wand is the upstream foundation of the separate [JMeter MCP](https://github.com/bharathbk07/jmeter-mcp) plugin used by Enterprise QA. The toolkit integrates with that existing plugin rather than redistributing it or replacing the upstream project.
- **Apache JMeter contributors and the Apache Software Foundation** — [Apache JMeter](https://jmeter.apache.org/), the native performance-testing engine. JMeter remains independently maintained under its own license.
- **Microsoft's Playwright team and contributors** — [Playwright](https://github.com/microsoft/playwright), its browser automation library, [test agents](https://playwright.dev/docs/test-agents) and [Playwright MCP](https://github.com/microsoft/playwright-mcp). The recorder uses the library; the protected initializer obtains upstream definitions from the installed package and preserves notices. MCP is optional.
- **Python, Node.js and TypeScript communities** — the [Python](https://www.python.org/), [Node.js](https://nodejs.org/) and [TypeScript](https://www.typescriptlang.org/) ecosystems power the local validation and capture utilities and their dependencies.
- **Model Context Protocol contributors** — [MCP specification and ecosystem](https://modelcontextprotocol.io/), the interoperability model used when connecting existing assistant clients to tool providers.

## Integration references

Thanks to the documentation and engineering teams at Splunk, Dynatrace, Tricentis NeoLoad, Atlassian, AppDynamics and Datadog. The [integration guides](integrations/SETUP.md) and [provider catalog](integrations/catalog.json) identify their official sources. These are documented integration targets, not bundled products, endorsements or claims of production qualification.

For further contributor attribution see the repository's [public contributor history](https://github.com/bharathbk07/enterprise-qa/graphs/contributors). For corrections or missing credits, see [CONTRIBUTING.md](CONTRIBUTING.md). This acknowledgement complements, not replaces, the [MIT license](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).
