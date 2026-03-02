import random

health = 100
has_key = False

print("==== DUNGEON ESCAPE GAME ====")
print("You wake up inside a dark dungeon.")

while True:

    print("\nYour Health:", health)
    print("1. Search the room")
    print("2. Open the door")
    print("3. Quit game")

    choice = input("Enter your choice: ")

    if choice == "1":
        if not has_key:
            print("You found a small key!")
            has_key = True
        else:
            print("Nothing found here.")

    elif choice == "2":
        if not has_key:
            print("The door is locked. You need a key.")
        else:
            print("You opened the door and a monster appears!")

            fight = input("Do you want to fight? (yes/no): ")

            if fight == "yes":
                damage = random.randint(10, 30)
                health -= damage
                print("Monster attacked you! You lost", damage, "health.")

                if health <= 0:
                    print("You died! Game Over.")
                    break
                else:
                    print("You defeated the monster and escaped!")
                    print("Congratulations! You Win!")
                    break
            else:
                print("You tried to run but the monster caught you.")
                print("Game Over.")
                break

    elif choice == "3":
        print("Game exited.")
        break

    else:
        print("Invalid choice. Try again.")
