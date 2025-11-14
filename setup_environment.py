#!/usr/bin/env python3
"""
MPM_taichi 环境设置脚本
在两台电脑上运行此脚本可以配置相同的开发环境
"""

import subprocess
import sys
import os


def run_command(cmd, description):
    """运行命令并处理错误"""
    print(f"正在执行: {description}")
    try:
        result = subprocess.run(
            cmd, shell=True, check=True, capture_output=True, text=True
        )
        print(f"✓ {description} 完成")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} 失败")
        print(f"错误信息: {e.stderr}")
        return False


def setup_environment():
    """设置开发环境"""
    print("=" * 50)
    print("MPM_taichi 环境设置")
    print("=" * 50)

    # 1. 创建conda环境
    print("\n1. 创建conda环境...")
    if not run_command("conda env create -f environment.yml", "创建conda环境"):
        print("环境创建失败，请检查environment.yml文件")
        return False

    # 2. 激活环境
    print("\n2. 激活环境...")
    if sys.platform == "win32":
        activate_cmd = "conda activate mpm_taichi"
    else:
        activate_cmd = "source activate mpm_taichi"

    print(f"请手动运行: {activate_cmd}")

    # 3. 验证环境
    print("\n3. 验证环境...")
    if not run_command("conda list mpm_taichi", "验证环境"):
        print("环境验证失败")
        return False

    # 4. 测试关键包
    print("\n4. 测试关键包...")
    test_script = """
import sys
try:
    import numpy as np
    import taichi as ti
    import h5py
    import matplotlib.pyplot as plt
    print("✓ 所有关键包导入成功")
    print(f"  - NumPy版本: {np.__version__}")
    print(f"  - Taichi版本: {ti.__version__}")
    print(f"  - 当前设备: {ti.cfg.arch}")
except ImportError as e:
    print(f"✗ 包导入失败: {e}")
    sys.exit(1)
"""

    with open("test_imports.py", "w") as f:
        f.write(test_script)

    if run_command("python test_imports.py", "测试包导入"):
        os.remove("test_imports.py")
        print("✓ 环境测试通过")
    else:
        print("✗ 环境测试失败")
        return False

    print("\n" + "=" * 50)
    print("环境设置完成！")
    print("请运行以下命令激活环境:")
    if sys.platform == "win32":
        print("conda activate mpm_taichi")
    else:
        print("conda activate mpm_taichi")
    print("=" * 50)
    return True


def update_environment():
    """更新环境（当environment.yml有更新时）"""
    print("更新conda环境...")
    if run_command("conda env update -f environment.yml --prune", "更新环境"):
        print("✓ 环境更新完成")
        return True
    else:
        print("✗ 环境更新失败")
        return False


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "update":
        update_environment()
    else:
        setup_environment()
