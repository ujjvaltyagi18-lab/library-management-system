from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session, select
from .model import Address, Library, Publisher, Category, Book, Member, Staff, Salary, Book_Issued, Penality, Return_book
from .database import get_session


app=FastAPI()


@app.post("/Address/")
def create_Address(address: Address, session: Session=Depends(get_session)):
  session.add(address)
  session.commit()
  session.refresh(address)
  return address

@app.get("/Address/")
def get_Address(session: Session=Depends(get_session)):
  address = session.exec(select(Address)).all()
  return address

@app.get("/Address/{address_id}")
def get_Address_by_id(address_id:int, session: Session=Depends(get_session)):
  address= session.get(Address, address_id)
  return address

@app.delete("/Address/{address_id}", status_code=204)
def delete_Address(address_id: int, session: Session=Depends(get_session)):
    address = session.get(Address, address_id)
    if not address:
        raise HTTPException(status_code=404, detail="Address not found")
    session.delete(address)
    session.commit()
    return {"detail": f"Address {address_id} deleted"}

# Delete all Address
@app.delete("/Address", status_code=204)
def delete_all_Address(session: Session=Depends(get_session)):
    address = session.exec(select(Address)).all()
    for address in address:
        session.delete(address)
    session.commit()
    return {"detail": "All Address deleted"}

@app.post("/Library/")
def create_Library(library: Library, session: Session=Depends(get_session)):
  session.add(library)
  session.commit()
  session.refresh(library)
  return library

@app.get("/Library/")
def get_Library(session: Session=Depends(get_session)):
  library = session.exec(select(Library)).all()
  return library

@app.get("/Library/{library_id}")
def get_Library_by_id(library_id:int, session: Session=Depends(get_session)):
  library= session.get(Library, library_id)
  return library

@app.delete("/Library/{library_id}", status_code=204)
def delete_Library(library_id: int, session: Session=Depends(get_session)):
    library = session.get(Library, library_id)
    if not library:
        raise HTTPException(status_code=404, detail="Library not found")
    session.delete(library)
    session.commit()
    return {"detail": f"Library {library_id} deleted"}

# Delete all Library
@app.delete("/Library", status_code=204)
def delete_all_Library(session: Session=Depends(get_session)):
    library = session.exec(select(Library)).all()
    for library in library:
        session.delete(library)
    session.commit()
    return {"detail": "All Library deleted"}

@app.post("/Publisher/")
def create_Publisher(publisher: Publisher, session: Session=Depends(get_session)):
  session.add(publisher)
  session.commit()
  session.refresh(publisher)
  return publisher

@app.get("/Publisher/")
def get_Publisher(session: Session=Depends(get_session)):
  publisher = session.exec(select(Publisher)).all()
  return publisher

@app.get("/Publisher/{publisher_id}")
def get_Publisher_by_id(publisher_id:int, session: Session=Depends(get_session)):
  publisher= session.get(Publisher, publisher_id)
  return publisher

@app.delete("/Publisher/{publisher_id}", status_code=204)
def delete_Publisher(publisher_id: int, session: Session=Depends(get_session)):
    publisher = session.get(Publisher, publisher_id)
    if not publisher:
        raise HTTPException(status_code=404, detail="Publisher not found")
    session.delete(publisher)
    session.commit()
    return {"detail": f"Publisher {publisher_id} deleted"}

# Delete all Publisher
@app.delete("/Publisher", status_code=204)
def delete_all_Publisher(session: Session=Depends(get_session)):
    publisher = session.exec(select(Publisher)).all()
    for publisher in publisher:
        session.delete(publisher)
    session.commit()
    return {"detail": "All Publisher deleted"}

@app.post("/Category/")
def create_Category(category: Category, session: Session=Depends(get_session)):
  session.add(category)
  session.commit()
  session.refresh(category)
  return category

@app.get("/Category/")
def get_Category(session: Session=Depends(get_session)):
  category = session.exec(select(Category)).all()
  return category

@app.get("/Category/{category_id}")
def get_Category_by_id(category_id:int, session: Session=Depends(get_session)):
  category= session.get(Category, category_id)
  return category

@app.delete("/Category/{category_id}", status_code=204)
def delete_Category(category_id: int, session: Session=Depends(get_session)):
    category = session.get(Category, category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    session.delete(category)
    session.commit()
    return {"detail": f"Category {category_id} deleted"}

# Delete all Category
@app.delete("/Category", status_code=204)
def delete_all_Category(session: Session=Depends(get_session)):
    category = session.exec(select(Category)).all()
    for category in category:
        session.delete(category)
    session.commit()
    return {"detail": "All Category deleted"}


@app.post("/Book/")
def create_Book(book: Book, session: Session=Depends(get_session)):
  session.add(book)
  session.commit()
  session.refresh(book)
  return book

@app.get("/Book/")
def get_Book(session: Session=Depends(get_session)):
  book = session.exec(select(Book)).all()
  return book

@app.get("/Book/{book_id}")
def get_Book_by_id(book_id:int, session: Session=Depends(get_session)):
  book= session.get(Book, book_id)
  return book

@app.delete("/Book/{book_id}", status_code=204)
def delete_Book(book_id: int, session: Session=Depends(get_session)):
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    session.delete(book)
    session.commit()
    return {"detail": f"Book {book_id} deleted"}

# Delete all Book
@app.delete("/Book", status_code=204)
def delete_all_Book(session: Session=Depends(get_session)):
    book = session.exec(select(Book)).all()
    for book in book:
        session.delete(book)
    session.commit()
    return {"detail": "All Book deleted"}

@app.post("/Member/")
def create_Member(member: Member, session: Session=Depends(get_session)):
  session.add(member)
  session.commit()
  session.refresh(member)
  return member

@app.get("/Member/")
def get_Member(session: Session=Depends(get_session)):
  member = session.exec(select(Member)).all()
  return member

@app.get("/Member/{member_id}")
def get_Member_by_id(member_id:int, session: Session=Depends(get_session)):
  member= session.get(Member, member_id)
  return member

@app.delete("/Member/{member_id}", status_code=204)
def delete_Member(member_id: int, session: Session=Depends(get_session)):
    member = session.get(Member, member_id)
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    session.delete(member)
    session.commit()
    return {"detail": f"Member {member_id} deleted"}

# Delete all Member
@app.delete("/Member", status_code=204)
def delete_all_Member(session: Session=Depends(get_session)):
    member = session.exec(select(Member)).all()
    for member in member:
        session.delete(member)
    session.commit()
    return {"detail": "All Member deleted"}

@app.post("/Staff/")
def create_Staff(staff: Staff, session: Session=Depends(get_session)):
  session.add(staff)
  session.commit()
  session.refresh(staff)
  return staff

@app.get("/Staff/")
def get_Staff(session: Session=Depends(get_session)):
  staff = session.exec(select(Staff)).all()
  return staff

@app.get("/Staff/{staff_id}")
def get_Staff_by_id(staff_id:int, session: Session=Depends(get_session)):
  staff= session.get(Staff, staff_id)
  return staff

@app.delete("/Staff/{staff_id}", status_code=204)
def delete_Staff(staff_id: int, session: Session=Depends(get_session)):
    staff = session.get(Staff, staff_id)
    if not staff:
        raise HTTPException(status_code=404, detail="Staff not found")
    session.delete(staff)
    session.commit()
    return {"detail": f"Staff {staff_id} deleted"}

# Delete all Staff
@app.delete("/Staff", status_code=204)
def delete_all_Staff(session: Session=Depends(get_session)):
    staff = session.exec(select(Staff)).all()
    for staff in staff:
        session.delete(staff)
    session.commit()
    return {"detail": "All Staff deleted"}

@app.post("/Salary/")
def create_Salary(salary: Salary, session: Session=Depends(get_session)):
  session.add(salary)
  session.commit()
  session.refresh(salary)
  return salary

@app.get("/Salary/")
def get_Salary(session: Session=Depends(get_session)):
  salary = session.exec(select(Salary)).all()
  return salary

@app.get("/Salary/{salary_id}")
def get_Salary_by_id(salary_id:int, session: Session=Depends(get_session)):
  salary= session.get(Salary, salary_id)
  return salary

@app.delete("/Salary/{salary_id}", status_code=204)
def delete_Salary(salary_id: int, session: Session=Depends(get_session)):
    salary = session.get(Salary, salary_id)
    if not salary:
        raise HTTPException(status_code=404, detail="Salary not found")
    session.delete(salary)
    session.commit()
    return {"detail": f"Salary {salary_id} deleted"}

# Delete all Salary
@app.delete("/Salary", status_code=204)
def delete_all_Salary(session: Session=Depends(get_session)):
    salary = session.exec(select(Salary)).all()
    for salary in salary:
        session.delete(salary)
    session.commit()
    return {"detail": "All Salary deleted"}

@app.post("/Book_Issued/")
def create_Book_Issued(issue: Book_Issued, session: Session=Depends(get_session)):
  session.add(issue)
  session.commit()
  session.refresh(issue)
  return issue

@app.get("/Book_Issued/")
def get_Book_Issued(session: Session=Depends(get_session)):
  issue = session.exec(select(Book_Issued)).all()
  return issue

@app.get("/Book_Issued/{issue_id}")
def get_Book_Issued_by_id(issue_id:int, session: Session=Depends(get_session)):
  issue= session.get(Book_Issued, issue_id)
  return issue

@app.delete("/Book_Issued/{issue_id}", status_code=204)
def delete_Book_Issued(issue_id: int, session: Session=Depends(get_session)):
    issue = session.get(Book_Issued, issue_id)
    if not issue:
        raise HTTPException(status_code=404, detail="Book_Issued not found")
    session.delete(issue)
    session.commit()
    return {"detail": f"Book_Issued {issue_id} deleted"}

# Delete all Book_Issued
@app.delete("/Book_Issued", status_code=204)
def delete_all_Book_Issued(session: Session=Depends(get_session)):
    issue = session.exec(select(Book_Issued)).all()
    for issue in issue:
        session.delete(issue)
    session.commit()
    return {"detail": "All Book_Issued deleted"}

@app.post("/Penality/")
def create_Penality(penality: Penality, session: Session=Depends(get_session)):
  session.add(penality)
  session.commit()
  session.refresh(penality)
  return penality

@app.get("/Penality/")
def get_Penality(session: Session=Depends(get_session)):
  penality = session.exec(select(Penality)).all()
  return penality

@app.get("/Penality/{penality_id}")
def get_Penality_by_id(penality_id:int, session: Session=Depends(get_session)):
  penality= session.get(Penality, penality_id)
  return penality

@app.delete("/Penality/{penality_id}", status_code=204)
def delete_Penality(penality_id: int, session: Session=Depends(get_session)):
    penality = session.get(Penality, penality_id)
    if not penality:
        raise HTTPException(status_code=404, detail="Penality not found")
    session.delete(penality)
    session.commit()
    return {"detail": f"Penality {penality_id} deleted"}

# Delete all Penality
@app.delete("/Penality", status_code=204)
def delete_all_Penality(session: Session=Depends(get_session)):
    penality = session.exec(select(Penality)).all()
    for penality in penality:
        session.delete(penality)
    session.commit()
    return {"detail": "All Penality deleted"}

@app.post("/Return_book/")
def create_Return_book(return_book: Return_book, session: Session=Depends(get_session)):
  session.add(return_book)
  session.commit()
  session.refresh(return_book)
  return return_book

@app.get("/Return_book/")
def get_Address(session: Session=Depends(get_session)):
  return_book = session.exec(select(Return_book)).all()
  return return_book

@app.get("/Return_book/{return_book_id}")
def get_Address_by_id(return_book_id:int, session: Session=Depends(get_session)):
  return_book= session.get(Return_book, return_book_id)
  return return_book

@app.delete("/Return_book/{return_book_id}", status_code=204)
def delete_Return_book(return_book_id: int, session: Session=Depends(get_session)):
    return_book = session.get(Return_book, return_book_id)
    if not return_book:
        raise HTTPException(status_code=404, detail="Return_book not found")
    session.delete(return_book)
    session.commit()
    return {"detail": f"Return_book {return_book_id} deleted"}

# Delete all Return_book
@app.delete("/Return_book", status_code=204)
def delete_all_Return_book(session: Session=Depends(get_session)):
    return_book = session.exec(select(Return_book)).all()
    for return_book in return_book:
        session.delete(return_book)
    session.commit()
    return {"detail": "All Return_book deleted"}



