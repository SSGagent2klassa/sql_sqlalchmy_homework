from sqlalchemy.ext.automap import automap_base
from sqlalchemy import create_engine
# from sqlalchemy.ext.asyncio import create_async_engine
from config import settings


engine = create_engine(url=settings.db_url)

Base = automap_base()

Base.prepare(autoload_with=engine)
Customers = Base.classes.customers
Orders = Base.classes.orders
print(Customers)


