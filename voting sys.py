#Online voting system

import os

CANDIDATE_FILE = "candidates.txt"
VOTER_FILE = "voters.txt"
VOTE_FILE = "votes.txt"


def initialize_files():
    for file in [CANDIDATE_FILE, VOTER_FILE, VOTE_FILE]:
        if not os.path.exists(file):
            open(file, "w").close()


def add_candidate():
    print("\n--- Add Candidate ---")
    name = input("Enter Candidate Name: ")
    party = input("Enter Party Name: ")

    with open(CANDIDATE_FILE, "a") as file:
        file.write(f"{name},{party}\n")

    print("Candidate added successfully!")

def view_candidates():
    print("\n--- Candidate List ---")
    try:
        with open(CANDIDATE_FILE, "r") as file:
            data = file.readlines()
            if not data:
                print("No candidates available.")
                return
            for i, line in enumerate(data, start=1):
                name, party = line.strip().split(",")
                print(f"{i}. {name} ({party})")
    except FileNotFoundError:
        print("Candidate file not found!")

def register_voter():
    print("\n--- Register Voter ---")
    voter_id = input("Enter Voter ID: ")
    name = input("Enter Voter Name: ")

    with open(VOTER_FILE, "a") as file:
        file.write(f"{voter_id},{name},0\n")

    print("Voter registered successfully!")

def view_voters():
    print("\n--- Voter List ---")
    try:
        with open(VOTER_FILE, "r") as file:
            voters = file.readlines()
            if not voters:
                print("No voters registered.")
                return
            for voter in voters:
                vid, name, status = voter.strip().split(",")
                vote_status = "Voted" if status == "1" else "Not Voted"
                print(f"ID: {vid} | Name: {name} | Status: {vote_status}")
    except FileNotFoundError:
        print("Voter file not found!")


def cast_vote():
    print("\n--- Cast Your Vote ---")
    voter_id = input("Enter your Voter ID: ")

    voters = []
    voted = False

    with open(VOTER_FILE, "r") as file:
        voters = file.readlines()

    for i in range(len(voters)):
        vid, name, status = voters[i].strip().split(",")
        if vid == voter_id:
            if status == "1":
                print("You have already voted!")
                return
            else:
                voted = True
                voters[i] = f"{vid},{name},1\n"
                break

    if not voted:
        print("Invalid Voter ID!")
        return

    view_candidates()
    try:
        choice = int(input("Enter candidate number: "))
    except ValueError:
        print("Invalid input!")
        return

    with open(CANDIDATE_FILE, "r") as file:
        candidates = file.readlines()

    if choice < 1 or choice > len(candidates):
        print("Invalid candidate choice!")
        return

    selected_candidate = candidates[choice - 1].strip().split(",")[0]

    with open(VOTE_FILE, "a") as file:
        file.write(selected_candidate + "\n")

    with open(VOTER_FILE, "w") as file:
        file.writelines(voters)

    print("Vote cast successfully!")


def show_results():
    print("\n--- Voting Results ---")
    results = {}

    try:
        with open(VOTE_FILE, "r") as file:
            votes = file.readlines()

        for vote in votes:
            vote = vote.strip()
            results[vote] = results.get(vote, 0) + 1

        if not results:
            print("No votes cast yet.")
            return

        for candidate, count in results.items():
            print(f"{candidate}: {count} votes")

    except FileNotFoundError:
        print("Vote file not found!")


def admin_menu():
    while True:
        print("""
--- ADMIN MENU ---
1. Add Candidate
2. View Candidates
3. Register Voter
4. View Voters
5. Show Results
6. Logout
""")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_candidate()
        elif choice == "2":
            view_candidates()
        elif choice == "3":
            register_voter()
        elif choice == "4":
            view_voters()
        elif choice == "5":
            show_results()
        elif choice == "6":
            break
        else:
            print("Invalid choice!")


def main():
    initialize_files()

    while True:
        print("""
====== ONLINE VOTING SYSTEM ======
1. Admin Login
2. Cast Vote
3. Exit
""")
        choice = input("Enter your choice: ")

        if choice == "1":
            password = input("Enter Admin Password: ")
            if password == "admin123":
                admin_menu()
            else:
                print("Wrong Password!")
        elif choice == "2":
            cast_vote()
        elif choice == "3":
            print("Thank you for using Online Voting System!")
            break
        else:
            print("Invalid choice!")


main()