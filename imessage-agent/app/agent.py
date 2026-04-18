import os
from app.weather import get_weather
from app.calendar import get_today_events
from openai import OpenAI

# Initialize OpenAI client if API key is available
openai_api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=openai_api_key) if openai_api_key else None

async def handle_message(message: str) -> str:
    message = message.lower()

    if "good morning" in message or "gm" in message:
        weather = await get_weather()
        events = await get_today_events()

        if client:
            try:
                # One call for the entire briefing + personality
                system_prompt = (
                    "You are 'The Stoic Coach', a minimalist productivity assistant. "
                    "You provide calm, grounded briefings. Avoid fluff. Focus on the essential. "
                    "Use one single grounding insight for the day. Text-native format (iMessage)."
                )
                
                user_prompt = f"""
                Current Weather: {weather}
                Today's Schedule: {events}
                
                Draft a daily briefing. Pick the one most essential task (priority) and keep the message minimalist.
                """

                res = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ]
                )
                return res.choices[0].message.content
            except Exception as e:
                print(f"AI briefing error: {e}")
                return f"GM. Weather: {weather}. Events: {len(events)}. Focus on your first meeting."
        
        # Fallback if no AI client
        return f"Stoic GM. Weather: {weather}. You have {len(events)} events. Focus."

    return "Peace to you. Try saying 'good morning' to begin."
