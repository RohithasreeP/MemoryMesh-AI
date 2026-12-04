
from audit_logger import log_action, get_audit_logs

log_action(
    action="Memory Updated",
    entity="Server A",
    details="Python version changed from 3.10 to 3.12"
)

log_action(
    action="Workflow Approved",
    entity="Server A",
    details="Administrator approved the Python upgrade workflow"
)

print("\nMEMORYMESH AUDIT LOG")
print("----------------------")

for log in get_audit_logs():
    print(log)
