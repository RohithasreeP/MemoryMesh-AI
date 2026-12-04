
from automation_engine import (
    generate_workflow,
    display_workflow,
    approve_workflow
)

workflow = generate_workflow(
    entity="Server A",
    attribute="Python Version",
    old_value="3.10",
    new_value="3.12"
)

print("\nBEFORE APPROVAL")
display_workflow(workflow)

print("\nADMINISTRATOR APPROVAL")

decision = True

result = approve_workflow(workflow, decision)

print(result)

print("\nAFTER APPROVAL")
display_workflow(workflow)
