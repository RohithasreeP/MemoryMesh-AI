
from local_ai_engine import ask_memorymesh_ai


def generate_ai_insight(insight):

    question = f"""
    You are the AI analysis engine of MemoryMesh AI.

    Analyse the following detected memory insight.

    Insight Type: {insight['type']}
    Title: {insight['title']}
    Details: {insight['details']}
    Existing Recommendation: {insight['recommendation']}

    Provide your analysis using these sections:

    1. What happened?
    2. Why is this important?
    3. Possible risks or impacts.
    4. Recommended actions.
    5. Priority: Low, Medium, or High.

    IMPORTANT:
    - Use the supplied memory information.
    - Do not invent technical facts.
    - Clearly identify uncertain risks.
    - Give practical IT operations recommendations.
    - Do not claim that an action has been performed.
    """

    return ask_memorymesh_ai(question)
