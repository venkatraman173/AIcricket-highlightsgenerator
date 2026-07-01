from modules.event_classifier import classify_event

previous_score = 35
current_score = 39

event = classify_event(
    str(previous_score),
    str(current_score)
)

print("Event:", event)