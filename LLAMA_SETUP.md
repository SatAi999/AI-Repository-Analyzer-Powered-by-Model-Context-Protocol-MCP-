# 🦙 Llama2 / Local LLM Setup Guide

This guide shows you how to use **Llama2** or other local LLMs with the AI Repository Analyzer instead of cloud APIs.

---

## Why Use Local LLMs?

✅ **Privacy** - Your code never leaves your machine  
✅ **No API costs** - Run unlimited analyses  
✅ **Offline capable** - No internet required  
✅ **Customizable** - Use any model you want  

---

## Option 1: Ollama (⭐ Recommended - Easiest)

### What is Ollama?
Ollama is the easiest way to run Llama2, CodeLlama, Mistral, and other models locally.

### Step 1: Install Ollama

**Windows/Mac/Linux:**
Visit: https://ollama.ai and download

Or use command line:
```bash
# macOS/Linux
curl -fsSL https://ollama.ai/install.sh | sh

# Windows
# Download from https://ollama.ai/download
```

### Step 2: Pull Llama2 Model

```bash
# Pull Llama2 (7B - fastest, ~4GB)
ollama pull llama2

# Or CodeLlama (better for code analysis)
ollama pull codellama

# Or Mistral (excellent performance)
ollama pull mistral

# Or Mixtral (best quality, larger)
ollama pull mixtral
```

### Step 3: Test Ollama

```bash
# Test the model
ollama run llama2 "Hello, how are you?"
```

### Step 4: Configure the Analyzer

Edit `.env`:
```env
USE_LOCAL_LLM=true
LOCAL_LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama2  # or codellama, mistral, mixtral
```

### Step 5: Install Python Package

```bash
pip install ollama
```

### Step 6: Test Connection

```bash
python -c "from llm.llm_factory import test_llm_connection; test_llm_connection()"
```

You should see: `✅ LLM Test Successful!`

---

## Option 2: llama-cpp-python (Direct Llama2)

### What is llama-cpp-python?
Direct Llama2 inference using llama.cpp bindings. More control but requires model files.

### Step 1: Install llama-cpp-python

**CPU Only:**
```bash
pip install llama-cpp-python
```

**With GPU (CUDA):**
```bash
CMAKE_ARGS="-DLLAMA_CUBLAS=on" pip install llama-cpp-python
```

**With GPU (Metal - Mac M1/M2):**
```bash
CMAKE_ARGS="-DLLAMA_METAL=on" pip install llama-cpp-python
```

### Step 2: Download Llama2 Model

Download GGUF format models from HuggingFace:

**Llama-2-7B (Recommended):**
```bash
# Create models directory
mkdir models
cd models

# Download from HuggingFace
wget https://huggingface.co/TheBloke/Llama-2-7B-Chat-GGUF/resolve/main/llama-2-7b-chat.Q4_K_M.gguf
```

**Other options:**
- Llama-2-13B: Better quality, slower
- CodeLlama-7B: Optimized for code
- Mistral-7B: Great performance

### Step 3: Configure the Analyzer

Edit `.env`:
```env
USE_LOCAL_LLM=true
LOCAL_LLM_PROVIDER=llamacpp
LLAMA_CPP_MODEL_PATH=./models/llama-2-7b-chat.Q4_K_M.gguf
LLAMA_CPP_N_CTX=4096
LLAMA_CPP_N_GPU_LAYERS=0  # Set to -1 for full GPU
```

### Step 4: Test

```bash
python -c "from llm.llm_factory import test_llm_connection; test_llm_connection()"
```

---

## Option 3: HuggingFace Transformers

### What is HuggingFace Transformers?
Official transformers library. Requires more RAM/VRAM but very flexible.

### Step 1: Install Dependencies

```bash
pip install transformers torch accelerate
```

### Step 2: Get HuggingFace Token (for Llama2)

1. Visit: https://huggingface.co/settings/tokens
2. Create access token
3. Accept Llama2 license: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf

### Step 3: Configure the Analyzer

Edit `.env`:
```env
USE_LOCAL_LLM=true
LOCAL_LLM_PROVIDER=huggingface
HUGGINGFACE_MODEL=meta-llama/Llama-2-7b-chat-hf
HUGGINGFACE_TOKEN=your_hf_token_here
```

### Step 4: Test

```bash
python -c "from llm.llm_factory import test_llm_connection; test_llm_connection()"
```

**Note:** First run will download the model (~13GB for Llama-2-7B)

---

## Model Recommendations

### For Code Analysis:

| Model | Size | Speed | Quality | Use Case |
|-------|------|-------|---------|----------|
| **CodeLlama-7B** | 4GB | Fast | Good | Best for code analysis |
| **CodeLlama-13B** | 8GB | Medium | Better | Deeper code insights |
| **Mistral-7B** | 4GB | Fast | Excellent | General purpose |
| **Mixtral-8x7B** | 26GB | Slower | Best | Highest quality |
| **Llama-2-7B** | 4GB | Fast | Good | General use |
| **Llama-2-13B** | 8GB | Medium | Better | Better reasoning |

### Hardware Requirements:

**Minimum (CPU Only):**
- RAM: 8GB+ for 7B models
- Storage: 5GB+ for model files
- CPU: Modern multi-core

**Recommended (GPU):**
- GPU: 8GB+ VRAM (7B models)
- GPU: 16GB+ VRAM (13B models)
- GPU: 24GB+ VRAM (70B models)

---

## Usage in Analyzer

### AI Assistant Tab

Once configured, the AI Assistant tab will use your local LLM:

```python
# The analyzer automatically uses configured LLM
from llm.llm_factory import get_llm_client

client = get_llm_client()
response = client.chat([
    {"role": "user", "content": "Explain this architecture"}
])
print(response)
```

### Example Queries:

1. "Analyze the architecture of this repository"
2. "Find the main code quality issues"
3. "What security vulnerabilities exist?"
4. "Suggest refactoring improvements"
5. "Is this code production-ready?"

---

## Performance Optimization

### For Ollama:

**Use faster models:**
```bash
ollama pull phi  # Small, very fast
ollama pull mistral  # Fast, good quality
```

**GPU acceleration:**
Ollama automatically uses GPU if available (NVIDIA, AMD, or Apple Silicon)

### For llama-cpp-python:

**GPU Layers:**
```env
LLAMA_CPP_N_GPU_LAYERS=-1  # Use all GPU
LLAMA_CPP_N_GPU_LAYERS=20  # Use 20 layers on GPU
```

**Quantization:**
Use smaller quantized models:
- Q4_K_M - Best quality/size balance (recommended)
- Q3_K_M - Smaller, faster
- Q5_K_M - Better quality
- Q8_0 - Near full quality

### For HuggingFace:

**Use 8-bit quantization:**
```python
# Modify llm_factory.py
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    load_in_8bit=True,  # Reduce VRAM usage
    device_map="auto"
)
```

---

## Troubleshooting

### "Ollama not found"
**Solution:** Ensure Ollama is installed and running
```bash
ollama serve  # Start Ollama server
```

### "Model not found"
**Solution:** Pull the model first
```bash
ollama pull llama2
```

### "Out of memory"
**Solution:** Use smaller model or quantization
```bash
ollama pull phi  # Smaller model
```

### "Import error: ollama"
**Solution:** Install the package
```bash
pip install ollama
```

### "CUDA not available"
**Solution:** Install GPU version
```bash
# For NVIDIA GPU
CMAKE_ARGS="-DLLAMA_CUBLAS=on" pip install llama-cpp-python --force-reinstall
```

---

## Comparison: Cloud vs Local

### Cloud APIs (OpenAI/Anthropic):
✅ No setup required  
✅ Always latest models  
✅ High quality  
❌ Costs money  
❌ Sends code to cloud  
❌ Requires internet  

### Local LLMs (Llama2/Ollama):
✅ Completely private  
✅ No ongoing costs  
✅ Works offline  
✅ Customizable  
❌ Requires setup  
❌ Needs good hardware  
❌ May be slower  

---

## Quick Start Commands

### Ollama Setup (Fastest):
```bash
# 1. Install Ollama from https://ollama.ai

# 2. Pull model
ollama pull codellama

# 3. Install Python package
pip install ollama

# 4. Configure .env
echo "USE_LOCAL_LLM=true" >> .env
echo "LOCAL_LLM_PROVIDER=ollama" >> .env
echo "OLLAMA_MODEL=codellama" >> .env

# 5. Test
python -c "from llm.llm_factory import test_llm_connection; test_llm_connection()"
```

---

## Advanced: Custom Models

### Add your own model to Ollama:

```bash
# Create Modelfile
cat > Modelfile << EOF
FROM ./my-model.gguf
PARAMETER temperature 0.7
PARAMETER top_p 0.9
EOF

# Create custom model
ollama create my-custom-model -f Modelfile

# Use it
ollama run my-custom-model
```

Then set in `.env`:
```env
OLLAMA_MODEL=my-custom-model
```

---

## Resources

### Model Downloads:
- **Ollama**: https://ollama.ai/library
- **HuggingFace**: https://huggingface.co/models
- **TheBloke GGUF**: https://huggingface.co/TheBloke

### Documentation:
- **Ollama**: https://github.com/ollama/ollama
- **llama.cpp**: https://github.com/ggerganov/llama.cpp
- **llama-cpp-python**: https://github.com/abetlen/llama-cpp-python
- **Transformers**: https://huggingface.co/docs/transformers

---

<div align="center">

## 🦙 You're Ready!

**Local LLM setup complete. Enjoy private, unlimited code analysis!**

Questions? Check the main README.md or open a GitHub issue.

</div>
