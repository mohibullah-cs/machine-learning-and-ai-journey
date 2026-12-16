def validate_input(user_input):
    if not user_input.strip():
        raise ValueError("Input cannot be empty.")
    return user_input.strip()


def process_request(user_input):
    words = user_input.split()
    return {
        "original_input": user_input,
        "word_count": len(words),
        "processed_input": user_input.lower()
    }


def generate_response(data):
    return (
        f"You entered: {data['original_input']}\n"
        f"Word count: {data['word_count']}\n"
        f"Processed text: {data['processed_input']}"
    )


def run_ai_workflow():
    try:
        user_input = input("Enter your request: ")
        validated_input = validate_input(user_input)

        processed_data = process_request(validated_input)
        response = generate_response(processed_data)

        print("\n--- AI Workflow Result ---")
        print(response)

    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    run_ai_workflow()
