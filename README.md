# 🤖 AI Customer Support Agent (LangGraph)

An intelligent AI-powered customer support chatbot built using LangGraph, LangChain, and Groq LLM.
The system dynamically classifies user queries and routes them to either a predefined FAQ system or a generative AI model for accurate responses.

---

## 🚀 Features

* 🔍 Intent Classification (FAQ vs Complex Query)
* 🔀 Dynamic Routing using LangGraph
* 📚 FAQ Retrieval from JSON
* 🧠 LLM-based Response Generation (Groq - Llama 3.1)
* ⚡ Real-time Chat Interface using Streamlit
* 🧩 Stateful Workflow for multi-step reasoning

---

## 🧠 Architecture

User Query → Intent Classifier →
➡ FAQ → Retrieve Answer
➡ Complex → LLM Response
→ Final Output

---

## 🛠️ Tech Stack

* Python
* LangGraph
* LangChain
* Groq API (Llama 3.1)
* Streamlit

---

## 📂 Project Structure

```
├── app.py
├── faq.json
├── requirements.txt
├── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```
git clone https://github.com/your-username/ai-customer-support-agent.git
cd ai-customer-support-agent
```

---

### 2. Create virtual environment

```
python -m venv .venv
.\.venv\Scripts\activate
```

---

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

### 4. Set API Key

Replace your Groq API key inside `app.py`:

```
groq_api_key="YOUR_API_KEY"
```

---

### 5. Run the application

```
python -m streamlit run app.py
```

---

## 💬 Example Queries

* What is your refund policy?
* How long does delivery take?
* Explain machine learning
* Help me with my order

---

## 📈 Future Enhancements

* 🔄 Chat history (memory)
* 🧠 LLM-based intent classification
* 🗄️ Database integration
* 🤖 Multi-agent system using LangGraph
* 🌐 Deployment (Render / AWS)

---

## 📌 Resume Highlight

Built a LangGraph-based AI Customer Support Agent with intent classification and dynamic routing between FAQ retrieval and LLM-based responses using Groq API.

---

## 👨‍💻 Author

Dheeraj Rawat
Github: https://github.com/dheerajrawat7

---

## ⭐ If you like this project, give it a star!
