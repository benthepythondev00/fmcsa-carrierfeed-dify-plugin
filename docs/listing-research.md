# Listing research: FMCSA CarrierFeed (Dify Plugin Marketplace)

Date: 2026-12-15
Store: Dify Plugin Marketplace (langgenius/dify-plugins, marketplace.dify.ai)

## Search terms
- fmcsa: rank before: not found of 0 (Dify advanced search, 20 results per page)
- usdot: rank before: not found of 0
- motor carrier: rank before: not found of 2
- trucking: rank before: not found of 40
- carrier: rank before: not found of 60
- business data: rank before: not found of 92

## Rivals
- [Apify](https://marketplace.dify.ai/plugin/apify/apify-integration): "Largest marketplace of tools for web scraping, automation, and data for AI."; free Dify plugin, Apify account from $19/mo (plus usage); 1,118 installs; leads with web-scraping Actors and a broad tool bundle.
- [Bright Data Web Scraper](https://marketplace.dify.ai/plugin/idanvilenski/brightdata): "A comprehensive web scraping and data extraction plugin powered by Bright Data with intelligent auto-detection."; free Dify plugin, Bright Data from $14/mo; 6,034 installs; leads with 20+ scraping platforms and anti-bot extraction.
- [Crustdata](https://marketplace.dify.ai/plugin/crustdata/crustdata): "People, company and job data, 800M+ profiles and 200M+ companies."; free Dify plugin, usage-based Crustdata credits; 119 installs; leads with B2B people/company data through a hosted MCP server.
- [AutoScrape Building Permits](https://marketplace.dify.ai/plugin/avabuildsdata/autoscrape-building-permits): "Official-source building permit evidence for contractor leads, roof-age research, solar AHJ, and property workflows."; free Dify plugin with a no-key public evaluation endpoint; 97 installs; leads with one official-source public-records lookup tool.
- [DataForB2B](https://marketplace.dify.ai/plugin/dataforb2b/dataforb2b): "Power your sales or recruiting AI agent with live B2B data."; free Dify plugin, API key required; 127 installs; leads with 70+ people/company filters and enrichment tools.

## Applied
- Title: FMCSA CarrierFeed
- Headline: Search newly authorized US DOT / FMCSA motor carriers by state, fleet tier, cargo, and authority date, with USDOT lookup and state coverage counts.
- Description: Five read-only tools over the fixed HTTPS MCP endpoint at fmcsa.listingrail.com/mcp. Public preview works with no API key; an optional API key unlocks unmasked contact fields and up to 100 rows per search.
- Why: The marketplace has no FMCSA, USDOT, or motor-carrier plugin (0 results for fmcsa and usdot). The closest listings sell scraping or private B2B databases. FMCSA CarrierFeed owns a specific official-source feed (US DOT Company Census az4n-8mr2) and a keyless preview, so a buyer can test real carrier rows before configuring any key.

## Feature baseline
- Multi-tool bundle: baseline (4 of 5 rivals: Apify, Bright Data, Crustdata, DataForB2B); ours: yes, 5 tools wired in `provider/fmcsa_carrierfeed.yaml`, tested by `tests/test_dify_plugin.py::test_provider_and_tool_yaml_wire_up_all_five_tools`.
- Secret API key credential: baseline (4 of 5 rivals; AutoScrape is keyless); ours: yes, optional `api_key` secret-input, tested by manifest/provider test.
- README setup, usage, credentials, connection requirements, source link: baseline (5 of 5 rivals); ours: yes, tested by `tests/test_dify_plugin.py::test_readme_and_privacy_cover_marketplace_requirements`.
- PRIVACY.md: baseline (5 of 5 rivals); ours: yes, `dify-plugin/PRIVACY.md` referenced from `manifest.yaml`, tested by manifest test.
- Official-source public records: differentiator (AutoScrape only for building permits); ours: yes, US DOT FMCSA Company Census, documented in `dify-plugin/README.md`.
- Keyless public preview: differentiator (AutoScrape only); ours: yes, live `tools/fmcsa_client.py` call against `https://fmcsa.listingrail.com/mcp` returned public-preview carrier rows.
- No scraping/browser runtime: differentiator (scraper plugins require actor or proxy accounts); ours: yes, standard-library HTTP client with pinned `dify_plugin==0.11.1` only, validated by Dify Marketplace toolkit.
- Fixed host and 30 second timeout: differentiator (most rivals wrap a vendor SDK); ours: yes, one endpoint constant and timeout in `tools/fmcsa_client.py`, tested by `tests/test_dify_plugin.py::test_client_parses_mcp_response_and_sends_optional_key`.

## AI search (GEO/AEO)
- Is there a Dify plugin for FMCSA motor carrier data? Answered by the manifest and README first paragraph: FMCSA CarrierFeed gives Dify agents live access to newly authorized US DOT / FMCSA motor carriers.
- How do I look up newly authorized US DOT carriers in Dify? Answered by the README Tools table (`search_new_authorities`, `lookup_usdot`) and Usage examples.
- Does the FMCSA CarrierFeed Dify plugin need an API key? Answered by README Credentials: no key is required for the public preview; an optional Starter or Pro API key unlocks unmasked contact fields and up to 100 rows.
- What data source does FMCSA CarrierFeed use? Answered by README and manifest: the public US DOT FMCSA Company Census dataset (az4n-8mr2).
- Which states does FMCSA CarrierFeed cover? Answered by README Tools (`list_states_coverage`) and live `get_feed_stats`: all 50 US states plus DC.

## Rank after live
(day 7 and day 30 reads are appended here by the engine)
