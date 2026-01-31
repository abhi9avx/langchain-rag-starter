# 🤖 LangChain RAG Demo

<div align="center">
  <img src="rag_diagram.png" alt="RAG Architecture" width="100%">
</div>

This project demonstrates a **Retrieval-Augmented Generation (RAG)** system built with **Python**, utilizing **LangChain** for orchestration, **FAISS** for vector storage, and **OpenAI** for embeddings and generation.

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

### High-Level Design (HLD)

```mermaid
graph TD
    subgraph Injection_Phase
    Docs[Raw Documents] -->|1. Embed| EmbedModel["OpenAI Embeddings"]
    EmbedModel -->|2. Vectorize| Vectors[Vector Representations]
    Vectors -->|3. Index| VectorDB[("FAISS Vector Store")]
    end
    
    subgraph Query_Phase
    User([User Query]) -->|4. Search| VectorDB
    VectorDB -->|5. Retrieve Context| Chain[RetrievalQA Chain]
    Chain -->|"6. Prompt (Context + Query)"| LLM["ChatOpenAI (GPT)"]
    LLM -->|7. Generate| Answer([Final Answer])
    end
    
    style VectorDB fill:#2496ED,stroke:#333,stroke-width:2px,color:white
    style LLM fill:#8E75B2,stroke:#333,stroke-width:2px,color:white
    style EmbedModel fill:#ff9900,stroke:#333,stroke-width:2px,color:white
```

### Low-Level Design (LLD)

```mermaid
classDiagram
    direction TB
    
    class RAG_Demo_Script {
        +list documents()
        +main()
    }

    class LangChain_Components {
        +OpenAIEmbeddings
        +FAISS
        +ChatOpenAI
        +RetrievalQA
    }

    class External_Services {
        +OpenAI API (Embeddings)
        +OpenAI API (Chat Completion)
    }

    RAG_Demo_Script --> LangChain_Components : Imports & Initializes
    LangChain_Components --> External_Services : Makes API Calls
    
    note for RAG_Demo_Script "1. Defines static documents<br/>2. Creates Vector Store from texts<br/>3. Configures ChatOpenAI<br/>4. Runs RetrievalQA chain"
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
