import os

# One Packet, One Genius Upgrade: toast the dry block first, then simmer in
# half the water — crisp edges, thick nutty broth, street-stall depth.
ENTRY = "Toast the dry noodle block in sesame oil until its edges crisp, then simmer it in half the water so the broth turns thick, nutty and slick as a street-stall ramen."

assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} outside 1-180"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
