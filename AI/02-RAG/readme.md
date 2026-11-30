# Retrieval-augmented generation (RAG)

Follow these sixteen lessons in order to build a simple RAG workflow, from the
problem it solves to a complete pipeline that retrieves evidence and
generates a grounded answer. Lesson folders keep the supporting code, data,
and screenshots together; this is the chapter's single README and learning
path.

## Learning path

| Step | Lesson | Materials |
| --- | --- | --- |
| 1 | [The Problem RAG Solves](#1-the-problem-rag-solves) | [`ask.py`](./01-the-problem-rag-solves/ask.py) |
| 2 | [Tools You Will Use](#2-tools-you-will-use) | [`call-embedding.py`](./02-tools-you-will-use/call-embedding.py) |
| 3 | [Grounding a Prompt](#3-grounding-a-prompt) | [Lesson folder](./03-grounding-a-prompt/) |
| 4 | [Embeddings](#4-embeddings) | [`embedding.json`](./04-embeddings/embedding.json) |
| 5 | [Measuring Similarity](#5-measuring-similarity) | [`score-pairs.py`](./05-measuring-similarity/score-pairs.py) |
| 6 | [Semantic Search](#6-semantic-search) | [`rank-support-messages.py`](./06-semantic-search/rank-support-messages.py) |
| 7 | [Chunking](#7-chunking) | [`create_chunk.py`](./07-chunking/create_chunk.py), [`data.txt`](./07-chunking/data.txt), [`chunks.json`](./07-chunking/chunks.json) |
| 8 | [Build Your Own Vector Store](#8-build-your-own-vector-store) | [`create_store.py`](./08-build-your-own-vector-store/create_store.py), [`query_store.py`](./08-build-your-own-vector-store/query_store.py), [query task](#query-the-store), [quick check](#quick-check-your-vector-store) |
| 9 | [Chroma: A Real Vector Database](#9-chroma-a-real-vector-database) | [`add_chunks_chroma.py`](./09-chroma-a-real-vector-database/add_chunks_chroma.py), [`query_your_collection.py`](./09-chroma-a-real-vector-database/query_your_collection.py) |
| 10 | [The Full RAG Pipeline](#10-the-full-rag-pipeline) | [`full-rag-pipeline.py`](<./10-The Full RAG pipeline/full-rag-pipeline.py>) |
| 11 | [RAG on Chroma](#11-rag-on-chroma) | [`index.py`](<./11-RAG on Chroma/index.py>), [`answer.py`](<./11-RAG on Chroma/answer.py>), [`itpolicy.txt`](<./11-RAG on Chroma/itpolicy.txt>) |
| 12 | [Evaluating RAG](#12-evaluating-rag) | [`evaluate-rag.py`](<./12-Evaluating RAG/evaluate-rag.py>), [`evaluate-scoring.py`](<./12-Evaluating RAG/evaluate-scoring.py>), [retrieval results](<./12-Evaluating RAG/rag-output.json>), [answer results](<./12-Evaluating RAG/answer-eval.json>) |
| 13 | [RAG with LangChain](#13-rag-with-langchain) | [`text_splitter.py`](<./13-RAG with LangChain/text_splitter.py>), [`lc-vector_store.py`](<./13-RAG with LangChain/lc-vector_store.py>), [`lc-rag.py`](<./13-RAG with LangChain/lc-rag.py>) |
| 14 | [Project Docs Q&A](#14-project-docs-qa) | [`index_docs.py`](<./14-Project-Docs-QA/docsbot/index_docs.py>), [`ask_docs.py`](<./14-Project-Docs-QA/docsbot/ask_docs.py>), [source documents](<./14-Project-Docs-QA/docs/>) |
| 15 | [Project Support Assistant](#15-project-support-assistant) | [`support-index.py`](./15-Project-Support-Assistant/support-index.py), [`support-assistant.py`](./15-Project-Support-Assistant/support-assistant.py), [knowledge base](./15-Project-Support-Assistant/kb/), [tickets](./15-Project-Support-Assistant/tickets/) |
| 16 | [Project Runbook Assistant](#16-project-runbook-assistant) | [`assistant.py`](./16-Project-Runbook-Assistant/runbook-assistant/assistant.py), [runbook](./16-Project-Runbook-Assistant/runbook.md) |

## Before you start

The examples use Python, the OpenAI Python SDK, `python-dotenv`, and Chroma.
From the repository root, install the packages and configure your API
credentials:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install openai python-dotenv chromadb
export OPENAI_API_KEY="your-api-key"
export OPENAI_BASE_URL="https://api.openai.com"
```

`OPENAI_BASE_URL` is optional when using OpenAI directly. For a compatible
provider, set it to that provider's API base URL. Keep credentials out of
source files and commits. Embedding and chat examples make live API requests
and may incur usage charges.

### Quick `uv` reference

The lessons below use different setup approaches. For hands-on `uv` practice,
use it inside an individual runnable project's folder; each project can have
its own `pyproject.toml`, `uv.lock`, and `.venv`. Do not initialize one project
at the chapter root unless you intend to manage the whole chapter as a single
project.

#### Create a project

For a new application, create a folder and initialize it:

```bash
mkdir my-project
cd my-project
uv init
```

`uv init` creates a basic application project. Add `--package` if you want an
installable Python package with a `src/` layout. For an existing folder where
you want to add `uv` without generating starter files, use `--bare`. This is
enough when migrating an existing project: it creates only `pyproject.toml`.
Use `--no-package` when initializing a simple application and you want to
explicitly avoid installable-package setup:

```bash
uv init --no-package
uv init --bare
```

To initialize the project with minimum-version metadata based on Python 3.12,
pass `-p 3.12`:

```bash
uv init --bare -p 3.12
```

If you are migrating a project with a `requirements.txt`, initialize its
folder with `uv init --bare`, then import and lock those dependencies:

```bash
uv add -r requirements.txt
```

#### Add dependencies and run code

Add packages with `uv add`; it records them in `pyproject.toml` and updates
`uv.lock`. Run scripts with `uv run`:

```bash
uv add langchain-openai python-dotenv
uv run assistant.py "Ask a question"
uv run python --version
```

Use `uv remove package-name` to remove a dependency. `uv add` updates the
lockfile as dependencies change; use `uv lock` after editing dependency
metadata by hand. Use `uv sync` to synchronize the project environment from
its manifest and lockfile. To see what is installed in that environment, the
`uv pip` compatibility commands can target its interpreter explicitly:

```bash
uv remove python-dotenv
uv lock
uv sync
uv pip list --python .venv/bin/python
uv pip freeze --python .venv/bin/python
```

#### Select and pin Python

`uv init -p 3.12` sets the initial minimum Python version; it is not the same
as pinning the interpreter used for local runs. To write or change the
project's `.python-version` pin, run:

```bash
uv python pin 3.12
```

The `.python-version` file selects the Python version for local commands; it
does not declare the full range of versions the project supports. Set that
range separately in `pyproject.toml`, for example:

```toml
requires-python = ">=3.12,<3.15"
```

You can test a different supported interpreter with `uv run --python 3.14`.
`uv` uses one `.venv` for the project, so switching between Python versions
may replace that environment; the lockfile remains available to recreate it.

#### Run a tool without adding it to the project

Use `uv tool run` (also available as `uvx`) for one-off developer tools. Ruff
checks the current directory by default; add `--fix` to apply safe fixes:

```bash
uv tool run ruff check .
uv tool run ruff check . --fix
```

## 1. The Problem RAG Solves

A language model can answer general questions, but it does not automatically
know the contents of your documents or the latest information in your systems.
RAG retrieves relevant text from a source collection and includes that text
when asking the model to answer.

[`ask.py`](./01-the-problem-rag-solves/ask.py) is a starting point: it sends a
question to a chat model. By itself, it does not retrieve evidence. The
following lessons add the pieces needed to provide that evidence.

## 2. Tools You Will Use

The examples use an OpenAI-compatible API for chat and embeddings. The
[`call-embedding.py`](./02-tools-you-will-use/call-embedding.py) example sends
one text to the embeddings endpoint and prints the vector's dimensions and
first few values. An embedding is a list of numbers; the next lessons explain
what it represents and how to use it.

Run examples from the repository root:

```bash
python AI/02-RAG/02-tools-you-will-use/call-embedding.py
```

## 3. Grounding a Prompt

Retrieval only helps if the answer is grounded in the retrieved text. A prompt
can make that requirement explicit:

> Answer the question using only the document below. If the answer is not in
> the document, say "The document does not contain this information."

Provide the relevant document text with the question. This makes it clear
which source the model should use and what to do when the source has no answer.

![Prompt grounding example](./03-grounding-a-prompt/screenshots/image.png)

## 4. Embeddings

An embedding model turns text into a vector. Texts with related meaning tend
to have vectors that are close under a similarity measure. Embeddings can be
created for individual texts or in batches; the saved
[`embedding.json`](./04-embeddings/embedding.json) is an example response.

## 5. Measuring Similarity

Cosine similarity compares two vectors by measuring the angle between them.
For non-zero vectors, values nearer to `1` indicate a more similar direction.
This implementation is used by
[`score-pairs.py`](./05-measuring-similarity/score-pairs.py):

```python
import math

def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    length_a = math.sqrt(sum(x * x for x in a))
    length_b = math.sqrt(sum(y * y for y in b))
    return dot / (length_a * length_b)
```

The script embeds two related statements and one unrelated statement, then
compares their scores. These visuals accompany the similarity lesson:

![Similarity visual](./05-measuring-similarity/screenshots/image-1.png)
![Similarity visual](./05-measuring-similarity/screenshots/image-2.png)

## 6. Semantic Search

Semantic search embeds a query and a set of candidate texts, scores each
candidate against the query, and sorts the results by score. Unlike keyword
search, it can find related wording even when the query and source use
different words.

[`rank-support-messages.py`](./06-semantic-search/rank-support-messages.py)
demonstrates ranking candidate support messages against a question. The
highest-scoring result is the best semantic match, not a guarantee that it
contains a complete or correct answer.

![Semantic search visual](./06-semantic-search/screenshots/image-3.png)
![Semantic search visual](./06-semantic-search/screenshots/image-4.png)

## 7. Chunking

Documents are split into smaller pieces called chunks before embedding. This
keeps retrieval focused: the model can receive the most relevant passages
rather than an entire long document.

The sample source is [`data.txt`](./07-chunking/data.txt). The script
[`create_chunk.py`](./07-chunking/create_chunk.py) splits it at paragraph
breaks and writes [`chunks.json`](./07-chunking/chunks.json). Run it from any
working directory:

```bash
python AI/02-RAG/07-chunking/create_chunk.py
```

The script uses the source and output files beside itself. For another
document, the basic paragraph split looks like this:

```python
text = open("runbook.txt").read()
chunks = [p.strip() for p in text.split("\n\n") if p.strip()]

for i, chunk in enumerate(chunks):
    print(f"--- chunk {i} ({len(chunk)} chars)")
    print(chunk)
```

After chunking, embed each chunk and keep its text with its vector. Reuse those
vectors for later searches instead of embedding the source documents every
time.

![Chunking visual](./07-chunking/screenshots/image-9.png)
![Chunking visual](./07-chunking/screenshots/image-10.png)
![Chunking visual](./07-chunking/screenshots/image-11.png)
![Chunking visual](./07-chunking/screenshots/image-12.png)

## 8. Build Your Own Vector Store

A vector store keeps each chunk alongside its embedding so that a query can
retrieve matching chunks later. The lesson's
[`create_store.py`](./08-build-your-own-vector-store/create_store.py) example
embeds sample documents and stores their text and vectors in SQLite.

The workflow is:

1. Split source documents into chunks.
2. Embed each chunk and store the text and vector together.
3. Embed an incoming question.
4. Compare the question vector with the stored vectors and retrieve the best
   matches.

The sample screenshots walk through building and querying the store:

![Vector store visual](./08-build-your-own-vector-store/screenshots/image-13.png)
![Vector store visual](./08-build-your-own-vector-store/screenshots/image-14.png)
![Vector store visual](./08-build-your-own-vector-store/screenshots/image-15.png)
![Vector store visual](./08-build-your-own-vector-store/screenshots/image-16.png)

### Query the store

After building the store, try the task shown below: embed a question, compare
it with the stored vectors, and return the two most relevant articles. The
task asks what to do when a user says, "I removed a file by mistake, can I get
it back?" Compare your approach with the
[`query_store.py`](./08-build-your-own-vector-store/query_store.py) example.

![Query the store hands-on task](./08-build-your-own-vector-store/screenshots/image-17.png)

### Quick check: your vector store

Finish with the [vector-store quick check](./08-build-your-own-vector-store/screenshots/image-18.png):
why must the query use the same embedding model as the documents in the store?
The numbers from different embedding models are not directly comparable.

![Vector store quick-check question](./08-build-your-own-vector-store/screenshots/image-18.png)

Here is the SQLite storage step with three scheduling notes:

```python
import json
import os
import sqlite3
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

docs = [
    "Deploys to production happen every Tuesday at 4pm.",
    "The staging environment resets nightly at midnight.",
    "On-call handover is Friday at 10am.",
]

response = client.embeddings.create(
    model="text-embedding-3-small",
    input=docs,
)

db = sqlite3.connect("demo.db")
db.execute("create table if not exists docs (text TEXT, embedding TEXT)")
for doc, data in zip(docs, response.data):
    db.execute(
        "insert into docs values (?, ?)",
        (doc, json.dumps(data.embedding)),
    )
db.commit()
print("stored", len(docs), "docs")
```

For a question such as "When does new code go live?", embed the question once,
load the stored vectors, and rank them:

```python
import json
import math
import os
import sqlite3
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    length_a = math.sqrt(sum(x * x for x in a))
    length_b = math.sqrt(sum(y * y for y in b))
    return dot / (length_a * length_b)

question = "When does new code go live?"
response = client.embeddings.create(
    model="text-embedding-3-small",
    input=question,
)
query_vec = response.data[0].embedding

db = sqlite3.connect("demo.db")
scored = []
for text, embedding_json in db.execute("select text, embedding from docs"):
    vec = json.loads(embedding_json)
    scored.append({"text": text, "score": round(cosine(query_vec, vec), 3)})

scored.sort(key=lambda item: item["score"], reverse=True)
for item in scored[:2]:
    print(item["score"], item["text"])
```

This is similar to the ranking loop in [semantic search](#6-semantic-search),
but candidate vectors are loaded from SQLite instead of recomputed. The
question and stored documents must use the same embedding model; vectors from
different models do not share a comparable coordinate space.

## 9. Chroma: A Real Vector Database

The SQLite vector store in the previous lesson made the search process
visible: load each vector, calculate its score, sort, then take the top
results. A vector database such as Chroma stores documents and embeddings in
a collection and provides nearest-neighbor search, so application code does
not need to implement that scan-and-sort loop itself.

![Why use a real vector database](./09-chroma-a-real-vector-database/screenshots/why-use-a-vector-database.png)

In Chroma, a **collection** groups documents and their vectors. The
`PersistentClient` keeps its database on disk, `get_or_create_collection()`
opens or creates a collection, `add()` stores text with its embedding, and
`query()` retrieves the nearest matches. This replaces the SQLite table and
the manual cosine-scoring and sorting loop from Step 8.

| What the SQLite example did | Chroma equivalent |
| --- | --- |
| Store text and its vector in a row | `collection.add(...)` |
| Load every row, score, sort, and take the top two | `collection.query(..., n_results=2)` |

The `add_chunks_chroma.py` script embeds the chunks created in
[Step 7](#7-chunking) and writes them to the `handbook` collection. Chroma
persists its local database in this lesson folder. The database files are
local generated data and are excluded from Git.

The essential collection operations look like this:

```python
collection = chroma.get_or_create_collection("handbook")
collection.add(
    ids=["chunk-0", "chunk-1"],
    documents=chunks,
    embeddings=vectors,
)
print("stored:", collection.count())
```

Each ID identifies one stored entry, and the `documents` and `embeddings`
items must line up in the same order. The runnable chunk loader uses
`upsert()` rather than `add()` so that running it again updates existing
chunk IDs instead of failing on duplicates. See
[`add_chunks_chroma.py`](./09-chroma-a-real-vector-database/add_chunks_chroma.py)
for the complete example that reads and embeds the Step 7 chunks.

From the repository root, build or update the collection, then query it:

```bash
python AI/02-RAG/09-chroma-a-real-vector-database/add_chunks_chroma.py
python AI/02-RAG/09-chroma-a-real-vector-database/query_your_collection.py
```

The query script embeds the question with the same model used for the stored
chunks and asks Chroma for the two closest results. Chroma returns documents
and **distances**, not cosine-similarity scores. Query results are grouped by
input query: `[0]` selects the results for the first question. With Chroma's
default squared Euclidean (`l2`) distance, **smaller means closer**. This is
why a result near zero can be a better match than one with a larger value. In
contrast, when you calculate cosine similarity directly, higher values (near
`1`) mean more similar. They are different metrics and their numbers should
not be compared as if they were the same scale.

![Adding chunks to Chroma](./09-chroma-a-real-vector-database/screenshots/add-chunks-to-chroma.png)

![Query results and reading Chroma distances](./09-chroma-a-real-vector-database/screenshots/query-chroma-results.png)

## 10. The Full RAG Pipeline

The earlier lessons built each RAG component separately. This final lesson
connects them into one small application. A complete pipeline has three
phases:

1. **Index** — split the source material into chunks, embed them, and keep each
   chunk with its vector. This is normally done once when documents are added
   or changed.
2. **Retrieve** — embed the incoming question and find the chunk with the
   highest cosine similarity. This runs for each question. The included
   in-memory example recreates its small index at startup; a production
   application would load a persisted index or vector database, as in Step 9.
3. **Generate** — give the question and retrieved chunk to the chat model
   with instructions to answer only from that evidence and to say when the
   evidence does not contain the answer.

![The three RAG phases together](<./10-The Full RAG pipeline/screenshots/three-phases-together.png>)

The retriever always returns its closest available chunk—even if that chunk
isn't actually relevant. The grounding instructions are therefore important:
they tell the model to refuse when the retrieved chunk does not answer the
question, rather than filling the gap with general knowledge.

![Why grounding rules matter in the pipeline](<./10-The Full RAG pipeline/screenshots/why-grounding-rules-matter.png>)

The runnable
[`full-rag-pipeline.py`](<./10-The Full RAG pipeline/full-rag-pipeline.py>)
shows the full sequence. It embeds a four-document engineering handbook,
retrieves the best match for each question with a cosine-similarity loop, and
sends the retrieved evidence and question to the model. The same selection
can be written compactly using `max()`:

```python
best_chunk = max(
    zip(chunks, vectors),
    key=lambda pair: cosine_similarity(query_vector, pair[1]),
)[0]
```

![Building your own end-to-end pipeline](<./10-The Full RAG pipeline/screenshots/build-your-own-pipeline.png>)
![Selecting the highest-scoring chunk](<./10-The Full RAG pipeline/screenshots/retrieval-selects-the-best-match.png>)

### Try the pipeline

From the repository root, run:

```bash
python "AI/02-RAG/10-The Full RAG pipeline/full-rag-pipeline.py"
```

The example asks two questions:

- **Answerable:** "Where do the release notes get published?"
- **Not answerable from the handbook:** "What is the wifi password in the
  office?"

The script saves the first retrieved chunk and both generated answers in the
lesson's ignored `outputs/` folder. Check that the first answer uses the
team-wiki evidence and the second says the document does not contain the
requested information.

![A wrong retrieved chunk should lead to an honest refusal](<./10-The Full RAG pipeline/screenshots/wrong-chunk-honest-refusal.png>)

## 11. RAG on Chroma

This lesson combines the complete pipeline with a persistent Chroma database.
The indexing step normally runs once: split the source text into chunks, embed
those chunks, and store their documents and vectors in a collection. The
answering step runs whenever a question is asked: embed the question, retrieve
nearby chunks, and include that evidence in a grounded chat prompt.

The runnable example uses [`itpolicy.txt`](<./11-RAG on Chroma/itpolicy.txt>)
as its source. [`index.py`](<./11-RAG on Chroma/index.py>) reads the document,
splits it at blank lines, embeds each paragraph, and saves the collection under
its lesson folder. [`answer.py`](<./11-RAG on Chroma/answer.py>) opens the
same collection, asks Chroma for the closest entries, joins them into an
instructional context, and sends the context plus question to the chat model.

From the repository root, index the document once:

```bash
python "AI/02-RAG/11-RAG on Chroma/index.py"
```

Then ask one or more questions. The collection remains on disk, so no indexing
is needed for each separate question:

```bash
python "AI/02-RAG/11-RAG on Chroma/answer.py" "When do backups run and how long are they kept?"
```

The source text for this example contains the database-backup information used
above: backups run nightly at 2am and are kept for 30 days.

The core indexing operations are:

```python
chunks = []
for paragraph in text.split("\n\n"):
    chunks.append(paragraph.strip())

response = client.embeddings.create(
    model="text-embedding-3-small",
    input=chunks,
)

chroma = chromadb.PersistentClient(path=lesson_dir/"ragchroma")
collection = chroma.get_or_create_collection("itpolicy")
collection.add(
    ids=[f"chunk-{i}" for i in range(len(chunks))],
    documents=chunks,
    embeddings=[item.embedding for item in response.data],
)
```

For answering, embed the question and request two relevant chunks:

```python
question = sys.argv[1]
question_embedding = client.embeddings.create(
    model="text-embedding-3-small",
    input=question,
).data[0].embedding

results = collection.query(
    query_embeddings=[question_embedding],
    n_results=2,
)
top_chunks = results["documents"][0]
```

Chroma changes where documents are stored and how they are retrieved, but it
does not change the grounding rule. The prompt tells the model to use only the
retrieved documents and to say when the documents do not contain the answer.
This matters because retrieval is not proof that the result is relevant: a
nearest-neighbor search always returns available entries. The two retrieved
chunks are joined together in `answer.py` because several answers may be
spread across more than one document.

![Chroma indexing result](<./11-RAG on Chroma/screenshots/chroma-index-result.png>)

Swapping the in-memory pipeline for Chroma changes only storage and retrieval:

- The index phase calls `collection.add(...)` or `collection.upsert(...)`
  instead of rebuilding a Python list.
- The retrieve phase calls `collection.query(...)` instead of scoring every
  vector with a cosine-similarity loop.
- The generate phase keeps the retrieved text and the explicit grounding
  instruction unchanged.

The same separation applies to top-k retrieval. `n_results=2` asks for two
chunks rather than one. A two-chunk answer can catch information spread across
multiple passages, but also introduces the risk of irrelevant context. For a
larger, noisier collection, tune the number of retrieved chunks rather than
removing the grounding instruction.

![Swapping the in-memory pipeline for Chroma](<./11-RAG on Chroma/screenshots/swapping-store-explanation.png>)

### Quick check

Run the answer script with a question that is present in the source document.
For example, the backup question should identify the nightly 2am schedule and
30-day retention period. Then try a question that is not in the document. The
model should refuse to invent an answer because the prompt says to answer only
from the retrieved documents.

![Quick check: RAG on Chroma](<./11-RAG on Chroma/screenshots/quick-check-rag-chroma.png>)

## 12. Evaluating RAG

A RAG system can fail in two different places: retrieval may return the wrong
chunk, or the answer model may use the retrieved text incorrectly. Evaluate
these separately so a low score points to the part that needs attention.

An evaluation set is a small list of questions with known expected outcomes.
Write questions the way a real user would ask them, not by copying the source
sentence. For a retrieval test, include the ID of the chunk that contains the
answer:

```python
eval_set = [
    {
        "question": "How often do we back up the database?",
        "right_chunk": "chunk-1",
        "must_contain": "2am",
    },
    {
        "question": "When does new code reach production?",
        "right_chunk": "chunk-0",
        "must_contain": "Tuesday",
    },
    {
        "question": "What is the first check when the site is down?",
        "right_chunk": "chunk-2",
        "must_contain": "load balancer",
    },
    {
        "question": "Who takes over on-call duty, and when?",
        "right_chunk": "chunk-3",
        "must_contain": "Friday",
    },
]
```

These first examples use an operations collection to illustrate the fields.
The runnable evaluation scripts use the `itpolicy` Chroma collection built in
[Step 11](#11-rag-on-chroma). Its chunk IDs follow the paragraph order in the
policy document. The test questions should be phrased independently from that
document so retrieval has to match meaning rather than identical wording.

### Measure retrieval hit rate

For each question, embed it, retrieve the top two chunks, and check whether
the expected chunk ID appears anywhere in those results. The **hit rate** is
the number of questions where it appeared divided by the total number of
questions. This checks membership in the top-k set; it does not require the
right chunk to be ranked first.

The essential check is whether the expected ID appears among the returned
IDs:

```python
hit = test["right_chunk"] in returned_ids
if hit:
    hits += 1

hit_rate = hits / len(eval_set)
```

The four-question operations example in the screenshot has a hit rate of
`4/4 = 1.0`. A question string can be shortened and padded for aligned console
columns; that formatting does not affect the score.

[`evaluate-rag.py`](<./12-Evaluating RAG/evaluate-rag.py>) runs five IT policy
questions, writes each question's expected and returned IDs plus its hit
result to [`rag-output.json`](<./12-Evaluating RAG/rag-output.json>), and
stores the overall `hit_rate`. For example, a hit rate of `1.0` means all
expected chunks appeared in the top two for this small test set. It does not
prove that every possible question will retrieve correctly.

Run it from the repository root:

```bash
python "AI/02-RAG/12-Evaluating RAG/evaluate-rag.py"
```

![Why evaluate a RAG pipeline](<./12-Evaluating RAG/screenshots/why-evaluate-rag.png>)

![An example top-k hit-rate result](<./12-Evaluating RAG/screenshots/retrieval-hit-rate-example.png>)

The evaluation examples use three useful fields:

- `question` is a realistic test query.
- `right_chunk` is the known chunk ID that contains the answer, for grading
  retrieval.
- `must_contain` is a short, hard-to-avoid fact in a correct answer, for a
  simple answer check.

For readable console output, a format field can keep the result columns
aligned:

```python
print(f"{test['question'][:45]:48} {'HIT' if hit else 'MISS'} {returned_ids}")
```

Here `[:45]` keeps at most the first 45 question characters, and `:48` pads
that text to a 48-character field. It does not slice from character 45 to 48.

The answer-scoring set also includes a question whose answer is absent from
the source. It has no expected answer chunk and expects the refusal wording.
This tests whether the full pipeline can decline to invent an answer, not only
whether it can answer supported questions. The retrieval-only script scores
the five answerable questions against known chunk IDs.

![Evaluation-set design and a no-answer test](<./12-Evaluating RAG/screenshots/eval-question-design.png>)

![The three evaluation fields](<./12-Evaluating RAG/screenshots/eval-set-fields.png>)

![Retrieval evaluation task](<./12-Evaluating RAG/screenshots/retrieval-evaluation-task.png>)

### Check generated answers

[`evaluate-scoring.py`](<./12-Evaluating RAG/evaluate-scoring.py>) runs each
test question through retrieval and the grounded answer prompt. It checks
whether the expected `must_contain` text appears in the answer, without
distinguishing uppercase from lowercase, then writes the answers, individual
pass/fail results, and overall `accuracy` to
[`answer-eval.json`](<./12-Evaluating RAG/answer-eval.json>).

```bash
python "AI/02-RAG/12-Evaluating RAG/evaluate-scoring.py"
```

![Answer evaluation result](<./12-Evaluating RAG/screenshots/answer-evaluation-example.png>)

In the no-answer test, the expected phrase is `"not contain"` because the
grounding prompt says, “The documents do not contain this information.” The
prompt and test expectation need to agree: a correct refusal can otherwise
be marked as a failure simply because the test is looking for different
words. In the example run, correcting that mismatch raised the observed
answer score from `0.8` to `1.0`.

These scores are simple proxies, not proof that an answer is fully correct.
A substring check can miss a valid paraphrase or pass an answer that includes
the expected phrase alongside a false claim. Review the retrieved context and
full answer when a test fails, and strengthen the checks for important use
cases. A low retrieval hit rate points toward the questions, chunking, or
embeddings; good retrieval with weak answers points toward the context,
grounding prompt, or answer model.

![Answer evaluation task](<./12-Evaluating RAG/screenshots/answer-evaluation-task.png>)

## 13. RAG with LangChain

The previous lessons built the RAG pieces by hand. LangChain provides
standard components that connect those same pieces: a text splitter, an
embedding object, a Chroma vector store, and a retriever. The library saves
boilerplate; understanding the components still helps when retrieval gives a
poor answer.

![What LangChain provides for a RAG pipeline](<./13-RAG with LangChain/screenshots/langchain-gives-you.png>)

| What the earlier lessons built | LangChain component |
| --- | --- |
| Split source text into manageable chunks | `RecursiveCharacterTextSplitter` |
| Call the embedding API for text and questions | `OpenAIEmbeddings` |
| Store and search vectors in Chroma | `Chroma` |
| Embed a question and return the top matching chunks | `as_retriever()` and `retriever.invoke()` |

Use the repository's existing `.venv`. Activate it from the repository root
and install the LangChain packages if needed:

```bash
source .venv/bin/activate
python -m pip install langchain langchain-openai langchain-chroma langchain-text-splitters python-dotenv
```

The examples load API settings from the repository's `.env` file. Keep the key
out of source files. Indexing and answering make live API requests and may
incur usage charges.

![Installing LangChain and starting the splitter exercise](<./13-RAG with LangChain/screenshots/install-langchain-and-split.png>)

### Split the deployment guide

The first splitter exercise uses `chunk_size=200` and `chunk_overlap=30`.
[`text_splitter.py`](<./13-RAG with LangChain/text_splitter.py>) applies the
same idea to [`handbook.txt`](<./13-RAG with LangChain/handbook.txt>) with a
300-character target and 50-character overlap, then prints the chunks as a
JSON array. Redirect that output to the chunk file used by the indexer:

```bash
python "AI/02-RAG/13-RAG with LangChain/text_splitter.py" > "AI/02-RAG/13-RAG with LangChain/lc-chunks.json"
```

The splitter tries natural text boundaries, so chunk sizes are targets and
the actual overlap depends on where those boundaries fall. The task is to split
the deployment guide even though it has no blank lines; the resulting chunks
keep the source order.

![Example chunks from the splitter](<./13-RAG with LangChain/screenshots/splitter-output.png>)

![Task: split the deployment guide with LangChain](<./13-RAG with LangChain/screenshots/split-runbook-task.png>)

### Index chunks and retrieve documents

[`lc-vector_store.py`](<./13-RAG with LangChain/lc-vector_store.py>) reads
`lc-chunks.json`, embeds the text with `text-embedding-3-small`, and saves it
in the lesson's persistent `lc-store/` directory. The store is local generated
data and is excluded from Git. Run indexing after creating the chunks:

```bash
python "AI/02-RAG/13-RAG with LangChain/lc-vector_store.py"
```

The index script is intended to run once for a fresh store. It uses
`Chroma.from_texts()` with generated IDs, so rerunning it against the same
store can add duplicate entries. If the source changes, use a fresh store or
intentionally replace the old generated database after backing it up.

The small retrieval exercise shown in the screenshot starts with four inline
operations notes. The runnable index script instead reads the deployment
guide chunks from `lc-chunks.json`. In either case, the retriever is created
with `k=2`; calling `retriever.invoke(question)` embeds the question, searches
Chroma, and returns `Document` objects. Read each result's text from
`doc.page_content`:

```python
retriever = store.as_retriever(search_kwargs={"k": 2})
results = retriever.invoke("How often do we back up the database?")

for doc in results:
    print(doc.page_content)
```

In that practice collection, the matching note says that database backups
run nightly at 2am and are kept for 30 days.

![LangChain Chroma retriever example](<./13-RAG with LangChain/screenshots/retriever-example.png>)

### Connect retrieval to a grounded answer

[`lc-rag.py`](<./13-RAG with LangChain/lc-rag.py>) opens the persisted store,
retrieves up to four chunks, joins their text into a context, fills a
`ChatPromptTemplate`, and sends the prompt to `ChatOpenAI`. Its instruction
limits the answer to the document and specifies a refusal when the evidence
does not contain the answer.

Run the end-to-end example from the repository root:

```bash
python "AI/02-RAG/13-RAG with LangChain/lc-rag.py"
```

The script asks two questions and writes their answers to the ignored
`lc-answers/rollout.txt` and `lc-answers/oncall.txt` files. The handbook
contains the rollout schedule: five percent of traffic, then half, then all,
with ten minutes of monitoring between waves. It does not say who is on call
this week, so the grounded answer should decline to guess.

![Example grounded answer and refusal in the inline-operations demo](<./13-RAG with LangChain/screenshots/langchain-rag-answer-results.png>)

![Task: build the full RAG chain](<./13-RAG with LangChain/screenshots/build-rag-chain-task.png>)

![Quick check for the LangChain retriever](<./13-RAG with LangChain/screenshots/retriever-quick-check.png>)

## 14. Project Docs Q&A

This project puts the RAG steps together for a small project-document
assistant. It reads Markdown files from `docs/`, splits them into overlapping
chunks, embeds the chunks, and stores them in a local Chroma database. A
question is embedded and matched to the most relevant chunks before the
answer model responds using only that retrieved context.

The lesson's four source files cover [deploys](<./14-Project-Docs-QA/docs/deploys.md>),
[backups](<./14-Project-Docs-QA/docs/backups.md>),
[access](<./14-Project-Docs-QA/docs/access.md>), and
[incidents](<./14-Project-Docs-QA/docs/incidents.md>). The main project files
are [`index_docs.py`](<./14-Project-Docs-QA/docsbot/index_docs.py>) for
building the index and [`ask_docs.py`](<./14-Project-Docs-QA/docsbot/ask_docs.py>)
for answering questions.

### Prepare and index the documents

The seed script creates the four example Markdown files. Run it from anywhere
using its path from the repository root:

```bash
bash "AI/02-RAG/14-Project-Docs-QA/init.sh"
```

It overwrites those example files if they already exist, so do not rerun it
after editing the documents unless you want to restore the starter content.

Index the documents:

```bash
python "AI/02-RAG/14-Project-Docs-QA/docsbot/index_docs.py"
```

The indexer reads the Markdown files in sorted order, uses
`RecursiveCharacterTextSplitter` with a 300-character chunk size and 50
characters of overlap, and stores the embeddings in
`docsbot/chroma/`. The Chroma directory is generated local data and is
excluded from Git. Re-indexing intentionally removes and rebuilds that
directory to avoid duplicate chunks.

### Ask questions

Pass one question as a quoted command-line argument:

```bash
python "AI/02-RAG/14-Project-Docs-QA/docsbot/ask_docs.py" "When does the web app deploy?"
```

The answer should report Monday and Thursday at 14:00 UTC. Other useful
questions include when backups run and how long they are kept, or what
production access requires. To check grounding, ask for information that is
not in the source files, such as the office Wi-Fi password; the prompt should
instruct the model to say the documents do not contain the answer.

`ask_docs.py` retrieves the top two chunks, joins their text, and supplies
that context and the question to a `ChatPromptTemplate`. The prompt restricts
the answer to the documents; retrieval alone does not guarantee that a
returned chunk is relevant.

## 15. Project Support Assistant

This project uses RAG to draft answers to customer-support tickets. It reads
Markdown articles from the `kb/` folder, splits them into overlapping chunks,
and stores their embeddings in a local Chroma database. It then reads each
ticket from `tickets/`, retrieves the two most relevant chunks, and asks a chat
model to answer using only that context. Generated replies are saved in
`replies/`.

The knowledge base covers [refunds](./15-Project-Support-Assistant/kb/article-1.md),
[account deletion](./15-Project-Support-Assistant/kb/article-2.md),
[subscription changes](./15-Project-Support-Assistant/kb/article-3.md), and
[data exports](./15-Project-Support-Assistant/kb/article-4.md). The three
sample tickets are [ticket 1](./15-Project-Support-Assistant/tickets/ticket-1.txt),
[ticket 2](./15-Project-Support-Assistant/tickets/ticket-2.txt), and
[ticket 3](./15-Project-Support-Assistant/tickets/ticket-3.txt).

### Prepare the support data

This project uses the LangChain packages from [Lesson 13](#13-rag-with-langchain).
If they are not installed yet, run:

```bash
python -m pip install langchain-openai langchain-chroma langchain-text-splitters python-dotenv
```

Seed the knowledge base and ticket files:

```bash
bash "AI/02-RAG/15-Project-Support-Assistant/init.sh"
```

The script overwrites the four sample articles and three sample tickets. Do
not rerun it after editing those files unless you want to restore the starter
content. Set `OPENAI_API_KEY` as described in [Before you start](#before-you-start)
or provide it in the repository's `.env` file.

### Build the knowledge index

Run the indexer from the repository root:

```bash
python "AI/02-RAG/15-Project-Support-Assistant/support-index.py"
```

The indexer reads the Markdown articles in sorted order, splits them into
300-character chunks with 50 characters of overlap, embeds them with
`text-embedding-3-small`, and saves them in the project's `chroma/` directory.
That directory contains generated local data. Re-running the indexer deletes
and rebuilds it, so run this step again after changing the knowledge-base
articles.

### Generate ticket replies

After building the index, run:

```bash
python "AI/02-RAG/15-Project-Support-Assistant/support-assistant.py"
```

The assistant retrieves up to two chunks for each ticket and uses
`gpt-4o-mini` with a prompt that says to answer from the retrieved documents
or report that the documents do not contain the answer. It prints each reply
and writes it to a matching file in `replies/`, such as
[`ticket-1.txt`](./15-Project-Support-Assistant/replies/ticket-1.txt). The
prompt helps keep replies grounded, but it does not guarantee that the
retrieved context is relevant or that every generated answer is correct.

## 16. Project Runbook Assistant

This project applies RAG to an operations runbook. It indexes the Markdown
runbook, retrieves the two most relevant chunks for a question, and asks
`gpt-4o-mini` to answer using only that context. The starter
[payments runbook](./16-Project-Runbook-Assistant/runbook.md) covers deploy
windows, worker restarts, queue scaling, certificate renewal, and log handling.

The project declares its dependencies in
[`pyproject.toml`](./16-Project-Runbook-Assistant/runbook-assistant/pyproject.toml).
From the repository root, sync the project environment with:

```bash
uv sync --project "AI/02-RAG/16-Project-Runbook-Assistant/runbook-assistant"
```

Set `OPENAI_API_KEY` as described in [Before you start](#before-you-start)
or provide it in the repository's `.env` file.

### Prepare the runbook

From the repository root, run:

```bash
bash "AI/02-RAG/16-Project-Runbook-Assistant/init.sh"
```

The script writes the starter content to `runbook.md` beside the
`runbook-assistant/` directory. It overwrites that file, so do not rerun it
after editing the runbook unless you want to restore the starter content.

### Build or rebuild the index

Run the assistant's indexing mode from the repository root:

```bash
uv run --project "AI/02-RAG/16-Project-Runbook-Assistant/runbook-assistant" assistant.py --index
```

The indexer reads Markdown files in sorted order, splits their contents into
300-character chunks with 50 characters of overlap, and embeds them with
`text-embedding-3-small`. It deletes and rebuilds the generated Chroma
database under `runbook-assistant/chroma/`. Rebuild after changing the
runbook. The database is local generated data and is excluded from Git.

### Ask a runbook question

After building the index, pass a question in quotes:

```bash
uv run --project "AI/02-RAG/16-Project-Runbook-Assistant/runbook-assistant" assistant.py "When does the payments service deploy?"
```

The retriever returns the top two chunks and the prompt asks the model to
answer from those documents or say that they do not contain the answer. The
reply is printed in the terminal. For example, ask about deployment timing,
the queue threshold, or what to do if certificate renewal fails. A grounded
prompt does not guarantee that retrieval found relevant instructions or that
the generated answer is correct. If a question includes a number above a
documented threshold, the prompt tells the model to apply the instructions
for that threshold; for example, a queue backlog of 12,000 exceeds the
runbook's 10,000-message threshold.