import os
import httpx

async def get_weather():
    """
    Fetches real-time weather using a keyless system-style query (wttr.in).
    """
    try:
        async with httpx.AsyncClient() as client:
            # We use format=3 for a concise "City: Condition Temp" string
            res = await client.get("https://wttr.in/Bangalore?format=3")
            
            if res.status_code == 200:
                return res.text.strip()
            
            return "Weather: Service Temporarily Unavailable"
    except Exception as e:
        print(f"Weather error: {e}")
        return "Weather: Service Unavailable"
