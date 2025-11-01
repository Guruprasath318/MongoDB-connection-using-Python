from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

db=client["bankDB"]
collection=db["users"]

def insert_user():
    name = input("Enter user name:")
    age = int(input("enter the age:"))
    account = int(input("enter an account number:"))
    user = {"name":name,"age":age,"account":account}
    collection.insert_one(user)
    print("successfully inserted...")

def update_user():
    name = input("Enter student name to update: ")
    new_age = int(input("Enter new age: "))
    result = collection.update_one({"name": name}, {"$set": {"age": new_age}})
    if result.modified_count > 0:
        print("✅ Student updated successfully!")
    else:
        print("⚠️ No matching student found!")

def delete_user():
    name = input("Enter student name to delete: ")
    result = collection.delete_one({"name": name})
    if result.deleted_count > 0:
        print("✅ Student deleted successfully!")
    else:
        print("⚠️ No matching student found!")

def find_user():
     print("\n📘 All Students in Database:")
     for student in collection.find():
        print(student)

def main():
    while True:
        print("\n MongoDB Bank Database Menu :")
        print("1. Insert user")
        print("2. Update user")
        print("3. Delete user")
        print("4. Find user")
        print("5. Exit")

        choice = input("Enter your choice [1-5]:")

        if choice == "1":
            insert_user()
        elif choice == "2":
            update_user()
        elif choice == "3":
            delete_user()
        elif choice == "4":
            find_user()
        elif choice == "5":
            print("Exited")
            break
        else:
          print("invalid choice.please try again")

if __name__=="__main__":
    main()

