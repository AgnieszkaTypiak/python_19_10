from sqlalchemy import Column, Integer, String, DateTime, Boolean, Float, ForeignKey, Table
from sqlalchemy import create_engine, select, update, delete
from sqlalchemy.orm import declarative_base, Session, relationship
from datetime import datetime
import random

Base = declarative_base()

experiment_subject = Table(
    "experiment_subject",
    Base.metadata,
    Column("experiment_id", Integer, ForeignKey("Experiment.id"), primary_key=True),
    Column("subject_id", Integer, ForeignKey("Subject.id"), primary_key=True)
) 

class Experiment(Base):
    __tablename__ = "Experiment"

    id = Column(Integer, primary_key=True)
    title = Column(String(30), nullable = False)
    created_at = Column(DateTime, nullable=False)
    type = Column(Integer, nullable=False)
    finished = Column(Boolean, nullable=False, default=False)

    datapoints = relationship("DataPoint", back_populates= "experiment")
    subjects = relationship(
        "Subject",
        secondary=experiment_subject,
        back_populates="experiments"
    )

class DataPoint(Base):
    __tablename__ = "DataPoint"
    id = Column(Integer, primary_key=True)
    real_value = Column(Float)
    target_value = Column(Float)

    experiment_id = Column(Integer, ForeignKey(Experiment.id))
    experiment = relationship("Experiment", back_populates="datapoints")

class Subject(Base):
    __tablename__ = "Subject"
    id = Column(Integer, primary_key=True)
    gdpr_accepted = Column(Boolean, nullable=False, default=False)
    experiments = relationship(
        "Experiment",
        secondary=experiment_subject,
        back_populates="subjects"
    ) 
     

engine = create_engine("sqlite:///baza.db", echo=True)
# Base.metadata.create_all(engine)

"""
experiments = [Experiment(title="Exp1", created_at = datetime.now(), type=2, finished=False), 
               Experiment(title="Exp2", created_at = datetime.now(), type=3, finished=False)]

datapoints = []

for i in range(10):
    datapoint = DataPoint(real_value=random.random(), target_value=random.random());
    datapoints.append(datapoint)

with Session(engine) as session:
    session.add_all(experiments)
    session.add_all(datapoints)
    session.flush()

    experimentsStm = select(Experiment)
    savedExperiments = session.scalars(experimentsStm)

    print("Saved experiments: ")
    for savedExperiment in savedExperiments:
        print(f"Saved experiment: {savedExperiment.title} created at {savedExperiment.created_at} finished {savedExperiment.finished}")

    datapointsStm = select(DataPoint)
    savedDataPoints = session.scalars(datapointsStm)

    print("Saved Datapoints:")
    for savedDataPoint in savedDataPoints:
        print(f"Data Point: {savedDataPoint.real_value} - {savedDataPoint.target_value}")

    session.execute(update(Experiment).values(finished=True))

    session.flush()

    updatedExperiments = session.scalars(experimentsStm)

    print("Experiments after update")
    for updatedExperiment in updatedExperiments:
        print(f"Saved experiment: {updatedExperiment.title} created at {updatedExperiment.created_at} finished {updatedExperiment.finished}")

    session.execute(delete(Experiment))
    session.execute(delete(DataPoint))

    session.flush()

    dataPoints = session.scalars(datapointsStm)
    print(len(dataPoints.all()))

    experiments = session.scalars(experimentsStm)
    print(len(experiments.all()))

    session.commit()
"""

