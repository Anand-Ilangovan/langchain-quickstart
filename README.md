# LangChain Quickstart

A beginner-friendly introduction to LangChain — building a content generation 
chain using PromptTemplate, LLM, and OutputParser.

## What it does
- Takes any topic and target audience as input
- Generates a clear, engaging 3-sentence explanation
- Uses LangChain's chain syntax: Prompt → LLM → Parser

## Key Concepts Covered
- **PromptTemplate** — structured prompts with input variables
- **ChatGroq** — connecting LangChain to Groq's Llama 3 model
- **StrOutputParser** — parsing LLM response into clean text
- **Chain syntax** — combining components using the `|` pipe operator

## Tech Stack
- Python
- LangChain
- Groq API (Llama 3.3 70B)
- python-dotenv

## How to Run
1. Clone the repo
2. Create a `.env` file with your `GROQ_API_KEY`
3. Install dependencies: `pip install langchain langchain-groq langchain-core python-dotenv`
4. Run: `python main.py`
5. Enter any topic and audience when prompted
