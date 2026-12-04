
import os
from dotenv import load_dotenv
from openai import OpenAI

from memory_engine import display_memories

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OpenAI API key not found in .env")

client = OpenAI(api_key=api_key)


def ask_memorymesh_ai(question):

    memories = display_memories()

    if not memories:
        return "No stored memories available."

    memory_context = "\n".join(
        [
            f"Entity: {m['entity']} | "
            f"Attribute: {m['attribute']} | "
            f"Value: {m['value']} | "
            f"Status: {m['status']} | "
            f"Source: {m['source']}"
            for m in memories
        ]
    )

    response = client.responses.create(
        model="gpt-5.5",
        instructions="""
        You are MemoryMesh AI.

        Answer using only the supplied memory records.
        Prefer active records for current information.
        Use historical records for previous information.
        Never invent missing facts.
        Explain which stored information supports your answer.
        """,
        input=f"""
        MEMORY RECORDS:
        {memory_context}

        USER QUESTION:
        {question}
        """
    )

    return response.output_text
