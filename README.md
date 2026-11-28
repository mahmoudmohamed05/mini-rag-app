# Mini RAG App

A step-by-step implementation of a **Retrieval-Augmented Generation (RAG)** application built from scratch, designed to retrieve relevant context from data sources and generate accurate, grounded responses.

---

## 1. Prerequisites
Before setting up the project, ensure you have the following installed:
- **OS:** Linux (Ubuntu) or Windows with **WSL2 (Ubuntu)** enabled.
- **Python Distribution:** **Miniconda** or **Anaconda** (Python 3.8 or later).
- **Version Control:** **Git** configured with a GitHub account.
- **Editor:** **Visual Studio Code** (with the *Remote - WSL* extension if working on Windows).

---

## 2. Environment Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/mahmoudmohamed05/mini-rag-app.git](https://github.com/mahmoudmohamed05/mini-rag-app.git)
   cd mini-rag-app
   ```

2. **Create and activate an isolated Conda environment:**
   ```bash
   conda create -n mini-rag-app python=3.8 -y
   conda activate mini-rag-app
   ```

3. **Install required dependencies (once `requirements.txt` is available):**
   ```bash
   pip install -r requirements.txt
   ```

---

## 3. Configuration & Secrets Management
- **Environment Variables:** Never commit API keys or sensitive credentials to the repository.
- **Setup `.env`:** Copy the example file (once added) and fill in your credentials (such as `OPENAI_API_KEY`):
  ```bash
  cp .env.example .env
  ```
- All local `.env` files, virtual environments, and cache folders are automatically excluded via `.gitignore`.

---

## 4. Git Workflow & Branching Rules
To keep the codebase organized and conflict-free, follow this workflow before starting any new task:

1. **Sync `master` before creating a branch:**
   ```bash
   git checkout master
   git pull origin master
   ```

2. **Create or switch to a feature branch:**
   ```bash
   git checkout -b <branch-name>
   ```

3. **Commit and push changes regularly:**
   ```bash
   git add .
   git commit -m "Clear description of changes"
   git push -u origin <branch-name>
   ```

---

## 5. Project Structure
In progress — modular directories for configuration, data ingestion, vector storage, retrieval pipelines, and LLM generation will be added incrementally across upcoming branches.

---

## 6. License
This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for full details.

## 4. Run the FastAPI server
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 5000
```
