from datetime import datetime
import os


def mark_attendance(name):

    today_date = datetime.now().strftime("%Y-%m-%d")

    # If file doesn't exist, create it
    if not os.path.exists("attendance.csv"):

        with open("attendance.csv", "w") as f:
            pass

    already_marked = False

    with open("attendance.csv", "r") as f:

        lines = f.readlines()

        for line in lines:

            data = line.strip().split(",")

            if len(data) >= 2:

                saved_name = data[0]
                saved_datetime = data[1]

                saved_date = saved_datetime.split(" ")[0]

                if saved_name == name and saved_date == today_date:

                    already_marked = True
                    break

    if not already_marked:

        now = datetime.now()

        time_string = now.strftime("%Y-%m-%d %H:%M:%S")

        with open("attendance.csv", "a") as f:

            f.write(f"{name},{time_string}\n")

        print(f"{name} marked present")