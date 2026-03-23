from pydantic import BaseModel
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime, date


class Address(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  house_no: int | None=Field(default=None) 
  city: str | None=Field(default=None)
  state: str | None=Field(default=None)
  country: str | None=Field(default=None)
  pincode: int | None=Field(default=None)
  latitude: float | None=Field(default=None)
  longitude: float | None=Field(default=None)


class Library(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name: str | None=Field(default=None)
  phone: str | None=Field(default=None)
  email: str = Field(index=True, unique=True)
  address_id: int | None = Field(default=None, foreign_key="address.id")
  address: Address | None= Relationship()
  total_seat: int | None=Field(default=None)
  available_seat: int | None=Field(default=None)


class Publisher(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name:  str | None=Field(default=None)
  phone: str | None=Field(default=None)
  email: str = Field(index=True, unique=True)
  status: str | None=Field(default=None)


class Category(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name:  str | None=Field(default=None)


class Book(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name:  str | None=Field(default=None)
  title: str | None=Field(default=None)
  category_id: int | None = Field(default=None, foreign_key="category.id")
  category: Category | None = Relationship()
  publisher_id: int | None = Field(default=None, foreign_key="publisher.id")
  publisher: str | None=Field(default=None)
  price: int | None=Field(default=None)
  net_qty: int | None=Field(default=None)
  available_qty: int | None=Field(default=None)


class Member(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name:  str | None=Field(default=None)
  phone: str | None=Field(default=None)
  email: str = Field(index=True, unique=True)
  address_id: int | None = Field(default=None, foreign_key="address.id")
  address: Address | None= Relationship()
  dob: date | None=Field(default=None)
  status: str | None=Field(default=None)


class Staff(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name:  str | None=Field(default=None)
  phone: str | None=Field(default=None)
  email: str = Field(index=True, unique=True)
  address_id: int | None = Field(default=None, foreign_key="address.id")
  address: Address | None = Relationship()


class Salary(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  staff_id: int | None=Field(default=None, foreign_key="staff.id")
  staff:  Staff | None= Relationship()
  amount: float | None=Field(default=None)


class Book_Issued(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  book_id: int | None=Field(default=None, foreign_key="book.id")
  book: Book | None= Relationship()
  member_id: int | None=Field(default=None, foreign_key="member.id")
  member: Member | None= Relationship()
  issue_date: datetime | None=Field(default=None)
  due_date: datetime | None=Field(default=None)
  return_date: datetime | None=Field(default=None)
  penality: bool | None=Field(default=None)
  status: str | None=Field(default=None)


class Penality(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  member_id: int | None=Field(default=None, foreign_key="member.id")
  member: Member | None= Relationship()
  book_id: int | None=Field(default=None, foreign_key="book.id")
  book: Book | None= Relationship()
  amount: int | None=Field(default=None)
  status: str | None=Field(default=None)


class Return_book(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  book_issued_id: int | None=Field(default=None, foreign_key="book_issued.id")
  issue: Book_Issued | None= Relationship()
  date: datetime | None=Field(default=None)
  penality_id: int | None=Field(default=None, foreign_key="penality.id")
  penality: Penality | None= Relationship()

