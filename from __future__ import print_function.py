from icalendar import Calendar, Event
from datetime import datetime, timedelta
import pytz

tz = pytz.timezone("Asia/Dhaka")
cal = Calendar()
cal.add('prodid', '-//Rudra 6-Month Health Plan//mxm.dk//')
cal.add('version', '2.0')

# --- Weekly routines ---
weekly_schedule = {
    "Mon": [
        ("Wake up & Hydrate", 9, 30, 15),
        ("Stretch + Light Exercise", 9, 45, 30),
        ("Breakfast", 10, 15, 30),
        ("Office Work", 11, 0, 12*60),  # 11 AM - 11 PM
        ("Lunch", 15, 0, 60),
        ("Dinner", 23, 0, 30),
        ("Skin & Hair Routine", 23, 30, 30),
        ("Relaxation", 0, 0, 90),
        ("Sleep", 2, 0, 420)
    ],
    "Tue": [],  # Same as Mon
    "Wed": [],  # Same as Mon
    "Thu": [],  # Same as Mon
    "Fri": [
        ("Wake up & Hydrate", 9, 0, 15),
        ("Workout", 9, 15, 30),
        ("Breakfast", 9, 45, 30),
        ("Home Office", 10, 0, 9*60),  # 10 AM - 7 PM
        ("Lunch", 13, 0, 60),
        ("Dinner", 19, 0, 30),
        ("Evening Exercise", 20, 0, 45),
        ("Skin & Hair Routine", 21, 0, 30),
        ("Relaxation / Hobby", 21, 30, 90),
        ("Sleep", 2, 0, 420)
    ],
    "Sat": [
        ("Wake up & Hydrate", 9, 30, 15),
        ("Long Workout", 10, 0, 60),
        ("Breakfast", 11, 0, 30),
        ("Deep Work / Learning", 12, 0, 90),
        ("Lunch", 14, 0, 60),
        ("Hobby / Outdoor", 16, 0, 60),
        ("Snack + Hydrate", 17, 30, 30),
        ("Evening Workout", 21, 0, 60),
        ("Dinner", 22, 0, 60),
        ("Skin & Hair Routine", 23, 0, 30),
        ("Relaxation / Journaling", 23, 30, 90),
        ("Sleep", 2, 0, 420)
    ]
}

# Fill Tue, Wed, Thu same as Mon
weekly_schedule["Tue"] = weekly_schedule["Mon"]
weekly_schedule["Wed"] = weekly_schedule["Mon"]
weekly_schedule["Thu"] = weekly_schedule["Mon"]

# Hydration reminders every 2 hours from wake-up to sleep
def hydration_reminders(day_date, wake_hour=9, sleep_hour=2):
    reminders = []
    # adjust end time to next day if needed
    end_date = day_date + timedelta(days=1)
    current = day_date.replace(hour=wake_hour, minute=0, second=0)
    end_time = end_date.replace(hour=sleep_hour, minute=0, second=0)
    while current <= end_time:
        reminders.append(("Drink Water 💧 Stay hydrated!", current.hour, current.minute, 5))
        current += timedelta(hours=2)
    return reminders

# --- Generate 6 months schedule ---
start_date = datetime(2025, 1, 13, tzinfo=tz)  # Monday
weeks = 26  # ~6 months
for week in range(weeks):
    for day_offset in range(7):
        day_date = start_date + timedelta(days=week*7 + day_offset)
        weekday = day_date.strftime("%a")
        events_today = weekly_schedule.get(weekday, [])
        # Add routine events
        for name, h, m, duration_min in events_today:
            event = Event()
            start = day_date.replace(hour=h % 24, minute=m, second=0)
            end = start + timedelta(minutes=duration_min)
            event.add('summary', name)
            event.add('dtstart', start)
            event.add('dtend', end)
            event.add('dtstamp', datetime.now(tz))
            cal.add_component(event)
        # Add hydration reminders
        for name, h, m, duration_min in hydration_reminders(day_date):
            event = Event()
            start = day_date.replace(hour=h % 24, minute=m, second=0)
            end = start + timedelta(minutes=duration_min)
            event.add('summary', name)
            event.add('dtstart', start)
            event.add('dtend', end)
            event.add('dtstamp', datetime.now(tz))
            cal.add_component(event)

# --- Save to ICS ---
ics_file_path = "Rudra_6Month_Health_Schedule.ics"
with open(ics_file_path, 'wb') as f:
    f.write(cal.to_ical())

print(f"✅ ICS file created: {ics_file_path}")

