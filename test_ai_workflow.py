
from automation_engine import generate_workflow
from ai_workflow_engine import analyse_workflow

workflow = generate_workflow(
    "Server A",
    "Python Version",
    "3.10",
    "3.12"
)

result = analyse_workflow(
    "Server A",
    "Python Version",
    "3.10",
    "3.12",
    workflow
)

print("\n===== MEMORYMESH AI WORKFLOW ANALYSIS =====\n")
print(result)
