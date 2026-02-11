import asyncio
from typing import List, Dict, Any
from transformers import pipeline
import os

# Configuration for AI model
AI_MODEL = os.getenv('AI_MODEL', 'bigcode/starcoder')

async def analyze_code_snippet(snippet: str) -> Dict[str, Any]:
    """
    Analyze a given code snippet using a transformer-based model to enhance developer productivity.
    Args:
        snippet (str): The code snippet to be analyzed.
    Returns:
        Dict[str, Any]: Analysis results including possible optimizations.
    """
    code_analysis_pipeline = pipeline('text2text-generation', model=AI_MODEL)
    response = code_analysis_pipeline(snippet)
    return response

async def process_code_snippets(snippets: List[str]) -> List[Dict[str, Any]]:
    """
    Process a list of code snippets concurrently to analyze them.
    Args:
        snippets (List[str]): List of code snippets to analyze.
    Returns:
        List[Dict[str, Any]]: List of analysis results for each snippet.
    """
    tasks = [analyze_code_snippet(snippet) for snippet in snippets]
    results = await asyncio.gather(*tasks)
    return results

# Example usage
if __name__ == "__main__":
    code_snippets = [
        "def add(a, b): return a + b",
        "for i in range(10): print(i)"
    ]
    loop = asyncio.get_event_loop()
    analysis_results = loop.run_until_complete(process_code_snippets(code_snippets))
    for result in analysis_results:
        print(result)
