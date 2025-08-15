import datetime
from LostFoundDbDao import LostFoundDbService
from item_model import Item

class LostFoundManager:
    def __init__(self, source="db"):
        if source == "db": 
            self.repo = LostFoundDbService()
    
    def reportLostItem(self, itemId, description, category, reportedBy, contactInfo, location):
        item = Item(itemId)
        item.description = description
        item.category = category
        item.status = "lost"
        item.reportedBy = reportedBy
        item.contactInfo = contactInfo
        item.dateReported = datetime.date.today()
        item.location = location
        self.repo.reportItem(item)
        
        # Auto-match with found items
        print("\nSearching for potential matches...")
        self.repo.matchItems(description, "found")
    
    def reportFoundItem(self, itemId, description, category, reportedBy, contactInfo, location):
        item = Item(itemId)
        item.description = description
        item.category = category
        item.status = "found"
        item.reportedBy = reportedBy
        item.contactInfo = contactInfo
        item.dateReported = datetime.date.today()
        item.location = location
        self.repo.reportItem(item)
        
        # Auto-match with lost items
        print("\nSearching for potential matches...")
        self.repo.matchItems(description, "lost")
    
    def viewAllItems(self):
        self.repo.viewAllItems()
    
    def viewItemsByCategory(self, category):
        self.repo.viewItemsByCategory(category)
    
    def searchMatches(self, description, status):
        return self.repo.matchItems(description, status)
    
    def markItemAsClaimed(self, itemId):
        self.repo.updateItemStatus(itemId, "claimed")
    
    def markItemAsMatched(self, itemId):
        self.repo.updateItemStatus(itemId, "matched")
    
    def removeItem(self, itemId):
        self.repo.removeItem(itemId)
    
    def closeConnection(self):
        self.repo.closeConnection()

# Sample usage and testing
if __name__ == "__main__":
    manager = LostFoundManager()
    
    # Sample data for testing
    print("=== Testing Lost & Found Portal ===")
    
    # Report some lost items
    manager.reportLostItem(1001, "Black iPhone 13", "Electronics", "John Doe", "john@email.com", "Library")
    manager.reportLostItem(1002, "Blue Nike Backpack", "Bags", "Jane Smith", "jane@email.com", "Cafeteria")
    manager.reportLostItem(1003, "Red Water Bottle", "Personal Items", "Bob Wilson", "bob@email.com", "Gym")
    
    # Report some found items
    manager.reportFoundItem(2001, "iPhone with black case", "Electronics", "Alice Brown", "alice@email.com", "Parking Lot")
    manager.reportFoundItem(2002, "Blue sports bag", "Bags", "Charlie Davis", "charlie@email.com", "Sports Complex")
    manager.reportFoundItem(2003, "Metal water bottle", "Personal Items", "Eva Green", "eva@email.com", "Classroom 101")
    
    print("\n=== All Items ===")
    manager.viewAllItems()
    
    print("\n=== Electronics Category ===")
    manager.viewItemsByCategory("Electronics")
    
    manager.closeConnection()
