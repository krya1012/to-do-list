from datetime import datetime, timedelta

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


def print_tasks(rows):
    if not rows:
        print("Nothing to do!")
    else:
        for i, row in enumerate(rows, 1):
            print(f"{i}. {row}")


def print_today_tasks():
    today = datetime.today().date()
    rows = session.query(Table).filter(Table.deadline == today).all()
    print(f"Today {today.day} {today.strftime('%b')}:")
    print_tasks(rows)
    print()


def print_week_tasks():
    today = datetime.today().date()
    for i in range(7):
        day = today + timedelta(days=i)
        rows = session.query(Table).filter(Table.deadline == day).all()
        print(f"{day.strftime('%A')} {day.day} {day.strftime('%b')}:")
        print_tasks(rows)
        print()


def print_all_tasks():
    rows = session.query(Table).order_by(Table.deadline).all()
    print("All tasks:")
    if not rows:
        print("Nothing to do!")
    else:
        for i, row in enumerate(rows, 1):
            print(f"{i}. {row}. {row.deadline.day} {row.deadline.strftime('%b')}")
    print()


def add_task():
    task = input("Enter a task\n")
    deadline = input("Enter a deadline\n")
    deadline_date = datetime.strptime(deadline, '%Y-%m-%d').date()
    session.add(Table(task=task, deadline=deadline_date))
    session.commit()
    print("The task has been added!\n")


def main():
    while True:
        print("1) Today's tasks")
        print("2) Week's tasks")
        print("3) All tasks")
        print("4) Add a task")
        print("0) Exit")
        choice = input("> ")

        if choice == "1":
            print()
            print_today_tasks()
        elif choice == "2":
            print()
            print_week_tasks()
        elif choice == "3":
            print()
            print_all_tasks()
        elif choice == "4":
            print()
            add_task()
        elif choice == "0":
            print("\nBye!")
            break


if __name__ == '__main__':
    main()
