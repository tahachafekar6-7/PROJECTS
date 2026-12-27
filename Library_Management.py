books=[]

def add_books():
    name_of_the_book=input ("Eter the name of the book:")
    serial_no=int(input("Enter the serial no of the book:"))
    author_name = input("Enter the author name:")
    price = float(input("Enter the price of the book:"))

    book ={
        "name of the book":name_of_the_book,
        "serial_no": serial_no,
        "author":author_name,
        "price":price,
    }
    books.append(book)
    print ("Book Added Successfully")

def view_book():
          if len(books)==0:
            print("There are no books added")
          else:
            for book in books:
              print(book)    


def search_book():
    serialno = int(input("Enter the serial no "))
    for book in books:
        if serialno==book["serial_no"]:
            print (book)
            return
    print ("Book not found ")

def update_book():
    serialno= int(input("Enter the serial no "))
    for book in books:
        if serialno == book["serial_no"]:
            book["name of the book "] = input("Enter the new name of the book")
            book["author"] = input("enter the naem of the author ")
            book["price"] =float(input("Enter the price of the book"))
            return 
    print("the id was not found")

def delete_book():
    serialno = int(input("Enter the serial no "))
    for book in books:
        if serialno==book["serial_no"]:
            books.remove(book)
            print ("the book was removed succesfully ")
            return
    print("the book was not found ") 


while True:

    print ("=====BOOK MANAGEMENT SYSTEM=====") 
    print("1.ADD BOOK DETAILS")
    print("2.VIEW BOOK DETAILS ")    
    print("3.SEARCH BOOK DETAILS ")  
    print("4.UPDATE BOOK DETAILS  ")  
    print("5.DELETE BOOK DETAILS ")  
    print("6.VIEW BOOK DETAILS ") 

    choice =int(input("Enter the no from the menu :"))

    if choice == 1:
        add_books()
    elif choice ==2:
        view_book()
    elif choice ==3:
        search_book()
    elif choice ==4:
        update_book()
    elif  choice ==5:
        delete_book()
    elif choice ==6:
        print ("Thank you!!!")
        break 
    else:
        print ("The choice is invalid")                      


      
        