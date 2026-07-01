def menu():
    while True:
        print("\n--- Student Data Project Menu ---")
        print("1. Load Data")
        print("2. Clean Data")
        print("3. Transform Data")
        print("4. Analyze Data")
        print("5. Generate Report")
        print("6. Exit")
        choice=input("Enter your choice: ")
        if choice=="1":
            import load_data
        elif choice=="2":
            import clean_data
        elif choice=="3":
            import transform
        elif choice=="4":
            import analyze
        elif choice=="5":
            import report
        elif choice=="6":
            print("Exiting program...")
            break
        else:
            print("Invalid choice, try again.")

if __name__=="__main__":
    menu()

