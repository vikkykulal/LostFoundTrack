import mysql.connector
from enum import Enum
from datetime import datetime
from dotenv import load_dotenv
import os

load_dotenv()

class ItemStatus(Enum):
    LOST = "Lost"
    FOUND = "Found"
    RETURNED = "Returned"

class LostFoundManager:
    def __init__(self):
        try:
            self.conn = mysql.connector.connect(
                host=os.getenv("DB_HOST", "localhost"),
                user=os.getenv("DB_USER", "root"),
                password=os.getenv("DB_PASSWORD", ""),
                database=os.getenv("DB_NAME", "campus_lostfound")
            )
            self.cursor = self.conn.cursor()
            print(" Connected to database!")
        except mysql.connector.Error as e:
            print(f" Database connection error: {e}")
            exit()

    def report_item(self, description, category, status, contact_number):
        current_time = datetime.now()
        query = "INSERT INTO items (description, category, status, contact_number, date_reported) VALUES (%s, %s, %s, %s, %s)"
        self.cursor.execute(query, (description, category, status.value, contact_number, current_time))
        self.conn.commit()
        print(f" Item reported successfully at {current_time.strftime('%Y-%m-%d %H:%M:%S')}!\n")

        if status == ItemStatus.FOUND:
            self.find_potential_matches(description, category)

    def view_items(self):
        self.cursor.execute("SELECT id, description, category, status, contact_number, date_reported FROM items ORDER BY date_reported DESC")
        items = self.cursor.fetchall()
        if items:
            print("\n## All Reported Items: ##\n")
            for item in items:
                item_id, description, category, status, contact_number, date_reported = item
                formatted_date = date_reported.strftime('%Y-%m-%d %H:%M:%S') if date_reported else 'Unknown'
                print(f"🔹 ID: {item_id} | {status.upper()}")
                print(f"   Description: {description}")
                print(f"   Category: {category}")
                print(f"   Contact: {contact_number}")
                print(f"   Reported: {formatted_date}")
        else:
            print("\nNo items found in the database.")

    def update_item_status(self, item_id, new_status):
        query = "UPDATE items SET status = %s WHERE id = %s"
        self.cursor.execute(query, (new_status.value, item_id))
        self.conn.commit()
        print(" Item status updated successfully!")

    def find_potential_matches(self, description, category):
        print("\n Checking for possible matches...")
        query = "SELECT id, description, contact_number FROM items WHERE category = %s AND status = %s"
        self.cursor.execute(query, (category, ItemStatus.LOST.value))
        lost_items = self.cursor.fetchall()
        found_keywords = set(description.lower().split())

        for item_id, lost_description, contact_number in lost_items:
            lost_keywords = set(lost_description.lower().split())
            if found_keywords & lost_keywords:
                print(f"## Possible match found ## (Lost Item ID: {item_id}):")
                print(f"   Description: {lost_description}")
                print(f"   Contact: {contact_number}")

    def claim_item(self):
        print("\nAvailable Found Items:")
        self.cursor.execute("SELECT id, description, category, contact_number FROM items WHERE status = %s", (ItemStatus.FOUND.value,))
        found_items = self.cursor.fetchall()

        if not found_items:
            print("No found items available to claim.")
            return

        for item in found_items:
            item_id, description, category, contact = item
            print(f"! ID: {item_id} | Description: {description} | Category: {category} | Contact: {contact}")

        try:
            claim_id = int(input("\n Enter the ID of the item you want to claim: ").strip())
            contact_input = input(" Enter your contact number: ").strip()

            # Fetch the description of the found item
            self.cursor.execute("SELECT description FROM items WHERE id = %s AND status = %s", (claim_id, ItemStatus.FOUND.value))
            result = self.cursor.fetchone()
            if result:
                found_description = result[0]

                # Delete the found item
                self.cursor.execute("DELETE FROM items WHERE id = %s", (claim_id,))

                # Delete matching lost item
                self.cursor.execute("""
                    DELETE FROM items 
                    WHERE status = %s AND contact_number = %s AND description = %s
                """, (ItemStatus.LOST.value, contact_input, found_description))

                self.conn.commit()
                print(" Item claimed and matching lost item removed!")
            else:
                print(" Invalid item ID or item is not in FOUND status.")
        except Exception as e:
            print(f" Error claiming item: {e}")

    def close_connection(self):
        self.cursor.close()
        self.conn.close()

def main():
    manager = LostFoundManager()

    while True:
        print("\n CAMPUS LOST & FOUND PORTAL")
        print("1. Report Lost/Found Item")
        print("2. View All Items")
        print("3. Update Item Status")
        print("4. Claim an Item")
        print("5. Exit")

        choice = input("🔸 Enter your choice (1-5): ").strip()

        if choice == "1":
            print("\n REPORT NEW ITEM")
            print("-" * 30)
            description = input(" Enter item description: ").strip()
            category = input(" Enter category: ").strip()
            contact_number = input(" Enter your contact number: ").strip()
            status_input = input("  Enter item status (Lost/Found): ").strip().upper()

            if status_input in ItemStatus.__members__:
                status = ItemStatus[status_input]
                manager.report_item(description, category, status, contact_number)
            else:
                print(" Invalid status entered. Please use 'Lost' or 'Found'.")

        elif choice == "2":
            manager.view_items()

        elif choice == "3":
            try:
                item_id = int(input(" Enter item ID to update: ").strip())
                new_status_input = input(" Enter new status (Lost/Found/Returned): ").strip().upper()
                if new_status_input in ItemStatus.__members__:
                    new_status = ItemStatus[new_status_input]
                    manager.update_item_status(item_id, new_status)
                else:
                    print(" Invalid status.")
            except ValueError:
                print(" Invalid ID input.")

        elif choice == "4":
            manager.claim_item()

        elif choice == "5":
            manager.close_connection()
            print(" Exited!")
            break

        else:
            print(" Invalid choice. Please try again.")

if __name__ == "__main__":
    main()