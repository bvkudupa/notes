# Introduction to LangChain: Master the Basics

This chapter introduces LangChain through six hands-on lessons. The examples compare
the raw OpenAI SDK with LangChain abstractions, show provider switching, build reusable
prompts, parse AI responses into Python data, compose complete chains, and compare prompt
engineering techniques.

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
6. [Prompt engineering](./lesson-06-Prompt-engineering/) - compare zero-shot, one-shot,
   few-shot, and chain-of-thought prompting.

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

## 6. Prompt engineering

The [lesson scripts](./lesson-06-Prompt-engineering/) demonstrate five prompt engineering
patterns and compare the prompting techniques on the same problem.

### Zero-shot prompting

The [zero-shot script](./lesson-06-Prompt-engineering/task_1_zero-shot.py) compares a
vague instruction with a specific instruction. A clear zero-shot prompt states the task,
constraints, context, and required details.

```python
specific_prompt = (
    "Write a 200-word data privacy policy for European customers covering GDPR "
    "requirements, data retention periods of 30 days, and user rights to deletion "
    "and portability"
)
```

Use zero-shot prompting when the model can complete the task without an example.

Run the task:

```bash
python lesson-06-Prompt-engineering/task_1_zero-shot.py
```

### One-shot prompting

The [one-shot script](./lesson-06-Prompt-engineering/task_2_one_shot.py) provides one
example policy and asks the model to follow its format.

```python
one_shot_template = PromptTemplate(
    template="""Here's an example of our policy format:

{example}

Now write a {policy_type} policy following this EXACT format with numbered sections:""",
    input_variables=["example", "policy_type"],
)
```

Use one-shot prompting when one example is enough to establish the desired style or
structure.

Run the task:

```bash
python lesson-06-Prompt-engineering/task_2_one_shot.py
```

### Few-shot prompting

The [few-shot script](./lesson-06-Prompt-engineering/task_3_few_shot.py) supplies several
input-output pairs through `FewShotPromptTemplate`. The examples establish the tone,
action, and level of detail for future customer-support responses.

```python
few_shot_prompt = FewShotPromptTemplate(
    examples=examples,
    example_prompt=example_prompt,
    prefix="You are a helpful customer support agent. Here are examples of how to respond:",
    suffix="Customer Issue: {input}\nSupport Response:",
    input_variables=["input"],
)
```

Use few-shot prompting when several examples are needed to communicate a repeated pattern
or consistent voice.

Run the task:

```bash
python lesson-06-Prompt-engineering/task_3_few_shot.py
```

### Chain-of-thought prompting

The [chain-of-thought script](./lesson-06-Prompt-engineering/task_4_chain_of_thoughts.py)
compares a direct policy request with a prompt that asks the model to work through explicit
steps.

```python
reasoning_steps = """Step 1: Review GDPR requirements related to data retention and storage limitation
Step 2: Identify compliance gaps in the current data retention policy
Step 3: Reference industry best practices for data retention and deletion
Step 4: Draft specific, GDPR-compliant policy changes
Step 5: Propose an implementation and enforcement timeline"""
```

Use chain-of-thought prompting for complex problems that benefit from staged reasoning,
analysis, and recommendations.

Run the task:

```bash
python lesson-06-Prompt-engineering/task_4_chain_of_thoughts.py
```

### Technique comparison

The [comparison script](./lesson-06-Prompt-engineering/task_5_comparison.py) applies all four
prompting techniques to the same employee remote-work policy request. It reports response
length and a basic structure check so the learner can compare results.

| Technique | When to use it |
| --- | --- |
| Zero-shot | Quick, general responses without examples |
| One-shot | One example is enough to establish format |
| Few-shot | Multiple examples establish style or repeated behavior |
| Chain-of-thought | Complex, multi-step problems need structured reasoning |

Run the comparison:

```bash
python lesson-06-Prompt-engineering/task_5_comparison.py
```

The lesson 06 runs write completion markers under
`lesson-06-Prompt-engineering/markers/`.

