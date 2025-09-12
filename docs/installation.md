# 安装指南

## 系统要求

- Python 3.7 或更高版本
- Windows 10/11, macOS 10.14+, 或 Linux
- 至少 100MB 可用磁盘空间

## 安装步骤

### 1. 克隆或下载项目

```bash
# 如果使用 Git
git clone <repository-url>
cd cryptosystem-assignment

# 或者直接下载并解压项目文件
```

### 2. 创建虚拟环境（推荐）

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. 安装依赖包

```bash
pip install -r requirements.txt
```

### 4. 验证安装

```bash
python main.py
```

如果看到主菜单，说明安装成功。

## 依赖包说明

- `cryptography`: 密码学库，提供AES、RSA等算法
- `pycryptodome`: 另一个密码学库，提供DES、哈希函数等
- `numpy`: 数值计算库
- `matplotlib`: 图表绘制库
- `requests`: HTTP请求库
- `scapy`: 网络包分析库
- `scipy`: 科学计算库
- `pytest`: 测试框架

## 常见问题

### Q: 安装依赖包时出现错误
A: 请确保Python版本符合要求，并尝试使用管理员权限运行命令。

### Q: 在Windows上无法安装某些包
A: 尝试使用以下命令：
```bash
pip install --upgrade pip
pip install --user -r requirements.txt
```

### Q: 在macOS上出现权限错误
A: 使用以下命令：
```bash
pip install --user -r requirements.txt
```

### Q: 在Linux上缺少编译工具
A: 安装必要的开发工具：
```bash
# Ubuntu/Debian
sudo apt-get install build-essential python3-dev

# CentOS/RHEL
sudo yum groupinstall "Development Tools"
sudo yum install python3-devel
```

## 卸载

如果需要卸载项目：

```bash
# 删除虚拟环境
rm -rf venv  # Linux/macOS
rmdir /s venv  # Windows

# 删除项目文件夹
rm -rf cryptosystem-assignment  # Linux/macOS
rmdir /s cryptosystem-assignment  # Windows
```
