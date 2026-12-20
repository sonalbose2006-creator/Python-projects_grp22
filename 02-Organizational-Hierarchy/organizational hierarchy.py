# PART 1: DATA SETUP
root_id = "E01"
unassigned_tasks = []

org = {
    "E01": {
        "name": "Sonal",
        "designation": "Director",
        "supervisor": None,
        "subordinates": ["E02", "E03"],
        "skills": ["Management", "Strategy"],
        "workload": 10,
        "max_capacity": 40,
        "available": True,
        "tasks": [
            {"id": "T01", "title": "Annual Plan", "hours": 10, "skill": "Strategy"}
        ]
    },
    "E02": {
        "name": "Soumojit",
        "designation": "Engineering Head",
        "supervisor": "E01",
        "subordinates": ["E04"],
        "skills": ["Management", "Python"],
        "workload": 20,
        "max_capacity": 40,
        "available": True,
        "tasks": [
            {"id": "T02", "title": "Code Review", "hours": 20, "skill": "Python"}
        ]
    },
    "E03": {
        "name": "Soumyadip",
        "designation": "Operations Head",
        "supervisor": "E01",
        "subordinates": ["E06"],
        "skills": ["Management", "Analytics", "Quantum"],
        "workload": 25,
        "max_capacity": 40,
        "available": True,
        "tasks": [
            {"id": "T03", "title": "Ops Budget", "hours": 10, "skill": "Management"},
            {"id": "T04", "title": "Quantum Audit", "hours": 15, "skill": "Quantum"}
        ]
    },
    "E04": {
        "name": "Soumyajit",
        "designation": "Team Lead",
        "supervisor": "E02",
        "subordinates": ["E05"],
        "skills": ["Python", "SQL"],
        "workload": 25,
        "max_capacity": 40,
        "available": True,
        "tasks": [
            {"id": "T05", "title": "DB Setup", "hours": 25, "skill": "SQL"}
        ]
    },
    "E05": {
        "name": "Hiya",
        "designation": "Developer",
        "supervisor": "E04",
        "subordinates": [],
        "skills": ["Python", "SQL"],
        "workload": 48,
        "max_capacity": 40,
        "available": True,
        "tasks": [
            {"id": "T08", "title": "Bug Fixes", "hours": 10, "skill": "Python"},
            {"id": "T07", "title": "SQL Queries", "hours": 18, "skill": "SQL"},
            {"id": "T06", "title": "Backend API", "hours": 20, "skill": "Python"}
        ]
    },
    "E06": {
        "name": "Swati",
        "designation": "Ops Analyst",
        "supervisor": "E03",
        "subordinates": [],
        "skills": ["Analytics", "Management"],
        "workload": 15,
        "max_capacity": 40,
        "available": True,
        "tasks": [
            {"id": "T09", "title": "KPI Report", "hours": 15, "skill": "Analytics"}
        ]
    }
}

# PART 2: MAIN INTERACTIVE MENU
while True:
    print("\n========================================================")
    print("   ORGANIZATIONAL HIERARCHY & WORKLOAD SYSTEM")
    print("========================================================")
    print("1. Print Organizational Hierarchy (Textual Tree)")
    print("2. Inspect Employee (Capacity, Skills, Tasks, Supervisor)")
    print("3. Find All Subordinates & Total Workload Under a Supervisor")
    print("4. Find Full Chain of Supervisors (Reporting Chain)")
    print("5. View Department-wise Workload & Overloaded Employees")
    print("6. Mark Employee Unavailable / Available")
    print("7. Redistribute Workload (Interactive Recommendation)")
    print("8. Transfer Employee (Cycle Prevention & Promotion Guard)")
    print("9. Find Nearest Common Supervisor of Two Employees")
    print("0. Exit")
    print("========================================================")

    choice = input("Enter your choice (0-9): ").strip()

    # OPTION 0: EXIT
    if choice == "0":
        print("Exiting system. Goodbye!")
        break

    # OPTION 1: PRINT HIERARCHY
    elif choice == "1":
        print("\n--- UPDATED ORGANIZATIONAL HIERARCHY ---")
        to_print = [[root_id, 0]]

        while len(to_print) > 0:
            item = to_print.pop()
            emp_id = item[0]
            level = item[1]
            emp = org[emp_id]

            status = "Available"
            if emp["available"] == False:
                status = "UNAVAILABLE"

            indent = "    " * level
            print(indent + "|-- " + emp_id + " (" + emp["name"] + " - " + emp["designation"] + ") [" +
                  str(emp["workload"]) + "/" + str(emp["max_capacity"]) + "h | " + status + "]")

            subs = emp["subordinates"]
            for i in range(len(subs) - 1, -1, -1):
                to_print.append([subs[i], level + 1])

    # OPTION 2: INSPECT EMPLOYEE
    elif choice == "2":
        emp_id = input("Enter Employee ID (e.g., E05): ").strip().upper()
        if emp_id not in org:
            print("Employee not found!")
            continue

        emp = org[emp_id]
        print("\nID:", emp_id, "| Name:", emp["name"], "| Role:", emp["designation"])
        print("Immediate Supervisor:", emp["supervisor"])
        print("Available:", emp["available"])
        print("Skills:", emp["skills"])
        print("Workload:", emp["workload"], "/", emp["max_capacity"], "hours")

        if emp["workload"] > emp["max_capacity"]:
            print("STATUS: OVERLOADED by", emp["workload"] - emp["max_capacity"], "hours!")
        else:
            print("STATUS: OK. Free capacity:", emp["max_capacity"] - emp["workload"], "hours.")

        print("Assigned Tasks:")
        if len(emp["tasks"]) == 0:
            print("  None")
        for task in emp["tasks"]:
            print("  -", task["id"], ":", task["title"], "(", task["hours"], "hrs | Skill:", task["skill"], ")")

    # OPTION 3: SUBORDINATES & SUBTREE WORKLOAD
    elif choice == "3":
        emp_id = input("Enter Supervisor ID (e.g., E02): ").strip().upper()
        if emp_id not in org:
            print("Employee not found!")
            continue

        subordinates = []
        to_check = []

        for sub in org[emp_id]["subordinates"]:
            to_check.append(sub)

        while len(to_check) > 0:
            person = to_check.pop(0)
            subordinates.append(person)
            for sub in org[person]["subordinates"]:
                to_check.append(sub)

        sub_load = 0
        for sub in subordinates:
            sub_load = sub_load + org[sub]["workload"]

        total_load = org[emp_id]["workload"] + sub_load

        print("\nAll Subordinates of", emp_id, "(" + org[emp_id]["name"] + "):", subordinates)
        print("Subordinates-Only Workload:", sub_load, "hours")
        print("Total Unit Workload (including", emp_id + "):", total_load, "hours")

    # OPTION 4: CHAIN OF SUPERVISORS
    elif choice == "4":
        emp_id = input("Enter Employee ID (e.g., E05): ").strip().upper()
        if emp_id not in org:
            print("Employee not found!")
            continue

        chain = []
        current = org[emp_id]["supervisor"]

        while current != None:
            chain.append(current + " (" + org[current]["name"] + " - " + org[current]["designation"] + ")")
            current = org[current]["supervisor"]

        if len(chain) == 0:
            print(emp_id, "is the Director and has no supervisors.")
        else:
            print("Employee Reporting Chain:", " -> ".join(chain))

    # OPTION 5: DEPARTMENT WORKLOAD & OVERLOADED EMPLOYEES
    elif choice == "5":
        print("\n--- DEPARTMENT-WISE WORKLOAD ---")
        for dept_head in org[root_id]["subordinates"]:
            dept_total = org[dept_head]["workload"]
            to_check = []
            for sub in org[dept_head]["subordinates"]:
                to_check.append(sub)

            while len(to_check) > 0:
                person = to_check.pop(0)
                dept_total = dept_total + org[person]["workload"]
                for sub in org[person]["subordinates"]:
                    to_check.append(sub)

            print(" ", org[dept_head]["designation"], "(" + dept_head + " - " + org[dept_head]["name"] + "):", dept_total, "hours")

        print("\n--- OVERLOADED EMPLOYEES ---")
        found_overloaded = False
        for emp_id in org:
            emp = org[emp_id]
            if emp["workload"] > emp["max_capacity"]:
                found_overloaded = True
                excess = emp["workload"] - emp["max_capacity"]
                print(" ", emp_id, "(" + emp["name"] + "):", emp["workload"], "/", emp["max_capacity"], "hrs | Excess: +" + str(excess) + "h")

        if found_overloaded == False:
            print("  None! All employees are within their capacity.")

    # OPTION 6: TOGGLE AVAILABILITY
    elif choice == "6":
        emp_id = input("Enter Employee ID to toggle availability (e.g., E03): ").strip().upper()
        if emp_id not in org:
            print("Employee not found!")
            continue

        if org[emp_id]["available"] == True:
            org[emp_id]["available"] = False
            print(emp_id, "(" + org[emp_id]["name"] + ") is now UNAVAILABLE.")
        else:
            org[emp_id]["available"] = True
            print(emp_id, "(" + org[emp_id]["name"] + ") is now AVAILABLE.")

    # OPTION 7: INTERACTIVE WORKLOAD REDISTRIBUTION
    elif choice == "7":
        report = []

        for emp_id in org:
            emp = org[emp_id]

            if emp["available"] == True and emp["workload"] <= emp["max_capacity"]:
                continue

            reason = "UNAVAILABLE"
            if emp["available"] == True:
                reason = "OVERLOADED (" + str(emp["workload"]) + "/" + str(emp["max_capacity"]) + "h)"

            print("\n--------------------------------------------------------")
            print("Checking", emp_id, "(" + emp["name"] + ") -> Status:", reason)
            print("--------------------------------------------------------")

            remaining_tasks = []

            for task in emp["tasks"]:
                if emp["available"] == True and emp["workload"] <= emp["max_capacity"]:
                    remaining_tasks.append(task)
                    continue

                print("\nTask to reassign:", task["id"], "-", task["title"],
                      "|", task["hours"], "hrs | Skill needed:", task["skill"])

                eligible = []
                best_person = None
                most_free_hours = -1

                for other_id in org:
                    other = org[other_id]
                    if other_id == emp_id or other["available"] == False:
                        continue

                    free_hours = other["max_capacity"] - other["workload"]

                    if task["skill"] in other["skills"] and free_hours >= task["hours"]:
                        eligible.append(other_id)
                        if free_hours > most_free_hours:
                            most_free_hours = free_hours
                            best_person = other_id

                if len(eligible) == 0:
                    print("  -> No eligible coworker found (missing skill or capacity).")
                    if emp["available"] == False:
                        emp["workload"] = emp["workload"] - task["hours"]
                        unassigned_tasks.append({
                            "id": task["id"],
                            "title": task["title"],
                            "hours": task["hours"],
                            "skill": task["skill"],
                            "from": emp_id + " (" + emp["name"] + ")"
                        })
                    else:
                        remaining_tasks.append(task)
                        print("  -> Task remains with", emp_id, "(" + emp["name"] + ") [still overloaded].")
                    continue

                print("  Eligible coworkers:")
                for cand_id in eligible:
                    cand = org[cand_id]
                    free = cand["max_capacity"] - cand["workload"]
                    tag = ""
                    if cand_id == best_person:
                        tag = "  <-- RECOMMENDED (Most Free Hours)"
                    print("   *", cand_id, "(" + cand["name"] + ") | Free:", free, "hrs" + tag)

                while True:
                    chosen = input("  Enter Employee ID to assign (Enter = " + best_person + ", or type SKIP): ").strip().upper()
                    if chosen == "":
                        chosen = best_person
                        break
                    if chosen == "SKIP" or chosen in eligible:
                        break
                    print("  Invalid input! Please type one of", eligible, "or SKIP.")

                if chosen == "SKIP":
                    print("  -> Skipped! Task was not moved.")
                    if emp["available"] == False:
                        emp["workload"] = emp["workload"] - task["hours"]
                        unassigned_tasks.append({
                            "id": task["id"],
                            "title": task["title"],
                            "hours": task["hours"],
                            "skill": task["skill"],
                            "from": emp_id + " (" + emp["name"] + ")"
                        })
                    else:
                        remaining_tasks.append(task)
                        print("  -> Task remains with", emp_id, "(" + emp["name"] + ").")
                else:
                    org[chosen]["tasks"].append(task)
                    org[chosen]["workload"] = org[chosen]["workload"] + task["hours"]
                    emp["workload"] = emp["workload"] - task["hours"]

                    msg = task["id"] + " (" + task["title"] + ", " + str(task["hours"]) + "h) moved: " + emp_id + " (" + emp["name"] + ") -> " + chosen + " (" + org[chosen]["name"] + ")"
                    report.append(msg)
                    print("  -> ASSIGNED to", chosen, "(" + org[chosen]["name"] + ")!",
                          emp["name"] + "'s workload is now", str(emp["workload"]) + "/" + str(emp["max_capacity"]) + "h.")

            emp["tasks"] = remaining_tasks

        print("\n--- FINAL TASK REDISTRIBUTION REPORT ---")
        if len(report) == 0:
            print("  No tasks were redistributed.")
        for line in report:
            print(" ", line)

        print("\n--- UNASSIGNED TASKS (BACKLOG) ---")
        if len(unassigned_tasks) == 0:
            print("  None")
        for u in unassigned_tasks:
            print("  -", u["id"], ":", u["title"], "|", u["hours"], "hrs | Skill:", u["skill"], "| From:", u["from"])

        print("\n--- REMAINING OVERLOADED EMPLOYEES ---")
        still_overloaded = False
        for emp_id in org:
            emp = org[emp_id]
            if emp["workload"] > emp["max_capacity"]:
                still_overloaded = True
                print("  -", emp_id, "(" + emp["name"] + ") is still overloaded:", emp["workload"], "/", emp["max_capacity"], "hrs")
        if still_overloaded == False:
            print("  None! All available employees are within capacity.")

    # OPTION 8: TRANSFER EMPLOYEE
    elif choice == "8":
        emp_id = input("Enter Employee ID to transfer (e.g., E05 or E02): ").strip().upper()
        new_sup = input("Enter New Supervisor ID (e.g., E01, E02, or E05): ").strip().upper()

        if emp_id not in org or new_sup not in org:
            print("Error: Invalid Employee ID or Supervisor ID.")
            continue
        if emp_id == root_id:
            print("Rejected: Cannot transfer the Director (root).")
            continue
        if emp_id == new_sup:
            print("Rejected: An employee cannot report to themselves.")
            continue
        if org[emp_id]["supervisor"] == new_sup:
            print("No change needed:", emp_id, "already reports to", new_sup + ".")
            continue

        is_cycle = False
        current = new_sup
        while current != None:
            if current == emp_id:
                is_cycle = True
                break
            current = org[current]["supervisor"]

        if is_cycle == True:
            print("REJECTED: Transferring", emp_id, "under", new_sup, "creates a circular reporting relationship!")
            continue

        emp_level = 0
        current = org[emp_id]["supervisor"]
        while current != None:
            emp_level = emp_level + 1
            current = org[current]["supervisor"]

        new_sup_level = 0
        current = org[new_sup]["supervisor"]
        while current != None:
            new_sup_level = new_sup_level + 1
            current = org[current]["supervisor"]

        new_level = new_sup_level + 1
        levels_jumped = emp_level - new_level

        if levels_jumped > 1:
            print("REJECTED: Unreasonable promotion!", emp_id, "(" + org[emp_id]["name"] + ") is at Level",
                  emp_level, "and cannot jump", levels_jumped, "levels up to Level", new_level, "in one step.")
            print("Hint: An employee can only be promoted by 1 level at a time.")
            continue

        old_sup = org[emp_id]["supervisor"]
        org[old_sup]["subordinates"].remove(emp_id)
        org[emp_id]["supervisor"] = new_sup
        org[new_sup]["subordinates"].append(emp_id)

        if levels_jumped == 1:
            print("PROMOTED:", emp_id, "(" + org[emp_id]["name"] + ") moved up 1 level (Level",
                  emp_level, "-> Level", new_level, ") and now reports to", new_sup, "(" + org[new_sup]["name"] + ").")
        else:
            print("TRANSFERRED:", emp_id, "(" + org[emp_id]["name"] + ") now reports to",
                  new_sup, "(" + org[new_sup]["name"] + ").")

    # OPTION 9: NEAREST COMMON SUPERVISOR
    elif choice == "9":
        emp1 = input("Enter First Employee ID (e.g., E05): ").strip().upper()
        emp2 = input("Enter Second Employee ID (e.g., E06): ").strip().upper()

        if emp1 not in org or emp2 not in org:
            print("Error: One or both Employee IDs not found.")
            continue

        if emp1 == emp2:
            common_sup = org[emp1]["supervisor"]
            if common_sup == None:
                print(emp1, "(" + org[emp1]["name"] + ") is the Director and has no supervisor.")
            else:
                print("Nearest Supervisor of", emp1, "is:",
                      common_sup, "(" + org[common_sup]["name"] + " - " + org[common_sup]["designation"] + ")")
            continue

        ancestors_1 = []
        current = emp1
        while current != None:
            ancestors_1.append(current)
            current = org[current]["supervisor"]

        common_sup = None
        current = emp2
        while current != None:
            if current in ancestors_1:
                common_sup = current
                break
            current = org[current]["supervisor"]

        print("Nearest Common Supervisor of", emp1, "and", emp2, "is:",
              common_sup, "(" + org[common_sup]["name"] + " - " + org[common_sup]["designation"] + ")")

    else:
        print("Invalid choice. Please enter a number between 0 and 9.")