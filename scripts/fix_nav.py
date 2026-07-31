import re
import os

base_dir = r'd:\Projects\MadeByLoops'
html_files = [f for f in os.listdir(base_dir) if f.endswith('.html')]

# Clean bottom nav
bottom_nav = '''<nav class="fixed bottom-0 w-full z-50 bg-surface/90 backdrop-blur-xl pb-safe shadow-[0_-1px_8px_rgba(123,84,85,0.05)]">
<div class="h-16 flex justify-around items-center px-4 max-w-md mx-auto">
<a class="flex flex-col items-center gap-1 {home_class}" href="index.html">
<span class="material-symbols-outlined text-[24px]">home</span>
<span class="text-[10px] font-label-sm">Home</span>
</a>
<a class="flex flex-col items-center gap-1 {shop_class}" href="shop.html">
<span class="material-symbols-outlined text-[24px]">storefront</span>
<span class="text-[10px] font-label-sm">Shop</span>
</a>
</div>
</nav>'''

for html_file in html_files:
    file_path = os.path.join(base_dir, html_file)
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    home_class = 'text-primary' if html_file == 'index.html' else 'text-on-surface-variant hover:text-primary transition-colors'
    shop_class = 'text-primary' if html_file == 'shop.html' else 'text-on-surface-variant hover:text-primary transition-colors'
    
    current_nav = bottom_nav.format(home_class=home_class, shop_class=shop_class)
    
    # Replace the existing nav if present
    nav_pattern = r'<nav class="fixed bottom-0[^>]*>[\s\S]*?</nav>'
    
    if re.search(nav_pattern, content):
        content = re.sub(nav_pattern, current_nav, content)
    else:
        # If no bottom nav exists, append it right before the script tags or at the end of body.
        # This will add it to custom-orders and product.html
        if '</body>' in content:
            content = content.replace('</body>', current_nav + '\n</body>')

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Restored and updated bottom nav.")
