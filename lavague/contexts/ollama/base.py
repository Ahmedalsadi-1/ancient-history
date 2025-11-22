"""Ollama context implementation for LaVague."""

import os
from typing import Optional, Union

from lavague.core.context import Context
from llama_index.core.llms import LLM
from llama_index.core.embeddings import Embedding
from llama_index.llms.ollama import Ollama as LlamaIndexOllama
from llama_index.embeddings.ollama import OllamaEmbedding


class OllamaContext(Context):
    """
    LaVague context that uses Ollama for both LLM and embeddings.
    
    This context provides a fully local setup using Ollama for running
    large language models and embeddings locally.
    
    Args:
        llm_model: Name of the Ollama model to use for LLM (e.g., "llama2", "mistral")
        embedding_model: Name of the Ollama embedding model (e.g., "nomic-embed-text")
        base_url: Base URL of the Ollama server (default: "http://localhost:11434")
        request_timeout: Timeout for requests to Ollama (default: 120)
        temperature: Temperature for LLM generation (default: 0.1)
        context_window: Context window size for LLM (default: 4096)
        additional_kwargs: Additional keyword arguments for Ollama models
    """
    
    def __init__(
        self,
        llm_model: str = "llama2",
        embedding_model: str = "nomic-embed-text",
        base_url: str = "http://localhost:11434",
        request_timeout: float = 120.0,
        temperature: float = 0.1,
        context_window: int = 4096,
        additional_kwargs: Optional[dict] = None,
    ):
        self.llm_model = llm_model
        self.embedding_model = embedding_model
        self.base_url = base_url
        self.request_timeout = request_timeout
        self.temperature = temperature
        self.context_window = context_window
        self.additional_kwargs = additional_kwargs or {}
        
        # Initialize Ollama LLM
        self._llm = LlamaIndexOllama(
            model=llm_model,
            base_url=base_url,
            request_timeout=request_timeout,
            temperature=temperature,
            context_window=context_window,
            **self.additional_kwargs
        )
        
        # Initialize Ollama embeddings
        self._embedding_model = OllamaEmbedding(
            model_name=embedding_model,
            base_url=base_url,
            request_timeout=request_timeout,
        )
        
        # Note: Ollama doesn't provide multi-modal models, so we set multi_modal to None
        super().__init__(
            llm=self._llm,
            embedding_model=self._embedding_model,
            multi_modal=None,
        )
    
    @property
    def llm(self) -> LLM:
        """Get the Ollama LLM instance."""
        return self._llm
    
    @property
    def embedding_model(self) -> Embedding:
        """Get the Ollama embedding model instance."""
        return self._embedding_model
    
    def get_llm_model_name(self) -> str:
        """Get the name of the current LLM model."""
        return self.llm_model
    
    def get_embedding_model_name(self) -> str:
        """Get the name of the current embedding model."""
        return self.embedding_model
    
    def is_ollama_available(self) -> bool:
        """Check if Ollama server is available."""
        try:
            import requests
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            return response.status_code == 200
        except Exception:
            return False
    
    def list_available_models(self) -> list:
        """List available models in Ollama."""
        try:
            import requests
            response = requests.get(f"{self.base_url}/api/tags", timeout=10)
            if response.status_code == 200:
                data = response.json()
                return [model["name"] for model in data.get("models", [])]
            return []
        except Exception:
            return []