# Guide-RAG: Quranic Guidance Through AI

An emotionally intelligent RAG (Retrieval Augmented Generation) system that provides Quranic verses and spiritual guidance based on your emotional state.

## 🌟 Features

- **Semantic Search**: Understands meaning and context, not just keywords
- **Emotion-Aware**: Provides appropriate guidance for sadness, happiness, anxiety, gratitude, and more
- **6,236 Verses**: Complete English translation of the Holy Quran from 114 Surahs
- **Local Embeddings**: Privacy-focused with sentence-transformers (no external API for search)
- **Fast Retrieval**: Milvus vector database for sub-second search
- **Compassionate AI**: Llama 3.3 (via Groq) provides contextual spiritual comfort

## 🏗️ Architecture

```
User Emotion → Local Embeddings → Milvus Vector DB → Top 3 Verses → Groq LLM → Guided Response
```

**Tech Stack:**
- **Vector DB**: Milvus (Docker)
- **Embeddings**: sentence-transformers (all-MiniLM-L6-v2)
- **LLM**: Llama 3.3-70B (Groq API)
- **Language**: Python 3.10+

## 🚀 Quick Start

### Prerequisites
- Docker Desktop
- Python 3.10+
- Groq API Key (free at [console.groq.com](https://console.groq.com))

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/Guide-RAG.git
cd Guide-RAG
```

2. **Create virtual environment**
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
# Create .env file
echo GROQ_API_KEY=your_groq_api_key_here > .env
```

5. **Start Milvus**
```bash
cd milvus
docker compose up -d
cd ..
```

6. **Build the index** (one-time setup)
```bash
python embeddings/build_index.py
```

7. **Run the chatbot**
```bash
python main.py
```

## 💬 Usage Examples

```
> I am feeling very sad and lost

Surah 94 (Ash-Sharh), Ayah 5-6

"Indeed, with hardship comes ease. Indeed, with hardship comes ease."

This powerful reminder assures you that your current difficulty is temporary. 
Allah promises that relief will come. Stay patient and trust in His mercy.
```

```
> I'm so happy and grateful today

Surah 14 (Ibrahim), Ayah 7

"If you are grateful, I will surely increase you [in favor]"

Your happiness is a blessing from Allah. Express gratitude and He will 
increase His blessings upon you. Continue to remember Him in times of joy.
```

## 🧪 Testing

Test the RAG system components:
```bash
python test_rag.py
```

This verifies:
- ✓ Milvus connection
- ✓ Embedding model functionality
- ✓ Semantic search with various emotions

## 📁 Project Structure

```
Guide-RAG/
├── data/
│   └── quran_en.json          # Complete Quran in English
├── embeddings/
│   └── build_index.py         # Index builder for Milvus
├── milvus/
│   └── docker-compose.yml     # Milvus configuration
├── rag/
│   ├── llm.py                 # Groq LLM wrapper
│   ├── retriever.py           # Milvus search wrapper
│   └── rag_chain.py           # Orchestration logic
├── main.py                    # CLI application
├── test_rag.py                # Testing script
├── download_data.py           # Quran data downloader
├── requirements.txt           # Python dependencies
└── README.md
```

## ⚙️ Configuration

### Emotion-Specific Guidance

The system provides tailored responses:
- **Sadness/Grief** → Hope, mercy, "hardship brings ease"
- **Happiness/Joy** → Gratitude, remembrance of blessings
- **Anxiety/Worry** → Reassurance, trust in Allah's plan
- **Anger** → Patience, forgiveness, self-control
- **Loneliness** → Reminder that Allah is always near

### Customization

Edit `rag/rag_chain.py` to modify:
- Number of verses retrieved (default: 3)
- Response style and length
- Emotion-specific guidelines

## 🛠️ Maintenance

### Rebuild Index
If you update the Quran data or want to change embedding models:
```bash
python embeddings/build_index.py
```

### Database Management
```bash
# Stop Milvus
cd milvus && docker compose down

# Restart Milvus
cd milvus && docker compose up -d

# View Milvus logs
docker logs milvus
```

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- Additional language support
- Web interface
- Mobile app
- More emotional categories
- Hadith integration

## 📝 License

MIT License - feel free to use this project for personal or educational purposes.

## 🙏 Acknowledgments

- Quran translation data from [github.com/risan/quran-json](https://github.com/risan/quran-json)
- Milvus vector database
- Groq for providing fast LLM inference
- sentence-transformers for embedding models

## ⚠️ Disclaimer

This tool is meant to provide spiritual comfort and guidance. For serious religious questions or mental health concerns, please consult qualified religious scholars or mental health professionals.

---

**Built with 💚 to bring comfort through the words of the Holy Quran**
