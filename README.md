# LaVague Ollama Context

A custom LaVague context that enables fully local web automation using [Ollama](https://ollama.ai/) for both LLM and embeddings.

## Features

- **Fully Local**: No API keys required, everything runs locally
- **Ollama Integration**: Uses Ollama for LLM and embeddings
- **Easy Setup**: Simple installation and configuration
- **Model Flexibility**: Support for any Ollama-compatible models

## Installation

1. **Install LaVague and Ollama dependencies**:
   ```bash
   pip install lavague llama-index-llms-ollama llama-index-embeddings-ollama
   ```

2. **Install this custom context**:
   ```bash
   cd /path/to/lavague-contexts-ollama
   pip install -e .
   ```

3. **Install and start Ollama**:
   ```bash
   # Install Ollama (macOS/Linux)
   curl -fsSL https://ollama.ai/install.sh | sh
   
   # Start Ollama server
   ollama serve
   ```

4. **Pull required models**:
   ```bash
   # Pull a chat model (choose one)
   ollama pull llama2
   # or
   ollama pull mistral
   # or
   ollama pull codellama
   
   # Pull embedding model
   ollama pull nomic-embed-text
   ```

## Usage

### Basic Usage

```python
from lavague.contexts.ollama import OllamaContext
from lavague.agents import WebAgent

# Create Ollama context
context = OllamaContext(
    llm_model="llama2",           # or "mistral", "codellama", etc.
    embedding_model="nomic-embed-text"
)

# Create web agent
agent = WebAgent.from_context(context)

# Use the agent
agent.get("https://example.com")
agent.run("Click on the login button")
```

### Advanced Configuration

```python
# Custom Ollama configuration
context = OllamaContext(
    llm_model="mistral",
    embedding_model="nomic-embed-text",
    base_url="http://localhost:11434",  # Custom Ollama URL
    temperature=0.1,                    # Lower temperature for more deterministic output
    context_window=4096,                # Context window size
    request_timeout=120.0               # Request timeout in seconds
)

# Check if Ollama is available
if context.is_ollama_available():
    print("Ollama is running!")
    print("Available models:", context.list_available_models())
else:
    print("Ollama is not available. Make sure Ollama is running.")
```

## Supported Models

### LLM Models
Any chat model available in Ollama can be used:
- `llama2` - Meta's Llama 2
- `mistral` - Mistral AI's model
- `codellama` - Code-specialized Llama
- `vicuna` - Vicuna model
- And many more...

### Embedding Models
- `nomic-embed-text` - Nomic's text embedding model (recommended)
- Any other embedding model available in Ollama

## Requirements

- Python 3.8+
- LaVague
- Ollama server running locally
- At least one chat model and one embedding model pulled in Ollama

## Troubleshooting

### Ollama Not Available
```python
context = OllamaContext()
if not context.is_ollama_available():
    print("Make sure Ollama is running: ollama serve")
```

### Model Not Found
```python
# List available models
models = context.list_available_models()
print("Available models:", models)

# Pull a model if needed
import subprocess
subprocess.run(["ollama", "pull", "llama2"])
```

### Performance Tips
- Use smaller models for faster response (`llama2` vs `codellama`)
- Adjust `context_window` based on your model's capabilities
- Set appropriate `request_timeout` for your hardware

## Example: Complete Web Automation

```python
from lavague.contexts.ollama import OllamaContext
from lavague.agents import WebAgent

# Initialize context with local models
context = OllamaContext(
    llm_model="mistral",
    embedding_model="nomic-embed-text"
)

# Create and configure agent
agent = WebAgent.from_context(context)

# Perform web automation
agent.get("https://github.com")
agent.run("Search for 'lavague' repository")
agent.run("Click on the first result")

# The agent will use your local Ollama models for all operations
```

## Limitations

- **No Multi-modal Support**: Ollama doesn't provide multi-modal models, so visual features are limited
- **Local Hardware Required**: Performance depends on your local hardware
- **Model Availability**: You need to manually pull models in Ollama

## Contributing

Feel free to submit issues and enhancement requests!