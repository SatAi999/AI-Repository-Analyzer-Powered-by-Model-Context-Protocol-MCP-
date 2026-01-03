"""
LLM Factory - Creates appropriate LLM client based on configuration
Supports: OpenAI, Anthropic, Ollama (Llama2), llama-cpp-python, HuggingFace
"""

import os
from typing import Optional, Dict, Any
from dotenv import load_dotenv

load_dotenv()


class LLMClient:
    """Base LLM client interface"""
    
    def generate(self, prompt: str, max_tokens: int = 2000) -> str:
        """Generate response from prompt"""
        raise NotImplementedError
    
    def chat(self, messages: list) -> str:
        """Chat-based generation"""
        raise NotImplementedError


class OllamaClient(LLMClient):
    """Ollama client for local Llama2, CodeLlama, Mistral, etc."""
    
    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama2"):
        self.base_url = base_url
        self.model = model
        
        try:
            import ollama
            self.client = ollama.Client(host=base_url)
        except ImportError:
            raise ImportError(
                "Ollama not installed. Install with: pip install ollama\n"
                "Also ensure Ollama is running: https://ollama.ai"
            )
    
    def generate(self, prompt: str, max_tokens: int = 2000) -> str:
        """Generate response using Ollama"""
        try:
            response = self.client.generate(
                model=self.model,
                prompt=prompt,
                options={"num_predict": max_tokens}
            )
            return response['response']
        except Exception as e:
            raise RuntimeError(f"Ollama generation failed: {e}")
    
    def chat(self, messages: list) -> str:
        """Chat with Ollama"""
        try:
            response = self.client.chat(
                model=self.model,
                messages=messages
            )
            return response['message']['content']
        except Exception as e:
            raise RuntimeError(f"Ollama chat failed: {e}")


class LlamaCppClient(LLMClient):
    """llama-cpp-python client for direct Llama2 inference"""
    
    def __init__(self, model_path: str, n_ctx: int = 4096, n_gpu_layers: int = 0):
        try:
            from llama_cpp import Llama
            
            self.llm = Llama(
                model_path=model_path,
                n_ctx=n_ctx,
                n_gpu_layers=n_gpu_layers,
                verbose=False
            )
        except ImportError:
            raise ImportError(
                "llama-cpp-python not installed. Install with:\n"
                "pip install llama-cpp-python\n"
                "Or with GPU support: CMAKE_ARGS=\"-DLLAMA_CUBLAS=on\" pip install llama-cpp-python"
            )
        except Exception as e:
            raise RuntimeError(f"Failed to load Llama model: {e}")
    
    def generate(self, prompt: str, max_tokens: int = 2000) -> str:
        """Generate response using llama.cpp"""
        try:
            response = self.llm(
                prompt,
                max_tokens=max_tokens,
                temperature=0.7,
                top_p=0.95,
                echo=False
            )
            return response['choices'][0]['text']
        except Exception as e:
            raise RuntimeError(f"Llama.cpp generation failed: {e}")
    
    def chat(self, messages: list) -> str:
        """Chat with Llama using chat format"""
        # Convert messages to Llama2 chat format
        prompt = self._format_chat_prompt(messages)
        return self.generate(prompt)
    
    def _format_chat_prompt(self, messages: list) -> str:
        """Format messages for Llama2 chat template"""
        prompt = ""
        for msg in messages:
            role = msg['role']
            content = msg['content']
            
            if role == 'system':
                prompt += f"<s>[INST] <<SYS>>\n{content}\n<</SYS>>\n\n"
            elif role == 'user':
                prompt += f"{content} [/INST] "
            elif role == 'assistant':
                prompt += f"{content} </s><s>[INST] "
        
        return prompt


class HuggingFaceClient(LLMClient):
    """HuggingFace Transformers client"""
    
    def __init__(self, model_name: str, token: Optional[str] = None):
        try:
            from transformers import AutoTokenizer, AutoModelForCausalLM
            import torch
            
            self.device = "cuda" if torch.cuda.is_available() else "cpu"
            
            self.tokenizer = AutoTokenizer.from_pretrained(
                model_name,
                token=token
            )
            
            self.model = AutoModelForCausalLM.from_pretrained(
                model_name,
                token=token,
                torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
                device_map="auto" if self.device == "cuda" else None
            )
            
        except ImportError:
            raise ImportError(
                "HuggingFace transformers not installed. Install with:\n"
                "pip install transformers torch accelerate"
            )
        except Exception as e:
            raise RuntimeError(f"Failed to load HuggingFace model: {e}")
    
    def generate(self, prompt: str, max_tokens: int = 2000) -> str:
        """Generate response using HuggingFace"""
        try:
            inputs = self.tokenizer(prompt, return_tensors="pt").to(self.device)
            
            outputs = self.model.generate(
                **inputs,
                max_new_tokens=max_tokens,
                temperature=0.7,
                top_p=0.95,
                do_sample=True
            )
            
            response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            # Remove the prompt from response
            response = response[len(prompt):].strip()
            
            return response
        except Exception as e:
            raise RuntimeError(f"HuggingFace generation failed: {e}")
    
    def chat(self, messages: list) -> str:
        """Chat using HuggingFace"""
        # Convert messages to prompt
        prompt = "\n".join([f"{msg['role']}: {msg['content']}" for msg in messages])
        prompt += "\nassistant: "
        return self.generate(prompt)


class OpenAIClient(LLMClient):
    """OpenAI client"""
    
    def __init__(self, api_key: str, model: str = "gpt-4-turbo-preview"):
        try:
            from openai import OpenAI
            self.client = OpenAI(api_key=api_key)
            self.model = model
        except ImportError:
            raise ImportError("OpenAI not installed. Install with: pip install openai")
    
    def generate(self, prompt: str, max_tokens: int = 2000) -> str:
        """Generate using OpenAI"""
        return self.chat([{"role": "user", "content": prompt}])
    
    def chat(self, messages: list) -> str:
        """Chat with OpenAI"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=max_tokens
            )
            return response.choices[0].message.content
        except Exception as e:
            raise RuntimeError(f"OpenAI request failed: {e}")


class AnthropicClient(LLMClient):
    """Anthropic Claude client"""
    
    def __init__(self, api_key: str, model: str = "claude-3-5-sonnet-20241022"):
        try:
            from anthropic import Anthropic
            self.client = Anthropic(api_key=api_key)
            self.model = model
        except ImportError:
            raise ImportError("Anthropic not installed. Install with: pip install anthropic")
    
    def generate(self, prompt: str, max_tokens: int = 2000) -> str:
        """Generate using Claude"""
        return self.chat([{"role": "user", "content": prompt}])
    
    def chat(self, messages: list) -> str:
        """Chat with Claude"""
        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                messages=messages
            )
            return response.content[0].text
        except Exception as e:
            raise RuntimeError(f"Anthropic request failed: {e}")


def get_llm_client() -> LLMClient:
    """
    Factory function to get Ollama/Llama2 LLM client
    
    Returns:
        LLMClient: Configured Ollama client
    
    Raises:
        ValueError: If configuration is invalid
    """
    base_url = os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434')
    model = os.getenv('OLLAMA_MODEL', 'llama2')
    
    print(f"🦙 Using Ollama with model: {model}")
    return OllamaClient(base_url=base_url, model=model)


def test_llm_connection():
    """Test LLM connection and generation"""
    try:
        client = get_llm_client()
        response = client.generate("Say 'Hello, I am working!' in one sentence.")
        print(f"✅ LLM Test Successful!\nResponse: {response}")
        return True
    except Exception as e:
        print(f"❌ LLM Test Failed: {e}")
        return False


if __name__ == "__main__":
    # Test the LLM connection
    test_llm_connection()
