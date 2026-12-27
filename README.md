# Autonomous Research Agent: Search, Scrape, Cite Sketch, Honest Limits

A small Python sketch that runs one DuckDuckGo query, scrapes the top five links concurrently with aiohttp and BeautifulSoup, sends the first 4,000 characters of each page to a language model at temperature 0.3, and saves a Markdown report with inline citations requested.

Write-up with honest limits: https://muhammadrauf.com/autonomous-research-agent-cited-research-report/

## Honest scope

- Credit: clean three module pipeline, empty scrapes filtered, all empty extraction stops honestly, missing model key and provider failure exit with an error.
- When search fails, batteries win. Any search exception returns three hardcoded solid-state battery references for every question, verified on an unrelated poetry question, and the saved report carries no marker that the topic was substituted. Negative result count returned two mock links, verified. The single test locks the fallback in.
- Five links, no research plan. No sub-questions, query rewriting, second search, relevance, recency or primary source judgement. Titles, snippets, dates and domains are discarded, duplicate addresses kept and a JavaScript pseudo link accepted as a source, verified. Result count fixed at five, no command line option.
- Scraping anything that answers. Spoofed old Chrome user agent, robots never consulted, no content type check, size cap or private address refusal. Private local address fetched, PDF bytes and sign-in cookie text accepted as sources, 200,000 character page read whole, all verified. Titles, authors, dates and table structure discarded.
- The first 4,000 characters decide. Each source is read from character zero, conclusions beyond the cut never reach the model, truncation undisclosed in the report. Source text is unfenced, page prompt injection reached the model prompt intact, verified.
- Citations nobody checks. Grounding is prompt wording only, invented citation 99 with an invented reference address accepted verbatim, empty reply saved with celebration, 1,500 token cap truncation unchecked, all verified. No report metadata, output folder not created, silent overwrite, missing key discovered after searching and scraping. README and licence were empty, MIT added.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Autonomous-Research-Agent.git
cd Autonomous-Research-Agent
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, then:
python -m src.synthesizer "What are the latest advancements in solid-state batteries?" --output research_report.md
```

## Testing

Checked 28 December 2026. All five Python files compile. Behaviour verified by direct execution with stubbed dependencies, covering search failure returning battery references for an unrelated question, duplicate and JavaScript pseudo link results, negative result count, 403 handled as empty, PDF bytes and sign-in cookie text accepted, private local address fetched, 200,000 character page read whole, source prompt injection, first 4,000 character truncation, invented citation accepted, empty reply, provider failure and missing key exits. Existing test suite not run, pytest and runtime libraries not installed. No live search, page fetch or model call made.

## Build order

1. Delete the mock fallback or label sample mode in the report, exit honestly when search fails.
2. Plan sub-questions, several queries, keep titles, snippets, dates and domains, deduplicate, recency and source filters.
3. Honest user agent, robots respect, content type and size caps, private address refusal, PDF parsing.
4. Evidence passages by relevance, author and date kept, source text fenced against injection.
5. Verify citation numbers and reference addresses, flag unsupported claims, check reply finish reason.
6. Report metadata, output folders created, no silent overwrite.
7. Test search failure, blocked pages, injection, invented citations and empty replies.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep source provenance, citation verification and honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
