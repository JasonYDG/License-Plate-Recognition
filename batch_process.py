#!/usr/bin/env python3
"""
批量处理已有图片的脚本
一次性处理 input 文件夹中的所有图片
"""

import os
from pathlib import Path
from license_plate_monitor import LicensePlateMonitor

def batch_process():
    """批量处理现有图片"""
    print("🚀 批量处理模式")
    
    monitor = LicensePlateMonitor()
    input_dir = Path("input")
    
    if not input_dir.exists():
        print("❌ input 文件夹不存在")
        return
    
    # 获取所有图片文件
    image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp'}
    image_files = [
        f for f in input_dir.iterdir() 
        if f.is_file() and f.suffix.lower() in image_extensions
    ]
    
    if not image_files:
        print("📁 input 文件夹中没有图片文件")
        return
    
    print(f"📸 找到 {len(image_files)} 个图片文件")
    print("开始批量处理...\n")
    
    success_count = 0
    for i, image_path in enumerate(image_files, 1):
        print(f"[{i}/{len(image_files)}] ", end="")
        if monitor.process_image(image_path):
            success_count += 1
        print()
    
    print(f"✅ 批量处理完成！")
    print(f"📊 成功处理: {success_count}/{len(image_files)} 个文件")
    print(f"📄 结果保存在: {monitor.csv_file}")

if __name__ == "__main__":
    batch_process()