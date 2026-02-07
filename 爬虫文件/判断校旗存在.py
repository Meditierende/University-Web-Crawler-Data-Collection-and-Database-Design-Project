import os

path = r"C:\Users\陈瑜倩\baike_60_pages"
keywords = ["校旗"]

print(f"在 {path} 中搜索: {keywords}\n")

for filename in sorted(os.listdir(path)):
    if filename.endswith('.txt') and not filename.startswith('00_'):
        with open(os.path.join(path, filename), 'r', encoding='utf-8') as f:
            text = f.read()

        school = filename.split('_', 1)[1].replace('.txt', '') if '_' in filename else filename[:-4]

        for word in keywords:
            if word in text:
                print(f"{school} - 包含: {word}")
                break 