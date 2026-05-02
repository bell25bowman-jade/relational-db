from __future__ import annotations
from typing import List, Optional
from sqlalchemy import create_engine, String, ForeignKey, Boolean, func
from sqlalchemy.orm import sessionmaker, relationship, mapped_column, Mapped, DeclarativeBase

class Base(DeclarativeBase):
    pass

# Create engine and session
engine = create_engine('sqlite:///shop.db')
Session = sessionmaker(bind=engine)
session = Session()

# define tables
class User(Base):
    __tablename__ = 'users'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    email: Mapped[str] = mapped_column(String(100))
    
    #one user to many orders
    orders: Mapped[List[Order]] = relationship(back_populates="user")
        
    def __repr__(self):
        return f"User(id={self.id}, name='{self.name}', email='{self.email}')"

    
class Product(Base):
    __tablename__ = 'products'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    price: Mapped[int] = mapped_column()

    #one product to many orders
    orders: Mapped[List[Order]] = relationship(back_populates="product")
    
    def __repr__(self):
        return f"Product(id={self.id}, name='{self.name}', price={self.price})"
    
class Order(Base):
    __tablename__ = 'orders'

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[Optional[int]] = mapped_column(ForeignKey('users.id'))
    product_id: Mapped[Optional[int]] = mapped_column(ForeignKey('products.id'))
    quantity: Mapped[int] = mapped_column()

    #bonus shipping status
    shipped: Mapped[bool] = mapped_column(Boolean, default=False)

    #relationships
    user: Mapped[Optional[User]] = relationship(back_populates="orders")
    product: Mapped[Optional[Product]] = relationship(back_populates="orders")
    
    def __repr__(self):
        return f"Order(id={self.id}, user_id={self.user_id}, product_id={self.product_id}, quantity={self.quantity})"
    
#create tables
Base.metadata.create_all(engine)

#seed users (idempotent)
user1 = session.query(User).filter_by(email="kristia@example.com").first()
if user1 is None:
    user1 = User(name="Kristina", email="kristia@example.com")
    session.add(user1)

user2 = session.query(User).filter_by(email="jade@gmail.com").first()
if user2 is None:
    user2 = User(name="Jade", email="jade@gmail.com")
    session.add(user2)

#seed products (idempotent)
product1 = session.query(Product).filter_by(name="Shirt").first()
if product1 is None:
    product1 = Product(name="Shirt", price=15)
    session.add(product1)

product2 = session.query(Product).filter_by(name="Pants").first()
if product2 is None:
    product2 = Product(name="Pants", price=25)
    session.add(product2)

product3 = session.query(Product).filter_by(name="Shoes").first()
if product3 is None:
    product3 = Product(name="Shoes", price=50)
    session.add(product3)

session.commit()

#seed orders only once
if session.query(Order).count() == 0:
    order1 = Order(user_id=user1.id, product_id=product1.id, quantity=2)
    order2 = Order(user_id=user1.id, product_id=product2.id, quantity=1)
    order3 = Order(user_id=user2.id, product_id=product3.id, quantity=1)
    order4 = Order(user_id=user2.id, product_id=product1.id, quantity=4)
    session.add_all([order1, order2, order3, order4])
    session.commit()

#Queries
print("\n--- all User ---")
users = session.query(User).all()
for user in users:
    print(user)
    
print("\n--- All Product ---")
products = session.query(Product).all()
for product in products:
    print(f"{product.name} - ${product.price}")
    
#print("\n--- All Orders ---")
#orders = session.query(Order).all()
#for order in orders:
#    print(f"User: {order.user.name}, products: {order.product.name}, quantity: {order.quantity}")
    
#update product price
product_to_update = session.query(Product).filter_by(name="Shoes").first()
product_to_update.price = 100
session.commit()
print("\nUpdate Shoe price to $100")

#delete a user by ID
user_to_delete = session.query(User).filter_by(id=2).first()
session.delete(user_to_delete)
session.commit()

users = session.query(User).all()
for user in users:
    print(user)
    
# part 6: bonus

print("\n--- Unshipped Orders ---")
unshipped_orders = session.query(Order).filter_by(shipped=False).all()
for order in unshipped_orders:
    print(order)
    
print("\n--- Total Orders Per User ---")
order_counts = session.query(User.name, func.count(Order.id))\
    .join(Order)\
    .group_by(User.id)\
    .all()
for name, count in order_counts:
    print(f"{name}: {count}: orders")
    