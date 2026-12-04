
import json
import urllib.request
import urllib.error

from memory_engine import display_memories

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen2.5:3b"


def ask_memorymesh_ai(question, conversation_history=None):
    memories = display_memories()

    if not memories:
        return "No stored memories available yet."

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

    messages = [
        {
            "role": "system",
            "content": f"""
You are MemoryMesh AI, an intelligent memory assistant.

Use the following stored records as your factual source:

{memory_context}

Rules:
1. Prefer active records for current information.
2. Use historical records for previous information.
3. Never invent missing facts.
4. If information is unavailable, say so clearly.
5. Explain which stored records support your answer.
6. Use previous conversation messages to understand follow-up questions.
7. Do not treat your previous answers as new database facts.
"""
        }
    ]

    if conversation_history:
        messages.extend(conversation_history[-10:])

    messages.append({
        "role": "user",
        "content": question
    })

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result["message"]["content"]

    except urllib.error.URLError as error:
        return "Could not connect to Ollama. Make sure it is running. " + str(error)

    except Exception as error:
        return "MemoryMesh AI error: " + str(error)
