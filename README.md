# LLM PLAYGROUND – LLM Studio

### A Multi-Provider LLM Playground Evolving into a Full-Stack AI Platform

LLM Playground is a Python-based application that allows developers to interact with multiple Large Language Model (LLM) providers through a unified interface.

The project currently provides a command-line interface for experimenting with OpenAI, Google Gemini, Anthropic Claude, and Groq APIs.

Its next phase, **LLM Studio**, extends this foundation into a full-stack AI platform featuring an interactive chatbot, model comparison, conversation management, and advanced LLM capabilities.

The goal is to create a unified environment where developers can experiment with different LLMs, compare their outputs, and understand how to integrate multiple AI providers into real-world applications.

---

## Project Vision

**LLM Playground** is the foundation, while **LLM Studio** represents its evolution into a more comprehensive AI development platform.

The long-term vision is to provide a single application through which users can:

- Interact with multiple LLM providers.
- Experiment with different models.
- Compare AI-generated responses.
- Customize prompts and model parameters.
- Manage conversations and chat history.
- Monitor token usage and API performance.

---

## Supported LLM Providers

The current implementation integrates four major LLM providers:

| Provider | API |
|---|---|
| OpenAI | Responses API |
| Google Gemini | Interactions API |
| Anthropic Claude | Messages API |
| Groq | Chat Completions API |

Each provider is accessed through a unified provider abstraction function, making it easier to work with different LLM APIs using a common interface.

---

## Current Features

- Multi-provider LLM API integration.
- Unified provider abstraction layer.
- Interactive command-line interface.
- Environment-based API key management.
- Provider-specific model configuration.
- Basic prompt and response handling.
- Exception handling for API errors.

## Technology Stack

### Current Implementation

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| OpenAI SDK | OpenAI API integration |
| Google GenAI SDK | Gemini API integration |
| Anthropic SDK | Claude API integration |
| Groq SDK | Groq API integration |
| Python-dotenv | Environment variable management |

### Planned LLM Studio Architecture

| Technology | Purpose |
|---|---|
| Streamlit | Interactive frontend |
| FastAPI | Backend API development |
| SQLite | Database |
| SQLAlchemy | Database ORM |
| Pydantic | Data validation |
| Pytest | Automated testing |
| Docker | Containerization |
| Git & GitHub | Version control |

---

## Project Structure

### Current Repository Structure

```text
LLM_PLAYGROUND/
│
├── main.py
│
├── provider_abstraction_layer.py
│
└── README.md
```

### Extended LLM Studio Structure (Planned)

```text
LLM_PLAYGROUND/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── api/
│   │   ├── providers/
│   │   ├── services/
│   │   ├── schemas/
│   │   └── database/
│   │
│   └── requirements.txt
│
├── frontend/
│   ├── app.py
│   ├── components/
│   └── pages/
│
├── tests/
│
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.12
- Git
- VS Code (recommended)
- API keys for the providers you want to use

### 1. Clone the Repository

```bash
git clone https://github.com/FHG567990129/LLM_PLAYGROUND.git

cd LLM_PLAYGROUND
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install openai google-genai anthropic groq python-dotenv
```

### 4. Configure API Keys

Create a `.env` file in the project root directory.

```env
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=your_openai_model

GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_gemini_model

ANTHROPIC_API_KEY=your_anthropic_api_key
ANTHROPIC_MODEL=your_anthropic_model

GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_groq_model
```

Replace the placeholders with your actual API keys and supported model IDs.

You only need to configure credentials for the providers you intend to use.

**Important:** Never upload your `.env` file or API keys to GitHub.

### 5. Run the Application

```bash
python main.py
```

The application will display a provider selection menu:

```text
=============================================
          MULTI-LLM PLAYGROUND
=============================================

Choose an LLM provider:

1. OpenAI
2. Gemini
3. Anthropic
4. Groq

Enter your choice (1-4):
```

Select a provider, enter your prompt, and receive the generated response.

---

## Understanding the Architecture

### Provider Abstraction Layer

The `provider_abstraction_layer.py` file contains the `get_response()` function.

Its responsibility is to:

1. Identify the selected LLM provider.
2. Load the corresponding API credentials and model.
3. Initialize the provider's client.
4. Send the user prompt to the selected API.
5. Return the generated response.

This approach hides provider-specific API implementation details behind a common function.

### Main Application

The `main.py` file provides the command-line interface.

It handles:

- Provider selection.
- User prompt input.
- Calling the provider abstraction layer.
- Displaying generated responses.
- Handling errors.

This separation makes the application easier to maintain and extend.

---

## LLM Studio – Upcoming Enhancements

The next development phase will transform LLM Playground into LLM Studio.

The planned capabilities include:

| Feature | Description |
|---|---|
| Web-based chatbot | Interactive Streamlit interface |
| FastAPI backend | REST API for LLM operations |
| Model selection | Choose providers and models dynamically |
| Streaming responses | Display generated responses in real time |
| Model comparison | Compare outputs from multiple LLMs |
| Conversation history | Store and retrieve previous conversations |
| Prompt engineering | Customize system prompts and templates |
| Model parameters | Configure temperature and output limits |
| Token tracking | Monitor input and output token usage |
| Structured outputs | Generate structured JSON responses |
| Database integration | Persist conversations and application data |
| Docker support | Containerize the application |
| Cloud deployment | Make the platform publicly accessible |

These are planned extensions and will be implemented progressively.

---

## Five-Day Development Roadmap

The LLM Studio extension will be developed through the following milestones:

| Day | Development Focus |
|---|---|
| Day 1 | Multi-provider API integration |
| Day 2 | FastAPI backend development |
| Day 3 | Streamlit frontend development |
| Day 4 | Advanced LLM features and database integration |
| Day 5 | Testing, Docker and deployment |

---

## Learning Objectives

This project provides practical experience with:

- Integrating multiple LLM APIs.
- Designing provider-independent architectures.
- Working with Python SDKs.
- Building REST APIs using FastAPI.
- Developing AI interfaces using Streamlit.
- Managing application configuration and API credentials.
- Implementing conversation management.
- Working with databases and SQLAlchemy.
- Testing applications using Pytest.
- Containerizing applications using Docker.

---

## Future Vision

LLM Studio aims to become a unified workspace for experimenting with multiple LLM providers.

By bringing different AI models together in one application, the project explores practical approaches to building scalable, maintainable, and provider-independent AI applications.

---

## Author

**Sujoy Ghosh**

GitHub: [FHG567990129](https://github.com/FHG567990129)

**Repository:** [LLM_PLAYGROUND](https://github.com/FHG567990129/LLM_PLAYGROUND)

---

*Built with Python and a vision of making multi-provider AI development simpler and more accessible.*


<img width="1838" height="896" alt="Screenshot 2026-12-24 211524" src="https://github.com/user-attachments/assets/da23fa5f-6415-49ee-884b-fb3153217cd3" />
<img width="1817" height="816" alt="Screenshot 2026-12-24 211545" src="https://github.com/user-attachments/assets/4e5fd512-1846-4292-966b-9fb8a79a1f0b" />

