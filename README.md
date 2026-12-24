# LLM Playground

A small command-line tool for developers who want to try and compare chat LLMs from different providers through one interface.

Pick a provider, type a prompt, and read the response. All providers sit behind a single function, `get_response(provider, prompt)`.

## Supported providers

| Choice | Provider | API used | Get a key |
|---|---|---|---|
| 1 | OpenAI | Responses API | https://platform.openai.com/api-keys |
| 2 | Google Gemini | Interactions API | https://aistudio.google.com/apikey |
| 3 | Anthropic | Messages API (responses capped at 1000 tokens) | https://console.anthropic.com |
| 4 | Groq | Chat Completions API | https://console.groq.com/keys |

You only need a key for the providers you want to use. Usage limits and charges depend on each provider.

## Project structure

```
LLM_PLAYGROUND/
├── main.py                        # CLI menu, input handling, error display
└── provider_abstraction_layer.py  # get_response() and provider-specific calls
```

## Setup

You need Python 3 and Git.

### 1. Clone the repository

```bash
git clone https://github.com/FHG567990129/LLM_PLAYGROUND.git
cd LLM_PLAYGROUND
```

### 2. Create a virtual environment

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install openai google-genai anthropic groq python-dotenv
```

All five packages are needed, even if you use only one provider.

### 4. Add your API keys

Create a file named `.env` in the project folder:

```env
OPENAI_API_KEY=your_openai_key
OPENAI_MODEL=model_name

GEMINI_API_KEY=your_gemini_key
GEMINI_MODEL=model_name

ANTHROPIC_API_KEY=your_anthropic_key
ANTHROPIC_MODEL=model_name

GROQ_API_KEY=your_groq_key
GROQ_MODEL=model_name
```

Replace each `model_name` with a model ID from that provider's documentation.

**Never commit `.env`.** Add it to your `.gitignore`.

## Usage

```bash
python main.py
```

```
=============================================
       MULTI-LLM PLAYGROUND
=============================================

Choose an LLM provider:
1. OpenAI
2. Gemini
3. Anthropic
4. Groq

Enter your choice (1-4): 2

Enter your prompt: Explain machine learning in simple language.
```

To compare models, run the same prompt once per provider.

### Use it in your own code

```python
from provider_abstraction_layer import get_response

prompt = "Explain recursion in two sentences."

for provider in ("gemini", "groq"):
    print(f"--- {provider} ---")
    print(get_response(provider, prompt))
```

## Adding a provider

1. Add an `elif` branch in `get_response()` that reads the key and model, calls the API and returns the text.
2. Add the provider to the menu and the `providers` dictionary in `main.py`.

## Troubleshooting

| Problem | Likely cause and fix |
|---|---|
| `API key or model is missing` | Check the variable names in `.env` |
| Error 429 | Rate limit reached or no credits left on that account |
| `ModuleNotFoundError` | Activate `.venv` and install the dependencies |
| `'Client' object has no attribute 'interactions'` | Run `pip install -U google-genai` |

## Possible improvements

- Send one prompt to all providers and show results side by side
- Record response time and token usage
- Support multi-turn chat and streaming
- Save results to CSV for evaluation


<img width="1838" height="896" alt="Screenshot 2026-12-24 211524" src="https://github.com/user-attachments/assets/da23fa5f-6415-49ee-884b-fb3153217cd3" />
<img width="1817" height="816" alt="Screenshot 2026-12-24 211545" src="https://github.com/user-attachments/assets/4e5fd512-1846-4292-966b-9fb8a79a1f0b" />

