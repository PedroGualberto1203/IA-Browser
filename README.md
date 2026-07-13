# IA Browse

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-Ready-4285F4?style=for-the-badge&logo=google&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-Compatible-111827?style=for-the-badge&logo=openai&logoColor=white)
![Chromium](https://img.shields.io/badge/Chromium-Automation-4285F4?style=for-the-badge&logo=googlechrome&logoColor=white)
![uv](https://img.shields.io/badge/uv-Package_Manager-6C47FF?style=for-the-badge)
![Local First](https://img.shields.io/badge/Local--First-Agent-111827?style=for-the-badge)

</div>

IA Browse is a local Python project for running AI agents that can control a web browser. You describe a task in natural language, choose an LLM provider, and the agent opens pages, reads content, clicks elements, types into fields, fills forms, extracts information, and returns a final result.

The project is useful for testing browser automation flows, experimenting with AI-assisted web navigation, building local research agents, automating repetitive website tasks, and creating proof-of-concept assistants that interact with real pages.

## Features

- **Natural-language browser tasks**: describe what should happen and let the agent plan browser actions.
- **Real browser control**: navigate URLs, inspect page state, click buttons, type text, submit forms, use tabs, and read page content.
- **Multiple LLM providers**: supports Google Gemini, OpenAI-compatible models, Anthropic, Groq, Mistral, Ollama, and other providers available in the codebase.
- **Gemini-ready local script**: includes a local test runner configured through `.env` using `LLM_PROVIDER=google`.
- **Configurable browser mode**: run with a visible browser window for debugging or headless mode for automation.
- **Structured automation flow**: the agent captures the page state, sends context to the model, receives a structured action, executes it, and repeats until the task is complete.
- **Examples included**: search, form filling, extraction, downloads, multi-tab flows, custom tools, fallback models, and browser profile usage.
- **Local-first setup**: runs from your machine with local environment variables and local browser binaries.
- **Extensible tools**: custom Python actions can be added to let the agent call project-specific functions.
- **CLI and Python usage**: can be used directly from Python scripts or through the installed command-line tools.

## Tech Stack

- **Language**: Python 3.11+
- **Package manager**: `uv`
- **Browser automation**: Chromium/Chrome through CDP-based browser sessions
- **Configuration**: `.env` with `python-dotenv`
- **Data validation**: Pydantic
- **Async runtime**: `asyncio`, `anyio`, `aiohttp`, `httpx`
- **LLM integrations**: Google Gemini, OpenAI, Anthropic, Groq, Mistral, Ollama, Azure OpenAI, LiteLLM, and compatible providers
- **Testing and checks**: pytest, pyright, ruff, Python compilation checks

## Prerequisites

- macOS, Linux, or Windows
- Python 3.11 or newer
- `uv` installed
- A supported browser installed or a Chromium binary installed by the project
- At least one LLM API key

Recommended provider for the first local test:

- Google AI Studio / Gemini API key
- Model: `gemini-3-flash-preview`

## Quick Start

1. **Clone the repository**

```bash
git clone https://github.com/PedroGualberto1203/IA-Browser.git
cd IA-Browser
```

2. **Install Python dependencies**

```bash
uv sync --python 3.12 --extra core --no-dev
```

3. **Install a local browser runtime**

```bash
uv run browser-use install
```

4. **Create your environment file**

```bash
cp .env.example .env
```

5. **Configure Gemini**

Create a key at:

```text
https://aistudio.google.com/apikey
```

Then add these values to `.env`:

```env
LLM_PROVIDER=google
GOOGLE_API_KEY=your_google_ai_studio_key_here
GOOGLE_MODEL=gemini-3-flash-preview
GOOGLE_THINKING_LEVEL=high

BROWSER_USE_TEST_MAX_STEPS=8
BROWSER_USE_HEADLESS=false
```

6. **Run the local test agent**

```bash
uv run python examples/local_test_agent.py
```

By default, the local test script reads `BROWSER_USE_TEST_TASK` from `.env`. You can override the task directly from the terminal:

```bash
BROWSER_USE_TEST_TASK='Open https://example.com and tell me the page heading in one sentence.' uv run python examples/local_test_agent.py
```

## Example Tasks

### Summarize a Page

```bash
BROWSER_USE_TEST_TASK='Open https://en.wikipedia.org/wiki/Democratic_Republic_of_the_Congo and give me a short summary of the page.' uv run python examples/local_test_agent.py
```

### Fill a Demo Form

```bash
BROWSER_USE_TEST_TASK='Open https://www.selenium.dev/selenium/web/web-form.html, fill the text input with Pedro Test, check the checkbox, submit the form, and tell me the success message.' uv run python examples/local_test_agent.py
```

### Research a Topic

```bash
BROWSER_USE_TEST_TASK='Search the web for Python asyncio documentation and tell me the official page title and one useful detail.' uv run python examples/local_test_agent.py
```

### Compare Public Information

```bash
BROWSER_USE_TEST_TASK='Open the GitHub trending page for Python and list three repositories with a short description.' uv run python examples/local_test_agent.py
```

## Using OpenAI Instead of Gemini

If you want to use OpenAI-compatible models, update `.env`:

```env
LLM_PROVIDER=openai
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-5.5
OPENAI_REASONING_EFFORT=xhigh
```

Then run:

```bash
uv run python examples/local_test_agent.py
```

Important: ChatGPT Plus and API usage are separate products. A paid ChatGPT subscription does not automatically provide API quota. The API key must have billing or credits enabled in the provider platform.

## Python Usage

The project can also be used directly from Python code:

```python
import asyncio
import os

from browser_use import Agent, ChatGoogle


async def main():
    llm = ChatGoogle(
        model='gemini-3-flash-preview',
        api_key=os.environ['GOOGLE_API_KEY'],
        thinking_level='high',
    )

    agent = Agent(
        task='Open https://example.com and tell me the page heading.',
        llm=llm,
        use_vision=False,
    )

    history = await agent.run(max_steps=8)
    print(history.final_result())


if __name__ == '__main__':
    asyncio.run(main())
```

## Local Test Script

The repository includes a practical local runner:

```text
examples/local_test_agent.py
```

It supports these environment variables:

| Variable | Purpose |
| --- | --- |
| `LLM_PROVIDER` | Selects `google`, `openai`, or another configured provider path |
| `GOOGLE_API_KEY` / `GEMINI_API_KEY` | Gemini API key |
| `GOOGLE_MODEL` | Gemini model used by the agent |
| `GOOGLE_THINKING_LEVEL` | Gemini thinking level when supported by the selected model |
| `OPENAI_API_KEY` | OpenAI API key |
| `OPENAI_MODEL` | OpenAI model used by the agent |
| `OPENAI_REASONING_EFFORT` | Reasoning effort for supported OpenAI models |
| `BROWSER_USE_TEST_TASK` | Natural-language task executed by the local test agent |
| `BROWSER_USE_TEST_MAX_STEPS` | Maximum number of agent steps before stopping |
| `BROWSER_USE_HEADLESS` | `true` for headless mode, `false` to show the browser |
| `BROWSER_USE_BROWSER_PATH` | Optional explicit path to Chrome/Chromium |

## Project Structure

```text
.
|-- browser_use/
|   |-- agent/              # Agent loop, prompts, history, planning, judging
|   |-- browser/            # Browser sessions, profiles, CDP events, watchdogs
|   |-- dom/                # DOM extraction, page serialization, markdown extraction
|   |-- llm/                # LLM provider integrations
|   |-- tools/              # Built-in browser actions and custom tool registry
|   |-- mcp/                # MCP server/client integration
|   |-- skills/             # Skill installation and packaged browser skills
|   |-- telemetry/          # Optional usage telemetry plumbing
|   `-- tokens/             # Token/cost tracking helpers
|-- examples/
|   |-- getting_started/    # Basic examples for search, forms, extraction, tasks
|   |-- features/           # Advanced feature examples
|   |-- browser/            # Browser/session/profile examples
|   |-- models/             # Provider-specific model examples
|   `-- local_test_agent.py # Local runnable test script
|-- tests/                  # CI and integration tests
|-- skills/                 # Packaged agent skill documentation
|-- docker/                 # Docker support files
|-- pyproject.toml          # Python package metadata and tool configuration
`-- uv.lock                 # Locked dependency graph
```

## Agent Flow

1. The user provides a task in natural language.
2. The browser session opens or reuses a browser instance.
3. The agent captures the current page state and relevant DOM information.
4. The selected LLM receives the task, page state, memory, and available actions.
5. The LLM returns a structured next action.
6. The tool layer executes the action in the browser.
7. The agent evaluates progress, updates memory, and repeats.
8. When the goal is complete, the agent returns a final result.

## Useful Commands

### Run the Local Agent

```bash
uv run python examples/local_test_agent.py
```

### Run With a One-Off Task

```bash
BROWSER_USE_TEST_TASK='Open https://example.com and tell me the heading.' uv run python examples/local_test_agent.py
```

### Compile the Local Test Script

```bash
uv run python -m py_compile examples/local_test_agent.py
```

### Run Tests

```bash
uv run pytest
```

### Run Linting

```bash
uv run ruff check .
```

### Format Code

```bash
uv run ruff format .
```

## Browser Mode

To watch the automation happen on screen:

```env
BROWSER_USE_HEADLESS=false
```

To run without opening a visible window:

```env
BROWSER_USE_HEADLESS=true
```

Visible mode is recommended while learning or debugging. Headless mode is better for repeatable scripts and background jobs.

## Troubleshooting

### The Site Opens, Then the Agent Fails

If the browser opens the page but the task fails afterward, the browser is probably working and the issue is likely the LLM provider, selected model, API key, quota, or rate limit.

Check:

- the provider selected in `LLM_PROVIDER`;
- whether the API key is present in `.env`;
- whether the selected model is available for that key;
- whether the account has API quota or billing enabled.

### Gemini Model Returns `404 NOT_FOUND`

Change the model to one currently available for your API key. A tested starting point is:

```env
GOOGLE_MODEL=gemini-3-flash-preview
```

### Gemini Returns `429 RESOURCE_EXHAUSTED`

The key is valid, but the project exceeded Gemini API quota. Check the Google AI Studio quota page or switch to a model with available quota.

### OpenAI Returns `insufficient_quota`

The OpenAI API key is valid, but the API account has no available quota or billing credits. ChatGPT Plus does not automatically provide API credits.

### The Browser Does Not Open

Run:

```bash
uv run browser-use install
```

Then retry:

```bash
uv run python examples/local_test_agent.py
```

### The Browser Opens but Cannot Load a Website

Check internet access, DNS, VPN/proxy settings, and whether the target site blocks automated browsers.

## Important Notes

- IA Browse controls real websites, so use it responsibly.
- Avoid sending private credentials or sensitive personal data to pages or models you do not trust.
- Some websites block automation, require CAPTCHA, or change their layout frequently.
- LLM provider plans are separate from consumer chat subscriptions.
- Complex tasks may require higher step limits, better models, or more specific instructions.
- Always test on demo sites before automating real workflows.

## License

This repository includes an MIT license file. See:

```text
LICENSE
```

---

<div align="center">
Built as a local-first AI browser automation project.
</div>
