# APPLICATION FEATURE ISSUE TRACKER

# Initial dataset: a nested list of dictionaries containing a list of notes per issue
# Keys: id (int), feature_name, source, severity, status, note
main_data = [
    {
        "id": 1001,
        "feature_name": "Checkout Voucher",
        "source": "QA Team",
        "severity": "High",
        "status": "Open",
        "note": [
            "Promo code failed to apply when e-wallet payment was selected"
        ]
    },
    {
        "id": 1002,
        "feature_name": "Push Notification",
        "source": "Customer Support",
        "severity": "Medium",
        "status": "In Progress",
        "note": [
            "Push notifications delayed by ~10 minutes for several users",
            "Under investigation by backend team",
        ]
    },
    {
        "id": 1003,
        "feature_name": "Profile Avatar Upload",
        "source": "User Feedback",
        "severity": "Low",
        "status": "Resolved",
        "note": [
            "PNG files above 2 MB previously failed to upload",
            "Fixed with a clear size limit and validation message",
        ]
    },
    {
        "id": 1004,
        "feature_name": "Search Filter",
        "source": "QA Team",
        "severity": "Medium",
        "status": "Open",
        "note": []
    },
    {
        "id": 1005,
        "feature_name": "Order History Export",
        "source": "Product Team",
        "severity": "High",
        "status": "In Progress",
        "note": [
            "Date columns shifted when exporting ranges longer than 3 months"
        ]
    },
]

length = 95 #length var that helps create title/table 


# Helper function: repeatedly ask a prompt for a yes/no confirmation and return a boolean
def confirm_yes_no(prompt):
    while True:
        ask = input(f"{prompt} (y/n): ").strip().lower()
    
        if ask == "y":
            return True
        elif ask == "n":
            return False
        else:
            print("\nPlease answer with 'y' or 'n'.")

# Helper Function: show the the data in table without note
def show_without_note(data):
    print(f'{"Issue ID":<15} | {"Feature Name":<25} | {"Source":<20} | {"Severity":<15} | {"Status":<15}')
    for i in range(len(data)):
        print(f'{data[i]["id"]:<15} | {data[i]["feature_name"]:<25} | {data[i]["source"]:<20} | {data[i]["severity"]:<15} | {data[i]["status"]:<15}')

# Helper Function: show issue detail
def print_issue_detail(item):
    print(f"\nID       : {item['id']}")
    print(f"Feature  : {item['feature_name']}")
    print(f"Source   : {item['source']}")
    print(f"Severity : {item['severity']}")
    print(f"Status   : {item['status']}")
    print("Notes    :")
    if item["note"] != []:
        for i in range(len(item["note"])):
            print(f'{i + 1}. {item["note"][i]}')
    else:
        print("No note.")
#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## READ MENU
def read_menu(data):
    while True:
        print("\n" + "READ MENU".center(length))
        print("=" * length)
        print("\n1. Show All Issues\n2. Search Issue by ID\n3. Search Issue by Severity\n4. Search Issue by Status\n5. Back")
        sub = input("Select option: ").strip()
        if sub == "1":
            show_all_issues(data)

        elif sub == "2":
            search_by_id(data)

        elif sub == "3":
            search_by_severity(data)

        elif sub == "4":
            search_by_status(data)

        elif sub == "5":
            return

        else:
            print("\nInvalid option. Choose between 1-5.")

       
# Function under read menu (1)
def show_all_issues(data):
    if data == []:
        print("\nNo issues found.")
        return

    print("=" * length)
    print("Show All Issues".center(length))
    print("=" * length)
    show_without_note(data)

    if confirm_yes_no("\nOpen issue details with notes"):
        search_by_id(data)
    return

# Function under read menu (2 and 1,2)
def search_by_id(data):
    while True:
        input_id = input(f"\nInput Issue ID: ").strip()

        if not input_id.isdigit():
            print("\nInvalid ID. Please enter numbers only (e.g., 1001).")
            continue

        issue_id = int(input_id)
        found = False

        for item in data:
            if item["id"] == issue_id:
                print_issue_detail(item)
                found = True
                break

        if found == False:
            print(f"\nIssue ID '{issue_id}' not found.")
            if confirm_yes_no("\nTry another Issue ID"):
                continue
            return

        if confirm_yes_no("\nView another Issue ID"):
            continue
        return

# Function under read menu (3)
def search_by_severity(data):
    while True:
        target_severity = input("\nInput Severity (Low / Medium / High / Critical): ").strip().lower()

        if target_severity == "low" or target_severity == "medium" or target_severity == "high" or target_severity == "critical":
            match = []
            for i in range(len(data)):
                if data[i]["severity"].strip().lower() == target_severity:
                    match.append(data[i])

            if match == []:
                print(f"\nNo issues found with severity '{target_severity}'.")
                if confirm_yes_no("\nTry another severity"):
                    continue
                return

            print("=" * length)
            print(f"Issues - {target_severity.capitalize()}".center(length))
            print("=" * length)
            show_without_note(match)

            if confirm_yes_no("\nOpen issue details with notes"):
                search_by_id(data)

            if confirm_yes_no("\nSearch another severity"):
                continue
            return
            
        else:
            print("\nInvalid input.")
            continue

# Function under read menu (4)
def search_by_status(data):
    while True:
        target_status = input("\nInput Status (Open / In Progress / Resolved / Closed): ").strip().lower()

        if target_status == "open" or target_status == "in progress" or target_status == "resolved" or target_status == "closed":
            match = []
            for i in range(len(data)):
                if data[i]["status"].strip().lower() == target_status:
                    match.append(data[i])

            if match == []:
                print(f"\nNo issues found with status '{target_status.title()}'.")
                if confirm_yes_no("\nTry another status"):
                    continue
                return

            print("=" * length)
            print(f"Issue with {target_status.title()} Status".center(length))
            print("=" * length)
            show_without_note(match)

            if confirm_yes_no("\nOpen issue details with notes"):
                search_by_id(data)

            if confirm_yes_no("\nSearch another status"):
                continue
            return
            
        else:
            print("\nInvalid input.")
            continue
 
#------------------------------------------------------------------------------------------------------------------------------------------------

# CREATE ISSUE / ADD NEW ISSUE
def create_issue(data):
    while True:
        # Automated ID
        if data == []:
            new_id = 1001
        else:
            max_id = data[0]["id"]
            for i in range(len(data)):
                if data[i]["id"] > max_id:
                    max_id = data[i]["id"]
            new_id = max_id + 1

        # Feature Name
        while True:
            print("\n" + "Issues in the Database".center(length))
            print("=" * length)
            show_without_note(data)

            print("\nPlease answer these questions to add a new issue in the database.")
            feature_name = input("\nInput Feature Name: ").strip()
            if feature_name.isdigit():
                print("\nFeature name cannot be number only (e.g., Login Page)")
            elif feature_name == "":
                print("\nFeature name cannot be empty.")
            else:
                break

        # Source
        while True:
            source = input("\nInput Source: ").strip()
            if source.isdigit():
                print("\nSource cannot be number only (e.g., Product Team)")
            elif source == "":
                print("\nSource cannot be empty.")
            else:
                break

        # Severity
        while True:
            input_severity = input("\nInput Severity (Low / Medium / High / Critical): ").strip().lower()

            if input_severity == "":
                print("\nSeverity cannot be empty.")
            elif input_severity == "low" or input_severity == "medium" or input_severity == "high" or input_severity== "critical":
                severity = input_severity.title()
                break
            else:
                print("\nInvalid severity. You can only input Low / Medium / High / Critical.")

        # Status
        while True:
            input_status = input("\nInput Status (Open / In Progress / Resolved / Closed): ").strip().lower()

            if input_status == "":
                print("\nStatus cannot be empty.")
            elif input_status == "open" or input_status == "in progress" or input_status == "resolved" or input_status == "closed":
                status = input_status.title()
                break
            else:
                print("\nInvalid status. You can only input Open / In Progress / Resolved / Closed.")

        # Note
        notes = []
        if confirm_yes_no("\nAdd initial note"):
            while True:
                input_note = input("\nInput note: ").strip()
                if input_note != "":
                    notes.append(input_note)
                else:
                    print("\nNote cannot be empty.")
                    
                if not confirm_yes_no("\nAdd another note"):
                    break

        # Preview
        print("=" * length)
        print("Preview".center(length))
        print("=" * length)
        print(f"\nID       : {new_id}")
        print(f"Feature  : {feature_name}")
        print(f"Source   : {source}")
        print(f"Severity : {severity}")
        print(f"Status   : {status}")
        print("Notes    :")
        if notes != []:
            for i in range(len(notes)):
                print(f'{i + 1}. {notes[i]}')
        else:
            print("No note.")

        # Confirmation
        if confirm_yes_no("\nSave this issue"):
                new_issue = {
                    "id": new_id,
                    "feature_name": feature_name,
                    "source": source,
                    "severity": severity,
                    "status": status,
                    "note": notes,
                }
                data.append(new_issue)
                print(f"\nIssue #{new_id} saved.\n")
        else:
            print("\nIssue creation cancelled.")

        show_without_note(data)

        if confirm_yes_no("\nCreate another issue"):
            continue
        return

#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## UPDATE ISSUE
def update_issue(data):
    if data == []:
        print("\nNo issues available to update.")
        return

    show_all_issues(data)

    # Select based on ID
    while True:
        input_id = input("\nInput Issue ID to update: ").strip()
        
        if not input_id.isdigit():
            print("\nInvalid ID. Please enter numbers only (e.g., 1001).")
            continue

        target_id = int(input_id)
        found = False

        for item in data:
            if item["id"] == target_id:
                selected_issue = item
                print_issue_detail(selected_issue)
                found = True
                break

        if found == False:
            print(f"\nIssue ID '{target_id}' not found.")
            if confirm_yes_no("\nTry another Issue ID to update"):
                continue
            return
        break

    #Select field submenu
    while True:
        print("\nSelect field to update:")
        print("1. Severity")
        print("2. Status")
        print("3. Add Note")
        print("4. Back")

        menu = input("Choose option: ").strip()

        #Update by severity
        if menu == "1":
            while True:
                print("\nSelect new severity:")
                print("1. Low")
                print("2. Medium")
                print("3. High")
                print("4. Critical")

                update_sev = input("\nChoose severity (1-4): ").strip()

                if update_sev == "1":
                    selected_issue["severity"] = "Low"
                    break
                elif update_sev == "2":
                    selected_issue["severity"] = "Medium"
                    break
                elif update_sev == "3":
                    selected_issue["severity"] = "High"
                    break
                elif update_sev == "4":
                    selected_issue["severity"] = "Critical"
                    break
                else:
                    print("\nInvalid option. Please choose 1-4.")

        #Update by status
        elif menu == "2":
            while True:
                print("\nSelect new status:")
                print("1. Open")
                print("2. In Progress")
                print("3. Resolved")
                print("4. Closed")

                update_stat = input("\nChoose status (1-4): ").strip()

                if update_stat == "1":
                    selected_issue["status"] = "Open"
                    break
                elif update_stat == "2":
                    selected_issue["status"] = "In Progress"
                    break
                elif update_stat == "3":
                    selected_issue["status"] = "Resolved"
                    break
                elif update_stat == "4":
                    selected_issue["status"] = "Closed"
                    break
                else:
                    print("\nInvalid option. Please choose 1-4.")

        #Update note   
        elif menu == "3":
            new_note = input("\nInput additional note: ").strip()
            if new_note != "":
                selected_issue["note"].append(new_note)
                print("\nNote added.")
            else:
                print("\nNote cannot be empty.")
        
        elif menu == "4":
            return
        else:
            print("\nInvalid option. Please choose between 1-4.")
            continue

        print_issue_detail(selected_issue)
        if not confirm_yes_no("\nUpdate another field for this issue"):
            return

#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------    

## DELETE ISSUE
def delete_issue(data):
    if data == []:
        print("\nNo issues available to delete.")
        return

    while True:
        print("\n" + "Issues in the Database".center(length))
        print("=" * length)
        show_without_note(data)

        input_id = input("\nInput Issue ID to delete: ").strip()
        
        if not input_id.isdigit():
            print("\nInvalid ID. Please enter numbers only (e.g., 1001).")
            continue

        target_id = int(input_id)
        found = False

        for item in data:
            if item["id"] == target_id:
                selected_issue = item
                print_issue_detail(selected_issue)
                found = True
                break

        if found == False:
            print(f"\nIssue ID '{target_id}' not found.")
            if confirm_yes_no("\nTry another Issue ID"):
                continue
            return
        
        if confirm_yes_no("\nDelete this issue permanently"):
            data.remove(selected_issue)
            print(f"\nIssue #{target_id} deleted.")

            if data == []:
                print("\nNo issues left in the database.")
                return

            print("\n" + "Remaining Issues in the Database".center(length))
            print("=" * length)
            show_without_note(data)

        else:
            print("\nDeletion cancelled. The issue still exists in the database.")

        if confirm_yes_no("\nDelete another issue"):
            continue
        return
    
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## MAIN MENU
def main_menu(data):
    while True:
        print("=" * length)
        print("APPLICATION FEATURE ISSUE TRACKER".center(length))
        print("=" * length)
        print("1. Read Issue")
        print("2. Create New Issue")
        print("3. Update Existing Issue")
        print("4. Delete Issue")
        print("5. Exit")
        print("=" * length)

        menu = input("Select option (1-5): ").strip()

        if menu == "1":
            read_menu(data)
        elif menu == "2":
            create_issue(data)
        elif menu == "3":
            update_issue(data)
        elif menu == "4":
            delete_issue(data)
        elif menu == "5":
            print("\nExiting program. Goodbye!")
            break  
        else:
            print("\nThe option you entered is not valid.")  

## CALL THE MAIN MENU FUNCTION
main_menu(main_data)
                
                        

                
