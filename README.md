# CampusQA

A command-line campus event Q&A assistant powered by the Google Gemini API. The assistant uses the event information and response instructions in `prompt.txt`.

## Requirements

- Python 3.10 or newer
- A Google Gemini API key

## Setup

1. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root and add your API key:

   ```text
   GEMINI_API_KEY=your_api_key_here
   ```

   Keep `.env` private; it is excluded from Git. The model is set by `MODEL_NAME` in `main.py`.

## Run

```powershell
python main.py
```

Ask a question at the prompt. Type `quit` or `exit` to stop.

## Push to GitHub

After creating a GitHub repository at <https://github.com/dinanath-devthing/CampusQA>, run these commands from this project directory:

```powershell
git init
git add .
git commit -m "Prepare CampusQA project"
git branch -M main
git remote add origin https://github.com/dinanath-devthing/CampusQA.git
git push -u origin main
```

If `origin` is already configured, skip `git remote add origin`. If the remote repository already contains commits (such as a README), first pull and integrate its history before pushing:

```powershell
git pull origin main --allow-unrelated-histories
```
