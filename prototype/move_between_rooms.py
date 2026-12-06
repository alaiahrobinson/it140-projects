"""Module Six Milestone starter for the simplified movement prototype."""
rooms = {
    'Great Hall': {'south': 'Bedroom'},
    'Bedroom': {'north': 'Great Hall', 'east': 'Cellar'},
    'Cellar': {'west': 'Bedroom'}
}


def main():
    """Run the simplified room-movement game."""
    current_room = 'Great Hall'

    print('Welcome to the Simplified Dragon Text Game!')
    print("Enter 'go north', 'go south', 'go east', or 'go west' to move.")
    print("Enter 'exit' whenever you want to leave the game.")

    # Continue asking for commands until the player chooses to exit.
    while current_room != 'exit':
        print('\nYou are in the', current_room)
        command = input('Enter your move: ').strip().lower()

        if command == 'exit':
            current_room = 'exit'
            print('Thanks for playing. Goodbye!')

        elif command.startswith('go '):
            direction = command[3:].strip()

            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
                print('You move', direction + '.')
            else:
                print("You can't go that way!")

        else:
            print("Invalid command. Enter 'go' followed by a direction, or enter 'exit'.")


if __name__ == '__main__':
    main()
