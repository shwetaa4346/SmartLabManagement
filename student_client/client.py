import asyncio
import json
import random
import websockets


# ==========================================
# SMART LAB STUDENT CLIENT
# ==========================================

SERVER_URL = "ws://127.0.0.1:8000/ws/student"


async def run_student_client():

    print()
    print("=" * 55)
    print("          SMART LAB - STUDENT CLIENT")
    print("=" * 55)
    print()

    student_id = input("Enter Student ID: ").strip()

    student_name = input("Enter Student Name: ").strip()

    if not student_id or not student_name:

        print()
        print("Student ID and Name are required.")

        return


    print()
    print("Connecting to Smart Lab Server...")
    print()


    try:

        async with websockets.connect(
            SERVER_URL
        ) as websocket:


            # --------------------------------------
            # REGISTER STUDENT
            # --------------------------------------

            registration = {

                "type": "register",

                "student_id":
                    student_id,

                "name":
                    student_name

            }


            await websocket.send(
                json.dumps(registration)
            )


            response = await websocket.recv()

            response_data = json.loads(response)


            if response_data.get("type") == "registration_success":

                print("=========================================")
                print("       CONNECTED SUCCESSFULLY")
                print("=========================================")

                print()

                print(
                    "Student:",
                    student_name
                )

                print(
                    "ID:",
                    student_id
                )

                print()

                print(
                    "Connected to Smart Lab Server."
                )

                print(
                    "Activity monitoring started."
                )

                print()

            else:

                print(
                    "Server response:",
                    response_data
                )


            # --------------------------------------
            # SIMULATED ACTIVITY
            # --------------------------------------

            applications = [

                "VS Code",

                "Google Chrome",

                "GitHub",

                "PyCharm",

                "Command Prompt"

            ]


            activities = [

                "Writing code",

                "Reading documentation",

                "Working on practical",

                "Searching reference material",

                "Running program"

            ]


            while True:


                application = random.choice(
                    applications
                )


                activity = random.choice(
                    activities
                )


                activity_data = {

                    "type":
                        "activity",

                    "status":
                        "Active",

                    "application":
                        application,

                    "activity":
                        activity

                }


                await websocket.send(
                    json.dumps(activity_data)
                )


                print(
                    f"[ACTIVITY] "
                    f"{application} | "
                    f"{activity}"
                )


                await asyncio.sleep(5)


    except ConnectionRefusedError:

        print()
        print("ERROR: Could not connect to server.")
        print()
        print(
            "Make sure the FastAPI server is running:"
        )
        print()
        print(
            "uvicorn main:app "
            "--host 0.0.0.0 "
            "--port 8000"
        )


    except websockets.exceptions.ConnectionClosed:

        print()
        print("Connection to server closed.")


    except Exception as error:

        print()
        print("ERROR:", error)


# ==========================================
# PROGRAM START
# ==========================================

if __name__ == "__main__":

    asyncio.run(
        run_student_client()
    )