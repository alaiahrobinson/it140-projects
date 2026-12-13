    # Each room lists its available exits and, when applicable, its item.
    rooms = {
        "Airlock": {
            "east": "Control Room",
            "south": "Cargo Bay"
        },
        "Control Room": {
            "west": "Airlock",
            "east": "Research Lab",
            "south": "Engine Room",
            "item": "Security Keycard"
        },
        "Research Lab": {
            "west": "Control Room",
            "east": "Medical Bay",
            "south": "Crew Quarters",
            "item": "Oxygen Cell"
        },
        "Medical Bay": {
            "west": "Research Lab",
            "south": "Reactor Chamber",
            "item": "Medkit"
        },
        "Cargo Bay": {
            "north": "Airlock",
            "east": "Engine Room",
            "item": "Magnetic Boots"
        },
        "Engine Room": {
            "north": "Control Room",
            "west": "Cargo Bay",
            "east": "Crew Quarters",
            "item": "Power Core"
        },
        "Crew Quarters": {
            "north": "Research Lab",
            "west": "Engine Room",
            "east": "Reactor Chamber",
            "item": "Access Code"
        },
        "Reactor Chamber": {
            "north": "Medical Bay",
            "west": "Crew Quarters"
        }
    }

    total_items = 6
    current_room = "Airlock"
    inventory = []

    show_instructions()

    # The loop ends only when the player enters the Reactor Chamber.
    while True:
        show_status(current_room, inventory, rooms)
        command = input("What would you like to do? ").strip().lower()

        if command.startswith("go "):
            direction = command[3:].strip()

            if direction in ("north", "south", "east", "west"):
                next_room = rooms[current_room].get(direction)

                if next_room is None:
                    print("You cannot move in that direction from here.")
                    continue

                current_room = next_room
                print("You traveled", direction, "and entered the", current_room + ".")

                if current_room == "Reactor Chamber":
                    if len(inventory) == total_items:
                        print("\nYou have all six items. You are ready to face OVERLORD.")
                        print("You use the equipment to shut down the station's hostile AI.")
                        print("Congratulations! You saved the space station.")
                    else:
                        print("\nYou entered without collecting all six items.")
                        print("OVERLORD catches you unprepared. Game over.")
                    print("Thank you for playing The Forgotten Space Station.")
                    break
            else:
                print("That is not a valid direction. Choose north, south, east, or west.")

        elif command.startswith("get "):
            requested_item = command[4:].strip()
            item_in_room = rooms[current_room].get("item")

            if not requested_item:
                print("Enter the name of the item you want to collect.")
            elif item_in_room is None:
                print("There is no item left to collect in this room.")
            elif requested_item.casefold() == item_in_room.casefold():
                inventory.append(item_in_room)
                del rooms[current_room]["item"]
                print("You collected the", item_in_room + ".")
            else:
                print("That item is not available here.")
                print("Look for the item shown in your current room.")
        else:
            print("Command not recognized. Use 'go' with a direction or 'get' with an item name.")


if __name__ == "__main__":
    main()

