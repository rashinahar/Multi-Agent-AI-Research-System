# 🔎 Multi-Agent AI Research System

An automated, 4-stage multi-agent research pipeline powered by **LangChain**, **Google Gemini**, and **Tavily**. Given any topic, the system searches the web for recent sources, scrapes the most relevant page for deeper context, drafts a structured research report, and critiques its own output.

Available as both an interactive **Streamlit web app** and a **CLI tool**.

---

## 🛠️ Tech Stack

`Python` • `LangChain` • `Google Gemini` • `Tavily API` • `BeautifulSoup4` • `Streamlit`

---

## 🧠 Architecture & Workflow

The pipeline executes four sequential stages:

```text
Topic ──▶ [1. Search Agent] ──▶ [2. Reader Agent] ──▶ [3. Writer Chain] ──▶ [4. Critic Chain]
             (Tavily API)        (BeautifulSoup)       (Structured Report)    (Score & Review)
```

---

## 📁 Project Structure

```text
├── app.py               # Streamlit web application
├── pipeline.py          # Standalone CLI research pipeline
├── agents.py            # LLM setup, Search/Reader agents, Writer/Critic chains
├── tools.py             # Custom LangChain tools (web_search, web_scrape)
├── requirements.txt     # Python dependencies
└── .env                 # Environment variables (not tracked in git)
```

---

## 🚀 Setup & Installation

### 1. Clone the repository
```bash
git clone [https://github.com/rashinahar/Multi-Agent-AI-Research-System.git](https://github.com/rashinahar/Multi-Agent-AI-Research-System.git)
cd Multi-Agent-AI-Research-System
```

### 2. Install dependencies
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

pip install -r requirements.txt
pip install streamlit
```

### 3. Configure environment variables
Create a `.env` file in the root directory and add your API keys:

```env
TAVILY_API_KEY="your_tavily_api_key"
GOOGLE_API_KEY="your_google_api_key"
```

---

## 💻 Usage

### Streamlit Web App (Recommended)
```bash
streamlit run app.py
```

### Command Line Interface
```bash
python pipeline.py
```

---

## 🔮 Future Improvements

- **Parallel Scraping:** Scrape and synthesize multiple top URLs simultaneously for richer coverage.
- **Self-Correction Loop:** Automatically pass the Critic's feedback back to the Writer to revise the report if the score falls below a threshold.
- **Export Options:** Support exporting final reports to PDF in addition to Markdown.
