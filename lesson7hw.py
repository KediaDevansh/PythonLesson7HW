books = ["Harry Potter","Percy Jackson","Oliver Twist","Geronimo Stilton","Famous 5","Secret Seven"]
print("Books Available In the Library: ",books)
print("No Of Books In Library: ",len(books))
print("Book Which Is Unavailable: ",books[4])
print("First Book: ",books[0])
print("Last Book: ",books[5])
books.remove("Famous 5")
books.append("Julius Caesar")
print("Updated Book List: ",books)
books.sort()
print("Alphabetically Sorted List: ",books)
books.reverse()
print("Reversed List: ",books)

hp = {"Name":"Harry Potter","Type":"Fantasy","Language":"English","Author":"JK Rowling"}
print("Name of Book: ",hp.get("Name"))
print("Type of Book: ",hp.get("Type"))
print("Language of Book: ",hp.get("Language"))
print("Author of Book: ",hp.get("Author"))