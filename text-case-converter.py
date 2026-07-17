def menu():
    print("\nText Case Converter")
    print("1. UPPERCASE")
    print("2. lowercase")
    print("3. Title Case")
    print("4. Sentence case")
    print("5. Swap Case")


menu()

choice = input("Choose an option (1-5): ")
text = input("Enter text: ")

if choice == "1":
    print("\nOutput:")
    print(text.upper())

elif choice == "2":
    print("\nOutput:")
    print(text.lower())

elif choice == "3":
    print("\nOutput:")
    print(text.title())

elif choice == "4":
    print("\nOutput:")
    print(text.capitalize())

elif choice == "5":
    print("\nOutput:")
    print(text.swapcase())

else:
    print("Invalid choice.")