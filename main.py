from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()

# Step 1 — Initialize the LLM
llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile"
)

# Step 2 — Create a Prompt Template
prompt = PromptTemplate(
    input_variables=["topic", "audience"],
    template="""You are an expert content writer.
Write a short 3 sentence explanation of {topic} for a {audience} audience.
Make it engaging and easy to understand."""
)

# Step 3 — Create Output Parser
parser = StrOutputParser()

# Step 4 — Chain them together (Prompt → LLM → Parser)
chain = prompt | llm | parser

# Step 5 — Run the chain
if __name__ == "__main__":
    print("=== LangChain Quickstart ===\n")

    # Example 1
    result1 = chain.invoke({
        "topic": "Retrieval Augmented Generation",
        "audience": "beginner"
    })
    print("Topic: RAG for Beginners")
    print(result1)
    print("\n" + "="*50 + "\n")

    # Example 2
    result2 = chain.invoke({
        "topic": "Vector Databases",
        "audience": "business executive"
    })
    print("Topic: Vector Databases for Executives")
    print(result2)
    print("\n" + "="*50 + "\n")

    # Example 3 — User input
    topic = input("Enter your own topic: ")
    audience = input("Enter target audience: ")
    result3 = chain.invoke({
        "topic": topic,
        "audience": audience
    })
    print(f"\nTopic: {topic} for {audience}")
    print(result3)