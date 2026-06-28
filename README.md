# Next Word Generation API

FastAPI service that loads GPT-2 once and returns Gmail-like next-word suggestions.

## Setup

```powershell
cd "C:\Coding Practice\AI\LLM\Finetune Model\Classification base\NextWordGeneration\API service"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Before starting the API, create the PyTorch checkpoint once:

```powershell
cd ..
python convert_gpt2_to_pth.py
cd "API service"
```

## Start API

```powershell
python run.py
```

API docs:

```text
http://127.0.0.1:8001/docs
```

## Predict Next Words

```http
POST http://127.0.0.1:8001/predict-next-words
Content-Type: application/json
```

```json
{
  "prompt": "Please find attached",
  "num_words": 2
}
```

Response:

```json
{
  "prompt": "Please find attached",
  "suggestion": "the file"
}
```

The API loads `../gpt2_next_word_model.pth` with PyTorch at startup. TensorFlow is only needed for `convert_gpt2_to_pth.py`, not for API runtime.
