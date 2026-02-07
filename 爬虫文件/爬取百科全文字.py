from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
import time
import re
import os
import json

EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
EDGE_DRIVER = r"C:\Users\陈瑜倩\Desktop\edge\msedgedriver.exe"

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

def setup_browser_fast():
    options = Options()
    options.binary_location = EDGE_PATH
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    prefs = {
        "profile.managed_default_content_settings.images": 2,
        "profile.default_content_setting_values.notifications": 2,
        "profile.managed_default_content_settings.stylesheets": 1,
    }
    options.add_experimental_option("prefs", prefs)
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    service = Service(EDGE_DRIVER)
    driver = webdriver.Edge(service=service, options=options)
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    return driver

def get_complete_page_text(driver, url, page_num):
    print(f"[{page_num:02d}/60] 处理: {url[:60]}...")
    try:
        driver.get(url)
        time.sleep(6) 
        initial_text = driver.find_element(By.TAG_NAME, "body").text
        print(f"  初始: {len(initial_text)} 字符")
        scroll_height = driver.execute_script("return document.body.scrollHeight")
        viewport_height = driver.execute_script("return window.innerHeight")
        scroll_steps = max(3, scroll_height // viewport_height)
        scroll_steps = min(scroll_steps, 10)
        print(f"  页面高度: {scroll_height}px, 需要滚动: {scroll_steps} 次")
        collected_text = initial_text
        for step in range(1, scroll_steps + 1):
            scroll_to = int((step / scroll_steps) * scroll_height * 0.9)
            driver.execute_script(f"window.scrollTo({{top: {scroll_to}, behavior: 'smooth'}});")
            time.sleep(2)  
            new_text = driver.find_element(By.TAG_NAME, "body").text
            if len(new_text) > len(collected_text) + 50: 
                new_content = new_text[len(collected_text):]
                print(f"  滚动 {step}: +{len(new_content)} 字符")
                collected_text = new_text
            else:
                print(f"  滚动 {step}: 无新内容")
            time.sleep(1)
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(3)
        final_text = driver.find_element(By.TAG_NAME, "body").text
        if len(final_text) > len(collected_text):
            collected_text = final_text
        cleaned_text = clean_text_advanced(collected_text)
        print(f"  总计: {len(cleaned_text):,} 字符")
        return cleaned_text, driver.title
    except Exception as e:
        print(f"  错误: {str(e)[:50]}")
        return None, None

def clean_text_advanced(text):
    if not text: return ""
    lines = []
    for line in text.split('\n'):
        line = line.strip()
        if line and len(line) > 2:
            line = re.sub(r'\s+', ' ', line)
            lines.append(line)
    unique_lines = []
    seen_patterns = set()
    for line in lines:
        if any(keyword in line for keyword in ['首页', '登录', '注册', '©', 'ICP', '隐私', '条款', '返回顶部']):continue
        simplified = re.sub(r'[^\u4e00-\u9fa5a-zA-Z0-9]', '', line)
        if simplified and len(simplified) > 4 and simplified not in seen_patterns:
            unique_lines.append(line)
            seen_patterns.add(simplified)
    paragraphs = []
    current_para = ""
    for line in unique_lines:
        if (line.endswith(('。', '！', '？', '.', '!', '?')) or 
            len(line) < 30 and current_para):
            if current_para:
                current_para += " " + line
                paragraphs.append(current_para.strip())
                current_para = ""
            else:
                paragraphs.append(line)
        else:
            if current_para:
                current_para += " " + line
            else:
                current_para = line
    if current_para: paragraphs.append(current_para.strip())
    result = '\n\n'.join(paragraphs)
    result = re.sub(r'(.)\1{10,}', '', result)
    return result

def process_all_60_urls():
    print("开始时间:", time.strftime('%Y-%m-%d %H:%M:%S'))
    output_dir = "baike_60_pages"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"创建输出目录: {output_dir}")
    stats_file = f"{output_dir}/00_爬取统计.json"
    statistics = {
        "start_time": time.strftime('%Y-%m-%d %H:%M:%S'),
        "total_urls": len(URLS),
        "processed": 0,
        "success": 0,
        "failed": 0,
        "details": []
    }
    driver = setup_browser_fast()
    start_total_time = time.time()
    try:
        for i, url in enumerate(URLS, 1):
            start_time = time.time()
            print(f"\n{'='*60}")
            print(f"进度: [{i:02d}/60] ({i/60*100:.1f}%)")
            print(f"{'='*60}")
            text_content, page_title = get_complete_page_text(driver, url, i)
            process_time = time.time() - start_time
            if text_content and page_title:
                clean_title = re.sub(r'[-_]\s*快懂百科\s*$', '', page_title)
                clean_title = re.sub(r'[-_]\s*百科\s*$', '', clean_title)
                clean_title = re.sub(r'[\\/*?:"<>|]', '_', clean_title)
                if len(clean_title) > 50:
                    clean_title = clean_title[:50]
                filename = f"{output_dir}/{i:03d}_{clean_title}.txt"
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(f"网页标题: {page_title}\n")
                    f.write(f"网页URL: {url}\n")
                    f.write(f"爬取时间: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write(f"处理耗时: {process_time:.1f}秒\n")
                    f.write(f"文本长度: {len(text_content):,} 字符\n")
                    f.write("="*70 + "\n\n")
                    f.write(text_content)
                    f.write("\n\n" + "="*70)
                print(f"✓ 保存成功: {filename}")
                print(f"  标题: {page_title}")
                print(f"  长度: {len(text_content):,} 字符")
                print(f"  耗时: {process_time:.1f}秒")
                statistics["success"] += 1
                statistics["details"].append({
                    "index": i,
                    "url": url,
                    "title": page_title,
                    "filename": filename,
                    "length": len(text_content),
                    "time_seconds": round(process_time, 1),
                    "status": "success"
                })
                lines = text_content.split('\n')
                if lines:
                    print(f"  首段: {lines[0][:80]}..." if len(lines[0]) > 80 else f"  首段: {lines[0]}")
                    if len(lines) > 1:
                        print(f"  尾段: {lines[-1][:80]}..." if len(lines[-1]) > 80 else f"  尾段: {lines[-1]}")
            else:
                print(f"✗ 处理失败: {url}")
                error_file = f"{output_dir}/{i:03d}_ERROR.txt"
                with open(error_file, 'w', encoding='utf-8') as f:
                    f.write(f"错误: 无法获取页面内容\n")
                    f.write(f"URL: {url}\n")
                    f.write(f"时间: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
                statistics["failed"] += 1
                statistics["details"].append({
                    "index": i,
                    "url": url,
                    "filename": error_file,
                    "time_seconds": round(process_time, 1),
                    "status": "failed"
                })
            statistics["processed"] = i
            if i < len(URLS):
                if i < 10:
                    interval = 3
                elif i < 30:
                    interval = 4
                else:
                    interval = 5
                if i % 10 == 0:
                    elapsed = time.time() - start_total_time
                    remaining = (elapsed / i) * (len(URLS) - i)
                    print(f"\n进度报告: 已完成 {i}/60, 预计剩余时间: {remaining/60:.1f}分钟")
                print(f"等待 {interval} 秒后继续...")
                time.sleep(interval)
    finally:
        print("\n正在关闭浏览器...")
        driver.quit()
        print("浏览器已关闭")
    total_time = time.time() - start_total_time
    statistics["end_time"] = time.strftime('%Y-%m-%d %H:%M:%S')
    statistics["total_time_seconds"] = round(total_time, 1)
    with open(stats_file, 'w', encoding='utf-8') as f:
        json.dump(statistics, f, ensure_ascii=False, indent=2)
    generate_summary(output_dir, statistics)
    return statistics
def generate_summary(output_dir, statistics):
    summary_file = f"{output_dir}/00_结果摘要.txt"
    with open(summary_file, 'w', encoding='utf-8') as f:
        f.write(f"开始时间: {statistics['start_time']}\n")
        f.write(f"结束时间: {statistics['end_time']}\n")
        f.write(f"总耗时: {statistics['total_time_seconds']/60:.1f} 分钟\n")
        f.write(f"总网页数: {statistics['total_urls']}\n")
        f.write(f"成功爬取: {statistics['success']}\n")
        f.write(f"失败数量: {statistics['failed']}\n")
        f.write(f"成功率: {statistics['success']/statistics['total_urls']*100:.1f}%\n")
        success_details = [d for d in statistics['details'] if d.get('status') == 'success']
        success_details.sort(key=lambda x: x.get('length', 0), reverse=True)
        for detail in success_details:
            f.write(f"{detail['index']:03d}. {detail.get('title', '无标题')[:40]}\n")
            f.write(f"     长度: {detail.get('length', 0):,} 字符\n")
            f.write(f"     文件: {os.path.basename(detail.get('filename', ''))}\n")
            f.write(f"     耗时: {detail.get('time_seconds', 0):.1f}秒\n")
            f.write(f"     URL: {detail.get('url', '')[:60]}...\n")
            f.write("-"*70 + "\n")
        if statistics['failed'] > 0:
            f.write("\n失败页面:\n")
            f.write("-"*70 + "\n")
            failed_details = [d for d in statistics['details'] if d.get('status') == 'failed']
            for detail in failed_details:
                f.write(f"{detail['index']:03d}. {detail.get('url', '')}\n")

def main():
    print(f"预计总时间: 约 {len(URLS) * 15 / 60:.1f} 分钟")
    confirm = input("是否开始爬取60个网页? (y/n): ").strip().lower()
    if confirm != 'y':
        print("已取消")
        return
    stats = process_all_60_urls()
    print(f"总耗时: {stats['total_time_seconds']/60:.1f} 分钟")
    print(f"平均每个网页: {stats['total_time_seconds']/stats['total_urls']:.1f} 秒")
    print(f"成功: {stats['success']}/{stats['total_urls']}")
def quick_run():
    driver = setup_browser_fast()
    for i, url in enumerate(URLS, 1):
        print(f"[{i:02d}/60] {url}")
        try:
            driver.get(url)
            time.sleep(5)
            for _ in range(3):
                driver.execute_script("window.scrollBy(0, 800);")
                time.sleep(2)
            text = driver.find_element(By.TAG_NAME, "body").text
            with open(f'page_{i:03d}.txt', 'w', encoding='utf-8') as f:
                f.write(f"URL: {url}\n")
                f.write("="*50 + "\n")
                f.write(text)
            print(f"  保存 {len(text)} 字符")
            time.sleep(3)
        except Exception as e:
            print(f"  错误: {e}")
    driver.quit()
if __name__ == "__main__":
    main()