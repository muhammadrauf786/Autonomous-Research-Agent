import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from searcher import get_search_results

def test_duckduckgo_fallback_search():
    # If the network fails or DDG blocks us, it should fallback to mock links
    # Let's ensure the function returns a list of URLs under all conditions.
    results = get_search_results("solid state batteries", max_results=2)
    
    assert len(results) == 2
    assert all(r.startswith("http") for r in results)
