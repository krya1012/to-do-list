from datetime import datetime

from sqlalchemy import Column, Date, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()


class Table(Base):
    __tablename__ = 'task'
    id = Column(Integer, primary_key=True)
    task = Column(String, default='default_task')
    deadline = Column(Date, default=datetime.today())

    def __repr__(self):
        return self.task


engine = create_engine('sqlite:///todo.db?check_same_thread=False')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()


def print_today_tasks():
    rows = session.query(Table).filter(Table.deadline == datetime.today().date()).all()
    print("Today:")
    if not rows:
        print("Nothing to do!")
    else:
        for i, row in enumerate(rows, 1):
            print(f"{i}. {row}")
    print()


def add_task():
    task = input("Enter a task\n")
    session.add(Table(task=task, deadline=datetime.today().date()))
    session.commit()
    print("The task has been added!\n")


def main():
    while True:
        print("1) Today's tasks")
        print("2) Add a task")
        print("0) Exit")
        choice = input("> ")

        if choice == "1":
            print()
            print_today_tasks()
        elif choice == "2":
            print()
            add_task()
        elif choice == "0":
            print("\nBye!")
            break


if __name__ == '__main__':
    main()
