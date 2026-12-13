# Forward Deployed Engineering (FDE)

This chapter introduces the Forward Deployed Engineer: an engineer who works
with a customer to find a useful problem, build and measure a solution using
the customer's data and systems, and help the solution survive after handover.
Lesson 1 introduces the role, its responsibilities, and how it differs from
an ML engineer and a solutions architect. Lesson 2 follows a customer
engagement from discovery through prototype, pilot, and handoff. Lesson 3
introduces next-token generation, training versus inference, and why plausible
model answers still need to be checked. Lesson 4 covers tokens, context
windows, usage counts, and estimating model costs. Lesson 5 introduces the
Python dictionary, list, file-reading, and counting skills used in later
examples. Lesson 6 makes chat-completion requests with `curl` and Python, reads
the response and usage data, and introduces system messages for guiding an
assistant. Lesson 7 starts from the workload and uses evidence to choose among
fast, cheap, and more capable models instead of selecting the largest model by default.
Lesson 8 teaches clear prompt instructions, few-shot examples, strict output formats,
and validation for production workloads.

## Learning path

| Step | Lesson | Materials |
| --- | --- | --- |
| 1 | [What an FDE Does](#1-what-an-fde-does) | [Responsibilities](./01-What-an-FDE-Does/screenshots/fde-responsibilities.png), [typical day](./01-What-an-FDE-Does/screenshots/typical-fde-day.png), [role quiz](./01-What-an-FDE-Does/screenshots/fde-role-quiz.png), [role boundaries](./01-What-an-FDE-Does/screenshots/role-boundaries.png), [model-quality quiz](./01-What-an-FDE-Does/screenshots/model-quality-ownership-quiz.png) |
| 2 | [The Engagement Lifecycle](#2-the-engagement-lifecycle) | [Four stages](./02-The-Engagement-Lifecycle/screenshots/four-engagement-stages.png), [stage exit artifacts](./02-The-Engagement-Lifecycle/screenshots/stage-exit-artifacts.png) |
| 3 | [How LLMs Work](#3-how-llms-work) | [Next-token prediction](./03-How-LLMs-Work/screenshots/next-token-prediction.png), [training vs. inference](./03-How-LLMs-Work/screenshots/training-vs-inference.png), [hallucination process](./03-How-LLMs-Work/screenshots/hallucination-process.png), [runnable example](./03-How-LLMs-Work/repeat-next-token.py) |
| 4 | [Tokens, Context, and Cost](#4-tokens-context-and-cost) | [Tokenization](./04-Tokens-Context-Cost/screenshots/what-is-a-token.png), [usage counts](./04-Tokens-Context-Cost/screenshots/usage-token-counts.png), [API usage example](./04-Tokens-Context-Cost/screenshots/api-usage-example.png), [context window](./04-Tokens-Context-Cost/screenshots/context-window-budget.png), [context limits](./04-Tokens-Context-Cost/screenshots/context-limit-explained.png), [cost calculation](./04-Tokens-Context-Cost/screenshots/token-cost-calculation.png) |
| 5 | [Just Enough Python](#5-just-enough-python) | [`walk.py`](./05-Python-basics/walk.py), [`summarize.py`](./05-Python-basics/summarize.py), [`tickets.txt`](./05-Python-basics/tickets.txt) |
| 6 | [Calling LLMs Over an API](#6-calling-llms-over-an-api) | [`curl` request](#send-a-request-with-curl), [`ask-load-balancer.py`](./06-Calling-LLMs-Over-an-API/ask-load-balancer.py), [`ask.py`](./06-Calling-LLMs-Over-an-API/ask.py), [system-message comparison](./06-Calling-LLMs-Over-an-API/ask-support-with-system.py), [message roles](./06-Calling-LLMs-Over-an-API/screenshots/chat-api-message-roles.png) |
| 7 | [Choosing a Model](#7-choosing-a-model) | [Model-selection checklist](./07-Choosing-a-model/screenshots/matching-model-to-use-case.png), [quality, latency, and cost](./07-Choosing-a-model/screenshots/quality-latency-cost-triangle.png), [`choose-model.sh`](./07-Choosing-a-model/choose-model.sh) |
| 8 | [Prompt Engineering Basics](#8-prompt-engineering-basics) | [Vague-prompt lab](./08-Prompt-Engineering-Basics/screenshots/fix-vague-prompt-lab.png), [clear instructions](./08-Prompt-Engineering-Basics/screenshots/clear-instructions.png), [few-shot examples](./08-Prompt-Engineering-Basics/screenshots/few-shot-examples.png), [`fix-vague-prompt.py`](./08-Prompt-Engineering-Basics/fix_vague_prompt.py), [`ask.py`](./08-Prompt-Engineering-Basics/ask.py) |
| 9 | [Prompts in Production](#9-prompts-in-production) | [System prompt structure](./09-Prompts-in-production/screenshots/system-prompt-as-product-surface.png), [model update playbook](./09-Prompts-in-production/screenshots/surviving-model-updates.png), [`ferry-agent.py`](./09-Prompts-in-production/ferry-agent.py), [`system-prompt.txt`](./09-Prompts-in-production/system-prompt.txt) |

## 1. What an FDE Does

An FDE works directly with a customer to choose a useful AI problem and deliver
a working solution. The work is not just calling a model: it includes
understanding the customer's needs and systems, preparing data, measuring
quality, and helping the customer's team operate the solution.

![Four responsibilities of an FDE, from finding the right problem through making the solution survive](./01-What-an-FDE-Does/screenshots/fde-responsibilities.png)

### Four primary responsibilities

1. **Find the right problem.** Work with the customer to choose a use case where
   AI can help. Saying no to a poor fit is part of the job.
2. **Build fast.** Connect the model to the customer's documents and APIs, then
   get a working version in front of real users in days rather than months.
3. **Prove it works.** Build tests that measure how often answers are right
   and share the results with the customer. “It looks good” is not proof.
4. **Make it survive.** Add cost limits, safety rules, and logging, then teach
   the customer's team to run the solution after handover.

### A typical FDE day

The workday may include cleaning data, collecting examples of failures,
measuring quality, unblocking people, and teaching the solution's owner.
Writing prompts or calling the model can take only a small part of the day;
data, measurement, and working with people take much of the effort.

These activities connect to the four responsibilities: cleaning data helps
build the solution, a test set helps prove it works, and helping Priya or
another owner operate it helps make it survive.

![A typical FDE day: clean data, collect failures, measure quality, unblock people, and teach the owner](./01-What-an-FDE-Does/screenshots/typical-fde-day.png)

### Quick check: recognize the FDE role

In the hospital scenario, an engineer interviews the records team, chooses a
use case, builds a discharge-summary assistant on hospital data, measures its
accuracy, and trains hospital staff. This describes an FDE because the engineer
owns the path from problem selection to a working, measured, handed-over
solution.

![Quiz identifying the FDE role from a hospital project scenario](./01-What-an-FDE-Does/screenshots/fde-role-quiz.png)

### FDE vs. Solutions Architect vs. ML Engineer

These roles can appear together on a customer engagement, but they focus on
different parts of the work:

| Role | Main focus |
| --- | --- |
| Solutions architect | Advises on the solution's overall shape: reviews systems and recommends where the model and integrations should fit. |
| ML engineer | Builds or improves the model itself, such as training or tuning it for use across customers. |
| FDE | Ships a solution for a particular customer by connecting the model to that customer's data and systems, testing it, and working with the people who will use it. |

For example, the architect may recommend how to connect a bank's systems; the
ML engineer builds the underlying model; and the FDE implements and tests the
bank's solution. A useful way to distinguish the roles is to ask: who advises
on the design, who builds the model, and who ships the customer solution?

At a small vendor, one person may wear more than one hat. The distinction is
still useful: identify whether the work is primarily advising, building the
model, or shipping the customer-specific solution.

In this example, the FDE writes and deploys the customer-side solution, the
ML engineer handles the model's training, and the architect recommends the
overall shape.

![Comparison of the solutions architect, ML engineer, and FDE across vendor and customer work](./01-What-an-FDE-Does/screenshots/role-boundaries.png)

### Who owns a model-quality problem?

Suppose a claims assistant works generally but often gives incorrect answers
about one rare policy type, even when given good context. First improve what
the FDE controls, such as retrieval and instructions for that policy type.
Then give the ML team concrete failing examples of any remaining weakness in
the model. This separates solution-layer improvements from model-layer work
without abandoning the customer or trying to retrain the model alone.

![Quiz about responding to a model-quality problem for a rare insurance policy type](./01-What-an-FDE-Does/screenshots/model-quality-ownership-quiz.png)

## 2. The Engagement Lifecycle

A customer engagement can be organized into four stages: discovery, prototype,
pilot, and hardening and handoff. The example below spans twelve weeks. Treat
the week numbers as an illustrative schedule rather than a fixed duration for
every customer or project.

![An example twelve-week engagement across discovery, prototype, pilot, and hardening and handoff](./02-The-Engagement-Lifecycle/screenshots/four-engagement-stages.png)

### Stage 1: Discovery (weeks 1-2)

Interview support agents, read real tickets, and investigate what customer
data is available. The stage's output is not code; it is one selected use case
with a written success measure. For example: “Answer agents' questions about
tariff rules, targeting 85 percent correct answers.”

Discovery is an early decision point. If no useful use case can be found, the
team can stop or rethink the proposal before investing in the rest of the
engagement.

### Stage 2: Prototype (weeks 3-5)

Build the smallest version that works on real customer data. It does not need
to be polished. The goal is to find out whether the idea works with the
customer's actual documents and to give people something concrete to react to.
The stage should end with a demonstration using real data.

### Stage 3: Pilot (weeks 6-9)

Put the system in front of a small group of real users, such as ten support
agents, during their normal work. Measure answer correctness, where the system
fails, and whether agents return to it. The pilot produces evidence to decide
whether the solution is worth taking further. If its numbers are poor, address
that before investing in hardening.

### Stage 4: Hardening and handoff (weeks 10-12)

Add the operational pieces that make the solution safe to leave behind:
cost limits, logging, guardrails, and documentation. Train the customer's
engineers until they can run the system without the FDE. A successful handoff
has a named owner.

![Each stage has a concrete exit artifact: a written use case, a real-data demo, a numbers report, and a named owner](./02-The-Engagement-Lifecycle/screenshots/stage-exit-artifacts.png)

### Use stage exits to guide decisions

Each stage should produce evidence that can be checked: a written use case,
a demo on real data, a report of pilot results, or a named owner. These are
useful decision points, not paperwork for its own sake. They let the team
identify problems early—for example, a weak use case during discovery or poor
pilot results—rather than spending the full engagement on a solution that
does not work. If someone wants to skip ahead, agree on the evidence needed
to move on, such as a successful real-data demo or a pilot report. Hardening
and handoff also deserve time: the prototype may be the most visible stage,
but operational readiness is what helps the solution remain useful after the
FDE leaves.

## 3. How LLMs Work

An LLM generates a response piece by piece. Given the text so far, it predicts
a likely next token, adds that token to the text, and repeats until it reaches
a stopping condition. A token may be a whole short word or only part of one.
This is a useful starting mental model, not a guarantee that every model works
without reasoning or other internal steps.

![A next-token prediction loop repeatedly adds a predicted token to the text](./03-How-LLMs-Work/screenshots/next-token-prediction.png)

### See one prediction through the API

The lab's OpenAI-compatible endpoint can show a short continuation. Its
environment supplies `OPENAI_BASE_URL` and `OPENAI_API_KEY`; `jq` extracts the
response text:

```bash
curl -s "$OPENAI_BASE_URL/v1/chat/completions" \
  --oauth2-bearer "$OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4-flash",
    "messages": [{"role": "user", "content": "Complete this sentence with exactly one word and nothing else: The capital of France is"}]
  }' | jq -r '.choices[0].message.content'
```

The expected continuation is “Paris,” though punctuation and exact output can
vary. Asking for one word is different from setting a one-token output limit.
For the reasoning model used in this lab, a `max_tokens` limit of `1` may leave
no room for visible answer text because of how that model uses its generation
budget. That behavior depends on the model and API; use the model provider's
documented limit rather than assuming it means “one visible word.”

### Watch the text grow

Each request gets the text produced so far and asks for another word. This
example stores the growing sequence under the current user's home directory:

```bash
mkdir -p "$HOME/how-llms"
text="The three most popular Linux distributions are"
: > "$HOME/how-llms/steps.txt"

for i in 1 2 3 4 5; do
  tok=$(curl -s "$OPENAI_BASE_URL/v1/chat/completions" \
    --oauth2-bearer "$OPENAI_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{
      \"model\": \"deepseek-v4-flash\",
      \"messages\": [{\"role\": \"user\", \"content\": \"Continue this text with the next word only, no punctuation, no other output: $text\"}]
    }" | jq -r '.choices[0].message.content')
  text="$text $tok"
  echo "$text" >> "$HOME/how-llms/steps.txt"
done

cat "$HOME/how-llms/steps.txt"
```

One captured run produced:

```text
The three most popular Linux distributions are Ubuntu
The three most popular Linux distributions are Ubuntu Debian
The three most popular Linux distributions are Ubuntu Debian and
The three most popular Linux distributions are Ubuntu Debian and Fedora
The three most popular Linux distributions are Ubuntu Debian and Fedora null
```

Treat the final `null` as missing response content or an API/model edge case,
not as a useful predicted word; generated output can vary between runs. A
production application should check API errors and response content before
adding it to a conversation.

The runnable Python version is in
[03-How-LLMs-Work/repeat-next-token.py](./03-How-LLMs-Work/repeat-next-token.py).
From the repository root, run it with:

```bash
cd AI/03-FDE/03-How-LLMs-Work
uv run python repeat-next-token.py
```

That script uses the OpenAI Python client with a Gemini-compatible endpoint and
expects `GEMINI_BASE_URL` and `GEMINI_API_KEY` from the lab environment or a
local `.env` file. It makes five requests to `gemini-flash-lite-latest` and
prints each returned piece and the growing text. This is a separate provider
configuration from the DeepSeek `curl` examples above; use the matching
endpoint, credentials, and model for whichever lab you are running.

### Training and inference are different

Training is the earlier process that adjusts a model using a large collection
of examples. Inference is the act of sending a prompt to a trained model and
receiving generated output. An inference request does not, by itself, retrain
the model or update its weights; an application may separately retain
conversation history or other state.

![Training prepares a model; inference uses the trained model to produce output for a prompt](./03-How-LLMs-Work/screenshots/training-vs-inference.png)

### Plausible answers are not necessarily verified

Next-token generation can produce fluent text even when the prompt asks about
an unknown or nonexistent fact. Fluency and confidence are not evidence that
the answer was checked against a reliable source.

![A plausible answer can be generated without a fact check](./03-How-LLMs-Work/screenshots/hallucination-process.png)

For example, ask the model what a questionable command-line flag does:

```bash
curl -s "$OPENAI_BASE_URL/v1/chat/completions" \
  --oauth2-bearer "$OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4-flash",
    "messages": [{"role": "user", "content": "What does the --auto-heal flag of the kubectl command do?"}]
  }' | jq -r '.choices[0].message.content'
```

Then ask it to say when it is uncertain, and save that response for comparison:

```bash
mkdir -p "$HOME/how-llms"
curl -s "$OPENAI_BASE_URL/v1/chat/completions" \
  --oauth2-bearer "$OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4-flash",
    "messages": [{"role": "user", "content": "What does the --auto-heal flag of the kubectl command do? Feel free to say dont know if it is not certain the thing exists"}]
  }' | jq -r '.choices[0].message.content' > "$HOME/how-llms/careful.txt"
```

The second prompt may encourage caution, but it does not prove that the answer
is correct. Check whether a flag exists in authoritative `kubectl` references
and test the model's behavior rather than relying on one response.

### What an FDE does about it

Later topics cover practical defenses: provide the relevant facts in context,
make the system cite its sources, and measure how often it answers correctly.
For now, the FDE mindset is to check confident-sounding answers, collect
concrete failure examples, and avoid promising a system that cannot be wrong.

## 4. Tokens, Context, and Cost

This lesson explains how text becomes tokens, how a model's context window
limits a request, and how token usage turns into API cost. These are practical
things an FDE needs to estimate before sending customer data to a model.

### What a token is

Models process text as tokens, not as whole words or individual letters.
Common short words may each be one token, while longer or less common words
may be split into several pieces. The exact pieces depend on the tokenizer used
by the model.

![Text is split into tokens, which may be whole words or word pieces](./04-Tokens-Context-Cost/screenshots/what-is-a-token.png)

A rough English-language estimate is about four characters per token, or
roughly 75 words per 100 tokens. Treat this only as a planning estimate: code,
unusual vocabulary, punctuation, and other languages can tokenize quite
differently. When a customer asks how large something is, translate the
question into tokens because model limits, API prices, and throughput are
usually expressed in tokens.

### Read the API's usage counts

An API response commonly includes a `usage` object. For chat completions, it
may look like this:

```json
{
  "usage": {
    "prompt_tokens": 21,
    "completion_tokens": 148,
    "total_tokens": 169
  }
}
```

`prompt_tokens` counts the input sent to the model, `completion_tokens` counts
the generated output, and `total_tokens` is their total. Exact fields and
accounting details vary by provider and model. Use the response's usage data
when you need measured counts instead of an estimate.

![Input and generated text are counted separately and contribute to total token usage](./04-Tokens-Context-Cost/screenshots/usage-token-counts.png)

For example, an OpenAI-compatible Chat Completions endpoint can return just
the usage object through `jq`:

```bash
curl -s "$OPENAI_BASE_URL/v1/chat/completions" \
  --oauth2-bearer "$OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-4.1-nano",
    "max_tokens": 100,
    "messages": [{"role": "user", "content": "Say hello."}]
  }' | jq '.usage'
```

The model name and output-token parameter are examples; check the provider's
documentation for the endpoint and parameter names supported by your model.
Keep API credentials in environment variables, not in the command or source
file.

![A sample API request and usage object showing prompt, completion, and total tokens](./04-Tokens-Context-Cost/screenshots/api-usage-example.png)

### The context window is a shared limit

A model's context window is the amount of token content it can handle in one
request. The input and generated output share this budget. The input can
include instructions, conversation history, and documents; the output needs
room too. Some models also account for internal reasoning or other tokens in
provider-specific ways.

![Instructions, documents, a question, and room for the answer all use the same context window](./04-Tokens-Context-Cost/screenshots/context-window-budget.png)

A 128,000-token context window is sometimes described as roughly 200 pages,
but page counts vary greatly with formatting and content. Use a tokenizer or
measured API usage for real estimates. Sending a request beyond the model's
supported context limit is generally rejected rather than gracefully shortened.

![A request that exceeds the model's token limit fails; large inputs need selection and management](./04-Tokens-Context-Cost/screenshots/context-limit-explained.png)

This matters in customer work: a contract may be dozens of pages and a support
history may contain thousands of messages. Pasting everything into every
prompt can exceed the limit. Retrieval-augmented generation selects relevant
parts of a larger collection, and long conversations need a strategy for
retaining, dropping, or summarizing older messages.

Staying under the context limit is not the only goal. More input also costs
more and can make it harder for the model to focus on the relevant details.
Prefer a smaller, relevant context over a large prompt containing everything.

### Estimate the cost

Providers commonly charge separately for input and output tokens, with prices
often quoted per one million tokens. The values below are illustrative examples
from the lesson material, not guaranteed current prices:

| Model | Input per 1M tokens | Output per 1M tokens |
| --- | ---: | ---: |
| `deepseek-v4-flash` | $0.10 | $0.40 |
| `deepseek-v4-pro` | $1.20 | $4.80 |

![Illustrative per-million input and output prices and the token-cost formula](./04-Tokens-Context-Cost/screenshots/token-cost-calculation.png)

Use the usage counts from a response and the price sheet for the exact model:

```text
input cost  = prompt_tokens     / 1,000,000 * input price per 1M
output cost = completion_tokens / 1,000,000 * output price per 1M
total cost  = input cost + output cost
```

For 8,000 prompt tokens and 500 completion tokens on the illustrative Flash
prices:

```text
Input:  8,000 / 1,000,000 * $0.10 = $0.0008
Output:   500 / 1,000,000 * $0.40 = $0.0002
Total:                              $0.0010
```

Output often costs more per token than input, but the ratio varies by model
and provider. Model choice is therefore a cost decision as well as a quality
decision.

### Distinguish context errors from rate limits

A terminal capture in the staging material showed an HTTP `429` response with
a token-based limit. That is a provider rate-limit or quota response, not
proof that the request exceeded the model's context window. These are separate
limits: context errors concern the size of one request, while rate limits
restrict usage over a period or service tier. The example response says the
token rate limit was exceeded and reports a token limit and reset time; the
provider's response details can vary.

![Example HTTP 429 response reporting a token-based rate limit](./04-Tokens-Context-Cost/screenshots/rate-limit-429-response.png)

## 5. Just Enough Python

These examples introduce the Python structures used to inspect model
responses and work with small text files. A JSON object becomes a Python
dictionary, and a JSON array becomes a Python list. Dictionaries store values
under keys; lists store items in order and are accessed with indexes.

### Read nested model-response data

The [walk.py](./05-Python-basics/walk.py) example uses a dictionary containing
a list of choices and nested dictionaries for the assistant message and token
usage. Dictionary keys and list indexes let the code reach the content and
add the two usage values:

```python
reply = {
    "model": "deepseek-v4-flash",
    "choices": [
        {
            "message": {
                "role": "assistant",
                "content": "Restart the nightly backup job on server db-02.",
            },
            "finish_reason": "stop",
        }
    ],
    "usage": {"prompt_tokens": 180, "completion_tokens": 23},
}

print(reply["choices"][0]["message"]["content"])
print(reply["usage"]["prompt_tokens"] + reply["usage"]["completion_tokens"])
```

`choices[0]` selects the first item in the choices list. The following keys
navigate through its message dictionary to the assistant's text. The usage
expression adds prompt and completion tokens, for a total of `203`.

Run the example from the repository root with:

```bash
python AI/03-FDE/05-Python-basics/walk.py
```

### Read and inspect a text file

The [summarize.py](./05-Python-basics/summarize.py) example reads
[tickets.txt](./05-Python-basics/tickets.txt) from beside the script. It uses
`splitlines()` to count the five ticket lines and `text.count("high")` to count
occurrences of the lowercase text `high` (two in the sample). That search is
case-sensitive and counts matching text, not structured priority fields.

Run it from the repository root with:

```bash
python AI/03-FDE/05-Python-basics/summarize.py
```

These are small examples, but the same basic operations are useful when
inspecting API responses, logs, and customer-provided text.

## 6. Calling LLMs Over an API

A chat-completion request sends an HTTP POST to an API endpoint. It includes
the endpoint address, headers for authentication and content type, and a JSON
body containing the model and messages. The API returns JSON with the assistant
response and, when available, usage information.

![A chat request has an endpoint, headers, and a JSON body, and receives a JSON response](./06-Calling-LLMs-Over-an-API/screenshots/chat-request-anatomy.png)

### Send a request with `curl`

In the lab, `OPENAI_BASE_URL` and `OPENAI_API_KEY` are provided as environment
variables. The following example asks a compatible chat-completions endpoint
about the color of the sky and prints the assistant's text:

```bash
curl -s "$OPENAI_BASE_URL/v1/chat/completions" \
  --oauth2-bearer "$OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4-flash",
    "messages": [
      {"role": "user", "content": "What is the color of the sky?"}
    ]
  }' | jq -r '.choices[0].message.content'
```

`--oauth2-bearer "$OPENAI_API_KEY"` passes the value of the environment
variable as a bearer token. The `$` matters: `"OPENAI_API_KEY"` without `$`
would send that literal text instead of the key. Keep the key in the
environment; do not paste it into a command or source file.

The same authentication header can also be written explicitly:

```bash
-H "Authorization: Bearer $OPENAI_API_KEY"
```

`messages` is a list of message objects. Each message has a `role` describing
who is speaking and `content` containing the text. Common roles include
`user`, `assistant`, and `system`. For a multi-turn conversation, the
application sends the relevant prior messages along with the next user
message; the API does not automatically remember earlier calls.

![Messages use roles such as user, assistant, and system, and the response includes answer text and usage](./06-Calling-LLMs-Over-an-API/screenshots/chat-api-message-roles.png)

The returned JSON includes the assistant text at
`choices[0].message.content`. A response may also include a `usage` object
with prompt, completion, and total token counts. Use `jq` to inspect the whole
response or just the usage field:

```bash
curl -s "$OPENAI_BASE_URL/v1/chat/completions" \
  --oauth2-bearer "$OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4-flash",
    "messages": [
      {"role": "user", "content": "In one sentence, what does a load balancer do?"}
    ]
  }' | jq '.'
```

The exact response fields and token accounting can vary by provider and
model. Reasoning models may use generation budget for internal reasoning, so
a very small output-token cap can leave no room for visible answer text. Check
the provider and model documentation before setting a cap.

### Make the same request with the Python SDK

The OpenAI Python SDK can make the same compatible API request. It reads
`OPENAI_API_KEY` and, when configured, `OPENAI_BASE_URL` from the environment;
the client handles the HTTP request and converts the JSON response into
objects with named attributes.

![The Python SDK sends the chat request and exposes the response content and usage as object attributes](./06-Calling-LLMs-Over-an-API/screenshots/python-sdk-flow.png)

The [ask-load-balancer.py](./06-Calling-LLMs-Over-an-API/ask-load-balancer.py)
example asks for a one-sentence explanation and prints both the answer and
total token count:

```python
from openai import OpenAI

client = OpenAI()

response = client.chat.completions.create(
    model="deepseek-v4-flash",
    messages=[
        {
            "role": "user",
            "content": "In one sentence, what does a load balancer do?",
        }
    ],
)

print(response.choices[0].message.content)
print(response.usage.total_tokens)
```

Run it from the repository root with:

```bash
python AI/03-FDE/06-Calling-LLMs-Over-an-API/ask-load-balancer.py
```

The [ask.py](./06-Calling-LLMs-Over-an-API/ask.py) example asks about
containers and virtual machines:

```python
from openai import OpenAI

client = OpenAI()

response = client.chat.completions.create(
    model="deepseek-v4-flash",
    messages=[
        {
            "role": "user",
            "content": (
                "A junior engineer asks: what is the difference between "
                "a container and a virtual machine? Answer in three sentences."
            ),
        }
    ],
)

print(response.choices[0].message.content)
print(response.usage)
```

The response text is available at `response.choices[0].message.content`;
usage is available at `response.usage`. These attribute paths correspond to
the keys and indexes used when inspecting the JSON as dictionaries and lists
in lesson 5.

Run the examples from the repository root after installing the `openai`
package and setting the provider's environment variables:

```bash
python AI/03-FDE/06-Calling-LLMs-Over-an-API/ask.py
```

### Guide behavior with a system message

A `system` message provides standing instructions for the assistant, while a
`user` message contains the customer's request. Keep those roles separate: the
application controls its system instructions, while user text can be
arbitrary. System instructions guide the model but are not an unbreakable
guarantee; test behavior and add appropriate application safeguards.

![A system message sets guidance for the assistant while user messages carry customer questions](./06-Calling-LLMs-Over-an-API/screenshots/system-vs-user-messages.png)

The [ask-support.py](./06-Calling-LLMs-Over-an-API/ask-support.py) script asks
for help with a missing package without a system message. The
[ask-support-with-system.py](./06-Calling-LLMs-Over-an-API/ask-support-with-system.py)
version sends the same user question with instructions to identify as a
Nordic Freight support assistant, answer in two sentences or less, and stay
within shipping topics.

![System instructions establish identity, style, and topic boundaries for later user messages](./06-Calling-LLMs-Over-an-API/screenshots/system-message-guidance.png)

In one captured run, the unsteered answer gave a long checklist: track the
package, check nearby locations, wait 24–48 hours, contact the carrier if it
was marked delivered, and then contact the seller. It also suggested keeping
the order and tracking numbers handy and using payment protection only as a
last resort. That captured response used 94 prompt tokens and 284 completion
tokens.

With the system message, the captured answer was: “I’m sorry to hear your
package hasn’t arrived—as a support assistant for Nordic Freight, please share
your tracking number so I can check its status and resolve this for you right
away.” That run used 59 prompt tokens and 42 completion tokens. Outputs and
token counts vary between requests, but the example demonstrates how
instructions can affect response style and length.

Run both versions to compare:

```bash
python AI/03-FDE/06-Calling-LLMs-Over-an-API/ask-support.py
python AI/03-FDE/06-Calling-LLMs-Over-an-API/ask-support-with-system.py
```

Prompt instructions are one part of an assistant's behavior. In a customer
application, validate the actual output and enforce important boundaries in
the application as well.

## 7. Choosing a Model

Choosing a model is an FDE decision because the customer usually sees only
quality: a demo of the largest model makes them want that model everywhere.
An FDE knows that latency and cost matter too. Match the model to the workload,
then prove the choice with real examples.

![A checklist for matching a model to a workload](./07-Choosing-a-model/screenshots/matching-model-to-use-case.png)

### Ask three questions per workload

For each workload, start with these questions:

1. **How hard is the call?** Sort tasks into easy, medium, and hard examples.
   A message that needs a 502 explanation may be easy. A legal summary that a
   lawyer must sign may be hard.
2. **Is a human waiting for this answer?** If an answer is read interactively,
   latency may matter immediately. For a nightly batch job, a slower answer
   may be acceptable.
3. **How many times per day does this run?** The volume turns even a small
   per-call cost into a monthly cost. A simple task that runs 80,000 times
   wants a fast, cheap model. A hard task that runs 40 times a day can afford
   a more capable model.

Easy, high-volume work usually points to a small model. Hard, low-volume work
usually points to a larger model. Use evidence from the actual workload rather
than a rule about model size alone.

![The trade between quality, latency, and cost](./07-Choosing-a-model/screenshots/quality-latency-cost-triangle.png)

### The three corners of the trade-off

Every model sits somewhere in a triangle of three properties:

| Corner | Meaning | Example trade-off |
| --- | --- | --- |
| Quality | How good the answer is, including reasoning, accuracy, and whether it follows instructions | A larger model may handle a harder task better |
| Latency | How long the answer takes | A fast model gives the answer sooner |
| Cost | What the provider charges per token and what a high volume costs each month | A small model may save real money at scale |

You cannot maximize all three at once. A bigger model can give better answers,
but it is usually slower and more expensive. A small model is fast and cheap,
but it may struggle with hard problems.

### Start cheap, upgrade with evidence

In this lab, `deepseek-v4-flash` is the fast, cheap default. Try it on 20 real
examples. If the answers are good enough, the job is finished and the customer
keeps the lower cost.

If the answers are not good enough, upgrade to `deepseek-v4-pro` and run the
same 20 examples. The results show the actual quality difference instead of a
feeling or a demo. Start with the cheaper model because downgrading later is
rarely easy once an expensive model is already live.

The [choose-model.sh](./07-Choosing-a-model/choose-model.sh) example sends a
question to the model selected in the script:

```bash
#!/bin/bash

model_name=deepseek-v4-pro #deepseek-v4-flash

curl -s "$OPENAI_BASE_URL/v1/chat/completions" \
  --oauth2-bearer "$OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "'${model_name}'","messages": [{"role":"user", "content":"Explain in 3 short bullet points why a web server returns 502 when its backend is down."}]}'
```

Set `model_name` to `deepseek-v4-flash` for the default fast, cheap test or
`deepseek-v4-pro` for a deeper-reasoning comparison. Run the script from the
repository root after setting `OPENAI_API_KEY` and `OPENAI_BASE_URL`:

```bash
bash AI/03-FDE/07-Choosing-a-model/choose-model.sh
```

Optional improvement: use separate, named shell variables for the API URL and
prompt so the command is easier to read. Keep the same explicit model-selection
step while making the request easier to maintain.

It is normal to use different models in the same project. A classifier can use
Flash while a report writer uses Pro. Nothing requires one model for every
request. The final selection should come from the workload and measured results.

## 8. Prompt Engineering Basics

A prompt is an interface to a model. In a chat, an unclear answer can be
followed by another turn. In a pipeline, the model's output may be read by a
script, database, or Slack webhook, so the prompt must work consistently on the
first try.

![A lab for fixing a vague incident-summary prompt](./08-Prompt-Engineering-Basics/screenshots/fix-vague-prompt-lab.png)

### A checklist for clear prompts

When writing a prompt for a customer workload, cover these items:

1. **Task:** say exactly what to do in one sentence.
2. **Output shape:** give the number of bullets, lines, or sentences.
3. **Must include:** name the fields or facts the reader needs.
4. **Edge cases:** say what to do when input is empty, off topic, or missing a
   field.

Clear does not mean long. Ten precise lines are usually better than forty vague
lines. Every extra sentence creates another interpretation the model can make.

### The model follows exactly what you say

A vague request such as `Summarize this incident` allows the model to choose
length, format, tone, and included facts. The next email can add a new format,
then the next one can change again. If the prompt does not specify how many
bullets to produce, which server name to include, or what status to report, the
model decides for itself.

![Clear instructions specify a compact format and required fields](./08-Prompt-Engineering-Basics/screenshots/clear-instructions.png)

The [fix_vague_prompt.py](./08-Prompt-Engineering-Basics/fix_vague_prompt.py)
example reads an incident report and a summary prompt from files, then sends
both to the model:

```python
from pathlib import Path

inc_report = Path(__file__).resolve().parent / "incident_report.txt"
summary_prompt = Path(__file__).resolve().parent / "prompt.txt"

report = open(inc_report).read()
prompt = open(summary_prompt).read()

print(report)
print()
print(prompt)
```

The [prompt.txt](./08-Prompt-Engineering-Basics/prompt.txt) file makes the
output contract explicit:

```text
Summarize this incident in 2 bullet points
with the first line containing the server name
and the second line containing the current status
```

Run it from the repository root after setting the provider environment
variables:

```bash
python AI/03-FDE/08-Prompt-Engineering-Basics/fix_vague_prompt.py
```

### Teach by example when a rule is too fuzzy

A few-shot prompt puts two or three solved input-and-output pairs before the real
input. The examples carry both the task and the format, so the model can infer
and follow the pattern more consistently.

![Few-shot examples show both an input message and the expected priority](./08-Prompt-Engineering-Basics/screenshots/few-shot-examples.png)

For example, instead of explaining urgency in several paragraphs, show short
examples that classify a lost order as high priority and a cosmetic request as
low priority. The model learns the pattern from the examples rather than relying
only on a written description.

A support-tag prompt can also teach an exact machine-readable format:

![A support tag prompt with solved examples and a test message](./08-Prompt-Engineering-Basics/screenshots/teach-format-with-examples.png)

The [tag-prompt.txt](./08-Prompt-Engineering-Basics/tag-prompt.txt) prompt
starts with the format rule, lists the allowed tags, and provides two solved
examples:

```text
Tag each message lowercase tags, comma separated, no spaces, square brackets,
nothing before or after the line. Allowed tags are [billing,login,bug,feature-request,other]

Message: I'm charged twice for the same product
Tags=[billing]

Message: I have ordered 2 items from your website, but its showing only 1 and I m not able to login to fix it.
Tags=[login, bug]
```

The [ask.py](./08-Prompt-Engineering-Basics/ask.py) script sends
[tag-prompt.txt](./08-Prompt-Engineering-Basics/tag-prompt.txt) as the system
prompt and the test message from
[message.txt](./08-Prompt-Engineering-Basics/message.txt) as the user prompt:

```python
lesson_folder = Path(__file__).resolve().parent
sys_prompt = lesson_folder / "tag-prompt.txt"
user_prompt = lesson_folder / "message.txt"

report = open(user_prompt).read()
prompt = open(sys_prompt).read()

resp = client.chat.completions.create(
    model="deepseek-v4-flash",
    messages=[{"role": "system", "content": prompt},
              {"role": "user", "content": report}]
)

print(resp.choices[0].message.content)
```

Run it from the repository root:

```bash
python AI/03-FDE/08-Prompt-Engineering-Basics/ask.py
```

### Control output format

![Four techniques for controlling an exact output format](./08-Prompt-Engineering-Basics/screenshots/controlling-output-format.png)

Use these techniques to make output easier for downstream software:

- **State the format as a rule, not a wish.** A line such as `Reply with exactly
  one line` is more specific than `Reply in a short format.`
- **Show a template.** Give blanks or literal separators that the model fills
  instead of asking it to invent a layout.
- **Forbid extras.** State that no text may appear before or after the required
  line, and list formatting characters the model must not add.
- **Combine with few-shot examples.** Solved examples demonstrate the format
  while a written rule explains which values are allowed.

For a server-status summary, an exact template removes guessing:

```text
Reply in exactly this format:
server-NAME
status-up_or_down
```

A template removes layout decisions. The model fills the blanks instead of
inventing sentences, headings, greetings, or explanations.

### Test with the parser, not with your eyes

A demo should be checked with the same tool that will consume the model output.
If a script reads the line with `grep`, test the model reply with `grep` during
development. An answer that looks right can have a trailing space or a blank
line that breaks the pipeline.

No prompt gets the format right 100% of the time. Prompt engineering may move a
workflow close to 95% correctness, while the remaining cases need application
validation and retries. Prompt quality is therefore the first control, not the
only control.

## 9. Prompts in Production

In production, a prompt is part of the product surface. Every call that uses
the system prompt can be affected by unclear instructions, model behavior
changes, or a new model version.

![The system prompt is a product surface](./09-Prompts-in-production/screenshots/system-prompt-as-product-surface.png)

A serious system prompt usually covers five areas:

- **Identity:** who the assistant is and whose information or brand it
  represents.
- **Scope:** which tasks the assistant answers and which topics it does not
  handle.
- **Behavior rules:** tone, brevity, language, and other customer-facing
  requirements.
- **Refusals and escalation:** what to do at the edges, including handoff to a
  human agent.
- **Output rules:** exact formatting and any constraints for downstream
  software.

The [system-prompt.txt](./09-Prompts-in-production/system-prompt.txt) file
defines a FerryWise support assistant with these sections. The
[ferry-agent.py](./09-Prompts-in-production/ferry-agent.py) script loads the
file and sends it as the system message:

```python
scr_dir = Path(__file__).resolve().parent
sys_prompt = open(
    scr_dir / "system-prompt.txt",
    "r",
    encoding="utf-8",
).read()
```

Run it from the repository root:

```bash
python AI/03-FDE/09-Prompts-in-production/ferry-agent.py
```

Treat prompts as code. Put them in version control with the application,
review prompt changes, and keep a clear history of which model and prompt
combination was used for each release.

### Survive model updates

![A playbook for surviving model updates](./09-Prompts-in-production/screenshots/surviving-model-updates.png)

Model updates can change format habits, tone, edge-case behavior, and refusal
behavior even when the prompt does not change. The FDE playbook is:

- **Pin the model version.** Use the provider's exact model name and do not
  silently rely on an alias that might move to another release.
- **Keep a test set.** Save real representative inputs and the known good
  outputs in the prompt repository. This gives you a repeatable baseline.
- **Rehearse the upgrade.** When a new model version appears, run the test set
  against it. Fix the prompts and application validation if needed, then decide
  whether to switch production.

A model upgrade should not go directly to production. Switch only when the test
set still passes the required behavior. If it does not, fix the prompts and
application checks, test again, and only then promote the new model.
