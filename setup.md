# Local Amazon Bedrock Setup on Windows (Floci + Groq)

Run AWS `boto3` Amazon Bedrock code locally at zero cost using **Floci** (a lightweight local AWS emulator) connected to **Groq's free API**—no Docker or AWS account required.

---

## Prerequisites
1. **Free Groq API Key:** Create a free account and generate an API key at [https://groq.com](https://groq.com).
2. **`uv` Package Manager:** Install `uv` on Windows via PowerShell:
   ```powershell
   winget install --id=astral-sh.uv -e
   ```
   *(Restart your terminal after installing.)*

---

## Step 1: Download Floci (No Docker Needed)
1. Create a folder for Floci (e.g., `D:\floci`).
2. Go to the [Floci GitHub Releases](https://github.com) page.
3. Under **Assets** on the latest release, download **`floci-aws-windows-amd64.exe`** and place it inside `D:\floci`.

---

## Step 2: Create the Startup Script (`start-floci.ps1`)
Inside `D:\floci`, create a file named **`start-floci.ps1`** and paste the following (replace `YOUR_GROQ_API_KEY` with your actual key):

```powershell
$env:FLOCI_SERVICES_BEDROCK_RUNTIME_BACKEND="proxy"
$env:FLOCI_SERVICES_BEDROCK_RUNTIME_PROXY_URL="https://api.groq.com/openai/v1"
$env:FLOCI_SERVICES_BEDROCK_RUNTIME_PROXY_API_KEY="YOUR_GROQ_API_KEY"
$env:FLOCI_SERVICES_BEDROCK_RUNTIME_PROXY_DEFAULT_MODEL="openai/gpt-oss-120b"

.\floci-aws-windows-amd64.exe
```

### Start Floci
Open PowerShell in `D:\floci` and run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\start-floci.ps1
```
*(If Windows SmartScreen pops up, click **More info -> Run anyway**.)*

Leave this terminal window open—Floci is now listening on `http://127.0.0.1:4566`.

---

## Step 3: Set Up Your Python Project
Open a **second** terminal window in a separate folder for your coursework (e.g., `D:\claude-bedrock-course`):

```powershell
mkdir D:\claude-bedrock-course
cd D:\claude-bedrock-course
uv init
uv add boto3 ipykernel
```

---

## Step 4: Verify with a Test Script (`test_bedrock.py`)
Create **`test_bedrock.py`** in `D:\claude-bedrock-course`:

```python
import boto3

client = boto3.client(
    "bedrock-runtime",
    region_name="us-east-1",
    endpoint_url="http://127.0.0.1:4566",
    aws_access_key_id="test",
    aws_secret_access_key="test",
)

response = client.converse(
    modelId="anthropic.claude-3-5-sonnet-20240620-v1:0",
    messages=[
        {
            "role": "user",
            "content": [{"text": "Say 'Bedrock local is working!' in one short sentence."}],
        }
    ],
)

print(response["output"]["message"]["content"][0]["text"])
```

Run the test:
```powershell
uv run test_bedrock.py
```