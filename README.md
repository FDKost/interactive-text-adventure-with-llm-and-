# Interactive Text Adventure with LLM and Interrupts

This project demonstrates how to build an interactive text adventure using LangChain, LangGraph, and OpenAI's LLM. The adventure is driven by a graph that:

1. Generates a hook and three options.
2. Interrupts the flow to ask the user to choose an option.
3. Generates a short ending based on the user's choice.

## Prerequisites

- Python 3.10+
- An OpenAI API key. Set it in your environment:

```bash
export OPENAI_API_KEY=your_api_key_here
```

## Installation

```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Running the Adventure

```bash
python main.py
```

You will be presented with a hook and three options. Select an option, and the adventure will conclude with a short ending.

## Project Structure

- `main.py` – The core application logic.
- `requirements.txt` – Python dependencies.
- `README.md` – This file.

## License

MIT License
