
from automation_engine import (
    generate_workflow,
    display_workflow
)

workflow = generate_workflow(
    entity="Server A",
    attribute="Python Version",
    old_value="3.10",
    new_value="3.12"
)

display_workflow(workflow)
