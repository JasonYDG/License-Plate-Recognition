#!/usr/bin/env python3
"""
中国车牌自动识别监控程序
监控 input 文件夹，自动识别车牌并保存到 output/license_plates.csv
"""

import os
import time
import csv
import hashlib
from datetime import datetime
from pathlib import Path
import torch
from transformers import AutoModel, AutoTokenizer
from PIL import Image
import warnings
warnings.filterwarnings('ignore')

class LicensePlateMonitor:
    def __init__(self):
        """初始化车牌识别监控器"""
        self.input_dir = Path("input")
        self.output_dir = Path("output")
        self.csv_file = self.output_dir / "license_plates.csv"
        self.processed_files = set()
        
        # 创建必要的文件夹
        self.input_dir.mkdir(exist_ok=True)
        self.output_dir.mkdir(exist_ok=True)
        
        # 初始化 CSV 文件
        self.init_csv()
        
        # 加载模型
        self.load_model()
        
        print("🚗 中国车牌识别监控器已启动")
        print(f"📁 监控文件夹: {self.input_dir.absolute()}")
        print(f"📊 输出文件: {self.csv_file.absolute()}")
    
    def load_model(self):
        """加载 MiniCPM-V-4.5 模型"""
        print("🔄 正在加载 MiniCPM-V-4.5 模型...")
        
        try:
            self.model = AutoModel.from_pretrained(
                "openbmb/MiniCPM-V-4_5",
                trust_remote_code=True,
                torch_dtype=torch.float16,
                device_map="auto",
                low_cpu_mem_usage=True
            )
            self.tokenizer = AutoTokenizer.from_pretrained(
                "openbmb/MiniCPM-V-4_5", 
                trust_remote_code=True
            )
            print("✅ 模型加载成功！")
        except Exception as e:
            print(f"❌ 模型加载失败: {e}")
            raise
    
    def init_csv(self):
        """初始化 CSV 文件"""
        if not self.csv_file.exists():
            with open(self.csv_file, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow([
                    '序号', '文件名', '车牌号码', '车牌类型', '置信度', 
                    '识别时间', '文件大小(KB)', '图片尺寸', '备注'
                ])
            print(f"📝 创建 CSV 文件: {self.csv_file}")
    
    def get_file_hash(self, file_path):
        """获取文件哈希值，避免重复处理"""
        with open(file_path, 'rb') as f:
            return hashlib.md5(f.read()).hexdigest()
    
    def extract_license_plate(self, image_path):
        """使用 MiniCPM-V-4.5 识别车牌"""
        try:
            image = Image.open(image_path)
            
            # 专门针对中国车牌的提示词
            prompt = """请仔细识别这张图片中的中国车牌号码。
            
要求：
1. 只返回车牌号码，不要其他描述
2. 如果是蓝牌，格式如：京A12345
3. 如果是绿牌（新能源），格式如：京AD12345
4. 如果是黄牌（大型车辆），格式如：京A12345（黄牌）
5. 如果看不清楚，返回：无法识别
6. 如果没有车牌，返回：无车牌

请直接返回车牌号码："""
            
            msgs = [{'role': 'user', 'content': prompt}]
            
            result = self.model.chat(
                image=image,
                msgs=msgs,
                tokenizer=self.tokenizer,
                sampling=True,
                temperature=0.1  # 降低温度提高准确性
            )
            
            return self.parse_license_result(result)
            
        except Exception as e:
            print(f"❌ 识别失败 {image_path}: {e}")
            return None, "识别错误", "低", f"错误: {str(e)}"
    
    def parse_license_result(self, result):
        """解析识别结果"""
        result = result.strip()
        
        # 无法识别的情况
        if "无法识别" in result or "看不清" in result or "模糊" in result:
            return None, "无法识别", "低", "图片质量不佳"
        
        if "无车牌" in result or "没有车牌" in result:
            return None, "无车牌", "中", "图片中无车牌"
        
        # 解析车牌类型
        plate_type = "蓝牌"  # 默认
        confidence = "中"
        note = ""
        
        if "黄牌" in result:
            plate_type = "黄牌"
            result = result.replace("（黄牌）", "").replace("(黄牌)", "")
        elif "绿牌" in result or "新能源" in result:
            plate_type = "绿牌"
        
        # 提取车牌号码（简单的正则匹配）
        import re
        # 中国车牌格式：省份简称 + 字母 + 数字/字母组合
        pattern = r'[京津沪渝冀豫云辽黑湘皖鲁新苏浙赣鄂桂甘晋蒙陕吉闽贵粤青藏川宁琼使领][A-Z][A-Z0-9]{4,5}[A-Z0-9挂学警港澳]?'
        
        matches = re.findall(pattern, result)
        if matches:
            license_plate = matches[0]
            confidence = "高"
            note = "自动识别"
        else:
            # 如果正则匹配失败，尝试提取可能的车牌
            license_plate = result.replace(" ", "").replace("：", "").replace(":", "")
            if len(license_plate) >= 6 and len(license_plate) <= 8:
                confidence = "中"
                note = "可能的车牌号"
            else:
                license_plate = None
                confidence = "低"
                note = f"无法解析: {result}"
        
        return license_plate, plate_type, confidence, note
    
    def save_to_csv(self, filename, license_plate, plate_type, confidence, file_size, image_size, note):
        """保存识别结果到 CSV"""
        # 读取现有记录数量
        row_count = 0
        if self.csv_file.exists():
            with open(self.csv_file, 'r', encoding='utf-8') as f:
                row_count = sum(1 for line in f) - 1  # 减去标题行
        
        # 添加新记录
        with open(self.csv_file, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([
                row_count + 1,
                filename,
                license_plate or "未识别",
                plate_type,
                confidence,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                file_size,
                image_size,
                note
            ])
    
    def process_image(self, image_path):
        """处理单张图片"""
        try:
            print(f"🔍 正在处理: {image_path.name}")
            
            # 获取文件信息
            file_size = round(image_path.stat().st_size / 1024, 2)  # KB
            
            with Image.open(image_path) as img:
                image_size = f"{img.width}x{img.height}"
            
            # 识别车牌
            license_plate, plate_type, confidence, note = self.extract_license_plate(image_path)
            
            # 保存结果
            self.save_to_csv(
                image_path.name, 
                license_plate, 
                plate_type, 
                confidence, 
                file_size, 
                image_size, 
                note
            )
            
            # 显示结果
            if license_plate:
                print(f"✅ 识别成功: {license_plate} ({plate_type}, 置信度: {confidence})")
            else:
                print(f"⚠️  识别结果: {note}")
            
            return True
            
        except Exception as e:
            print(f"❌ 处理失败 {image_path.name}: {e}")
            self.save_to_csv(image_path.name, None, "错误", "低", 0, "未知", f"处理错误: {str(e)}")
            return False
    
    def scan_input_folder(self):
        """扫描输入文件夹中的新图片"""
        image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp'}
        new_files = []
        
        for file_path in self.input_dir.iterdir():
            if (file_path.is_file() and 
                file_path.suffix.lower() in image_extensions and
                file_path not in self.processed_files):
                
                # 检查文件是否完整（避免处理正在复制的文件）
                try:
                    file_hash = self.get_file_hash(file_path)
                    time.sleep(0.5)  # 等待一下
                    if file_hash == self.get_file_hash(file_path):  # 文件稳定
                        new_files.append(file_path)
                        self.processed_files.add(file_path)
                except:
                    continue
        
        return new_files
    
    def run(self):
        """运行监控循环"""
        print("🎯 开始监控，请将车牌图片放入 input 文件夹...")
        print("💡 支持格式: JPG, PNG, BMP, TIFF, WebP")
        print("⏹️  按 Ctrl+C 停止监控\n")
        
        try:
            while True:
                new_files = self.scan_input_folder()
                
                if new_files:
                    print(f"📸 发现 {len(new_files)} 个新图片文件")
                    
                    for image_path in new_files:
                        self.process_image(image_path)
                        print()  # 空行分隔
                    
                    print(f"📊 结果已保存到: {self.csv_file}")
                    print("-" * 50)
                
                time.sleep(2)  # 每2秒检查一次
                
        except KeyboardInterrupt:
            print("\n👋 监控已停止")
        except Exception as e:
            print(f"\n❌ 监控出错: {e}")

def main():
    """主函数"""
    try:
        monitor = LicensePlateMonitor()
        monitor.run()
    except Exception as e:
        print(f"❌ 程序启动失败: {e}")
        print("请确保已正确安装依赖包")

if __name__ == "__main__":
    main()