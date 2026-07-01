from modules.score_tracker import extract_runs

text = "IND 39-0 5.2"

runs = extract_runs(text)

print("Runs:", runs)