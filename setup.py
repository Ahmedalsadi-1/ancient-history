from setuptools import setup, find_packages

setup(
    name="lavague-contexts-ollama",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "lavague-core",
        "llama-index-llms-ollama",
        "llama-index-embeddings-ollama",
    ],
    author="Custom Ollama Context",
    description="Ollama context for Lavague - completely local LLM and embeddings",
    python_requires=">=3.8",
)