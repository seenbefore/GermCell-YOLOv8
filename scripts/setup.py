"""
智能环境配置脚本
自动检测系统环境并安装合适的 PyTorch 版本（CPU 或 GPU）
"""
import subprocess
import sys
import platform
import os

def run_command(command, check=True):
    """运行命令并返回结果"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, check=check)
        return result.stdout.strip(), result.returncode
    except subprocess.CalledProcessError as e:
        return e.stdout.strip() + e.stderr.strip(), e.returncode

def check_nvidia_gpu():
    """检查是否有 NVIDIA GPU"""
    print("正在检测 NVIDIA GPU...")
    output, code = run_command("nvidia-smi", check=False)
    if code == 0:
        print("✅ 检测到 NVIDIA GPU")
        # 尝试从 nvidia-smi 输出中提取 CUDA 版本
        lines = output.split('\n')
        for line in lines:
            if 'CUDA Version' in line:
                cuda_version = line.split('CUDA Version:')[1].strip().split()[0]
                print(f"   检测到 CUDA 版本: {cuda_version}")
                return True, cuda_version
        return True, None
    else:
        print("❌ 未检测到 NVIDIA GPU，将安装 CPU 版本")
        return False, None

def get_pytorch_install_command(has_gpu, cuda_version=None):
    """根据检测结果返回 PyTorch 安装命令"""
    if not has_gpu:
        return "pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu"
    
    # 根据 CUDA 版本选择对应的 PyTorch
    if cuda_version:
        # 提取主版本号
        major_minor = '.'.join(cuda_version.split('.')[:2])
        
        if major_minor >= "12.4":
            return "pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu124"
        elif major_minor >= "12.1":
            return "pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121"
        elif major_minor >= "11.8":
            return "pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118"
        elif major_minor >= "11.7":
            return "pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu117"
    
    # 默认使用 CUDA 11.8（最兼容的版本）
    print("   使用默认 CUDA 11.8 版本")
    return "pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118"

def install_pytorch(has_gpu, cuda_version):
    """安装 PyTorch"""
    print("\n正在安装 PyTorch...")
    command = get_pytorch_install_command(has_gpu, cuda_version)
    print(f"执行命令: {command}")
    
    result = subprocess.run(command, shell=True)
    if result.returncode == 0:
        print("✅ PyTorch 安装成功")
        return True
    else:
        print("❌ PyTorch 安装失败")
        return False

def install_requirements():
    """安装其他依赖"""
    print("\n正在安装其他依赖...")
    # 获取项目根目录
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    requirements_path = os.path.join(project_root, "requirements.txt")
    
    result = subprocess.run([sys.executable, "-m", "pip", "install", "-r", requirements_path])
    if result.returncode == 0:
        print("✅ 依赖安装成功")
        return True
    else:
        print("❌ 依赖安装失败")
        return False

def verify_installation():
    """验证安装"""
    print("\n正在验证安装...")
    try:
        import torch
        print(f"✅ PyTorch 版本: {torch.__version__}")
        
        if torch.cuda.is_available():
            print(f"✅ CUDA 可用: {torch.version.cuda}")
            print(f"✅ GPU 数量: {torch.cuda.device_count()}")
            print(f"✅ GPU 名称: {torch.cuda.get_device_name(0)}")
        else:
            print("ℹ️  使用 CPU 模式")
        
        from ultralytics import YOLO
        print("✅ Ultralytics 安装成功")
        print("\n🎉 所有依赖安装完成！")
        return True
    except Exception as e:
        print(f"❌ 验证失败: {e}")
        return False

def main():
    """主函数"""
    print("=" * 60)
    print("GermCell-YOLOv8 环境配置脚本")
    print("=" * 60)
    
    # 检查 Python 版本
    python_version = platform.python_version()
    print(f"\nPython 版本: {python_version}")
    
    # 检测 GPU
    has_gpu, cuda_version = check_nvidia_gpu()
    
    # 卸载可能存在的旧版本 PyTorch
    print("\n正在清理旧版本 PyTorch...")
    run_command("pip uninstall torch torchvision torchaudio -y", check=False)
    
    # 安装 PyTorch
    if not install_pytorch(has_gpu, cuda_version):
        print("\n❌ PyTorch 安装失败，请检查网络连接或手动安装")
        sys.exit(1)
    
    # 安装其他依赖
    if not install_requirements():
        print("\n❌ 依赖安装失败，请检查 requirements.txt")
        sys.exit(1)
    
    # 验证安装
    if not verify_installation():
        print("\n❌ 安装验证失败，请检查错误信息")
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("安装完成！现在可以开始训练了：")
    print("  python scripts/train.py")
    print("=" * 60)

if __name__ == "__main__":
    main()

