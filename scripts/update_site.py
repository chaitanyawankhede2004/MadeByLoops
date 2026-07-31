import re
import os

base_dir = r'd:\Projects\MadeByLoops'

# 1. Update shop.html with pricing
shop_path = os.path.join(base_dir, 'shop.html')
with open(shop_path, 'r', encoding='utf-8') as f:
    shop_content = f.read()

categories = [
    {
        'title': 'Bags & Wallets',
        'items': [
            {'name': 'Crochet Bag', 'img': './assets/images/CrochetBAg.jpg', 'code': 'MBL-BAG'},
            {'name': 'Crochet Wallet', 'img': './assets/images/CrochetWallet.jpg', 'code': 'MBL-WAL'},
            {'name': 'Sunflower Sling Bag', 'img': './assets/images/Sunflower SlingBag.jpg', 'code': 'MBL-SFL-BAG'},
            {'name': 'Wallet Bunny', 'img': './assets/images/crochetWalleetBunny.jpg', 'code': 'MBL-WAL-BUN'}
        ]
    },
    {
        'title': 'Toys & Dolls',
        'items': [
            {'name': 'Crochet Bunny', 'img': './assets/images/CrochetBunny.jpg', 'code': 'MBL-BUNNY'},
            {'name': 'Reversible Crochet Doll', 'img': './assets/images/ReversableCrochetDoll.jpg', 'code': 'MBL-REV-DOLL'},
            {'name': 'Chick With Sunflower', 'img': './assets/images/Crochet_Chick_With_suflower.jpg', 'code': 'MBL-CHICK'}
        ]
    },
    {
        'title': 'Keychains & Accessories',
        'items': [
            {'name': 'Daisy Keychain', 'img': './assets/images/DaisyKeychain.jpg', 'code': 'MBL-DSY-KC'},
            {'name': 'Jersey Keychain', 'img': './assets/images/CrochetJerseyKeychain.jpg', 'code': 'MBL-JRS-KC'},
            {'name': 'Tulip Keychain', 'img': './assets/images/TulipKeychain.jpg', 'code': 'MBL-TLP-KC'},
            {'name': 'Spectacles Holder', 'img': './assets/images/CrochetSpectsHolder.jpg', 'code': 'MBL-SPC-HLD'}
        ]
    },
    {
        'title': 'Botanicals & Hair Accessories',
        'items': [
            {'name': 'Sunflower Bouquet', 'img': './assets/images/CrochetSunflower Bouqute.jpg', 'code': 'MBL-SFL-BQT'},
            {'name': 'Deadpool Flower', 'img': './assets/images/CrochetDeadpoolFlower.jpg', 'code': 'MBL-DP-FLW'},
            {'name': 'Bow Hair Clip', 'img': './assets/images/CrochetBowHairClip.jpg', 'code': 'MBL-BOW-HC'},
            {'name': 'Sunflower Hair Tie', 'img': './assets/images/CrochetSunfloerHairTie.jpg', 'code': 'MBL-SFL-HT'}
        ]
    }
]

html_chunks = []
for cat in categories:
    html_chunks.append(f'''
<section class="mb-12">
    <div class="px-margin-mobile mb-6">
        <h3 class="font-headline-sm text-headline-sm text-on-surface">{cat['title']}</h3>
    </div>
    <div class="grid grid-cols-2 md:grid-cols-4 gap-x-4 gap-y-8 px-margin-mobile">
''')
    for item in cat['items']:
        html_chunks.append(f'''
        <div class="flex flex-col gap-3 group">
            <div class="aspect-[4/5] rounded-xl overflow-hidden bg-surface-container shadow-sm relative">
                <img alt="{item['name']}" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500" src="{item['img']}"/>
            </div>
            <div>
                <p class="text-label-sm font-label-sm text-on-surface-variant uppercase tracking-wider">{cat['title']}</p>
                <h4 class="text-body-lg font-body-lg text-on-surface mb-1">{item['name']}</h4>
                <div class="flex items-center gap-2 mb-3">
                    <span class="text-body-lg font-bold text-primary">₹450</span>
                    <span class="text-label-sm font-label-sm text-on-surface-variant line-through">₹500</span>
                </div>
                <button class="w-full border border-secondary text-secondary py-2 rounded-lg font-label-md text-label-sm active:bg-secondary/5 transition-colors flex items-center justify-center gap-2" onclick="openOrderModal('product', {{name: '{item['name']}', code: '{item['code']}'}})">
                    <span class="material-symbols-outlined text-[16px]">camera</span> Order on Instagram
                </button>
            </div>
        </div>
''')
    html_chunks.append('</div></section>')

shop_grid_html = ''.join(html_chunks)

grid_pattern = r'<section class="mb-12">.*?(?=<!-- Pagination -->|<footer)'
new_shop_content = re.sub(grid_pattern, shop_grid_html + '\n', shop_content, flags=re.DOTALL)

with open(shop_path, 'w', encoding='utf-8') as f:
    f.write(new_shop_content)
print("Updated shop.html with pricing")


# 2. Remove "Saved" and "Me" from all HTML files
html_files = [f for f in os.listdir(base_dir) if f.endswith('.html')]

# The navigation block looks like:
# <nav class="fixed bottom-0 w-full bg-surface/80 backdrop-blur-xl border-t border-outline-variant/30 pb-safe z-50">
# ...
# We need to remove the a tags with href "saved.html" or "profile.html" (or just the ones with favorite and person icons)
# Since the nav varies slightly across pages (active state), we can use regex to remove the specific anchor tags.

saved_pattern = r'<a class="flex flex-col items-center gap-1 text-on-surface-variant[^>]*>[\s\S]*?<span class="material-symbols-outlined text-\[24px\]">favorite</span>[\s\S]*?</a>'
me_pattern = r'<a class="flex flex-col items-center gap-1 text-on-surface-variant[^>]*>[\s\S]*?<span class="material-symbols-outlined text-\[24px\]">person</span>[\s\S]*?</a>'

# And for index.html where they might have a slightly different class if active, though they shouldn't be active.
# Actually, the active link has class `text-primary`.
# Let's just remove anything matching favorite or person in the nav.
saved_pattern2 = r'<a[^>]*>[\s\S]*?<span class="material-symbols-outlined[^>]*>favorite</span>[\s\S]*?</a>'
me_pattern2 = r'<a[^>]*>[\s\S]*?<span class="material-symbols-outlined[^>]*>person</span>[\s\S]*?</a>'

for html_file in html_files:
    file_path = os.path.join(base_dir, html_file)
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # We only want to remove these from the `<nav class="fixed bottom-0...">` block to avoid deleting modal icons.
    # Find the nav block
    nav_match = re.search(r'<nav class="fixed bottom-0[^>]*>[\s\S]*?</nav>', content)
    if nav_match:
        nav_block = nav_match.group(0)
        # Remove Saved and Me
        nav_block = re.sub(saved_pattern2, '', nav_block)
        nav_block = re.sub(me_pattern2, '', nav_block)
        
        # Replace the old nav block with the new one
        content = content[:nav_match.start()] + nav_block + content[nav_match.end():]
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Removed nav items from {html_file}")

print("Done")
