import re
import os

with open(r'd:\Projects\MadeByLoops\tote.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace main product image
content = re.sub(
    r'<img alt="Sage Green Shell Tote"[^>]+>',
    r'<img alt="Sunflower Sling Bag" class="w-full h-full object-cover" src="./Sunflower SlingBag.jpg"/>',
    content
)

# Replace thumbnail images (just use the same image or variations if there were any, but we'll use the same one for simplicity)
thumb_pattern = r'<img class="w-full h-full object-cover" src="https://[^"]+"/>'
content = re.sub(thumb_pattern, r'<img class="w-full h-full object-cover" src="./Sunflower SlingBag.jpg"/>', content)

# Replace Title and Description
content = content.replace('Sage Green Shell Tote', 'Sunflower Sling Bag')
content = content.replace('MBL-003', 'MBL-SFL-BAG')
content = content.replace('Accessories', 'Bags & Wallets')
content = content.replace(
    'A beautiful, handcrafted shell tote bag in a calming sage green.',
    'A vibrant, handcrafted sling bag featuring beautiful crochet sunflower motifs.'
)

with open(r'd:\Projects\MadeByLoops\product.html', 'w', encoding='utf-8') as f:
    f.write(content)

# Delete the old tote.html
if os.path.exists(r'd:\Projects\MadeByLoops\tote.html'):
    os.remove(r'd:\Projects\MadeByLoops\tote.html')

print("Updated product.html")
