from sqlalchemy import create_engine, select, update, delete, and_, or_
from sqlalchemy.orm import sessionmaker, Session, selectinload, joinedload
from config import settings
from models import Base, Users, Courses, Teacher
from schemas import UserDetail

engine = create_engine(
    url=settings.postgres_dsn,
    echo=True
)

make_session = sessionmaker(
    bind=engine,
    expire_on_commit=False
)


class Orm_db:
    def __init__(self, recreate: bool):
        if recreate:
            Base.metadata.drop_all(engine)
        Base.metadata.create_all(engine)

    @staticmethod
    def create_users(user_username: str):
        with make_session() as session:
            user = Users(
                username=user_username
            )
        session.add(user)
        session.commit()
        session.refresh(user)

        print(user.id)
        print(user.username)

    @staticmethod
    def get_all_users():
        with make_session() as session:
            query = select(Users)
            result = session.execute(query)

            for user in result.scalars():
                print(user.id)
                print(user.username)
                print("===========")

    @staticmethod
    def get_by_users_id(user_id: int):
        with make_session() as session:
            query = select(Users).where(Users.id == user_id)
            result = session.execute(query)
            data = UserDetail.model_validate(result.scalar(), from_attributes=True)
            print(data)
            print(data.id)
            print(data.username)

    @staticmethod
    def update_user(user_id: int, username: str):
        with make_session() as session:
            stmt = update(Users).where(Users.id == user_id).values(username=username)
            session.execute(stmt)
            session.commit()

    @staticmethod
    def delete_user(user_id: int):
        with make_session() as session:
            stmt = delete(Users).where(Users.id == user_id)
            # stmt = delete(Users).where(and_(Users.id == user_id, Users.username == ""))
            session.execute(stmt)
            session.commit()

    @staticmethod
    def create_courses(teacher_id: int, title_name: str, description: str | None = None):
        with make_session() as session:
            yangi_kurs = Courses(teacher_id=teacher_id, title=title_name, description=description)
            session.add(yangi_kurs)
            session.commit()
            session.refresh(yangi_kurs)

        print(f"Kurs ID: {yangi_kurs.id}")
        print(f"Kurs Title: {yangi_kurs.title}")

    @staticmethod
    def get_all_courses():
        with make_session() as session:
            query = select(Courses)
            result = session.execute(query)
            print(result.scalars().all())

    @staticmethod
    def get_by_courses_id(course_id: int):
        with make_session() as session:
            query = select(Courses).where(Courses.id == course_id).options(
                joinedload(Courses.teacher)
            )
            result = session.execute(query)
            course_data = result.scalar()
            print(course_data.title)
            print(course_data.teacher.full_name)
            print(course_data.teacher.salary)

    @staticmethod
    def create_teachers(name: str, experience: int, monthly_salary: int):
        with make_session() as session:
            new_teachers = Teacher(full_name=name, exp=experience, salary=monthly_salary)
            session.add(new_teachers)
            session.commit()
            session.refresh(new_teachers)

        print(new_teachers.id)
        print(new_teachers.full_name)

    @staticmethod
    def get_all_teachers():
        with make_session() as session:
            query = select(Teacher)
            result = session.execute(query)
            print(result.scalars().all())

    @staticmethod
    def get_teacher_by_id(teacher_id: int):
        with make_session() as session:
            query = select(Teacher).where(Teacher.id == teacher_id)
            result = session.execute(query)
            print(result.scalar())


db_orm = Orm_db(recreate=False)
# db_orm.create_users(user_username="Tony")
# db_orm.get_all_users()
# db_orm.update_user(1, "Rano")
# db_orm.get_all_users()
# db_orm.get_by_users_id(1)
# db_orm.create_teachers(
#     name="Tolibjon",
#     experience=400,
#     monthly_salary=60
# )
# db_orm.create_courses(
#     title_name="Matematika",
#     teacher_id=1,
#     description=None
# )
# db_orm.create_courses(
#     title_name="Fizika",
#     teacher_id=1,
#     description="Enshtain"
# )

# db_orm.get_all_courses()
# db_orm.get_by_courses_id(course_id=2)