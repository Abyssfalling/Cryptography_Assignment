# 技术文档

## 项目架构

### 目录结构

```
cryptosystem-assignment/
├── main.py                 # 主程序入口
├── requirements.txt        # 依赖包列表
├── README.md              # 项目说明
├── src/                   # 源代码目录
│   ├── __init__.py
│   ├── menu.py            # 主菜单模块
│   ├── symmetric/         # 对称加密算法
│   │   ├── __init__.py
│   │   ├── aes.py         # AES实现
│   │   └── des.py         # DES实现
│   ├── asymmetric/        # 公钥加密算法
│   │   ├── __init__.py
│   │   └── rsa.py         # RSA实现
│   ├── hash/              # 哈希函数
│   │   ├── __init__.py
│   │   └── hash_functions.py
│   ├── rng/               # 随机数生成器
│   │   ├── __init__.py
│   │   └── random_generators.py
│   ├── tls/               # TLS安全分析
│   │   ├── __init__.py
│   │   └── tls_analyzer.py
│   ├── attacks/           # 密码学攻击
│   │   ├── __init__.py
│   │   └── crypto_attacks.py
│   └── utils/             # 工具函数
├── tests/                 # 测试文件
├── examples/              # 使用示例
└── docs/                  # 文档
    ├── installation.md
    ├── user_guide.md
    └── technical_documentation.md
```

### 模块设计

#### 1. 主菜单模块 (menu.py)
- **功能**: 提供用户交互界面
- **设计模式**: 命令模式
- **特点**: 模块化设计，易于扩展

#### 2. 对称加密模块 (symmetric/)
- **AES类**: 实现AES加密算法
  - 支持多种密钥长度 (128/192/256位)
  - 支持多种加密模式 (ECB/CBC/CFB/OFB/CTR)
  - 性能测试功能
- **DES类**: 实现DES和3DES算法
  - 支持多种加密模式
  - 性能对比分析

#### 3. 公钥加密模块 (asymmetric/)
- **RSA类**: 实现RSA算法
  - 密钥生成和管理
  - 加密/解密功能
  - 数字签名功能
  - 性能测试

#### 4. 哈希函数模块 (hash/)
- **HashFunctions类**: 实现多种哈希算法
  - SHA-256, MD5, SHA-1, SHA-384, SHA-512
  - 文件哈希计算
  - 碰撞检测
  - 雪崩效应测试
  - 彩虹表攻击演示

#### 5. 随机数生成器模块 (rng/)
- **SecureRandomGenerator类**: 密码学安全随机数生成
  - 系统熵源收集
  - 随机数生成
- **RandomnessTests类**: 随机性测试
  - 频率测试
  - 游程测试
  - 自相关测试
  - 熵估计

#### 6. TLS分析模块 (tls/)
- **TLSAnalyzer类**: TLS安全分析
  - 协议版本检测
  - 弱密码套件识别
  - 证书分析
  - 安全报告生成

#### 7. 攻击演示模块 (attacks/)
- **FrequencyAnalysisAttack类**: 频率分析攻击
- **BruteForceAttack类**: 暴力破解攻击
- **SideChannelAttack类**: 侧信道攻击
- **CryptanalyticAttacks类**: 密码分析攻击

## 核心算法实现

### 1. AES加密算法

```python
class AESEncryption:
    def __init__(self, key_size=256):
        self.key_size = key_size
        self.key = None
        self.iv = None
    
    def encrypt_cbc(self, plaintext, key=None, iv=None):
        # 使用CBC模式加密
        cipher = AES.new(key, AES.MODE_CBC, iv)
        padded_plaintext = pad(plaintext, AES.block_size)
        ciphertext = cipher.encrypt(padded_plaintext)
        return ciphertext, key, iv
```

**特点**:
- 使用PyCryptodome库
- 支持多种填充方式
- 自动密钥和IV生成
- 性能测试集成

### 2. RSA加密算法

```python
class RSAEncryption:
    def __init__(self, key_size=2048):
        self.key_size = key_size
        self.private_key = None
        self.public_key = None
    
    def generate_keypair(self):
        self.private_key = RSA.generate(self.key_size)
        self.public_key = self.private_key.publickey()
        return self.private_key, self.public_key
```

**特点**:
- 支持多种密钥长度
- OAEP和PKCS#1填充
- 数字签名功能
- 密钥信息提取

### 3. 哈希函数实现

```python
class HashFunctions:
    def __init__(self):
        self.supported_algorithms = {
            'md5': hashlib.md5,
            'sha1': hashlib.sha1,
            'sha256': hashlib.sha256,
            'sha384': hashlib.sha384,
            'sha512': hashlib.sha512
        }
    
    def hash_data(self, data, algorithm='sha256'):
        if algorithm not in self.supported_algorithms:
            raise ValueError(f"不支持的哈希算法: {algorithm}")
        
        hash_func = self.supported_algorithms[algorithm]()
        hash_func.update(data)
        return hash_func.hexdigest()
```

**特点**:
- 支持多种哈希算法
- 文件和字符串哈希
- 碰撞检测
- 性能测试

### 4. 随机数生成器

```python
class SecureRandomGenerator:
    def generate_secure_random(self, length):
        # 混合所有熵源
        mixed_entropy = b''.join([source['data'] for source in self.entropy_sources])
        
        # 使用哈希函数提取随机性
        random_data = b''
        counter = 0
        
        while len(random_data) < length:
            input_data = mixed_entropy + str(counter).encode('utf-8')
            hash_output = hashlib.sha256(input_data).digest()
            random_data += hash_output
            counter += 1
        
        return random_data[:length]
```

**特点**:
- 多熵源混合
- 密码学安全
- 随机性测试
- 性能优化

## 安全考虑

### 1. 密钥管理
- 使用密码学安全的随机数生成器
- 密钥长度符合安全标准
- 避免硬编码密钥

### 2. 数据保护
- 敏感数据及时清理
- 使用安全的填充方式
- 避免侧信道攻击

### 3. 输入验证
- 严格的输入验证
- 防止缓冲区溢出
- 异常处理

### 4. 实现安全
- 使用经过验证的密码学库
- 避免自实现核心算法
- 定期更新依赖

## 性能优化

### 1. 算法选择
- 根据安全需求选择算法
- 平衡安全性和性能
- 考虑硬件加速

### 2. 内存管理
- 及时释放大对象
- 使用生成器减少内存占用
- 避免内存泄漏

### 3. 并发处理
- 多线程处理独立任务
- 异步I/O操作
- 线程安全考虑

## 测试策略

### 1. 单元测试
- 每个模块独立测试
- 边界条件测试
- 异常情况测试

### 2. 集成测试
- 模块间交互测试
- 端到端功能测试
- 性能测试

### 3. 安全测试
- 攻击模拟测试
- 漏洞扫描
- 渗透测试

## 扩展性设计

### 1. 模块化架构
- 松耦合设计
- 接口标准化
- 易于替换和扩展

### 2. 插件系统
- 支持新算法添加
- 自定义攻击方法
- 扩展分析功能

### 3. 配置管理
- 外部配置文件
- 运行时参数调整
- 环境适配

## 部署考虑

### 1. 环境要求
- Python版本兼容性
- 依赖包管理
- 系统权限配置

### 2. 安全部署
- 网络安全配置
- 访问控制
- 日志监控

### 3. 维护更新
- 版本管理
- 安全补丁
- 性能监控

## 未来改进

### 1. 功能扩展
- 更多加密算法支持
- 图形用户界面
- 云端分析功能

### 2. 性能优化
- 并行计算支持
- GPU加速
- 内存优化

### 3. 安全增强
- 侧信道攻击防护
- 硬件安全模块支持
- 量子密码学准备
