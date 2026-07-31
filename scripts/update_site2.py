import re
import os

base_dir = r'd:\Projects\MadeByLoops'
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

html_chunks = ['<div class="px-margin-mobile grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-10 pb-12" id="product-grid">\n']
for cat in categories:
    for item in cat['items']:
        html_chunks.append(f'''
        <!-- {item['name']} -->
        <div class="product-card flex flex-col group" data-cat="{cat['title']}">
            <div class="relative overflow-hidden rounded-xl bg-surface-container aspect-[4/5]">
                <img alt="{item['name']}" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" src="{item['img']}"/>
                <div class="absolute top-4 right-4 bg-surface/90 backdrop-blur-md px-3 py-1 rounded-full">
                    <span class="font-label-sm text-primary">{item['code']}</span>
                </div>
            </div>
            <div class="pt-5 flex flex-col">
                <div class="flex justify-between items-start">
                    <div>
                        <span class="font-label-sm text-on-secondary-fixed-variant uppercase tracking-wider">{cat['title']}</span>
                        <h3 class="font-headline-sm text-on-surface mt-1">{item['name']}</h3>
                    </div>
                    <div class="text-right">
                        <div class="font-headline-sm text-primary">₹450</div>
                        <div class="font-label-sm text-on-surface-variant line-through text-[12px]">₹500</div>
                    </div>
                </div>
                <button class="mt-4 w-full bg-surface-container-highest text-on-surface py-3 rounded-lg font-label-md hover:bg-primary hover:text-on-primary transition-colors duration-300 flex items-center justify-center gap-2" onclick="openOrderModal('product', {{name: '{item['name']}', code: '{item['code']}'}})">
                    <span class="material-symbols-outlined text-[18px]">camera</span> Order on Instagram
                </button>
            </div>
        </div>
''')
html_chunks.append('</div>')

shop_grid_html = ''.join(html_chunks)

grid_pattern = r'<div class="px-margin-mobile grid grid-cols-1 gap-10 pb-12" id="product-grid">.*?(?=<!-- Pagination -->|<footer)'
new_shop_content = re.sub(grid_pattern, shop_grid_html + '\n', shop_content, flags=re.DOTALL)

with open(shop_path, 'w', encoding='utf-8') as f:
    f.write(new_shop_content)
print("Fixed shop.html with pricing grid")
