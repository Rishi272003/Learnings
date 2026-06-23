import asyncio
import websockets

async def chat():
    uri = "ws://localhost:8765"
    async with websockets.connect(uri) as websocket:
        print("Connected to server")
        await websocket.send("Hello from product team")
        
        async for message in websocket:
            print(f"Got:{message}")
asyncio.run(chat())