from modules.event_storage import add_event
from modules.event_storage import get_events

add_event(25, "FOUR")
add_event(40, "SIX")

print(get_events())