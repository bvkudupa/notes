# Introduction to LangChain: Master the Basics

This chapter introduces LangChain through five hands-on lessons. The examples compare
the raw OpenAI SDK with LangChain abstractions, show provider switching, build reusable
prompts, parse AI responses into Python data, and compose complete chains.

## Learning path

1. [OpenAI SDK vs LangChain](./lesson-01-openai-vs-langchain/) - compare a direct API call
   with LangChain's `ChatOpenAI` interface.
2. [Multi-model support](./lesson-02-multi-model-support/) - initialize multiple providers
   through the same LangChain model abstraction.
3. [Prompt templates](./lesson-03-prompt-templates/) - reuse prompts by supplying dynamic
   template variables.
4. [Output parsers](./lesson-04-output-parsers/) - convert model text into lists and JSON
   dictionaries.
5. [Complete chains](./lesson-05-complete-chain/) - connect prompts, models, and parsers
   with LangChain's pipe operator.

## Screenshots

![Introduction to LangChain course overview](./lesson-01-openai-vs-langchain/screenshots/langchain-basics-course-overview.png)

![OpenAI SDK and LangChain code comparison](./lesson-01-openai-vs-langchain/screenshots/openai-vs-langchain-code-comparison.png)

## Setup

Run all commands from this chapter directory.

Install the Python packages used by the lessons:

```bash
python -m pip install python-dotenv langchain-core langchain-openai
```

Create a `.env` file in this chapter directory. Do not commit API keys:

```dotenv
OPENAI_API_KEY=your-openai-api-key
OPENAI_BASE_URL=your-openai-compatible-base-url

GEMINI_API_KEY=your-gemini-api-key
GEMINI_BASE_URL=your-gemini-compatible-base-url

OPENROUTER_API_KEY=your-openrouter-api-key
OPENROUTER_BASE_URL=your-openrouter-compatible-base-url
```

The scripts use `python-dotenv` to load these values. The exact model names and base URLs
depend on the provider and API gateway available to you.

## 1. OpenAI SDK vs LangChain

The [lesson script](./lesson-01-openai-vs-langchain/task_1_openai_vs_langchain.py)
compares two approaches.

The raw OpenAI approach creates an `OpenAI` client, sends a nested `chat.completions`
request, and reads the response from `choices[0].message.content`. LangChain wraps the
provider configuration and call in `ChatOpenAI` and `invoke()`.

```python
llm = ChatOpenAI(
    model="gpt-6-luna",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL"),
)

response = llm.invoke("Explain machine learning in one sentence")
print(response.content)
```

Run the lesson:

```bash
python lesson-01-openai-vs-langchain/task_1_openai_vs_langchain.py
```

A completed run writes `markers/task1_complete.txt` inside the lesson folder.

## 2. Multi-model support

The [lesson script](./lesson-02-multi-model-support/task_2_multi_model.py) initializes
three `ChatOpenAI` objects for OpenAI, Gemini, and OpenRouter. Although they target
different providers, each one uses LangChain's same `invoke(prompt)` interface.

This allows a prompt to be tested with several models while changing only the model
configuration:

```python
openai_llm = ChatOpenAI(
    model="gpt-6-luna",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL"),
)

response = openai_llm.invoke("Explain cloud computing in one sentence")
print(response.content)
```

Run the lesson:

```bash
python lesson-02-multi-model-support/task_2_multi_model.py
```

A completed run writes `markers/task2_complete.txt`.

## 3. Prompt templates

The [lesson script](./lesson-03-prompt-templates/task_3_prompt_templates.py) creates a
`PromptTemplate` with named variables. Calling `format()` replaces variables while
keeping the prompt structure reusable.

```python
template = PromptTemplate(
    input_variables=["topic", "style"],
    template="Explain {topic} in {style}",
)

test_prompt = template.format(
    topic="artificial intelligence",
    style="exactly 5 words",
)
```

The template can be sent to `ChatOpenAI` with `llm.invoke(test_prompt)`. The values change,
but the prompt structure remains consistent.

Run the lesson:

```bash
python lesson-03-prompt-templates/task_3_prompt_templates.py
```

A completed run writes `markers/task3_complete.txt`.

## 4. Output parsers

The [lesson script](./lesson-04-output-parsers/task_4_output_parser.py) shows two output
formats.

`CommaSeparatedListOutputParser` converts comma-separated model text into a Python list.
`JsonOutputParser` uses format instructions and converts valid JSON text into a Python
dictionary.

```python
list_chain = list_prompt | llm | list_parser
result = list_chain.invoke({"technology": "cloud computing"})
print(result)
print(type(result))
```

Chains are built from runnable components. The pipe operator sends each component's output
to the next component.

Run the lesson:

```bash
python lesson-04-output-parsers/task_4_output_parser.py
```

A completed run writes `markers/task4_complete.txt`.

## 5. Complete chain composition

The [lesson script](./lesson-05-complete-chain/task_5_complete_chain.py) combines prompts,
a model, and parsers into complete pipelines.

```python
analysis_chain = analysis_prompt | llm | str_parser
list_chain = list_prompt | llm | list_parser

analysis = analysis_chain.invoke({"technology": "artificial intelligence"})
use_cases = list_chain.invoke({"technology": "artificial intelligence"})
```

This final lesson demonstrates the reusable pipeline shape:

```text
PromptTemplate -> ChatOpenAI -> OutputParser
```

Use `StrOutputParser` when the result should remain text. Use
`CommaSeparatedListOutputParser` or `JsonOutputParser` when the application needs Python
data structures.

Run the lesson:

```bash
python lesson-05-complete-chain/task_5_complete_chain.py
```

A completed run writes `markers/task5_complete.txt`.

