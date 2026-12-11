print("====================================")
print("        AI DATASET MANAGER")
print("====================================")

scores = [0.92, 0.75, 0.88, 0.45, 0.96]

while True:

    print("\n----------- MENU -----------")
    print("1. View all scores")
    print("2. Add a score")
    print("3. Remove a score")
    print("4. Sort scores")
    print("5. Analyze dataset")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        print("\nPrediction Scores:")

        for index, score in enumerate(scores, start=1):
            print(f"{index}. {score}")

    elif choice == "2":

        try:
            new_score = float(input("Enter new score (0-1): "))

            if 0 <= new_score <= 1:
                scores.append(new_score)
                print("Score added successfully!")
            else:
                print("Score must be between 0 and 1.")

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "3":

        try:
            remove_score = float(input("Enter score to remove: "))

            if remove_score in scores:
                scores.remove(remove_score)
                print("Score removed successfully!")
            else:
                print("Score not found.")

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "4":

        scores.sort()
        print("Scores sorted successfully!")
        print(scores)

    elif choice == "5":

        if len(scores) > 0:

            total = sum(scores)
            average = total / len(scores)

            print("\n====== DATASET REPORT ======")
            print("Total records:", len(scores))
            print("Average score:", round(average, 2))
            print("Highest score:", max(scores))
            print("Lowest score:", min(scores))

        else:
            print("Dataset is empty.")

    elif choice == "6":

        print("Thank you for using AI Dataset Manager!")
        break

    else:
        print("Invalid choice. Please try again.")