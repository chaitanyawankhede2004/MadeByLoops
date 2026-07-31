import os
from bs4 import BeautifulSoup

base_dir = r'd:\Projects\MadeByLoops'
html_files = [f for f in os.listdir(base_dir) if f.endswith('.html')]

for html_file in html_files:
    file_path = os.path.join(base_dir, html_file)
    print(f"Processing {html_file}...")
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    soup = BeautifulSoup(content, 'html.parser')
    
    # Update navigation links
    for a in soup.find_all('a'):
        text = a.get_text(strip=True).lower()
        if 'home' in text:
            a['href'] = 'index.html'
        elif 'shop' in text:
            a['href'] = 'shop.html'
        elif 'custom' in text:
            a['href'] = 'custom-orders.html'
        elif 'about' in text:
            a['href'] = 'index.html' # Keep it simple, just go home for now
        elif 'product' in text:
            # Leave product links if any, maybe to product.html
            a['href'] = 'product.html'
    
    # Remove external images
    for img in soup.find_all('img'):
        src = img.get('src', '')
        if not ('assets' in src or src.startswith('./assets') or src.startswith('/assets')):
            # The user wants to remove images that aren't in assets
            print(f"Removing image with src: {src}")
            img.decompose()
            
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(str(soup))

print("Done updating HTML files.")
