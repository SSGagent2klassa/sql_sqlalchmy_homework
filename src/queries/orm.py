from sqlalchemy import distinct, func, select
from sqlalchemy.orm import aliased
from database import session_factory
from models import *

def task_1():
    with session_factory() as session:
        p = aliased(Products)
        b = aliased(Brands)
        query = (select(p.product_name, b.brand_name)
                .join(b, p.brand_id == b.brand_id))
        res = session.execute(query).all()
        print(res)

def task_2():
    with session_factory() as session:
        query = (select(Staffs.first_name, Staffs.last_name, Stores.store_name)
                 .join(Staffs, Staffs.store_id == Stores.store_id)
                 .where(Staffs.active == 1))
        res = session.execute(query).all()
        print(res)
        
def task_3(store_id: int):
    with session_factory() as session:
        c = aliased(Customers)
        subq = (
            select(
                Orders,
                Stores
            )
            .join(Orders, Orders.store_id == Stores.store_id)
            .where(Stores.store_id == store_id)
            .subquery()
        )
        
        # Основной запрос: находим клиентов, которые делали заказы в этом магазине
        query = (
            select(
                subq.c.store_name,
                c.first_name,
                c.last_name,
                c.phone,
                c.email
            )
            .join(c, subq.c.customer_id == c.customer_id)
            .distinct()
            
        )
        
        res = session.execute(query).all()
        print(res)

def task_4():
    with session_factory() as session:
        
        query = (select(
            Products.product_name, 
            func.count()
            .label('count_of_products')
        )
                 .join(Categories, 
                       Categories.category_id == Products.category_id)
                 
                 .group_by(Products.product_name))
        
        res = session.execute(query).all()
        print(res)

def task_5():
    with session_factory() as session:
        query = (
            select(Customers.customer_id,
                   Customers.first_name,
                   Customers.last_name,
                   func.count().label('count_of_orders'))
            .join(Orders, Orders.customer_id == Customers.customer_id)
            .group_by(Customers.customer_id)
            
        )
        res = session.execute(query).all()
        print(res)