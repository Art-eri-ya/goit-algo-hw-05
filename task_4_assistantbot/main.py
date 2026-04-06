from functools import wraps


def input_error(func):
    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "The provided data is not enough for adding a new contact."
        except KeyError:
            return "Contact is not found."
        except IndexError:
            return "Enter the user name."

    return inner


@input_error
def parse_input(user_input):
    cmd, *args = user_input.split(" ")
    cmd = cmd.strip().lower()
    return cmd, *args


@input_error
def add_contact(args, contacts):
        name, phone = args
        contacts[name] = phone
        return "Contact added successfully!"

@input_error
def change_contact(args, contacts):
    name, new_phone = args
    contacts[name] = new_phone
    return "Contact updated successfully!"

@input_error
def show_phone(args, contacts):
    name = args[0]
    return contacts[name]

@input_error
def show_all(args, contacts):
    return contacts

@input_error
def main ():
    contacts = {}
    print("Hey, I'm your assistant bot!")
    while True:
        command = input("Enter your command: ").strip().lower()
        command, *args = parse_input(command)

        if command in ["close", "exit"]:
            print("Goodbye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(args, contacts))
        else:
            print("I don't know what you mean.")

if __name__ == "__main__":
    main()