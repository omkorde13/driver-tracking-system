from fastapi import FastAPI, WebSocket
from redis_service import publish_location

app = FastAPI()

connected_clients = []


@app.get("/")
async def home():

    return {
        "message": "Real-Time Driver Tracking Running"
    }


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await websocket.accept()

    connected_clients.append(websocket)

    try:

        while True:

            # Receive driver update
            data = await websocket.receive_text()

            driver_id, location = data.split(",")

            # Publish to Redis
            publish_location(driver_id, location)

            # Broadcast to all clients
            for client in connected_clients:

                await client.send_text(
                    f"Driver {driver_id} location: {location}"
                )

    except:

        connected_clients.remove(websocket)