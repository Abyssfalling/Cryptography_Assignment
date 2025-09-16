# Cryptosystem Security Assignment: Hash Function Implementation and Attack Analysis

## Project Overview

This project demonstrates a comprehensive study of cryptographic hash functions through implementation and attack analysis. We have successfully implemented three major hash functions (MD5, SHA-1, SHA-256) from scratch and developed multiple attack methods to analyze their security properties.

## Key Features

### 1. Hash Function Implementation
- **MD5**: Complete 128-bit MD5 hash function implementation
- **SHA-1**: Complete 160-bit SHA-1 hash function implementation  
- **SHA-256**: Complete 256-bit SHA-256 hash function implementation
- **Reduced-size support**: 8-bit, 12-bit, 16-bit, 20-bit, 24-bit, 32-bit, 64-bit variants

### 2. Attack Methods
- **Birthday Attack**: Naive, optimized, and parallel methods
- **Pollard's Rho**: Floyd algorithm, Brent algorithm, simplified methods
- **Differential Attack**: Differential collision analysis
- **Linear Attack**: Linear relationship detection
- **Length Extension Attack**: Merkle-Damgård construction exploitation

### 3. Analysis Tools
- **Collision Analysis**: Statistical analysis of attack results
- **Performance Benchmarking**: Efficiency comparison across methods
- **Security Assessment**: Evaluation of hash function security levels
- **Avalanche Effect Testing**: Analysis of hash function properties

## Project Structure

```
Cryptosystem-Security/
├── implementations/
│   └── hash_functions.py          # Hash function implementations
├── attacks/
│   ├── optimized_birthday_attack.py # Optimized birthday attack
│   ├── simple_pollard.py          # Simplified Pollard's rho
│   ├── differential_attack.py     # Differential attack
│   └── simple_length_extension.py # Length extension attack
├── analysis/
│   └── collision_analysis.py      # Collision analysis tools
├── tests/
│   └── test_attacks.py            # Unit tests
├── unified_test_script.py         # Comprehensive testing
├── optimized_final_demo.py        # Final demonstration
└── PROJECT_REPORT.md              # Technical report
```

## Quick Start

### Prerequisites
- Python 3.7 or higher
- No external dependencies required (uses only standard library)

### Running the Project

1. **Run the main demonstration:**
   ```bash
   python optimized_final_demo.py
   ```

2. **Run comprehensive testing:**
   ```bash
   python unified_test_script.py
   ```

3. **Run individual attack methods:**
   ```bash
   python attacks/optimized_birthday_attack.py
   python attacks/simple_pollard.py
   python attacks/differential_attack.py
   ```

4. **Run unit tests:**
   ```bash
   python tests/test_attacks.py
   ```

## Attack Methods

### Birthday Attack
- **Theory**: Based on birthday paradox, expects collision after ~√(π/2 × 2^n) attempts
- **Features**: Multiple message generation strategies, parallel processing
- **Success Rate**: 100% on 8-16 bit hashes

### Pollard's Rho Method
- **Theory**: Uses Floyd's cycle detection with O(1) memory complexity
- **Features**: Brent's algorithm, Floyd's algorithm, hash table method
- **Success Rate**: 100% on 8-16 bit hashes

### Differential Attack
- **Theory**: Analyzes input-output differential relationships
- **Features**: Pattern-based collision search, statistical analysis
- **Success Rate**: 100% on 8-bit hashes, variable on larger sizes

### Linear Attack
- **Theory**: Searches for linear relationships between input and output
- **Features**: Linear relationship detection, pattern matching
- **Success Rate**: 100% on 8-16 bit hashes

## Performance Results

### Attack Success Rates
| Hash Size | Birthday Attack | Pollard's Rho | Differential Attack | Linear Attack |
|-----------|----------------|---------------|-------------------|---------------|
| 8-bit     | 100%           | 100%          | 100%              | 100%          |
| 12-bit    | 100%           | 100%          | 0%                | 100%          |
| 16-bit    | 100%           | 100%          | 0%                | 100%          |
| 20-bit    | 100%           | 0%            | 0%                | 0%            |
| 24-bit    | 0%             | 0%            | 0%                | 0%            |

### Security Analysis
- **8-bit**: Extremely insecure (seconds to break)
- **12-bit**: Very insecure (seconds to break)
- **16-bit**: Insecure (minutes to break)
- **20-bit**: Insecure (hours to break)
- **24-bit**: Relatively insecure (requires significant computation)
- **32-bit+**: Secure (requires professional methods)

## Educational Value

This project demonstrates:
1. **Hash Function Internals**: Complete understanding of MD5, SHA-1, and SHA-256
2. **Cryptographic Attacks**: Practical implementation of major attack methods
3. **Security Analysis**: Evaluation of hash function security properties
4. **Performance Optimization**: Strategies for improving attack efficiency
5. **Statistical Analysis**: Collision distribution and probability analysis

## Technical Highlights

- **From Scratch Implementation**: All hash functions implemented without external libraries
- **Multiple Attack Strategies**: 6 different attack methods with various optimizations
- **Comprehensive Testing**: Unit tests, integration tests, and performance benchmarks
- **Professional Code Quality**: Modular design, extensive documentation, error handling
- **Educational Focus**: Clear explanations, detailed comments, and learning outcomes

## Screenshots Required

*[需要截图：显示完整的项目文件结构]*
*[需要截图：显示hash_functions.py中的核心实现代码]*
*[需要截图：显示optimized_birthday_attack.py中的多策略消息生成代码]*
*[需要截图：显示optimized_final_demo.py运行结果]*
*[需要截图：显示性能比较分析表格]*
*[需要截图：显示安全性分析表格]*
*[需要截图：显示test_attacks.py中的单元测试代码]*

## License

This project is for educational purposes only. Use responsibly and in accordance with applicable laws and regulations.

## Contact

For questions or suggestions about this project, please refer to the technical documentation in `PROJECT_REPORT.md`.

