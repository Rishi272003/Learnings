import asyncio
import websockets

async def handle(websocket):
    async for message in websocket:
        print("Message from client : ",{message},type(message))
        response = f"Server proceed {message}"
        await websocket.send(response)

async def main():
    await websockets.serve(handle,"localhost",8765)
    print("Websocket is running at ws://localhot:8765")
    await asyncio.Future()

asyncio.run(main())