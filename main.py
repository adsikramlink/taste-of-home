import os
line = "Toast your spices in the empty pan until they smell like home, then add the onions - that 30 seconds is the whole recipe."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line + "\n")
print(line)
