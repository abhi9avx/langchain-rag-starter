# 🤖 LangChain RAG Demo

![RAG Architecture](rag_diagram.png)

A simple **Retrieval-Augmented Generation** implementation using LangChain, FAISS, and OpenAI.

## 🚀 Quick Start

```bash
# 1. Setup
./setup.sh

# 2. Activate environment
source venv/bin/activate

# 3. Set API key
export OPENAI_API_KEY="your-openai-api-key"

# 4. Run
python rag_demo.py
```

## 📦 What You Need

- Python 3.8+
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

## 🏗️ Architecture

### High-Level Design

```
Documents → Embeddings → FAISS Vector Store
                              ↓
User Query → Similarity Search → Retrieve Context → GPT → Answer
```

### Components

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Embeddings | OpenAI text-embedding-ada-002 | Convert text to vectors |
| Vector DB | FAISS | Fast similarity search |
| LLM | GPT-3.5-turbo | Generate answers |
| Framework | LangChain | Orchestrate RAG pipeline |

### How It Works

```
┌─────────────────────────────────────────────────┐
│                 RAG PIPELINE                    │
├─────────────────────────────────────────────────┤
│                                                 │
│  1. Documents → Embeddings (1536-dim vectors)   │
│  2. Store in FAISS index                        │
│  3. Query → Embed → Search similar docs         │
│  4. Retrieved context + Query → GPT             │
│  5. GPT generates contextual answer             │
│                                                 │
└─────────────────────────────────────────────────┘
```

## 📊 Example Output

```
--- RAG Demo ---

Q: Where is the Eiffel Tower?
A: The Eiffel Tower is in Paris.

Q: How long is the Great Wall of China?
A: The Great Wall of China is over 13,000 miles long.

Q: How tall is Mount Everest?
A: Mount Everest is 8,848 meters tall.
```

## 📁 Project Structure

```
langchain-rag-starter/
├── rag_demo.py          # Main code (40 lines)
├── requirements.txt     # Dependencies
├── setup.sh            # Automated setup
├── README.md           # This file
├── LICENSE             # MIT License
├── .env.example        # API key template
├── .gitignore          # Git ignore
└── venv/               # Virtual environment
```

## ⚙️ Customization

### Add Your Documents

```python
documents = [
    "Your document text here...",
    "Another document...",
]
```

### Change Model

```python
llm = ChatOpenAI(model="gpt-4", temperature=0)
```

### Adjust Temperature

```python
llm = ChatOpenAI(temperature=0.7)  # More creative
```

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| Module not found | `pip install -r requirements.txt` |
| No API key | Set `OPENAI_API_KEY` environment variable |
| Python not found | Use `python3` instead of `python` |

## 📚 Learn More

- [LangChain Docs](https://python.langchain.com/)
- [FAISS Guide](https://github.com/facebookresearch/faiss)
- [OpenAI API](https://platform.openai.com/docs)

## 📄 License

MIT License - see [LICENSE](LICENSE) file

---

**Built with ❤️ by Abhinav**
