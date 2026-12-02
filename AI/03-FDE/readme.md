# Forward Deployed Engineering (FDE)

This chapter introduces the Forward Deployed Engineer: an engineer who works
with a customer to find a useful problem, build and measure a solution using
the customer's data and systems, and help the solution survive after handover.
Lesson 1 introduces the role, its responsibilities, and how it differs from
an ML engineer and a solutions architect. Lesson 2 follows a customer
engagement from discovery through prototype, pilot, and handoff. Lesson 3
introduces next-token generation, training versus inference, and why plausible
model answers still need to be checked.

## Learning path

| Step | Lesson | Materials |
| --- | --- | --- |
| 1 | [What an FDE Does](#1-what-an-fde-does) | [Responsibilities](./01-What-an-FDE-Does/screenshots/fde-responsibilities.png), [typical day](./01-What-an-FDE-Does/screenshots/typical-fde-day.png), [role quiz](./01-What-an-FDE-Does/screenshots/fde-role-quiz.png), [role boundaries](./01-What-an-FDE-Does/screenshots/role-boundaries.png), [model-quality quiz](./01-What-an-FDE-Does/screenshots/model-quality-ownership-quiz.png) |
| 2 | [The Engagement Lifecycle](#2-the-engagement-lifecycle) | [Four stages](./02-The-Engagement-Lifecycle/screenshots/four-engagement-stages.png), [stage exit artifacts](./02-The-Engagement-Lifecycle/screenshots/stage-exit-artifacts.png) |
| 3 | [How LLMs Work](#3-how-llms-work) | [Next-token prediction](./03-How-LLMs-Work/screenshots/next-token-prediction.png), [training vs. inference](./03-How-LLMs-Work/screenshots/training-vs-inference.png), [hallucination process](./03-How-LLMs-Work/screenshots/hallucination-process.png), [runnable example](./03-How-LLMs-Work/repeat-next-token.py) |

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
