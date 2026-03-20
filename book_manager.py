import json

def load_data():
    try:
        with open("books.txt",'r') as file:
            test = json.load(file)
            return test
    except FileNotFoundError:
        print("The File doesn't exist ")
        return []

def data_saver_helper(books):
    with open("books.txt",'w')as file:
        json.dump(books,file)

def list_all_books(books):
    print("\n")
    print("*"*70)
    for index ,book in enumerate(books,start=1):
        print(f"{index} {book["name"]}-{book["status"]}")
    print("\n")
    print("*"*70)

def add_books(book):
    name = input("Enter the name of Book: ")
    status = input("Enter the status of Book: ")
    book.append({"name":name,"status":status})
    data_saver_helper(book)

def update_books(books):
    list_all_books(books)
    num = int(input("Enter the Index of desired book: "))
    if 1 <= num <= len(books):
        name = input("Enter the name of Book: ")
        status = input("Enter the status of Book: ")
        books[num-1] = {"name":name,"status":status}
    else:
        "Invalid Index"

def delete_books(books):
    list_all_books(books)
    num = int(input("Enter the Index of desired book: "))
    if 1 <= num <= len(books):
        del books[num-1]
    else:
        "Invalid Index"



def main():
    Books = load_data()
    while True:
        print("\n Book Manager | choose an option ")
        print("1. List all Books ")
        print("2. Add a Book ")
        print("3. Update a book's Detail ")
        print("4. Delete a Book ")
        print("5. Exit the app ")
        choice = input("Enter your choice: ")

        match choice:
            case "1":
                list_all_books(Books)
            case "2":
                add_books(Books)
            case "3":
                update_books(Books)
            case "4":
                delete_books(Books)
            case "5":
                break
            case _:
                print("Invaild Input")

if __name__ == "__main__":
    main()