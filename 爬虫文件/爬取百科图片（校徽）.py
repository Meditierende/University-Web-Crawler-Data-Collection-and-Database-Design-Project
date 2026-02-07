import requests
from bs4 import BeautifulSoup
import re
import time
import os

URLS = [
    "https://www.baike.com/wikiid/7237341658164052008?source=search",
    "https://www.baike.com/wikiid/7236953549808435255?source=search",
    "https://www.baike.com/wikiid/7236952955882324002?source=search",
    "https://www.baike.com/wikiid/7236953071170977826?source=search",
    "https://www.baike.com/wikiid/7235992136134410300?source=search",
    "https://www.baike.com/wikiid/7236543618033745952?source=search",
    "https://www.baike.com/wikiid/7236088921011945472?source=search",
    "https://www.baike.com/wikiid/7236948324250337340?source=search",
    "https://www.baike.com/wikiid/7236953391191064636?source=search",
    "https://www.baike.com/wikiid/7236947127082025012?source=search",
    "https://www.baike.com/wikiid/7236953549807206455?source=search",
    "https://www.baike.com/wikiid/7236953564374089768?source=search",
    "https://www.baike.com/wikiid/7236953372451520570?source=search",
    "https://www.baike.com/wikiid/7222856848155754530?source=search",
    "https://www.baike.com/wikiid/7236954092764299299?source=search",
    "https://www.baike.com/wikiid/7236953846005301305?source=search",
    "https://www.baike.com/wikiid/7236954489453445155?source=search",
    "https://www.baike.com/wikiid/7236953564374433832?source=search",
    "https://www.baike.com/wikiid/7236953117635002420?source=search",
    "https://www.baike.com/wikiid/7236953930281533495?source=search",
    "https://www.baike.com/wikiid/7236955162614038568?source=search",
    "https://www.baike.com/wikiid/7237024804972183586?source=search",
    "https://www.baike.com/wikiid/7236952955881750562?source=search",
    "https://www.baike.com/wikiid/7236002648536301628?source=search",
    "https://www.baike.com/wikiid/7236953564374646824?source=search",
    "https://www.baike.com/wikiid/7236953495793664052?source=search",
    "https://www.baike.com/wikiid/7236952418231042059?source=search",
    "https://www.baike.com/wikiid/7237053103773270050?source=search",
    "https://www.baike.com/wikiid/7236953810123325498?source=search",
    "https://www.baike.com/wikiid/7235895643763834880?source=search",
    "https://www.baike.com/wikiid/7236953930294050872?source=search",
    "https://www.baike.com/wikiid/7236950735358951457?source=search",
    "https://www.baike.com/wikiid/7236954077026893885?source=search",
    "https://www.baike.com/wikiid/7236954092765446179?source=search",
    "https://www.baike.com/wikiid/7236954017577713701?source=search",
    "https://www.baike.com/wikiid/7236953930294116408?source=search",
    "https://www.baike.com/wikiid/7236953372460056634?source=search",
    "https://www.baike.com/wikiid/7236953810134958140?source=search",
    "https://www.baike.com/wikiid/7236946736873619467?source=search",
    "https://www.baike.com/wikiid/7236946736873930763?source=search",
    "https://www.baike.com/wikiid/7236955719646756898?source=search",
    "https://www.baike.com/wikiid/7236953372459892794?source=search",
    "https://www.baike.com/wikiid/7236953930294329400?source=search",
    "https://www.baike.com/wikiid/7237078564796514319?source=search",
    "https://www.baike.com/wikiid/7236953044330627083?source=search",
    "https://www.baike.com/wikiid/7236953044331872267?source=search",
    "https://www.baike.com/wikiid/7237455565634158648?source=search",
    "https://www.baike.com/wikiid/7237032515167780903?source=search",
    "https://www.baike.com/wikiid/7227409192968536079?source=search",
    "https://www.baike.com/wikiid/7237850341474123779?source=search",
    "https://www.baike.com/wikiid/7207760235507073059?source=search",
    "https://www.baike.com/wikiid/6186049448877553321?source=search",
    "https://www.baike.com/wikiid/7233776193757184012?source=search",
    "https://www.baike.com/wikiid/7230671036374564868?source=search",
    "https://www.baike.com/wikiid/7221052896711426087?source=search",
    "https://www.baike.com/wikiid/7220725379367157815?source=search",
    "https://www.baike.com/wikiid/7211786583967744033?source=search",
    "https://www.baike.com/wikiid/7210672335007055930?source=search",
    "https://www.baike.com/wikiid/7218833729602781243?source=search",
    "https://www.baike.com/wikiid/7235891972756652065?source=search"
]

def get_school_name(soup, url):
    if soup.title and soup.title.string:
        title = soup.title.string.strip()
        title = re.sub(r'\s*[-_]\s*快懂百科\s*$', '', title)
        title = re.sub(r'\s*[-_]\s*百科\s*$', '', title)
        if title:
            return title

    h1_tags = soup.find_all('h1')
    for h1 in h1_tags:
        text = h1.get_text().strip()
        if text and len(text) < 50:
            return text
    if '/wikiid/' in url:
        wiki_id = url.split('/wikiid/')[1].split('?')[0]
        return f"学校_{wiki_id[:10]}"
    return "未知学校"

def extract_byteimg_urls(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Referer': 'https://www.baike.com/',
    }
    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.encoding = 'utf-8'
        if response.status_code != 200:
            return None, []
        soup = BeautifulSoup(response.text, 'html.parser')
        school_name = get_school_name(soup, url)
        all_images = soup.find_all('img')
        byteimg_urls = []
        seen_urls = set()
        for img in all_images:
            urls_to_check = []
            src = img.get('src', '')
            if src:
                urls_to_check.append(src)
            for attr in ['data-src', 'data-original', 'data-url']:
                lazy_url = img.get(attr, '')
                if lazy_url:
                    urls_to_check.append(lazy_url)
            data_image_id = img.get('data-image-id', '')
            if data_image_id:
                possible_sizes = ['1440', '1080', '720', '480', '360', '240', '192']
                possible_formats = ['awebp', 'webp', 'image', 'jpg', 'png']
                for size in possible_sizes:
                    for fmt in possible_formats:
                        url_pattern = f"https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/{data_image_id}~tplv-xv4ileqgde-resize-w:{size}.{fmt}"
                        urls_to_check.append(url_pattern)
            for img_url in urls_to_check:
                if not img_url:
                    continue
                full_url = normalize_url(img_url)
                if is_byteimg_pattern(full_url) and full_url not in seen_urls:
                    seen_urls.add(full_url)
                    byteimg_urls.append(full_url)
        return school_name, byteimg_urls
    except Exception as e:
        print(f"提取错误: {e}")
        return None, []

def normalize_url(url):
    if not url:
        return ""
    url = url.strip()
    if url.startswith('//'):
        return 'https:' + url
    if url.startswith('http'):
        return url
    return ""

def is_byteimg_pattern(url):
    patterns = [
        r'p3-sdbk2-media\.byteimg\.com/tos-cn-i-xv4ileqgde/[a-f0-9]+~tplv-xv4ileqgde-resize-w:\d+\.(awebp|webp|image|jpg|jpeg|png)',
        r'p3-sdbk2-media\.byteimg\.com/tos-cn-i-xv4ileqgde/[a-f0-9]+~tplv-xv4ileqgde-resize:\d+\.(awebp|webp|image|jpg|jpeg|png)',
        r'p3-sdbk2-media\.byteimg\.com/tos-cn-i-xv4ileqgde/[a-f0-9]+~tplv-xv4ileqgde\.(awebp|webp|image|jpg|jpeg|png)',
    ]
    for pattern in patterns:
        if re.search(pattern, url, re.IGNORECASE):
            return True
    return False

def process_all_schools():
    output_file = "学校图片网址.txt"
    print(f"开始处理60个学校页面...")
    print(f"输出文件: {output_file}")
    print()
    all_results = []
    total_images = 0
    start_time = time.time()
    with open(output_file, 'w', encoding='utf-8') as f:
        for i, url in enumerate(URLS, 1):
            print(f"[{i:03d}/60] 处理: {url[:60]}...")
            
            school_name, image_urls = extract_byteimg_urls(url)
            
            if school_name and image_urls:

                f.write(f"{school_name}\n")
                for img_url in image_urls:
                    f.write(f"{img_url}\n")
                f.write("\n") 
                
                all_results.append({
                    'school': school_name,
                    'url': url,
                    'image_count': len(image_urls),
                    'image_urls': image_urls
                })
                
                total_images += len(image_urls)
                print(f"找到 {len(image_urls)} 张图片")
                
                for img_url in image_urls[:3]:
                    print(f"    {img_url}")
            else:
                if school_name:
                    f.write(f"{school_name}\n\n")
                    print(f"未找到图片")
                else:
                    print(f"处理失败")

            if i % 10 == 0:
                elapsed = time.time() - start_time
                print(f"\n进度: {i}/60, 已找到 {total_images} 张图片")
                print(f"耗时: {elapsed/60:.1f} 分钟\n")

            if i < len(URLS):
                time.sleep(2)
    
    return all_results


def main():

    print(f"准备处理 {len(URLS)} 个学校页面")
    print(f"预计耗时: 约 {len(URLS) * 3 / 60:.1f} 分钟")
    
    confirm = input("\n是否开始批量爬取? (y/n): ").strip().lower()
    if confirm != 'y':
        print("已取消")
        return
    process_all_schools()

main()