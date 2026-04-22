# Ask Quest — browser test

Single-file page that lets anyone talk to the
[`osunlp/Quest`](https://huggingface.co/spaces/osunlp/Quest) deep-research
agent. Uses [`@gradio/client`](https://www.gradio.app/guides/getting-started-with-the-js-client)
to call the public Hugging Face Space directly from the browser — no
backend, no API keys on your side.

## Run it (1 minute)

ES modules can't load from `file://`, so you need a tiny local web server.
Python 3 (bundled with macOS / Linux; on Windows grab it from python.org)
is enough:

```bash
cd space_client_test
python3 -m http.server 8080
```

Open <http://127.0.0.1:8080/test.html>, type a question, press
**Ask Quest-4B**. The answer streams in.

Stop the server with `Ctrl+C` when you're done.

> **First request may take 30–60 seconds** while the Space and its
> inference endpoint wake up. Subsequent requests are fast.

If something goes wrong, expand *Raw event log* at the bottom of the page
— each status frame and error lands there.

## Also: Python client

`test_space.py` does the same thing from Python, useful for sanity
checking the Space API:

```bash
pip install gradio_client
python test_space.py
```

Env var overrides:

```bash
QUESTION="Who won the last FIFA World Cup?" \
MAX_TURNS=20 \
MEMORY_STRATEGY=condenser \
TEMPERATURE=0.4 \
python test_space.py
```

Set `HF_TOKEN=hf_xxx` (token from <https://huggingface.co/settings/tokens>)
if you want the calls to count against your own HF account quota instead
of the Space's default.

## What's being called

```
Client.connect("osunlp/Quest")
  .submit("/run_ui", [question, max_turns, memory_strategy, temperature])
```

Streaming returns `(answer_markdown, trace_json)` tuples over time; the
page renders the latest `answer_markdown`.
