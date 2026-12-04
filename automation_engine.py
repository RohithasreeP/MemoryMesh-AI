
def generate_workflow(entity, attribute, old_value, new_value):

    workflow = []

    workflow.append({
        "step": 1,
        "task": f"Verify the new {attribute} for {entity}",
        "status": "Pending"
    })

    workflow.append({
        "step": 2,
        "task": f"Check compatibility with {new_value}",
        "status": "Pending"
    })

    workflow.append({
        "step": 3,
        "task": f"Review dependencies affected by {old_value} to {new_value}",
        "status": "Pending"
    })

    workflow.append({
        "step": 4,
        "task": "Prepare an implementation and rollback plan",
        "status": "Pending"
    })

    workflow.append({
        "step": 5,
        "task": "Obtain administrator approval before deployment",
        "status": "Waiting for Approval"
    })

    return workflow


def display_workflow(workflow):

    print("\nMEMORYMESH AUTOMATION WORKFLOW")
    print("--------------------------------")

    for task in workflow:
        print(f"\nStep {task['step']}: {task['task']}")
        print("Status:", task["status"])

def approve_workflow(workflow, approved):

    if approved:
        for task in workflow:
            task["status"] = "Approved"

        return "Workflow approved successfully!"

    else:
        for task in workflow:
            task["status"] = "Rejected"

        return "Workflow rejected by administrator!"
