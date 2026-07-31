import os

files_to_process = [
    (r"C:\Users\CHAITANYA\.gemini\antigravity-ide\brain\986bd44d-d353-4c79-97d6-129828542f9f\.system_generated\steps\72\content.md", "index.html"),
    (r"C:\Users\CHAITANYA\.gemini\antigravity-ide\brain\986bd44d-d353-4c79-97d6-129828542f9f\.system_generated\steps\73\content.md", "custom-orders.html"),
    (r"C:\Users\CHAITANYA\.gemini\antigravity-ide\brain\986bd44d-d353-4c79-97d6-129828542f9f\.system_generated\steps\74\content.md", "shop.html"),
    (r"C:\Users\CHAITANYA\.gemini\antigravity-ide\brain\986bd44d-d353-4c79-97d6-129828542f9f\.system_generated\steps\75\content.md", "tote.html"),
]

for src, dest in files_to_process:
    with open(src, 'r', encoding='utf-8') as f:
        content = f.read()
    
    html_start = content.find("<html")
    if html_start != -1:
        html_content = content[html_start:]
        with open(os.path.join(r"d:\Projects\MadeByLoops", dest), 'w', encoding='utf-8') as out:
            out.write(html_content)
        print(f"Written {dest}")
    else:
        print(f"Error: <html not found in {src}")

print("Done")
