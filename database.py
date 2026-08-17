from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, sessionmaker
from config import settings
from models import Base, Users


engine = create_engine(
    url=settings.postgres_dsn,
    echo=True,
    pool_size=5,
    max_overflow=10
)

make_session = sessionmaker(
    bind=engine,
    expire_on_commit=False,
)


class Orm_db:
    def __init__(self, recreate: bool):
        if recreate:
            Base.metadata.drop_all(engine)
        Base.metadata.create_all(engine)

    @staticmethod
    def create(user_username: str):
        with make_session() as session:
            user = Users(
                username=user_username
            )

            session.add(user)
            session.commit()
            # session.refresh(user)

            print(user.id)
            print(user.username)

    @staticmethod
    def get_all():
        with make_session() as session:
            query = select(Users)
            result = session.execute(query)
            print(result.scalars().all())

    @staticmethod
    def get_by_id(user_id: int):
        with make_session() as session:
            query = select(Users).where(Users.id == user_id)
            result = session.execute(query)
            print(result.scalar().username)



db_orm = Orm_db(recreate=False)
# db_orm.create(user_username="tony")
# db_orm.get_all()
db_orm.get_by_id(3)




