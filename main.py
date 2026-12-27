from pathlib import Path

ENTRY = "Stack grated sharp cheddar and Gruyere in thick sourdough, brush outsides with mayo, cook on low 4 min/side (covered first side), then press Parm into the crust 30 sec/side for a lacy frico."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY + "\n", encoding="ascii")
print(ENTRY)
