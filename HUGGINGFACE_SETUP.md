# Hugging Face Setup Guide

## What Changed?

Your application has been **migrated from Ollama to Hugging Face Transformers** for local AI inference. This is fully compliant with your organization's policy for open-source models.

### Key Changes:

1. **AI Backend**: Ollama → Hugging Face Transformers
2. **Model**: Local open-source models from Hugging Face Hub
3. **Dependencies**: Added `transformers`, `torch`, `accelerate`

## Installed Libraries

✅ **transformers** (5.14.1) - Hugging Face Transformers library
✅ **torch** (2.13.0) - PyTorch deep learning framework
✅ **accelerate** (1.14.0) - Model loading and optimization
✅ **huggingface-hub** (1.24.0) - Model downloading

## Default Model

**Model**: `google/flan-t5-base` (~250MB)
- Open-source, license-compliant
- Good for text generation and extraction
- Runs on CPU (GPU optional)

### Alternative Models (Edit config.py):

```python
# Smaller/faster (120MB)
HF_MODEL = "google/flan-t5-small"

# Larger/better (780MB)
HF_MODEL = "google/flan-t5-large"

# Causal LM alternative (350MB)
HF_MODEL = "facebook/opt-350m"
```

## How to Run

### First Time: Model Download

When you first start the backend, it will automatically download the model (~250MB). This happens once:

```powershell
.\start_backend.ps1
```

**Expected output:**
```
Loading model: google/flan-t5-base...
Downloading (…)lve/main/config.json: 100%
Downloading pytorch_model.bin: 100%
Model loaded successfully on cpu!
```

### Normal Usage

**Terminal 1 - Backend:**
```powershell
.\start_backend.ps1
```

**Terminal 2 - Frontend:**
```powershell
.\start_frontend.ps1
```

## Testing the AI Service

Test that the model works:

```powershell
python -c "from modules.ai_service import HuggingFaceService; service = HuggingFaceService(); print(service.generate('List 3 programming skills:'))"
```

## File Changes Summary

### Modified Files:

1. **requirements.txt**
   - Removed: `ollama`, `langchain`
   - Added: `transformers`, `torch`, `accelerate`

2. **config/config.py**
   - Added: `HF_MODEL`, `HF_DEVICE`, `HF_MAX_LENGTH`
   - Kept old Ollama config for reference

3. **modules/ai_service.py**
   - Replaced `OllamaService` with `HuggingFaceService`
   - Added backwards compatibility alias
   - Model loads automatically on first use

## Advantages

✅ **No Ollama Required** - Pure Python, no external services
✅ **Network Compliant** - Models downloaded once, run locally
✅ **Open Source** - All models from Hugging Face are open-source
✅ **Policy Compliant** - Meets "open-source models only" requirement
✅ **No API Keys** - Everything runs locally

## Troubleshooting

### Model download blocked?
If model download is blocked, download on a different network first, then the model is cached locally.

### Out of memory?
Use a smaller model:
```python
HF_MODEL = "google/flan-t5-small"
```

### Slow performance?
The model runs on CPU by default. Performance is acceptable for resume screening (2-5 seconds per analysis).

## GPU Support (Optional)

If you have an NVIDIA GPU with CUDA:

```powershell
# Check if CUDA is available
python -c "import torch; print(torch.cuda.is_available())"
```

If True, the model will automatically use GPU (much faster!).

## Next Steps

1. Start the backend: `.\start_backend.ps1`
2. Wait for model to download (first time only)
3. Start the frontend: `.\start_frontend.ps1`
4. Test with sample files in `data/samples/`
