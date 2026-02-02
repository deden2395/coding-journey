def project_status(project_name, tasks_completed, tasks_total, days_remaining):
    completion_percent = (tasks_completed / tasks_total) * 100

    if completion_percent >= 90:
        status = "Ready for delivery"
    elif completion_percent >= 75:
        status = "On track"
    else:
        status = "At risk"

    print("Project:", project_name)
    print("Completion:", round(completion_percent, 1), "%")
    print("Status:", status)
    if days_remaining < 5 and status != "Ready for delivery":
        print("Timeline risk")
    print("-" * 30)

    


project_status("Network Upgrade", 9, 10,6)
project_status("Office Move", 6, 10, 5)
project_status("Firewall Refresh", 3, 10, 1)
