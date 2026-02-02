import csv


def get_status(completion_percent: float) -> str:
    if completion_percent >= 90:
        return "Ready for delivery"
    elif completion_percent >= 75:
        return "On track"
    else:
        return "At risk"


# ---- Phase A: setup (runs once) ----
total_projects = 0
ready_count = 0
on_track_count = 0
at_risk_count = 0
timeline_risks = []

# ---- Phase B: read + process CSV (loop runs many times) ----
with open("projects.csv", newline="") as csvfile:
    reader = csv.DictReader(csvfile)

    for row in reader:
        total_projects += 1

        project_name = row["project_name"]
        project_owner = row.get("owner", "").strip()  # handles missing column safely

        tasks_completed = int(row["tasks_completed"])
        tasks_total = int(row["tasks_total"])
        days_remaining = int(row["days_remaining"])

        completion_percent = (tasks_completed / tasks_total) * 100
        status = get_status(completion_percent)

        # Count statuses
        if status == "Ready for delivery":
            ready_count += 1
        elif status == "On track":
            on_track_count += 1
        else:
            at_risk_count += 1

        # Detail output (optional, but useful)
        print("Project:", project_name)
        print("Owner:", project_owner if project_owner else "(unassigned)")
        print("Completion:", round(completion_percent, 1), "%")
        print("Status:", status)
        print("Days Remaining:", days_remaining)

        # Timeline risk
        if days_remaining < 5 and status != "Ready for delivery":
            print("⚠️ Timeline risk")
            timeline_risks.append(project_name)

        # Owner warning
        if not project_owner:
            print("⚠️ Unassigned project owner")

        print("-" * 30)

# ---- Phase C: summary (runs once, AFTER the loop) ----
print("\n--- SUMMARY ---")
print("Total Projects:", total_projects)
print("Ready for delivery:", ready_count)
print("On track:", on_track_count)
print("At risk:", at_risk_count)

if timeline_risks:
    print("Projects with timeline risks:", ", ".join(timeline_risks))
else:
    print("Projects with timeline risks: None 🎉")



