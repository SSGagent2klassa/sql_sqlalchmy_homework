from sqlalchemy.ext.automap import automap_base
from sqlalchemy import create_engine
from config import settings
from sqlalchemy.orm import sessionmaker


engine = create_engine(url=settings.db_url)

Base = automap_base()

Base.prepare(autoload_with=engine)

session_factory = sessionmaker(engine)



