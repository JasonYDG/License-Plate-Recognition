#!/usr/bin/env python3
"""
修复依赖冲突的脚本
"""

import subprocess
import sys

def run_command(cmd):
    """运行命令并打印输出"""
    print(f"执行: {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.stdout:
        print(result.stdout)
    if result.stderr:
        print(result.stderr)
    return result.returncode == 0

def fix_dependencies():
    """修复依赖问题"""
    print("开始修复依赖冲突...")
    
    # 1. 升级 wrapt
    print("\n1. 升级 wrapt 包...")
    run_command("pip install --upgrade wrapt>=1.14.0")
    
    # 2. 卸载可能冲突的 TensorFlow
    print("\n2. 检查并处理 TensorFlow 冲突...")
    run_command("pip uninstall tensorflow tensorflow-cpu -y")
    
    # 3. 重新安装核心依赖
    print("\n3. 安装核心依赖...")
    run_command("pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118")
    run_command("pip install transformers>=4.36.0")
    run_command("pip install Pillow requests accelerate")
    
    print("\n依赖修复完成！")

if __name__ == "__main__":
    fix_dependencies()