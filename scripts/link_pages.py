import re
import os

base_dir = r'd:\Projects\MadeByLoops'
html_files = [f for f in os.listdir(base_dir) if f.endswith('.html')]

for html_file in html_files:
    file_path = os.path.join(base_dir, html_file)
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace hrefs in a tags that have data-path
    content = re.sub(
        r'data-path="home"\s*href="[^"]*"',
        r'data-path="home" href="index.html"',
        content
    )
    content = re.sub(
        r'data-path="shop"\s*href="[^"]*"',
        r'data-path="shop" href="shop.html"',
        content
    )
    content = re.sub(
        r'data-path="custom-orders"\s*href="[^"]*"',
        r'data-path="custom-orders" href="custom-orders.html"',
        content
    )
    content = re.sub(
        r'data-path="instagram"\s*href="[^"]*"',
        r'data-path="instagram" href="https://www.instagram.com/snehak_22/" target="_blank"',
        content
    )

    # Make the current page active in the bottom navigation (if it exists)
    # The bottom nav uses <span class="... text-primary"> for active, text-on-surface-variant for inactive.
    # It also has text-primary on the <a> tag itself.
    
    # First, let's reset all bottom nav links to inactive.
    nav_pattern = r'(<nav class="fixed bottom-0[^>]*>[\s\S]*?</nav>)'
    
    def update_bottom_nav(match):
        nav_block = match.group(1)
        # Make all inactive first
        nav_block = re.sub(r'text-primary', r'text-on-surface-variant', nav_block)
        
        # Now make the current file active
        if html_file == 'index.html':
            active_path = 'home'
        elif html_file == 'shop.html':
            active_path = 'shop'
        else:
            active_path = None
            
        if active_path:
            # We need to find the a tag with data-path="active_path" and change its text-on-surface-variant to text-primary
            # Also the span inside it.
            # Using regex to target the specific a tag block.
            a_tag_pattern = rf'(<a[^>]*data-path="{active_path}"[^>]*>)([\s\S]*?)(</a>)'
            def make_active(m):
                a_tag_open = m.group(1).replace('text-on-surface-variant', 'text-primary')
                inner_content = m.group(2).replace('text-on-surface-variant', 'text-primary')
                return a_tag_open + inner_content + m.group(3)
            
            nav_block = re.sub(a_tag_pattern, make_active, nav_block)
            
        return nav_block

    content = re.sub(nav_pattern, update_bottom_nav, content)

    # Let's also link product images/cards in shop to product.html
    # In shop.html, clicking "Order on Instagram" opens modal, but the product card itself doesn't link anywhere.
    # Let's wrap the image in a link to product.html, or just add an href.
    if html_file == 'shop.html':
        content = re.sub(
            r'<div class="relative overflow-hidden rounded-xl bg-surface-container aspect-\[4/5\]">',
            r'<a href="product.html" class="relative overflow-hidden rounded-xl bg-surface-container aspect-[4/5] block">',
            content
        )
        content = content.replace('</div>\n            <div class="pt-5 flex flex-col">', '</a>\n            <div class="pt-5 flex flex-col">')

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Links updated across all HTML files.")
