from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

engine = create_engine('sqlite:///app.db')
Base = declarative_base()

class Task(Base):
    __tablename__ = 'tasks'
    id = Column(Integer, primary_key=True)
    text = Column(String)
    done = Column(Boolean, default=False)

Base.metadata.create_all(engine)
print("Table created successfully.")

Session = sessionmaker(bind=engine)
session = Session()

new_task = Task(text="Sample Task")
session.add(new_task)
session.commit()
print("New task added successfully.")

all_tasks = session.query(Task).all()
for task in all_tasks:
    print(f"Task ID: {task.id}, Text: {task.text}, Done: {task.done}")

session.close()