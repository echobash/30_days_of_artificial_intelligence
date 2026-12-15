<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:6a11cb,50:2575fc,100:00d2ff&height=200&section=header&text=30%20Days%20of%20AI&fontSize=60&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Learn%20AI%20concepts%20bit%20by%20bit%2C%20daily&descAlignY=58&descSize=18" alt="30 Days of AI" width="100%"/>

<p>
  <img src="https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.14"/>
  <img src="https://img.shields.io/badge/uv-package%20manager-DE5FE9?style=for-the-badge&logo=uv&logoColor=white" alt="uv"/>
  <img src="https://img.shields.io/badge/LangChain-1.7-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangChain"/>
  <img src="https://img.shields.io/badge/OpenAI-API-412991?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI"/>
</p>

<p>
  <img src="https://img.shields.io/badge/code%20style-black-000000?style=flat-square" alt="Code style: black"/>
  <img src="https://img.shields.io/badge/imports-isort-ef8336?style=flat-square" alt="Imports: isort"/>
  <img src="https://img.shields.io/github/last-commit/echobash/30_days_of_artificial_intelligence?style=flat-square&color=2575fc" alt="Last commit"/>
  <img src="https://img.shields.io/github/stars/echobash/30_days_of_artificial_intelligence?style=flat-square&color=f5c518" alt="Stars"/>
</p>

<p>
  <a href="https://echobash.com"><img src="https://img.shields.io/badge/🌐%20Website-echobash.com-ff6b6b?style=for-the-badge" alt="Website: echobash.com"/></a>
</p>

**🧠 One concept a day · 💻 Hands-on code · 🚀 30 days to AI confidence**

</div>

---

## ✨ What is this?

A hands-on, day-by-day journey into **artificial intelligence and LLM application development**. Each day covers one small, focused concept with runnable Python code, built with [**LangChain**](https://www.langchain.com/) and the [**OpenAI API**](https://platform.openai.com/).

> 💡 **The idea:** small daily steps beat cramming. Fifteen minutes a day adds up to real skills in a month.

---

## 🛠️ Tech Stack

| | Tool | Why |
|:-:|---|---|
| 🐍 | **Python 3.14** | The language for everything here |
| ⚡ | **uv** | Fast package and environment manager |
| 🦜 | **LangChain** | Framework for building LLM apps |
| 🤖 | **langchain-openai** | OpenAI models inside LangChain |
| 🔐 | **python-dotenv** | Loads API keys from a `.env` file |
| 🎨 | **black + isort** | Consistent formatting and import order |

---

## 🚀 Getting Started

### 1️⃣ Install uv

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2️⃣ Clone the repo

```sh
git clone git@github.com:echobash/30_days_of_artificial_intelligence.git
cd 30_days_of_artificial_intelligence
```

### 3️⃣ Install dependencies

```sh
uv sync
```

This creates a `.venv` with Python 3.14 and installs everything from `uv.lock`. If Python 3.14 isn't installed, uv downloads it for you.

### 4️⃣ Add your OpenAI API key

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=sk-your-key-here
```

> ⚠️ **Never commit your `.env` file.** It's already listed in `.gitignore`.

### 5️⃣ Run it

```sh
uv run main.py
```

You should see:

```text
Hello from 30-days-of-artificial-intelligence!
```

🎉 You're ready to go!

---

## 🗺️ Roadmap

<details open>
<summary><b>🟢 Week 1 · Foundations</b></summary>

- [ ] Day 1: Project setup with uv and your first LLM call
- [ ] Day 2: Prompts and prompt templates
- [ ] Day 3: Chat models and message types
- [ ] Day 4: Output parsers and structured output
- [ ] Day 5: Chains with LCEL
- [ ] Day 6: Streaming responses
- [ ] Day 7: Recap and mini project

</details>

<details>
<summary><b>🔵 Week 2 · Memory & Data</b></summary>

- [ ] Day 8: Conversation memory
- [ ] Day 9: Document loaders
- [ ] Day 10: Text splitters
- [ ] Day 11: Embeddings
- [ ] Day 12: Vector stores
- [ ] Day 13: Retrievers
- [ ] Day 14: Recap and mini project

</details>

<details>
<summary><b>🟣 Week 3 · RAG & Tools</b></summary>

- [ ] Day 15: Retrieval-augmented generation (RAG)
- [ ] Day 16: Improving RAG quality
- [ ] Day 17: Tool calling
- [ ] Day 18: Building custom tools
- [ ] Day 19: Agents
- [ ] Day 20: Agents with memory
- [ ] Day 21: Recap and mini project

</details>

<details>
<summary><b>🟠 Week 4+ · Building Real Apps</b></summary>

- [ ] Day 22: Multi-step workflows
- [ ] Day 23: Evaluating LLM outputs
- [ ] Day 24: Guardrails and safety
- [ ] Day 25: Cost and token management
- [ ] Day 26: Serving an LLM app as an API
- [ ] Day 27: Adding a simple UI
- [ ] Day 28: Final project, part 1
- [ ] Day 29: Final project, part 2
- [ ] Day 30: Wrap-up and what's next 🎓

</details>

> 📝 The roadmap is a plan and may change as the course grows. Ticked boxes mark finished days.

---

## 🧹 Code Style

Format the code before committing:

```sh
uv run isort .
uv run black .
```

---

## 📂 Project Structure

```text
30_days_of_artificial_intelligence/
├── 📄 main.py            # Entry point
├── ⚙️ pyproject.toml     # Project config and dependencies
├── 🔒 uv.lock            # Exact dependency versions
├── 🐍 .python-version    # Pins Python 3.14
├── 🙈 .gitignore
└── 📘 README.MD
```

---

## 🤝 Contributing

Found a bug or have an idea for a lesson? Open an issue or a pull request. Suggestions are welcome!

---

## 👋 Author

<div align="center">

**Built by [echobash](https://echobash.com)**

<a href="https://echobash.com"><img src="https://img.shields.io/badge/Visit-echobash.com-ff6b6b?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Visit echobash.com"/></a>
<a href="https://github.com/echobash"><img src="https://img.shields.io/badge/GitHub-echobash-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub: echobash"/></a>

</div>

---

<div align="center">

### ⭐ If this helps you learn, give it a star!

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00d2ff,50:2575fc,100:6a11cb&height=100&section=footer" alt="" width="100%"/>

</div>
