import json

def get_user_data():
    name = input("Enter your name: ")
    
    while True:
        try:
            age = int(input("Enter your age: "))
            break
        except ValueError:
            print("Please enter a valid number for age.")
    
    return {"name": name, "age": age}


def save_to_file(data, filename="user_data.json"):
    try:
        with open(filename, "w") as file:
            json.dump(data, file)
        print("Data saved successfully.")
    except Exception as e:
        print("Error saving file:", e)


def read_from_file(filename="user_data.json"):
    try:
        with open(filename, "r") as file:
            data = json.load(file)
        print("Data loaded successfully.")
        return data
    except FileNotFoundError:
        print("File not found.")
    except json.JSONDecodeError:
        print("File is corrupted or not valid JSON.")
    except Exception as e:
        print("Unexpected error:", e)


def main():
    user_data = get_user_data()
    save_to_file(user_data)

    print("\nReading data back from file...")
    loaded_data = read_from_file()

    if loaded_data:
        print("Stored Data:", loaded_data)


if __name__ == "__main__":
    main()