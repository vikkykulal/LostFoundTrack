# Lost & Found Portal - Sample Data and Testing

from LostFoundService import LostFoundManager
import datetime

# Create sample lost and found items for testing
def create_sample_data():
    manager = LostFoundManager()
    
    print("Creating sample data for Lost & Found Portal...")
    
    # Lost Items Sample Data
    lost_items = [
        {
            "itemId": 1001,
            "description": "Black iPhone 13 with cracked screen",
            "category": "Electronics",
            "reportedBy": "John Doe",
            "contactInfo": "john.doe@student.university.edu",
            "location": "Main Library - 2nd Floor"
        },
        {
            "itemId": 1002,
            "description": "Blue Nike backpack with laptop compartment",
            "category": "Bags",
            "reportedBy": "Sarah Johnson", 
            "contactInfo": "sarah.j@student.university.edu",
            "location": "Student Cafeteria"
        },
        {
            "itemId": 1003,
            "description": "Red metal water bottle with university logo",
            "category": "Personal Items",
            "reportedBy": "Mike Chen",
            "contactInfo": "mike.chen@student.university.edu", 
            "location": "Gymnasium"
        },
        {
            "itemId": 1004,
            "description": "Data Structures textbook by Cormen",
            "category": "Books",
            "reportedBy": "Emily Davis",
            "contactInfo": "emily.davis@student.university.edu",
            "location": "Computer Science Building"
        },
        {
            "itemId": 1005,
            "description": "Silver MacBook Air 13 inch",
            "category": "Electronics",
            "reportedBy": "David Wilson",
            "contactInfo": "david.wilson@student.university.edu",
            "location": "Engineering Lab"
        }
    ]
    
    # Found Items Sample Data
    found_items = [
        {
            "itemId": 2001,
            "description": "iPhone with black protective case",
            "category": "Electronics", 
            "reportedBy": "Alice Brown",
            "contactInfo": "alice.brown@staff.university.edu",
            "location": "Parking Lot B"
        },
        {
            "itemId": 2002,
            "description": "Blue sports bag with Nike logo",
            "category": "Bags",
            "reportedBy": "Charlie Davis",
            "contactInfo": "charlie.davis@student.university.edu", 
            "location": "Sports Complex"
        },
        {
            "itemId": 2003,
            "description": "Stainless steel water bottle",
            "category": "Personal Items",
            "reportedBy": "Eva Green",
            "contactInfo": "eva.green@student.university.edu",
            "location": "Classroom 101"
        },
        {
            "itemId": 2004,
            "description": "Programming textbook - Introduction to Algorithms",
            "category": "Books", 
            "reportedBy": "Frank Miller",
            "contactInfo": "frank.miller@staff.university.edu",
            "location": "Library Study Room"
        },
        {
            "itemId": 2005,
            "description": "Apple laptop with university stickers",
            "category": "Electronics",
            "reportedBy": "Grace Lee",
            "contactInfo": "grace.lee@student.university.edu",
            "location": "Student Union Building"
        }
    ]
    
    # Add lost items
    print("\n=== Adding Lost Items ===")
    for item in lost_items:
        manager.reportLostItem(
            item["itemId"],
            item["description"], 
            item["category"],
            item["reportedBy"],
            item["contactInfo"],
            item["location"]
        )
        print("-" * 50)
    
    # Add found items  
    print("\n=== Adding Found Items ===")
    for item in found_items:
        manager.reportFoundItem(
            item["itemId"],
            item["description"],
            item["category"], 
            item["reportedBy"],
            item["contactInfo"],
            item["location"]
        )
        print("-" * 50)
    
    return manager

def demonstrate_functionality():
    manager = create_sample_data()
    
    print("\n" + "="*60)
    print("🎓 LOST & FOUND PORTAL DEMONSTRATION")
    print("="*60)
    
    # Show all items
    print("\n📋 ALL ITEMS IN DATABASE:")
    manager.viewAllItems()
    
    # Show items by category
    print("\n📱 ELECTRONICS CATEGORY:")
    manager.viewItemsByCategory("Electronics")
    
    print("\n🎒 BAGS CATEGORY:")
    manager.viewItemsByCategory("Bags")
    
    # Demonstrate matching
    print("\n🔍 SEARCHING FOR MATCHES:")
    print("Searching for 'iPhone' matches...")
    manager.searchMatches("iPhone", "lost")
    
    # Mark some items as matched/claimed
    print("\n✅ MARKING ITEMS AS MATCHED/CLAIMED:")
    manager.markItemAsMatched(1001)  # iPhone lost item
    manager.markItemAsClaimed(2001)  # iPhone found item
    
    print("\n📊 UPDATED STATUS - ALL ITEMS:")
    manager.viewAllItems()
    
    manager.closeConnection()
    print("\n✅ Demonstration completed successfully!")

if __name__ == "__main__":
    demonstrate_functionality()
