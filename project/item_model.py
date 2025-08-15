class Item:
    def __init__(self, itemId, description=None, category=None, status=None, reportedBy=None, contactInfo=None, dateReported=None, location=None):
        self.itemId = itemId
        self.description = description
        self.category = category
        self.status = status  # "lost", "found", "matched", "claimed"
        self.reportedBy = reportedBy
        self.contactInfo = contactInfo
        self.dateReported = dateReported
        self.location = location
    
    def __str__(self):
        return f"Item Details: ID: {self.itemId} | Description: {self.description} | Category: {self.category} | Status: {self.status} | Reported by: {self.reportedBy} | Date: {self.dateReported} | Location: {self.location} | Contact: {self.contactInfo}\n"
