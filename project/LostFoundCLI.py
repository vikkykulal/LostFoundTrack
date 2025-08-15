from item_model import Item
import os
from dotenv import load_dotenv
from LostFoundService import LostFoundManager
import datetime

load_dotenv()

def display_menu():
    print("\n" + "="*50)
    print("🎓 CAMPUS LOST & FOUND PORTAL 🔍")
    print("="*50)
    print("1. Report Lost Item")
    print("2. Report Found Item") 
    print("3. View All Items")
    print("4. View Items by Category")
    print("5. Search for Matches")
    print("6. Mark Item as Claimed")
    print("7. Mark Item as Matched")
    print("8. Remove Item")
    print("9. Exit")
    print("="*50)

def get_item_details():
    print("\nEnter item details:")
    itemId = int(input("Enter item ID: "))
    description = input("Enter item description: ")
    category = input("Enter category (Electronics/Bags/Personal Items/Books/Accessories/Other): ")
    reportedBy = input("Enter your name: ")
    contactInfo = input("Enter your contact (email/phone): ")
    location = input("Enter location where lost/found: ")
    return itemId, description, category, reportedBy, contactInfo, location

def main():
    print("🎓 Welcome to Campus Lost & Found Portal! 🔍")
    manager = LostFoundManager()
    
    try:
        while True:
            display_menu()
            choice = input("\nSelect an option (1-9): ")
            
            if choice == "1":
                print("\n📋 REPORT LOST ITEM")
                itemId, description, category, reportedBy, contactInfo, location = get_item_details()
                manager.reportLostItem(itemId, description, category, reportedBy, contactInfo, location)
                
            elif choice == "2":
                print("\n📋 REPORT FOUND ITEM")
                itemId, description, category, reportedBy, contactInfo, location = get_item_details()
                manager.reportFoundItem(itemId, description, category, reportedBy, contactInfo, location)
                
            elif choice == "3":
                print("\n📝 ALL ITEMS IN DATABASE")
                manager.viewAllItems()
                
            elif choice == "4":
                print("\n🗂️ VIEW BY CATEGORY")
                category = input("Enter category to filter: ")
                manager.viewItemsByCategory(category)
                
            elif choice == "5":
                print("\n🔍 SEARCH FOR MATCHES")
                description = input("Enter item description to search: ")
                status = input("Enter status to match against (lost/found): ")
                manager.searchMatches(description, status)
                
            elif choice == "6":
                print("\n✅ MARK AS CLAIMED")
                itemId = int(input("Enter item ID to mark as claimed: "))
                manager.markItemAsClaimed(itemId)
                
            elif choice == "7":
                print("\n🤝 MARK AS MATCHED")
                itemId = int(input("Enter item ID to mark as matched: "))
                manager.markItemAsMatched(itemId)
                
            elif choice == "8":
                print("\n🗑️ REMOVE ITEM")
                itemId = int(input("Enter item ID to remove: "))
                manager.removeItem(itemId)
                
            elif choice == "9":
                print("\n👋 Thank you for using Campus Lost & Found Portal!")
                break
                
            else:
                print("\n❌ Invalid choice! Please select 1-9.")
                
            input("\nPress Enter to continue...")
            
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
    finally:
        manager.closeConnection()
        print("Database connection closed.")

if __name__ == "__main__":
    main()
