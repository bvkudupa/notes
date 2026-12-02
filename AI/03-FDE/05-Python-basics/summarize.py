from pathlib import Path
ticket_list = []
file = Path(__file__).resolve().parent / "tickets.txt"
with open(file) as f:
    text = f.read()

cnt = 0
for line in text.splitlines():
    cnt += 1

print(cnt)

print(text.count("high"))
