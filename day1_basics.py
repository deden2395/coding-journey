project_name = "Network Upgrade"
tasks_completed = 7
tasks_total = 10
project_owner = "Dalton"
days_remaining = 12

completion_percent = (tasks_completed / tasks_total) * 100

print("Project:", project_name)
print("Owner:", project_owner)
print("Days Remaining:", days_remaining)
print("Progress:", completion_percent, "%")

if completion_percent >= 90:
    print("Status: On track")
elif completion_percent >= 75:
    print("Status: Slightly behind")
else:
    print("Status: At risk")
