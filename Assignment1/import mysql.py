
import mysql.connector

connection = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password="Bunny@18",
    database="s_a"
)


# CREATE operation
def create_record():
    sensor_id = int(input("Enter Sensor ID: "))
    m_level = float(input("Enter Moisture Level: "))

    q =f"""INSERT INTO s_m (sensor_id, m_level)
           VALUES ({sensor_id},{m_level});"""

    c = connection.cursor()
    c.execute(q)
    connection.commit()

    print("Record inserted successfully!")
    c.close()


# READ operation
def read_record():
  

    q = "SELECT * FROM s_m"
    c = connection.cursor()
    c.execute(q)

    records = c.fetchall()

    print("\n--- All Sensor Records ---")

    for row in records:
        print(row)

    c.close()


# UPDATE operation
def update_record():
    m_level = float(input("Enter New Moisture Level: "))
    sensor_id = int(input("Enter Sensor ID: "))
   

    q = """UPDATE s_m
           SET moisture_level = {m_level}
           WHERE sensor_id ={sensor_id};"""

    c = connection.cursor()
    c.execute(q)
    connection.commit()

    print("Record updated successfully!")
    c.close()


# DELETE operation
def delete_record():
    sensor_id = int(input("Enter Sensor ID: "))

    q = "DELETE FROM s_m WHERE sensor_id ={sensor_id};"

    c = connection.cursor()
    c.execute(q)
    connection.commit()

    print("Record deleted successfully!")
    c.close()


# Display records below threshold
def threshold_record():
    threshold = float(input("Enter Moisture Threshold: "))

    q = """SELECT * FROM s_m
           WHERE moisture_level < {threshold};"""

    c = connection.cursor()
    c.execute(q)

    records = c.fetchall()

    print("\n--- Low Moisture Records ---")

    for row in records:
        print(row)

    c.close()


# Main menu
while True:

    print("\n===== SMART AGRICULTURE IoT =====")
    print("1. Insert Sensor Reading")
    print("2. Display All Records")
    print("3. Update Sensor Reading")
    print("4. Delete Sensor Reading")
    print("5. Search Below Threshold")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        create_record()

    elif choice == 2:
        read_record()

    elif choice == 3:
        update_record()

    elif choice == 4:
        delete_record()

    elif choice == 5:
        threshold_record()

    elif choice == 6:
        print("Program terminated.")
        break

    else:
        print("Invalid choice! Try again.")

connection.close()
