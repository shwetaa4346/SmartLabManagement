from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

app = FastAPI(
    title="Smart Lab Management System",
    description="LAN based Smart Laboratory Management System",
    version="1.0"
)

# Allow the teacher dashboard to communicate with the server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Temporary student storage
# Later we will replace this with MongoDB
students = {}


@app.get("/")
def home():

    return {
        "project": "Smart Lab Management System",
        "status": "Server Running",
        "version": "1.0"
    }


@app.get("/students")
def get_students():

    return list(students.values())


@app.get("/stats")
def get_stats():

    total = len(students)

    active = sum(
        1
        for student in students.values()
        if student["status"] == "Active"
    )

    idle = sum(
        1
        for student in students.values()
        if student["status"] == "Idle"
    )

    offline = sum(
        1
        for student in students.values()
        if student["status"] == "Offline"
    )

    return {
        "total": total,
        "active": active,
        "idle": idle,
        "offline": offline
    }


@app.websocket("/ws/student")
async def student_websocket(websocket: WebSocket):

    await websocket.accept()

    student_id = None

    try:

        while True:

            data = await websocket.receive_json()

            message_type = data.get("type")


            # Student registration
            if message_type == "register":

                student_id = data.get("student_id")

                name = data.get("name")


                students[student_id] = {

                    "student_id": student_id,

                    "name": name,

                    "status": "Active",

                    "application": "Unknown",

                    "activity": "Connected",

                    "last_activity":
                        datetime.now().strftime(
                            "%H:%M:%S"
                        )

                }


                print(
                    f"[CONNECTED] {name} ({student_id})"
                )


                await websocket.send_json({

                    "type":
                        "registration_success",

                    "message":
                        "Connected to Smart Lab Server"

                })


            # Student activity
            elif message_type == "activity":

                if student_id in students:

                    students[student_id][
                        "status"
                    ] = data.get(
                        "status",
                        "Active"
                    )


                    students[student_id][
                        "application"
                    ] = data.get(
                        "application",
                        "Unknown"
                    )


                    students[student_id][
                        "activity"
                    ] = data.get(
                        "activity",
                        "Working"
                    )


                    students[student_id][
                        "last_activity"
                    ] = datetime.now().strftime(
                        "%H:%M:%S"
                    )


    except WebSocketDisconnect:

        if student_id in students:

            students[student_id][
                "status"
            ] = "Offline"


        print(
            f"[DISCONNECTED] {student_id}"
        )