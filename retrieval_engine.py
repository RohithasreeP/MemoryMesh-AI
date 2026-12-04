
from memory_engine import display_memories
from local_ai_engine import ask_memorymesh_ai


def answer_question(question):

    question = question.strip()

    if not question:
        return "Please enter a question."

    # Check whether memories exist in the database
    memories = display_memories()

    if not memories:
        return "No memories are stored yet. Please add memories first."

    try:
        # Send the question to your local Ollama AI
        # The AI engine uses the stored memories as its context.
        answer = ask_memorymesh_ai(question)

        if not answer:
            return "I could not generate an answer. Please try again."

        return answer

    except Exception as e:
        return f"Unable to process your question: {str(e)}"
