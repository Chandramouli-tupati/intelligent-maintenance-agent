from classifier import classify_complaint
from database import initialize_database, save_complaint


def main():

    initialize_database()

    complaint = input("Enter Complaint: ").strip()

    if not complaint:
        print("Complaint cannot be empty")
        return

    try:
        result = classify_complaint(complaint)

        print("\nClassification result:")
        print(result.model_dump_json(indent=4))

        save_complaint(
            result.complaint,
            result.category,
            result.priority
        )

        print("\nComplaint saved successfully!")

    except Exception as error:
        print("Unable to process Complaint:", error)


if __name__ == "__main__":
    main()