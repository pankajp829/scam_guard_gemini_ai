# ScamGuard AI

An intelligent scam detection system powered by Google Gemini LLM. Analyzes text messages using a **ReAct (Reasoning + Acting)** framework to classify them as **Scam**, **Not Scam**, or **Uncertain** — with structured reasoning, intent analysis, and risk factor identification.

---

## Features

- **LLM-powered analysis** using Google Gemini 2.5 Flash Lite
- **ReAct reasoning framework** — structured Thought → Action → Observation → Final Answer chain
- **Multi-factor detection**: urgency tactics, financial requests, impersonation, suspicious links, grammar quality, emotional manipulation
- **Structured JSON output** with classification, reasoning, intent, and risk factors
- **Retry logic** with exponential backoff for API resilience
- **Modular pipeline architecture** for easy extension

---

## Project Structure

```
scam_guard_ai/
├── main.py                        # CLI entry point
├── config.py                      # Centralized configuration
├── utils.py                       # Helper functions (logging, file I/O, JSON extraction)
├── requirements.txt               # Python dependencies
├── .env                           # API key and model config (not committed)
├── llm/
│   ├── client.py                  # Gemini API client with retry logic
│   ├── prompts.py                 # Prompt generation
│   └── prompt/
│       └── react.md               # ReAct prompt template
├── pipeline/
│   └── scam_detector/
│       ├── detector.py            # Main detection orchestrator
│       ├── builder.py             # Prompt builder
│       ├── executor.py            # LLM execution wrapper
│       └── parser.py              # JSON output parser
└── experiments/
    └── workflow.py                # Experimental/prototype scripts
```

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.x |
| LLM | Google Gemini 2.5 Flash Lite (`google-genai`) |
| Data Validation | Pydantic |
| Web UI (planned) | Streamlit |
| Testing | pytest |
| Config | python-dotenv |

---

## Getting Started

### Prerequisites

- Python 3.8+
- A [Google AI Studio](https://aistudio.google.com/) API key

### Installation

```bash
# Clone the repository
git clone https://github.com/your-username/scam_guard_ai.git
cd scam_guard_ai

# Create and activate a virtual environment
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Configuration

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
MODEL_NAME=gemini-2.5-flash-lite
```

> **Note:** Never commit your `.env` file. Add it to `.gitignore`.

### Running the App

```bash
python main.py
```

You will be prompted to enter a message for analysis:

```
Enter message to analyze: Congratulations! You've won $10,000. Click here to claim your prize now!
```

---

## Output

The system returns a structured JSON response:

```json
{
  "label": "Scam",
  "reasoning": "The message uses urgency tactics ('now'), offers an unrealistic financial reward, and contains a suspicious link...",
  "intent": "Phishing attempt to steal personal or financial information",
  "risk_factors": ["urgency", "financial reward", "suspicious link", "unsolicited contact"]
}
```

| Field | Description |
|-------|-------------|
| `label` | `Scam`, `Not Scam`, or `Uncertain` |
| `reasoning` | Step-by-step ReAct analysis |
| `intent` | Short description of the message's likely purpose |
| `risk_factors` | List of detected scam indicators |

---

## How It Works

```
User Input
    ↓
[main.py] — CLI interface
    ↓
[ScamDetector.detect()] — Orchestrator
    ├── build_prompt()      — Formats message with ReAct template
    ├── LLMExecutor.execute() — Sends to Gemini API (with retry)
    └── OutputParser.parse() — Extracts structured JSON from response
    ↓
JSON Output
```

The **ReAct prompt template** instructs the model to reason through:
- Tone and urgency signals
- Financial or credential requests
- Impersonation of legitimate organizations
- Suspicious URLs or attachments
- Grammar and spelling patterns
- Emotional manipulation tactics

---

## Configuration Options

Edit `config.py` to adjust:

| Setting | Default | Description |
|---------|---------|-------------|
| `DEFAULT_MODEL` | `gemini-2.5-flash-lite` | Gemini model to use |
| `MAX_RETRIES` | `3` | API call retry attempts |
| `RETRY_DELAY` | `2` | Base delay (seconds) for exponential backoff |
| `OUTPUTS_DIR` | `<root>/outputs` | Directory for saved outputs |
| `LOGS_DIR` | `<root>/logs` | Directory for log files |

---

## Roadmap

- [ ] Streamlit web UI
- [ ] Batch message processing
- [ ] Output logging to files
- [ ] Unit and integration tests
- [ ] Support for additional LLM providers
- [ ] Confidence scoring

---

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

## Acknowledgements

- Built as part of the **IIT Hyderabad GenAI** program
- Powered by [Google Gemini](https://deepmind.google/technologies/gemini/)
- ReAct framework inspired by [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
