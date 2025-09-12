#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
密码学安全的随机数生成器实现
包括各种随机性测试和熵源分析
"""

import os
import time
import random
import hashlib
import math
from collections import Counter
from Crypto.Random import get_random_bytes
from Crypto.Random.random import getrandbits

class SecureRandomGenerator:
    """密码学安全的随机数生成器"""
    
    def __init__(self):
        """初始化随机数生成器"""
        self.entropy_pool = []
        self.entropy_sources = []
    
    def add_entropy_source(self, source_name, entropy_data):
        """
        添加熵源
        
        Args:
            source_name: 熵源名称
            entropy_data: 熵数据
        """
        if isinstance(entropy_data, str):
            entropy_data = entropy_data.encode('utf-8')
        
        self.entropy_sources.append({
            'name': source_name,
            'data': entropy_data,
            'timestamp': time.time()
        })
        
        # 将熵数据添加到熵池
        self.entropy_pool.extend(entropy_data)
    
    def collect_system_entropy(self):
        """收集系统熵源"""
        print("正在收集系统熵源...")
        
        # 系统时间
        current_time = str(time.time()).encode('utf-8')
        self.add_entropy_source("system_time", current_time)
        
        # 进程ID
        process_id = str(os.getpid()).encode('utf-8')
        self.add_entropy_source("process_id", process_id)
        
        # 随机系统数据
        try:
            system_random = os.urandom(32)
            self.add_entropy_source("os_urandom", system_random)
        except:
            pass
        
        # 内存地址 (模拟)
        memory_addr = str(id(self)).encode('utf-8')
        self.add_entropy_source("memory_address", memory_addr)
        
        print(f"✅ 收集了 {len(self.entropy_sources)} 个熵源")
    
    def generate_secure_random(self, length):
        """
        生成密码学安全的随机数
        
        Args:
            length: 随机数长度 (字节)
        
        Returns:
            bytes: 随机数
        """
        # 使用系统熵源
        if not self.entropy_sources:
            self.collect_system_entropy()
        
        # 混合所有熵源
        mixed_entropy = b''.join([source['data'] for source in self.entropy_sources])
        
        # 使用哈希函数提取随机性
        random_data = b''
        counter = 0
        
        while len(random_data) < length:
            # 组合熵数据和计数器
            input_data = mixed_entropy + str(counter).encode('utf-8') + str(time.time()).encode('utf-8')
            
            # 使用 SHA-256 生成随机数据
            hash_output = hashlib.sha256(input_data).digest()
            random_data += hash_output
            counter += 1
        
        return random_data[:length]
    
    def generate_cryptographically_secure_random(self, length):
        """
        使用加密库生成密码学安全的随机数
        
        Args:
            length: 随机数长度 (字节)
        
        Returns:
            bytes: 随机数
        """
        return get_random_bytes(length)
    
    def generate_pseudorandom(self, length, seed=None):
        """
        生成伪随机数 (仅用于对比)
        
        Args:
            length: 随机数长度 (字节)
            seed: 种子 (可选)
        
        Returns:
            bytes: 伪随机数
        """
        if seed is not None:
            random.seed(seed)
        
        return bytes([random.randint(0, 255) for _ in range(length)])

class RandomnessTests:
    """随机性测试类"""
    
    def __init__(self):
        """初始化随机性测试"""
        pass
    
    def frequency_test(self, data):
        """
        频率测试 - 检查每个字节的出现频率
        
        Args:
            data: 测试数据 (字节)
        
        Returns:
            dict: 测试结果
        """
        if len(data) == 0:
            return {'passed': False, 'reason': 'Empty data'}
        
        # 统计字节频率
        byte_counts = Counter(data)
        total_bytes = len(data)
        expected_frequency = total_bytes / 256
        
        # 计算卡方统计量
        chi_square = 0
        for byte_val in range(256):
            observed = byte_counts.get(byte_val, 0)
            chi_square += (observed - expected_frequency) ** 2 / expected_frequency
        
        # 自由度 = 255 (256个字节值 - 1)
        degrees_of_freedom = 255
        critical_value = 293.2478  # 95% 置信度
        
        passed = chi_square < critical_value
        
        return {
            'passed': passed,
            'chi_square': chi_square,
            'critical_value': critical_value,
            'degrees_of_freedom': degrees_of_freedom,
            'min_frequency': min(byte_counts.values()) if byte_counts else 0,
            'max_frequency': max(byte_counts.values()) if byte_counts else 0,
            'expected_frequency': expected_frequency
        }
    
    def runs_test(self, data):
        """
        游程测试 - 检查连续相同位的模式
        
        Args:
            data: 测试数据 (字节)
        
        Returns:
            dict: 测试结果
        """
        if len(data) == 0:
            return {'passed': False, 'reason': 'Empty data'}
        
        # 转换为位序列
        bit_sequence = []
        for byte_val in data:
            bit_sequence.extend([(byte_val >> i) & 1 for i in range(8)])
        
        if len(bit_sequence) < 2:
            return {'passed': False, 'reason': 'Insufficient data'}
        
        # 计算游程数
        runs = 1
        for i in range(1, len(bit_sequence)):
            if bit_sequence[i] != bit_sequence[i-1]:
                runs += 1
        
        # 计算期望值和方差
        n = len(bit_sequence)
        n1 = sum(bit_sequence)  # 1的个数
        n0 = n - n1  # 0的个数
        
        if n0 == 0 or n1 == 0:
            return {'passed': False, 'reason': 'No variation in bits'}
        
        expected_runs = (2 * n0 * n1) / n + 1
        variance = (2 * n0 * n1 * (2 * n0 * n1 - n)) / (n * n * (n - 1))
        
        if variance <= 0:
            return {'passed': False, 'reason': 'Invalid variance'}
        
        # 计算Z分数
        z_score = (runs - expected_runs) / math.sqrt(variance)
        
        # 95% 置信度，Z分数应该在 [-1.96, 1.96] 范围内
        passed = abs(z_score) < 1.96
        
        return {
            'passed': passed,
            'runs': runs,
            'expected_runs': expected_runs,
            'variance': variance,
            'z_score': z_score,
            'n0': n0,
            'n1': n1
        }
    
    def autocorrelation_test(self, data, lag=1):
        """
        自相关测试 - 检查数据中的周期性
        
        Args:
            data: 测试数据 (字节)
            lag: 滞后值
        
        Returns:
            dict: 测试结果
        """
        if len(data) < 2 * lag:
            return {'passed': False, 'reason': 'Insufficient data for lag'}
        
        # 转换为位序列
        bit_sequence = []
        for byte_val in data:
            bit_sequence.extend([(byte_val >> i) & 1 for i in range(8)])
        
        n = len(bit_sequence)
        
        # 计算自相关
        autocorr_sum = 0
        for i in range(n - lag):
            autocorr_sum += bit_sequence[i] * bit_sequence[i + lag]
        
        autocorr = autocorr_sum / (n - lag)
        
        # 期望值为0.5 (随机位)
        expected = 0.5
        variance = 1 / (4 * (n - lag))
        
        if variance <= 0:
            return {'passed': False, 'reason': 'Invalid variance'}
        
        # 计算Z分数
        z_score = (autocorr - expected) / math.sqrt(variance)
        
        # 95% 置信度
        passed = abs(z_score) < 1.96
        
        return {
            'passed': passed,
            'autocorr': autocorr,
            'expected': expected,
            'variance': variance,
            'z_score': z_score,
            'lag': lag
        }
    
    def entropy_estimation(self, data):
        """
        熵估计 - 计算数据的熵值
        
        Args:
            data: 测试数据 (字节)
        
        Returns:
            dict: 熵估计结果
        """
        if len(data) == 0:
            return {'entropy': 0, 'max_entropy': 0, 'efficiency': 0}
        
        # 统计字节频率
        byte_counts = Counter(data)
        total_bytes = len(data)
        
        # 计算熵
        entropy = 0
        for count in byte_counts.values():
            probability = count / total_bytes
            if probability > 0:
                entropy -= probability * math.log2(probability)
        
        # 最大可能熵 (8位/字节)
        max_entropy = 8.0
        efficiency = entropy / max_entropy
        
        return {
            'entropy': entropy,
            'max_entropy': max_entropy,
            'efficiency': efficiency,
            'unique_bytes': len(byte_counts),
            'total_bytes': total_bytes
        }
    
    def comprehensive_test(self, data):
        """
        综合随机性测试
        
        Args:
            data: 测试数据 (字节)
        
        Returns:
            dict: 综合测试结果
        """
        results = {
            'data_length': len(data),
            'tests': {}
        }
        
        # 频率测试
        results['tests']['frequency'] = self.frequency_test(data)
        
        # 游程测试
        results['tests']['runs'] = self.runs_test(data)
        
        # 自相关测试
        results['tests']['autocorr'] = self.autocorrelation_test(data)
        
        # 熵估计
        results['tests']['entropy'] = self.entropy_estimation(data)
        
        # 总体评估
        passed_tests = sum(1 for test in results['tests'].values() 
                          if isinstance(test, dict) and test.get('passed', False))
        total_tests = len([test for test in results['tests'].values() 
                          if isinstance(test, dict) and 'passed' in test])
        
        results['overall_passed'] = passed_tests == total_tests
        results['passed_tests'] = passed_tests
        results['total_tests'] = total_tests
        
        return results

def demo():
    """随机数生成器演示"""
    print("🔐 密码学安全随机数生成器演示")
    print("=" * 50)
    
    # 创建随机数生成器
    rng = SecureRandomGenerator()
    tester = RandomnessTests()
    
    # 收集系统熵
    print("--- 系统熵收集 ---")
    rng.collect_system_entropy()
    print(f"熵源数量: {len(rng.entropy_sources)}")
    for source in rng.entropy_sources:
        print(f"  {source['name']}: {len(source['data'])} 字节")
    print()
    
    # 生成不同类型的随机数
    print("--- 随机数生成 ---")
    test_length = 1024
    
    # 密码学安全随机数 (自定义)
    print("生成自定义密码学安全随机数...")
    custom_random = rng.generate_secure_random(test_length)
    print(f"长度: {len(custom_random)} 字节")
    print(f"前32字节 (hex): {custom_random[:32].hex()}")
    
    # 密码学安全随机数 (加密库)
    print("\n生成加密库密码学安全随机数...")
    crypto_random = rng.generate_cryptographically_secure_random(test_length)
    print(f"长度: {len(crypto_random)} 字节")
    print(f"前32字节 (hex): {crypto_random[:32].hex()}")
    
    # 伪随机数 (对比)
    print("\n生成伪随机数 (对比)...")
    pseudo_random = rng.generate_pseudorandom(test_length, seed=12345)
    print(f"长度: {len(pseudo_random)} 字节")
    print(f"前32字节 (hex): {pseudo_random[:32].hex()}")
    
    print("\n" + "=" * 50)
    
    # 随机性测试
    print("\n--- 随机性测试 ---")
    
    test_cases = [
        ("自定义安全随机数", custom_random),
        ("加密库安全随机数", crypto_random),
        ("伪随机数", pseudo_random)
    ]
    
    for name, data in test_cases:
        print(f"\n--- {name} 测试 ---")
        results = tester.comprehensive_test(data)
        
        print(f"数据长度: {results['data_length']} 字节")
        print(f"通过测试: {results['passed_tests']}/{results['total_tests']}")
        print(f"总体评估: {'✅ 通过' if results['overall_passed'] else '❌ 失败'}")
        
        # 详细结果
        for test_name, test_result in results['tests'].items():
            if isinstance(test_result, dict):
                if test_name == 'frequency':
                    print(f"  频率测试: {'✅' if test_result['passed'] else '❌'} "
                          f"(卡方: {test_result['chi_square']:.2f})")
                elif test_name == 'runs':
                    print(f"  游程测试: {'✅' if test_result['passed'] else '❌'} "
                          f"(Z分数: {test_result['z_score']:.2f})")
                elif test_name == 'autocorr':
                    print(f"  自相关测试: {'✅' if test_result['passed'] else '❌'} "
                          f"(Z分数: {test_result['z_score']:.2f})")
                elif test_name == 'entropy':
                    print(f"  熵估计: {test_result['entropy']:.2f} bits "
                          f"(效率: {test_result['efficiency']:.2%})")
    
    print("\n" + "=" * 50)
    
    # 性能测试
    print("\n--- 性能测试 ---")
    
    test_sizes = [1024, 10240, 102400]  # 1KB, 10KB, 100KB
    iterations = 100
    
    for size in test_sizes:
        print(f"\n测试大小: {size} 字节")
        
        # 自定义随机数生成器性能
        start_time = time.time()
        for _ in range(iterations):
            rng.generate_secure_random(size)
        custom_time = time.time() - start_time
        
        # 加密库随机数生成器性能
        start_time = time.time()
        for _ in range(iterations):
            rng.generate_cryptographically_secure_random(size)
        crypto_time = time.time() - start_time
        
        # 伪随机数生成器性能
        start_time = time.time()
        for _ in range(iterations):
            rng.generate_pseudorandom(size)
        pseudo_time = time.time() - start_time
        
        print(f"  自定义安全随机数: {custom_time:.4f} 秒 "
              f"({size * iterations / custom_time / 1024:.2f} KB/s)")
        print(f"  加密库安全随机数: {crypto_time:.4f} 秒 "
              f"({size * iterations / crypto_time / 1024:.2f} KB/s)")
        print(f"  伪随机数: {pseudo_time:.4f} 秒 "
              f"({size * iterations / pseudo_time / 1024:.2f} KB/s)")

if __name__ == "__main__":
    demo()
