#!/usr/bin/env python3
"""
Task 2: Multi-Model Support - One Interface, Many Providers!
Test OpenAI, Google, and X.AI models using the same LangChain interface.

Learning Goal: Experience provider flexibility without code changes.
"""

import os
from langchain_openai import ChatOpenAI
from pathlib import Path
scr_dir = Path(__file__).resolve().parent

def main():
    print("🎯 Task 2: Multi-Model Support with LangChain")
    print("=" * 50)

    print("\n🌐 Initialize Multiple AI Providers")
    print("=" * 50)

    # TODO 1: Initialize OpenAI model
    print("Setting up OpenAI model...")
    openai_llm = ChatOpenAI(
        model="gpt-6-luna",                    # Replace ___ with: "gpt-6-luna"
        api_key=os.getenv("OPENAI_API_KEY"),      # Replace ___ with: "OPENAI_API_KEY"
        base_url=os.getenv("OPENAI_BASE_URL")      # Replace ___ with: "OPENAI_API_BASE"
    )

    # TODO 2: Initialize Google Gemini model
    print("Setting up Google Gemini...")
    google_llm = ChatOpenAI(
        model="gemini-3.1-flash-lite",                    # Replace ___ with: ""
        api_key=os.getenv("GEMINI_API_KEY"),      # Replace ___ with: "OPENAI_API_KEY"
        base_url=os.getenv("GEMINI_BASE_URL")      # Replace ___ with: "OPENAI_API_BASE"
    )

    # TODO 3: Initialize X.AI Grok model
    print("Setting up openrouter...")
    openrouter_llm = ChatOpenAI(
        model="openrouter/free",                    # Replace ___ with: "xai/grok-4.3"
        api_key=os.getenv("OPENROUTER_API_KEY"),      # Replace ___ with: "OPENAI_API_KEY"
        base_url=os.getenv("OPENROUTER_BASE_URL")      # Replace ___ with: "OPENAI_API_BASE"
    )

    # Compare all models with the same prompt
    print("\n✅ All models initialized! Now let's compare them...")
    print("\nModel Comparison - Same Prompt, Different Models")
    print("=" * 50)

    test_prompt = "Explain cloud computing in one sentence"
    print(f"📝 Prompt: '{test_prompt}'\n")

    # Test all models with the same prompt
    if openai_llm:
        response = openai_llm.invoke(test_prompt)
        print(f"OpenAI: {response.content[:100]}...")

    if google_llm:
        response = google_llm.invoke(test_prompt)
        print(f"Google: {response.content[:100]}...")

    if openrouter_llm:
        response = openrouter_llm.invoke(test_prompt)
        print(f"Openrouter: {response.content[:100]}...")

    print("\n💡 Same code, different providers - perfect for A/B testing!")

    # Create marker for completion
    os.makedirs(scr_dir / "markers", exist_ok=True)
    with open(scr_dir / "markers/task2_complete.txt", "w") as f:
        f.write("COMPLETED")

    print("\n✅ Task 2 completed! You can now switch models at will!")
    print("🎉 You tested 3 different AI providers with identical code!")

if __name__ == "__main__":
    main()