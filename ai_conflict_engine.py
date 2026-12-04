
from local_ai_engine import ask_memorymesh_ai


def analyse_memory_conflict(
    entity,
    attribute,
    old_value,
    new_value,
    source
):

    question = f"""
You are the AI conflict analysis engine of MemoryMesh AI.

Analyse the following memory conflict.

ENTITY: {entity}
ATTRIBUTE: {attribute}
PREVIOUS VALUE: {old_value}
NEW VALUE: {new_value}
INFORMATION SOURCE: {source}

Provide your analysis using these sections:

1. Conflict Summary
Explain what changed.

2. Comparison
Compare the previous and new values.

3. Possible Impact
Explain what could be affected by this change.
Do not invent technical facts.

4. Source Evaluation
Explain what should be verified about the information source.
Do not assume that the new source is automatically correct.

5. Recommendation
Choose one:
- Accept after verification
- Keep previous value
- Request administrator review

6. Priority
Choose Low, Medium, or High.

IMPORTANT RULES:
- Do not modify or update any database records.
- Do not assume the new value is correct.
- Clearly identify uncertainty.
- The final decision belongs to the administrator.
"""

    return ask_memorymesh_ai(question)
