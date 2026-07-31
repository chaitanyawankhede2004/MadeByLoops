import re
import os

with open(r'd:\Projects\MadeByLoops\shop.html', 'r', encoding='utf-8') as f:
    content = f.read()

categories = [
    {
        'title': 'Bags & Wallets',
        'items': [
            {'name': 'Crochet Bag', 'img': './CrochetBAg.jpg', 'code': 'MBL-BAG'},
            {'name': 'Crochet Wallet', 'img': './CrochetWallet.jpg', 'code': 'MBL-WAL'},
            {'name': 'Sunflower Sling Bag', 'img': './Sunflower SlingBag.jpg', 'code': 'MBL-SFL-BAG'},
            {'name': 'Wallet Bunny', 'img': './crochetWalleetBunny.jpg', 'code': 'MBL-WAL-BUN'}
        ]
    },
    {
        'title': 'Toys & Dolls',
        'items': [
            {'name': 'Crochet Bunny', 'img': './CrochetBunny.jpg', 'code': 'MBL-BUNNY'},
            {'name': 'Reversible Crochet Doll', 'img': './ReversableCrochetDoll.jpg', 'code': 'MBL-REV-DOLL'},
            {'name': 'Chick With Sunflower', 'img': './Crochet_Chick_With_suflower.jpg', 'code': 'MBL-CHICK'}
        ]
    },
    {
        'title': 'Keychains & Accessories',
        'items': [
            {'name': 'Daisy Keychain', 'img': './DaisyKeychain.jpg', 'code': 'MBL-DSY-KC'},
            {'name': 'Jersey Keychain', 'img': './CrochetJerseyKeychain.jpg', 'code': 'MBL-JRS-KC'},
            {'name': 'Tulip Keychain', 'img': './TulipKeychain.jpg', 'code': 'MBL-TLP-KC'},
            {'name': 'Spectacles Holder', 'img': './CrochetSpectsHolder.jpg', 'code': 'MBL-SPC-HLD'}
        ]
    },
    {
        'title': 'Botanicals & Hair Accessories',
        'items': [
            {'name': 'Sunflower Bouquet', 'img': './CrochetSunflower Bouqute.jpg', 'code': 'MBL-SFL-BQT'},
            {'name': 'Deadpool Flower', 'img': './CrochetDeadpoolFlower.jpg', 'code': 'MBL-DP-FLW'},
            {'name': 'Bow Hair Clip', 'img': './CrochetBowHairClip.jpg', 'code': 'MBL-BOW-HC'},
            {'name': 'Sunflower Hair Tie', 'img': './CrochetSunfloerHairTie.jpg', 'code': 'MBL-SFL-HT'}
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
                <h4 class="text-body-lg font-body-lg text-on-surface mb-2">{item['name']}</h4>
                <button class="w-full border border-secondary text-secondary py-2 rounded-lg font-label-md text-label-sm active:bg-secondary/5 transition-colors flex items-center justify-center gap-2" onclick="openOrderModal('product', {{name: '{item['name']}', code: '{item['code']}'}})">
                    <span class="material-symbols-outlined text-[16px]">camera</span> Order on Instagram
                </button>
            </div>
        </div>
''')
    html_chunks.append('</div></section>')

shop_grid_html = ''.join(html_chunks)

# Replace everything between the filters/header and the pagination/footer.
# We will just replace everything between `<main class="pt-16 min-h-screen bg-surface">` and `</main>` EXCEPT we keep the header part of main.
# Actually, it's easier to find the specific section containing the grid.
# The grid usually starts with `<div class="grid grid-cols-2 ...">` or similar.

# Let's just locate the hero section in shop and replace the main product list.
# A simpler way is to replace the whole `<main>` content except the modals and standard wrappers.
# But shop.html has specific headers. Let's find `<div class="grid grid-cols-2 gap-x-4 gap-y-12 px-margin-mobile">` and replace it and everything after it until `<!-- Pagination -->` or `</main>`.

grid_pattern = r'<div class="grid grid-cols-2 gap-x-4 gap-y-12 px-margin-mobile">.*?(?=<!-- Pagination -->|<footer)'
new_content = re.sub(grid_pattern, shop_grid_html + '\n', content, flags=re.DOTALL)

with open(r'd:\Projects\MadeByLoops\shop.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Updated shop.html")
