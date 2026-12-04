
from local_ai_engine import ask_memorymesh_ai


def analyse_workflow(
    entity,
    attribute,
    old_value,
    new_value,
    workflow
):

    workflow_details = "\n".join(
        [
            f"Step {task['step']}: {task['task']} "
            f"- Status: {task['status']}"
            for task in workflow
        ]
    )

    question = f"""
You are MemoryMesh AI's intelligent workflow analysis engine.

Analyse this proposed IT workflow.

Entity: {entity}
Attribute: {attribute}
Previous Value: {old_value}
Proposed New Value: {new_value}

PROPOSED WORKFLOW:
{workflow_details}

Provide the following:

1. Workflow Summary
2. Purpose of Each Step
3. Potential Risks
4. Missing Safety Checks
5. Recommended Improvements
6. Approval Recommendation:
   - Approve after verification
   - Request changes
   - Reject
7. Priority: Low, Medium, or High

Rules:
- Do not claim that tasks have been executed.
- Do not modify the database.
- Do not approve the workflow automatically.
- Identify uncertain risks clearly.
- The administrator makes the final decision.
"""

    return ask_memorymesh_ai(question)
