import os
import requests
import pandas as pd
from PIL import Image
import time
import logging
from io import BytesIO
from concurrent.futures import ThreadPoolExecutor, as_completed
from openpyxl import Workbook
from openpyxl.drawing.image import Image as ExcelImage
from openpyxl.utils import get_column_letter
from openpyxl.styles import Alignment, Font, Border, Side

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class SchoolImageDownloader:
    def __init__(self):
        self.school_names = [
            "合肥滨湖职业技术学院", "安徽电气工程职业技术学院", "安徽冶金科技职业学院", "安徽城市管理职业学院", "安徽机电职业技术学院",
            "安徽工商职业学院", "安徽中澳科技职业学院", "阜阳科技职业学院", "亳州职业技术学院", "安徽国防科技职业学院",
            "安庆职业技术学院", "安徽艺术职业学院", "马鞍山师范高等专科学校", "安徽财贸职业学院", "安徽国际商务职业学院",
            "安徽公安职业学院", "安徽林业职业技术学院", "安徽审计职业学院", "安徽新闻出版职业技术学院", "安徽邮电职业技术学院",
            "安徽工业职业技术学院", "合肥财经职业学院", "安庆医药高等专科学校", "安徽涉外经济职业学院", "安徽绿海商务职业学院",
            "合肥共达职业技术学院", "蚌埠经济技术职业学院", "民办安徽旅游职业学院", "徽商职业学院", "马鞍山职业技术学院",
            "安徽现代信息工程职业学院", "安徽矿业职业技术学院", "合肥信息技术职业学院", "桐城师范高等专科学校", "黄山职业技术学院",
            "滁州城市职业学院", "安徽汽车职业技术学院", "皖西卫生职业学院", "合肥幼儿师范高等专科学校", "安徽扬子职业技术学院",
            "安徽黄梅戏艺术职业学院", "安徽粮食工程职业学院", "安徽卫生健康职业学院", "合肥科技职业学院", "皖北卫生职业学院",
            "阜阳幼儿师范高等专科学校", "黄山健康职业学院", "宿州航空职业学院", "厦门大学", "华侨大学",
            "福州大学", "福建工程学院", "福建农林大学", "集美大学", "福建医科大学", "福建中医药大学",
            "福建师范大学", "闽江学院", "武夷学院", "宁德师范学院"
        ]

        self.image_urls = [
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/51dc6e5e2f3a42738fb9f7fde64ddc2f~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/03722bc218424dfe9256b422b5923eee~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/f4abdb0a0ec74cdfa16c6e17c3c14eca~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/c829c270d63e4c7a9b30ac5a7d9ae42e~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/b90e2db682917ce00d5c3978ad5d9f86~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/b0d5996b2418494d9d395f3302c25a50~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/d00c324840b1474aa84e91dc7c1bcbee~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/0d336f31dbdd42f0a319969ec188303d~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/44862a1759164a299334cca612274989~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/989f141c801347578fd7df3aaf9409c4~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/8b5564c61c024884ad9c0e1a1f9faf25~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/e941404f0a8942ee8c999c08e353e0e2~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/5cecd11160514681b0eaafc7381eca56~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/a95800287cc74f2c8454aab625eb15c2~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/78acb447056841d78b16b44473952704~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/a27ff94e27c3490ca4e4b3f07fd11652~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/3f308c8b0fdd41ce9dd28443505ab734~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/99df665f278242889ee057186ce2e0f5~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/3f279d600c0f4759bac3cc19fedf4032~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/b97ff7271d5e4e36a1f1f0614f15e696~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/9974e300bcd249d0a7d2300ff31f7cec~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/f7c709050fe3470bb5718eb0b97f753d~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/4a991d68c373439f827d0f2045d8e855~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/78688976e90843e38fca04c2b81f98aa~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/1c20430d96964cf5b96c6a5d340a46b8~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/0371e1f4905940a189c65c14eff3fb41~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/4345e8a201794079b66cd576d7b24a08~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/a998b365ceee474eb80148e4c08c810e~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/d34482a98cf24b5b90c56db2853711b0~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/b05d84541813411e9603265b85e2f1db~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/4c19ca24da1c4e7a93a9da20c46939c5~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/f3f2b3cd56424bf99c18c1adb8f28f05~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/c57ff38d9d5e438fae5fad86886bce7d~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/926833b862e74880a46b49e5dadd0f91~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/ae333affb42445829674ab264285f66b~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/1cc80097b45f449daab3574a16004c27~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/f31b9d7fdf094d5196ec5d13e2eaa687~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/a2a3dfc3704c426a8a59b92209eda238~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/281a34b6ee1c496fb72d001a42c1a961~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/b436296057874f4eb9fb949ea9987edf~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/688dfb70a46a49c5b70b88cd44228e6f~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/aa9674b2dddd4c0697410434e3de171c~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/24410d1e90044399b8c6b07887f3cce9~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/934ec9fc9e660b3a1be2163075857d57~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/d515dec871f443bcbe5c941a342075c7~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/28596e4b82ca4731a3824beae5492c97~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/eaa4876797004ace8ab3ed7e729de23f~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/f153fa803f8c43fbaf6b31fe36c1ac6e~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/dc7c42b084ba47f2ab596a9a03ad50d6~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/d3e9bb8ac1de4fdeb065c9c5aaee8d6d~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/8a890481e85d4251b01f3942699d162f~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/11dbaad7552345b5875e4fb9f3fef58d~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/6cc0ff856a8a4944b29bbf277d91bf2b~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/a3e2422c10d54da19b2948cf9ac6acf0~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/6dde1842a3254f819e128b6605746054~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/63672d09d97b49d8ba8fb2241c7c59cc~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/07170a65d63bb6070556c1520fab7c69~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/11353742646f4f7da8c42d1e311a4502~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/fdae7ef4ffee4c51a1542cc30b9d3e74~tplv-xv4ileqgde-resize-w:360.image",
            "https://p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/a351b4cc8f31470a8f635ded45fe71ff~tplv-xv4ileqgde-resize-w:360.image"
        ]

        if len(self.school_names) != len(self.image_urls):
            logger.error(f"数据不一致！学校数量: {len(self.school_names)}, 图片数量: {len(self.image_urls)}")
            min_len = min(len(self.school_names), len(self.image_urls))
            self.school_names = self.school_names[:min_len]
            self.image_urls = self.image_urls[:min_len]
        
        self.download_folder = "学校图片"
        self.output_excel = "学校图片表格.xlsx"
        self.temp_folder = "temp_images"

        os.makedirs(self.download_folder, exist_ok=True)
        os.makedirs(self.temp_folder, exist_ok=True)
        
        logger.info(f"初始化完成: {len(self.school_names)} 所学校")
    
    def clean_filename(self, filename):
        import re
        invalid_chars = r'[<>:"/\\|?*\n\r\t]'
        filename = re.sub(invalid_chars, '_', filename)
        
        if len(filename) > 100:
            name_part = filename[:80]
            extension = os.path.splitext(filename)[1] if '.' in filename else ''
            filename = name_part + extension
        
        return filename.strip(' .')
    
    def download_image_to_temp(self, index, school_name, url):
        temp_path = os.path.join(self.temp_folder, f"temp_{index}.jpg")
        
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
                'Referer': 'https://www.example.com/',
                'Accept': 'image/webp,image/apng,image/*,*/*;q=0.8',
            }
            
            logger.info(f"正在下载 [{index+1:03d}/{len(self.school_names)}]: {school_name}")
            
            response = requests.get(url, headers=headers, timeout=(10, 30))
            response.raise_for_status()

            with open(temp_path, 'wb') as f:
                f.write(response.content)

            try:
                img = Image.open(temp_path)
                img.verify()
                img.close()

                img = Image.open(temp_path)

                max_size = (120, 120) 
                img.thumbnail(max_size, Image.Resampling.LANCZOS)

                if img.mode in ('RGBA', 'LA', 'P'):
                    rgb_img = Image.new('RGB', img.size, (255, 255, 255))
                    if img.mode == 'RGBA':
                        rgb_img.paste(img, mask=img.split()[3])
                    else:
                        rgb_img.paste(img)
                    img = rgb_img

                img.save(temp_path, 'JPEG', quality=85)
                img.close()
                
            except Exception as img_error:
                logger.warning(f"{school_name}: 图片处理失败 - {img_error}")
                return None
            
            return temp_path
            
        except Exception as e:
            logger.error(f"{school_name}: 下载失败 - {e}")
            return None
    
    def create_excel_with_images(self, results):

        try:
            wb = Workbook()
            ws = wb.active
            ws.title = "学校图片"

            titles = ["序号", "学校名称", "学校图片"]
            for col, title in enumerate(titles, 1):
                cell = ws.cell(row=1, column=col, value=title)
                cell.font = Font(bold=True, size=12)
                cell.alignment = Alignment(horizontal='center', vertical='center')

            thin_border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )

            ws.row_dimensions[1].height = 30 
            
 
            ws.column_dimensions['A'].width = 10  
            ws.column_dimensions['B'].width = 40   
            ws.column_dimensions['C'].width = 25  
       
            for i, result in enumerate(results, 2): 
                ws.cell(row=i, column=1, value=result['序号'])
                ws.cell(row=i, column=1).alignment = Alignment(horizontal='center', vertical='center')
                ws.cell(row=i, column=1).border = thin_border

                ws.cell(row=i, column=2, value=result['学校名称'])
                ws.cell(row=i, column=2).alignment = Alignment(horizontal='left', vertical='center', wrap_text=True)
                ws.cell(row=i, column=2).border = thin_border

                if result['图片路径']:
                    try:

                        img = ExcelImage(result['图片路径'])

                        img.width = 100
                        img.height = 100

                        cell_address = f'C{i}'
                        ws.add_image(img, cell_address)

                        ws.row_dimensions[i].height = 80

                        ws.cell(row=i, column=3).alignment = Alignment(horizontal='center', vertical='center')
                        
                    except Exception as img_error:
                        ws.cell(row=i, column=3, value=f"图片加载失败")
                        logger.error(f"插入图片失败 {result['学校名称']}: {img_error}")
                else:
                    ws.cell(row=i, column=3, value="下载失败")
                
                ws.cell(row=i, column=3).border = thin_border

            wb.save(self.output_excel)
            logger.info(f"Excel文件已创建: {self.output_excel}")
            return True
            
        except Exception as e:
            logger.error(f"创建Excel文件失败: {e}")
            return False
    
    def download_and_create_excel(self, max_workers=5):
        if not self.school_names:
            logger.error("没有可下载的图片")
            return False
        
        results = []
        failed_schools = []

        for i, (school, url) in enumerate(zip(self.school_names, self.image_urls)):
            safe_name = self.clean_filename(school)
            final_filename = f"{i+1:03d}_{safe_name}.jpg"
            final_path = os.path.join(self.download_folder, final_filename)
            
            results.append({
                '序号': i + 1,
                '学校名称': school,
                '临时路径': None,
                '图片路径': None,
                '最终路径': final_path,
                '原图URL': url,
                '下载状态': '待下载'
            })
        
        print(f"\n{'='*60}")
        print(f"开始下载 {len(results)} 张图片并创建Excel表格")
        print(f"{'='*60}\n")
        
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = {}
            for result in results:
                future = executor.submit(
                    self.download_image_to_temp,
                    result['序号'] - 1,
                    result['学校名称'],
                    result['原图URL']
                )
                futures[future] = result

            for future in as_completed(futures):
                result = futures[future]
                try:
                    temp_path = future.result(timeout=45)
                    if temp_path:
                        result['临时路径'] = temp_path
                        result['下载状态'] = '下载成功'
                    else:
                        result['下载状态'] = '下载失败'
                        failed_schools.append(result['学校名称'])
                except Exception as e:
                    logger.error(f"{result['学校名称']}: 下载异常 - {e}")
                    result['下载状态'] = '下载异常'
                    failed_schools.append(result['学校名称'])

        for result in results:
            if result['临时路径'] and os.path.exists(result['临时路径']):
                try:
                    import shutil
                    shutil.copy2(result['临时路径'], result['最终路径'])
                    result['图片路径'] = result['最终路径']
                except Exception as e:
                    logger.error(f"复制图片失败 {result['学校名称']}: {e}")
                    result['下载状态'] = '复制失败'
                    result['图片路径'] = None

        print(f"\n正在创建Excel表格...")
        excel_success = self.create_excel_with_images(results)

        self.cleanup_temp_files()

        successful = sum(1 for r in results if r['下载状态'] == '下载成功')
        
        print(f"\n{'='*60}")
        print(f"处理完成！")
        print(f"成功下载: {successful}/{len(results)}")
        print(f"失败: {len(results) - successful}")
        print(f"Excel文件: {self.output_excel}")
        print(f"{'='*60}")
        
        if failed_schools:
            print("\n失败的学校:")
            for school in failed_schools:
                print(f"  - {school}")

        self.create_summary(results)
        
        return successful > 0 and excel_success
    
    def cleanup_temp_files(self):
        try:
            if os.path.exists(self.temp_folder):
                import shutil
                shutil.rmtree(self.temp_folder)
                logger.info("临时文件已清理")
        except Exception as e:
            logger.warning(f"清理临时文件失败: {e}")
    
    def create_summary(self, results):

        summary = f"""
总数量: {len(results)} 所
下载时间: {time.strftime('%Y-%m-%d %H:%M:%S')}
保存位置: {os.path.abspath(self.download_folder)}
Excel文件: {os.path.abspath(self.output_excel)}
统计信息:
"""
        status_count = {}
        for result in results:
            status = result['下载状态']
            status_count[status] = status_count.get(status, 0) + 1
        
        for status, count in status_count.items():
            summary += f"  {status}: {count} 所\n"
        
        summary += "\n学校列表:\n"
        for result in results:
            status_icon = "✓" if result['下载状态'] == '下载成功' else "✗"
            summary += f"{status_icon} {result['序号']:3d}. {result['学校名称']}\n"
        
        with open('下载摘要.txt', 'w', encoding='utf-8') as f:
            f.write(summary)
        

def main():
    downloader = SchoolImageDownloader()

    print(f"\n准备处理 {len(downloader.school_names)} 所学校:")
    
    for i in range(min(5, len(downloader.school_names))):
        print(f"  {i+1:2d}. {downloader.school_names[i]}")
    
    if len(downloader.school_names) > 5:
        print(f"  ... 还有 {len(downloader.school_names) - 5} 所学校")
    
    print(f"\n图片将保存到: {downloader.download_folder}")
    print(f"Excel表格: {downloader.output_excel}")
    choice = input("\n是否开始处理？(y/n): ")
    if choice.lower() != 'y':
        print("处理已取消")
        return

    try:
        workers = input(f"输入下载线程数: ")
        max_workers = int(workers) if workers.strip() else 5
        max_workers = max(1, min(10, max_workers))
    except:
        max_workers = 5
        print(f"输入无效，使用默认值: {max_workers}")

    start_time = time.time()
    success = downloader.download_and_create_excel(max_workers=max_workers)
    end_time = time.time()
    
    print(f"\n总耗时: {end_time - start_time:.2f} 秒")
    
    if success:
        print("\n处理完成！")
    else:
        print("\n✗ 处理过程中出现问题")
    input("\n按回车键退出...")

if __name__ == "__main__":

    main()