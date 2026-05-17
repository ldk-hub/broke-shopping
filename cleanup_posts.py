import os
import re

posts_dir = r"C:\Users\ok601\OneDrive\바탕 화면\ldk-hub.github.io\_posts"

def clean_post(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split into front matter and body
    parts = content.split('---', 2)
    if len(parts) < 3:
        return # Not a standard jekyll post

    front_matter = parts[1]
    body = parts[2]

    modified = False

    # 1. Clean Title
    title_match = re.search(r'^title:\s*(.+)$', front_matter, re.MULTILINE)
    if title_match:
        old_title = title_match.group(1)
        # Remove [BMAD], BMAD, Intelligence
        new_title = re.sub(r'\[BMAD\]\s*', '', old_title, flags=re.IGNORECASE)
        new_title = re.sub(r'BMAD\s*', '', new_title, flags=re.IGNORECASE)
        new_title = re.sub(r'Intelligence\s*', '', new_title, flags=re.IGNORECASE)
        
        if old_title != new_title:
            front_matter = front_matter.replace(old_title, new_title)
            modified = True

    # 2. Clean Tags (Remove BMAD)
    tags_match = re.search(r'^tags:\s*\[(.*?)\]', front_matter, re.MULTILINE)
    if tags_match:
        old_tags = tags_match.group(1)
        tags_list = [t.strip().strip('"').strip("'") for t in old_tags.split(',')]
        new_tags = [t for t in tags_list if t.lower() != 'bmad']
        new_tags_str = f'[{", ".join(f"{t}" for t in new_tags)}]'
        if old_tags != new_tags_str.strip('[]'):
            front_matter = re.sub(r'^tags:\s*\[.*?\]', f'tags: {new_tags_str}', front_matter, flags=re.MULTILINE)
            modified = True
    else:
        # Check for list format tags
        if 'tags:' in front_matter:
            lines = front_matter.split('\n')
            new_lines = []
            for line in lines:
                if re.match(r'^\s*-\s*BMAD\s*$', line, re.IGNORECASE):
                    modified = True
                    continue # Skip this tag
                new_lines.append(line)
            front_matter = '\n'.join(new_lines)

    # 3. Clean Categories
    cat_match = re.search(r'^categories:\s*(.+)$', front_matter, re.MULTILINE)
    if cat_match:
        old_cat = cat_match.group(1)
        if old_cat.strip() == '열공해야한다.':
            front_matter = front_matter.replace(old_cat, '[Study]')
            modified = True

    # 4. Ensure excerpt exists
    if 'excerpt:' not in front_matter:
        # Find first paragraph in body
        first_para = ''
        for line in body.split('\n'):
            line = line.strip()
            if line and not line.startswith('#') and not line.startswith('<') and not line.startswith('!') and not line.startswith('['):
                first_para = line
                break
        
        if first_para:
            # truncate to 100 chars
            if len(first_para) > 100:
                first_para = first_para[:97] + '...'
            # Escape quotes
            first_para = first_para.replace('"', "'")
            
            # append excerpt to front matter
            front_matter = front_matter.rstrip() + f'\nexcerpt: "{first_para}"\n'
            modified = True

    if modified:
        new_content = f"---{front_matter}---{body}"
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated: {os.path.basename(file_path)}")

for filename in os.listdir(posts_dir):
    if filename.endswith('.md'):
        clean_post(os.path.join(posts_dir, filename))
print("Done.")
