import subprocess
import json
from datetime import datetime

def get_macos_events():
    """
    Fetches today's events from the macOS Calendar app using AppleScript.
    """
    script = """
    set totalEvents to ""
    tell application "Calendar"
        set todayStart to (current date)
        set time of todayStart to 0
        set todayEnd to todayStart + (1 * days)
        
        repeat with aCalendar in calendars
            set theEvents to (every event of aCalendar where its start date is greater than or equal to todayStart and its start date is less than todayEnd)
            repeat with anEvent in theEvents
                set eventSummary to (summary of anEvent)
                set eventStart to (start date of anEvent)
                set totalEvents to totalEvents & eventSummary & "|" & eventStart & "\\n"
            end repeat
        end repeat
    end tell
    get totalEvents
    """
    
    try:
        result = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
        if result.returncode != 0:
            print(f"AppleScript error: {result.stderr}")
            return []
        
        output = result.stdout.strip()
        if not output:
            return []
            
        events = []
        for line in output.split('\n'):
            if '|' in line:
                summary, start_str = line.split('|', 1)
                # Attempt to parse the time (e.g., "Sunday, 19 April 2026 at 10:00:00 AM")
                # AppleScript date formats vary by region, so we'll do a simple extraction
                time_val = "All Day"
                if "at " in start_str:
                    time_val = start_str.split("at ")[1].rsplit(":", 1)[0] # e.g. "10:00 AM"
                
                events.append({
                    "time": time_val,
                    "title": summary,
                    "priority": "Dynamic" # Let AI decide
                })
        
        return events
    except Exception as e:
        print(f"Error fetching macOS events: {e}")
        return []

if __name__ == "__main__":
    # Test it
    print(get_macos_events())
