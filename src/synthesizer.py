"""
Day 042 - Autonomous Research Agent
src/synthesizer.py

Orchestrates the research agent flow, formats LLM queries with context, and generates markdown reports.
CLI entry point.
"""

import os
import sys
import asyncio
import argparse
from pathlib import Path
import openai
from dotenv import load_dotenv

from .searcher import get_search_results
from .scraper import scrape_urls_concurrently

load_dotenv()

def synthesize_research(prompt: str, sources: list) -> str:
    """Sends the user prompt and the scraped article text to OpenAI to generate grounded reports."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("Error: OPENAI_API_KEY not set.")
        sys.exit(1)
        
    client = openai.OpenAI(api_key=key)
    
    # Format sources into a readable block
    sources_block = ""
    for idx, src in enumerate(sources, 1):
        url = src["url"]
        text = src["text"]
        if not text:
            continue
            
        # Truncate each source text to fit context window
        text_truncated = text[:4000]
        sources_block += f"=== Source [{idx}]: {url} ===\n{text_truncated}\n\n"
        
    system_prompt = (
        "You are an expert research analyst. Answer the user's research request using ONLY the provided sources.\n"
        "Rules:\n"
        "1. Do not use your own pre-trained knowledge if it conflicts or is not mentioned in the sources (prevent hallucinations).\n"
        "2. Structure the report beautifully in Markdown (headers, bullet points, bold text).\n"
        "3. Ingest citations inline matching the source index, e.g. [1], [2].\n"
        "4. Include a '## References' section listing the source index and its URL.\n"
        "5. Output only the Markdown research report."
    )
    
    user_prompt = f"RESEARCH REQUEST: {prompt}\n\nSOURCES DATA:\n{sources_block}"
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.3,
            max_tokens=1500
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"❌ OpenAI synthesis failed: {e}")
        sys.exit(1)

async def async_main():
    parser = argparse.ArgumentParser(description="Autonomous AI Research Agent")
    parser.add_argument("prompt", help="The research question or topic to investigate.")
    parser.add_argument("--output", "-o", type=Path, default=Path("research_report.md"), help="Path to save the generated report.")
    
    args = parser.parse_args()
    
    print(f"🔍 Searching the web for: '{args.prompt}'...")
    urls = get_search_results(args.prompt)
    
    if not urls:
        print("❌ No search results found.")
        sys.exit(1)
        
    print(f"🕷️ Scraped top {len(urls)} URLs concurrently...")
    sources = await scrape_urls_concurrently(urls)
    
    # Filter out empty scrapes
    active_sources = [s for s in sources if s["text"]]
    if not active_sources:
        print("❌ Failed to extract readable content from any of the target URLs.")
        sys.exit(1)
        
    print(f"🧠 Synthesizing report using {len(active_sources)} sources...")
    report = synthesize_research(args.prompt, active_sources)
    
    args.output.write_text(report, encoding="utf-8")
    
    print("\n" + "="*50)
    print("🔬 GENERATED RESEARCH REPORT")
    print("="*50)
    print(report)
    print("="*50)
    print(f"\n🎉 Research complete! Saved report to: {args.output}")

def main():
    asyncio.run(async_main())

if __name__ == "__main__":
    main()
