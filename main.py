import os
line = "★★☆☆☆ Died 47 times, looted my corpse, skipped my dying speech — would not respawn here again."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line + "\n")
print(line)
