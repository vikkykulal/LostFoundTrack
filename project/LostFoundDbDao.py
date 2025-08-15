import os
from dotenv import load_dotenv
import sqlite3
from item_model import Item

load_dotenv()

class LostFoundDbService:
    def __init__(self):
        self.connection = sqlite3.connect("lost_found.db")
        self.cursor = self.connection.cursor()
        self.table = "items"
        self.isTableExists()
    
    def getMessage(self, key, **kwargs):
        messages = {
            "MSG_TABLE_OK": "Lost & Found table has been created successfully",
            "MSG_ITEM_CREATE_OK": "{description} has been reported as {status}",
            "MSG_ITEM_CREATE_FAIL": "Failed to report {description}",
            "MSG_ITEM_CREATE_DUPLICATE": "{description} not reported due to duplicate ID {itemId}",
            "MSG_VIEW_ITEM": "{item}",
            "MSG_UPDATE_OK": "Item {itemId} has been updated successfully",
            "MSG_UPDATE_FAIL": "Item {itemId} could not be updated",
            "MSG_DELETE_OK": "Item {itemId} has been removed from system",
            "MSG_DELETE_NOT_OK": "Item {itemId} was not found",
            "MSG_MATCH_FOUND": "Potential match found! Contact: {contact}",
            "MSG_NO_MATCH": "No matches found for your item"
        }
        return messages.get(key, "").format(**kwargs)
    
    def isTableExists(self):
        qry = """CREATE TABLE IF NOT EXISTS items(
                 itemId INTEGER PRIMARY KEY,
                 description TEXT,
                 category TEXT,
                 status TEXT,
                 reportedBy TEXT,
                 contactInfo TEXT,
                 dateReported DATE,
                 location TEXT)"""
        self.cursor.execute(qry)
        self.connection.commit()
        print(self.getMessage("MSG_TABLE_OK"))
    
    def reportItem(self, item):
        try:
            qry = f"""INSERT INTO {self.table} VALUES(?,?,?,?,?,?,?,?)"""
            self.cursor.execute(qry, (item.itemId, item.description, item.category, 
                                    item.status, item.reportedBy, item.contactInfo, 
                                    item.dateReported, item.location))
            self.connection.commit()
            print(self.getMessage("MSG_ITEM_CREATE_OK", description=item.description, status=item.status))
        except Exception as e:
            print(self.getMessage("MSG_ITEM_CREATE_DUPLICATE", description=item.description, itemId=item.itemId))
    
    def viewAllItems(self):
        qry = f"SELECT * FROM {self.table}"
        self.cursor.execute(qry)
        items = self.cursor.fetchall()
        if items:
            for item in items:
                item_obj = Item(item[0], item[1], item[2], item[3], item[4], item[5], item[6], item[7])
                print(self.getMessage("MSG_VIEW_ITEM", item=item_obj))
        else:
            print("No items found in database")
    
    def viewItemsByCategory(self, category):
        qry = f"SELECT * FROM {self.table} WHERE category LIKE ?"
        self.cursor.execute(qry, (f"%{category}%",))
        items = self.cursor.fetchall()
        if items:
            print(f"\n=== Items in category: {category} ===")
            for item in items:
                item_obj = Item(item[0], item[1], item[2], item[3], item[4], item[5], item[6], item[7])
                print(self.getMessage("MSG_VIEW_ITEM", item=item_obj))
        else:
            print(f"No items found in category: {category}")
    
    def matchItems(self, description, category):
        # Match based on keywords in description and category
        keywords = description.lower().split()
        opposite_status = "found" if category == "lost" else "lost"
        
        matches = []
        qry = f"SELECT * FROM {self.table} WHERE status = ?"
        self.cursor.execute(qry, (opposite_status,))
        items = self.cursor.fetchall()
        
        for item in items:
            item_desc = item[1].lower()
            item_category = item[2].lower()
            
            # Check if any keyword matches in description or if categories match
            if (any(keyword in item_desc for keyword in keywords) or 
                category.lower() in item_category):
                matches.append(item)
        
        if matches:
            print(f"\n=== Potential matches found ===")
            for match in matches:
                item_obj = Item(match[0], match[1], match[2], match[3], match[4], match[5], match[6], match[7])
                print(self.getMessage("MSG_VIEW_ITEM", item=item_obj))
                print(self.getMessage("MSG_MATCH_FOUND", contact=match[5]))
        else:
            print(self.getMessage("MSG_NO_MATCH"))
        
        return matches
    
    def updateItemStatus(self, itemId, newStatus):
        try:
            qry = f"UPDATE {self.table} SET status = ? WHERE itemId = ?"
            self.cursor.execute(qry, (newStatus, itemId))
            self.connection.commit()
            if self.cursor.rowcount > 0:
                print(self.getMessage("MSG_UPDATE_OK", itemId=itemId))
            else:
                print(self.getMessage("MSG_UPDATE_FAIL", itemId=itemId))
        except Exception as e:
            print(self.getMessage("MSG_UPDATE_FAIL", itemId=itemId))
    
    def removeItem(self, itemId):
        qry = f"DELETE FROM {self.table} WHERE itemId = ?"
        self.cursor.execute(qry, (itemId,))
        self.connection.commit()
        if self.cursor.rowcount > 0:
            print(self.getMessage("MSG_DELETE_OK", itemId=itemId))
        else:
            print(self.getMessage("MSG_DELETE_NOT_OK", itemId=itemId))
    
    def closeConnection(self):
        self.connection.close()
