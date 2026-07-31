import os
import shutil

base_dir = r'd:\Projects\MadeByLoops'
images_dir = os.path.join(base_dir, 'assets', 'images')
scripts_dir = os.path.join(base_dir, 'scripts')

# Create directories
os.makedirs(images_dir, exist_ok=True)
os.makedirs(scripts_dir, exist_ok=True)

# Move files
for filename in os.listdir(base_dir):
    file_path = os.path.join(base_dir, filename)
    
    if not os.path.isfile(file_path):
        continue

    if filename.endswith('.jpg'):
        shutil.move(file_path, os.path.join(images_dir, filename))
    elif filename.endswith('.py') and filename != 'cleanup.py':
        shutil.move(file_path, os.path.join(scripts_dir, filename))

# Update HTML files
html_files = [f for f in os.listdir(base_dir) if f.endswith('.html')]

for html_file in html_files:
    file_path = os.path.join(base_dir, html_file)
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Simple replacement: src="./ImageName.jpg" to src="./assets/images/ImageName.jpg"
    # Note: Sometimes it might be src="ImageName.jpg" or src="./ImageName.jpg"
    # The safest way is to just replace src="./ with src="./assets/images/
    # But let's check for specifically .jpg
    import re
    # We will match src="./filename.jpg" or src="filename.jpg"
    content = re.sub(r'src="\./([^"]+\.jpg)"', r'src="./assets/images/\1"', content)
    content = re.sub(r'src="([^"/]+\.jpg)"', r'src="./assets/images/\1"', content)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

# Move cleanup.py itself
shutil.move(os.path.join(base_dir, 'cleanup.py'), os.path.join(scripts_dir, 'cleanup.py'))

print("Project organized for deployment.")
