# You will need to write your database connection file
# before being able to run your seed file
from db.data.index import index as data

from db.connection import create_conn, close_db
import json


parks = data["parks"]
rides = data["rides"]

def seed(db, parks, rides, stalls, foods):
    '''Seeds database'''
    db.run("DROP TABLE IF EXISTS rides;")
    db.run("DROP TABLE IF EXISTS stalls;")
    db.run("DROP TABLE IF EXISTS foods;")
    db.run("DROP TABLE IF EXISTS stalls_foods;")
    db.run("DROP TABLE IF EXISTS parks;")
    create_parks(db)
    create_rides(db)
    insert_parks(db, parks)
    insert_rides(db, rides)

def create_parks(db):
    db.run(
        """    
            CREATE TABLE parks (
                park_id SERIAL PRIMARY KEY,
                park_name VARCHAR(100),
                annual_attendance INT,
                year_opened INT
            );
        """
    )

def create_rides(db):
    db.run(
        """    
            CREATE TABLE rides (
                ride_id SERIAL PRIMARY KEY,
                park_id INT REFERENCES parks(park_id),
                ride_name VARCHAR(100),
                year_opened INT,
                votes INT
            );
        """
    )

def insert_parks(db, parks):
    for park in parks:
        # print(park)
        name = park["park_name"]
        park_year_opened = park["year_opened"]
        park_annual_attendance = park["annual_attendance"]

        db.run(
            """    
                INSERT INTO parks
                    (park_name, year_opened, annual_attendance)
                VALUES
                    (:name, :park_year_opened, :park_annual_attendance);     
            """,
            name = name,
            park_year_opened = park_year_opened,
            park_annual_attendance = park_annual_attendance
        )


def insert_rides(db, rides):
    for ride in rides:
        print(ride)
        name = ride["ride_name"]
        ride_year_opened = ride["year_opened"]
        ride_votes = ride["votes"]

        db.run(
            """    
                INSERT INTO rides
                    (ride_name, year_opened, votes)
                VALUES
                    (:name, :ride_year_opened, :ride_votes);     
            """,
            name = name,
            ride_year_opened = ride_year_opened,
            ride_votes = ride_votes
        )

def insert_employees(db, employees):
    for employee in employees:
        # print(employee)
        department_id = employee["department_id"]
        employees_name = employee["name"]
        employees_role = employee["role"]
        employees_hire_date = employee["hire_date"]

        db.run(
            """    
                INSERT INTO employees
                    (department_id, name, role, hire_date)
                VALUES
                    (:department_id, :employees_name, :employees_role, :employees_hire_date);     
            """,
            department_id = department_id,
            employees_name = employees_name,
            employees_role = employees_role,
            employees_hire_date = employees_hire_date
        )
