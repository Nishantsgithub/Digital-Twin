# 🚀 Digital Twin – Agentic AI Clone of Myself

An agentic AI-powered Digital Twin built using OpenAI, RAG, ChromaDB, Gradio, embeddings, and tool calling.

This project creates a conversational AI version of myself that can:
- remember contextual information using semantic retrieval,
- reason using personality-grounded memory,
- respond naturally like a real person,
- and autonomously execute tools such as notifications and dice rolling.

The goal was not to build a generic chatbot, but to create an AI system that genuinely feels human, opinionated, witty, contextual, and authentic.

---

# ✨ Features

- 🧠 RAG-based memory system using ChromaDB
- 🔎 Semantic search with OpenAI embeddings
- 💬 Human-like conversational responses
- 🎭 Personality-grounded digital twin behavior
- 🛠️ Tool calling support using OpenAI tools/functions
- 🔔 Real-world actions via notifications
- 🎲 Dice rolling and agentic tool execution
- 📚 Multi-document contextual retrieval
- 🌐 Gradio chat interface
- ☁️ Deployable on Hugging Face Spaces

---

# 🏗️ Tech Stack

- Python
- OpenAI API
- GPT-4.1-mini
- OpenAI Embeddings (`text-embedding-3-small`)
- ChromaDB
- Gradio
- NumPy
- Scikit-learn

---

# 🧠 How It Works

The system works in multiple stages:

1. Personal documents are chunked intelligently with overlap.
2. Chunks are converted into embeddings using OpenAI embeddings.
3. Embeddings are stored inside ChromaDB.
4. User queries are embedded at runtime.
5. Relevant memory chunks are retrieved semantically.
6. Retrieved context is injected into the system prompt.
7. GPT generates personality-grounded responses.
8. If needed, the model autonomously executes tools.

---

# 🛠️ Example Capabilities

- Answer questions about personality, education, interests, and experiences
- Maintain conversational realism and humor
- Trigger notifications when unknown information is encountered
- Retrieve semantically relevant memories dynamically
- Perform tool calls during conversation

---

# 📸 Demo

Hugging Face Deployment:  
https://huggingface.co/spaces/niishantx/digital-twin

---

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Nishantsgithub/Digital-Twin.git
cd Digital-Twin
