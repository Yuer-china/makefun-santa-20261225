line = "Ho ho ho, sorry kid, blame the reindeer: one sneeze at 30,000 feet and your bike became socks. Even Santa cannot steer a sneeze!"
try:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
except Exception:
    pass
print(line)
