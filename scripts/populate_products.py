import bs4
import json
import os

base_dir = r'd:\Projects\MadeByLoops'
shop_path = os.path.join(base_dir, 'shop.html')
product_path = os.path.join(base_dir, 'product.html')

with open(shop_path, 'r', encoding='utf-8') as f:
    shop_soup = bs4.BeautifulSoup(f.read(), 'html.parser')

products = {}
for card in shop_soup.find_all('div', class_='product-card'):
    code_span = card.find('span', string=lambda t: t and 'MBL-' in t)
    title_el = card.find('h3')
    img_el = card.find('img')
    price_el = card.find('div', class_='font-headline-sm text-primary')
    
    if code_span and title_el and img_el and price_el:
        code = code_span.text.strip()
        products[code] = {
            'code': code,
            'title': title_el.text.strip(),
            'img': img_el['src'],
            'price': price_el.text.strip(),
            'category': card.get('data-cat', '')
        }
        # Update link in shop to pass id
        a_tag = card.find('a', href='product.html')
        if a_tag:
            a_tag['href'] = f'product.html?id={code}'

with open(shop_path, 'w', encoding='utf-8') as f:
    f.write(str(shop_soup))

# Also update index.html
index_path = os.path.join(base_dir, 'index.html')
with open(index_path, 'r', encoding='utf-8') as f:
    index_soup = bs4.BeautifulSoup(f.read(), 'html.parser')
for card in index_soup.find_all('div', class_='product-card'):
    code_span = card.find('span', string=lambda t: t and 'MBL-' in t)
    if code_span:
        code = code_span.text.strip()
        a_tag = card.find('a', href='product.html')
        if a_tag:
            a_tag['href'] = f'product.html?id={code}'
with open(index_path, 'w', encoding='utf-8') as f:
    f.write(str(index_soup))

# Update product.html
with open(product_path, 'r', encoding='utf-8') as f:
    prod_soup = bs4.BeautifulSoup(f.read(), 'html.parser')

# Remove 'You May Also Love' section
for h3 in prod_soup.find_all('h3'):
    if 'You May Also Love' in h3.text:
        # Find the parent section and decompose it
        section = h3.find_parent('section')
        if section:
            section.decompose()

# Inject script to populate product data
script_tag = prod_soup.new_tag('script')
script_tag.string = f"""
    const products = {json.dumps(products)};
    document.addEventListener('DOMContentLoaded', () => {{
        const urlParams = new URLSearchParams(window.location.search);
        const id = urlParams.get('id');
        if (id && products[id]) {{
            const p = products[id];
            
            // Update title
            const titleEl = document.querySelector('h2.font-headline-md');
            if (titleEl) titleEl.textContent = p.title;
            
            // Update image
            const imgEl = document.querySelector('section.relative img');
            if (imgEl) imgEl.src = p.img;
            
            // Update price
            const priceEl = document.querySelector('.text-right p.font-headline-sm');
            if (priceEl) priceEl.textContent = p.price;
            
            // Update code and category
            const catCodeEl = document.querySelector('p.font-label-sm.text-primary.uppercase');
            if (catCodeEl) catCodeEl.textContent = p.category + ' • ' + p.code;
            
            // Update order button
            const orderBtn = document.querySelector('button[onclick^="openOrderModal"]');
            if (orderBtn) {{
                orderBtn.setAttribute('onclick', `openOrderModal('${{p.title.replace(/'/g, "\\\\'") }}', '${{p.code}}')`);
            }}
            
            const mentionText = document.querySelector('span.font-bold.underline');
            if (mentionText) mentionText.textContent = p.code;
        }}
    }});
"""
prod_soup.body.append(script_tag)

with open(product_path, 'w', encoding='utf-8') as f:
    f.write(str(prod_soup))

print("Successfully injected product details logic.")
