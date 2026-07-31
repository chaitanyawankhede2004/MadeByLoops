import re
import os

with open(r'd:\Projects\MadeByLoops\index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace Hero image
content = re.sub(
    r'<img class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105"[^>]+>',
    r'<img class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" src="./Crochet_Chick_With_suflower.jpg" alt="Made By Loops Hero" />',
    content
)

# Replace Featured Products HTML block
featured_html = """<!-- Featured Products -->
<section class="flex flex-col gap-6 py-section-gap">
<div class="px-margin-mobile flex justify-between items-end">
<div>
<span class="text-primary font-label-md text-label-sm tracking-widest uppercase">The Classics</span>
<h3 class="font-headline-sm text-headline-sm text-on-surface">Featured Loops</h3>
</div>
<button class="text-primary font-label-md text-label-md flex items-center gap-1">
                        View All <span class="material-symbols-outlined text-[18px]">arrow_forward</span>
</button>
</div>
<div class="flex overflow-x-auto pb-8 gap-4 px-margin-mobile snap-x snap-mandatory scrollbar-hide">
<!-- Product 1 -->
<div class="min-w-[280px] snap-start flex flex-col gap-3 group" onclick="openOrderModal('product', {name: 'Crochet Bunny', code: 'MBL-BUNNY'})">
<div class="aspect-[4/5] rounded-xl overflow-hidden bg-surface-container shadow-sm relative">
<img alt="Crochet Bunny" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500" src="./CrochetBunny.jpg"/>
<div class="absolute top-3 right-3">
<button class="w-10 h-10 rounded-full bg-surface/80 backdrop-blur-sm flex items-center justify-center text-primary shadow-sm active:scale-90 transition-transform" onclick="event.stopPropagation()">
<span class="material-symbols-outlined text-[20px]">favorite</span>
</button>
</div>
</div>
<div>
<p class="text-label-sm font-label-sm text-on-surface-variant uppercase tracking-wider">Toys & Dolls</p>
<h4 class="text-body-lg font-body-lg text-on-surface">Crochet Bunny</h4>
</div>
</div>
<!-- Product 2 -->
<div class="min-w-[280px] snap-start flex flex-col gap-3 group" onclick="openOrderModal('product', {name: 'Sunflower Sling Bag', code: 'MBL-SFL-BAG'})">
<div class="aspect-[4/5] rounded-xl overflow-hidden bg-surface-container shadow-sm relative">
<img alt="Sunflower Sling Bag" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500" src="./Sunflower SlingBag.jpg"/>
</div>
<div>
<p class="text-label-sm font-label-sm text-on-surface-variant uppercase tracking-wider">Bags & Wallets</p>
<h4 class="text-body-lg font-body-lg text-on-surface">Sunflower Sling Bag</h4>
</div>
</div>
<!-- Product 3 -->
<div class="min-w-[280px] snap-start flex flex-col gap-3 group" onclick="openOrderModal('product', {name: 'Daisy Keychain', code: 'MBL-DSY-KC'})">
<div class="aspect-[4/5] rounded-xl overflow-hidden bg-surface-container shadow-sm relative">
<img alt="Daisy Keychain" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500" src="./DaisyKeychain.jpg"/>
</div>
<div>
<p class="text-label-sm font-label-sm text-on-surface-variant uppercase tracking-wider">Accessories</p>
<h4 class="text-body-lg font-body-lg text-on-surface">Daisy Keychain</h4>
</div>
</div>
</div>
</section>"""

# Find and replace the entire featured products section
content = re.sub(
    r'<!-- Featured Products -->[\s\S]*?<!-- Brand Story -->',
    featured_html + '\n<!-- Brand Story -->',
    content
)

# Replace Studio Diary Images
diary_pattern = r'<img class="w-full h-full object-cover" src="https://[^"]+"/>'
diary_images = [
    '<img class="w-full h-full object-cover" src="./CrochetBAg.jpg"/>',
    '<img class="w-full h-full object-cover" src="./CrochetDeadpoolFlower.jpg"/>',
    '<img class="w-full h-full object-cover" src="./ReversableCrochetDoll.jpg"/>',
    '<img class="w-full h-full object-cover" src="./CrochetBowHairClip.jpg"/>'
]
for img in diary_images:
    content = re.sub(diary_pattern, img, content, count=1)

with open(r'd:\Projects\MadeByLoops\index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated index.html")
