"""
Local LLM Integration Module
Supports Ollama, llama-cpp-python, and HuggingFace models
"""

from .llm_factory import get_llm_client

__all__ = ['get_llm_client']
