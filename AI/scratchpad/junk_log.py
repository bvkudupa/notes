data = f"server responded with 404 error, pls stop it" * 100
with open("log.txt", "w") as f:
    f.write(data)
