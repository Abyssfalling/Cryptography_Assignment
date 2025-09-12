#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TLS安全分析工具
检测TLS/SSL配置中的安全漏洞
"""

import socket
import ssl
import time
import re
from datetime import datetime, timedelta
import requests
from urllib.parse import urlparse

class TLSAnalyzer:
    """TLS安全分析器"""
    
    def __init__(self):
        """初始化TLS分析器"""
        self.weak_ciphers = {
            'DES-CBC3-SHA': 'DES加密，已过时',
            'RC4-MD5': 'RC4流密码，存在漏洞',
            'RC4-SHA': 'RC4流密码，存在漏洞',
            'NULL-SHA': '无加密',
            'NULL-MD5': '无加密',
            'EXPORT': '导出级加密，强度不足',
            'DES-CBC-SHA': 'DES加密，已过时',
            'RC2-CBC-MD5': 'RC2加密，已过时',
            'RC4-40': 'RC4 40位，强度不足',
            'DES40-CBC-SHA': 'DES 40位，强度不足'
        }
        
        self.weak_protocols = {
            'SSLv2': 'SSL 2.0，存在严重安全漏洞',
            'SSLv3': 'SSL 3.0，存在POODLE攻击漏洞',
            'TLSv1': 'TLS 1.0，已过时，存在安全风险',
            'TLSv1.1': 'TLS 1.1，已过时，存在安全风险'
        }
        
        self.secure_protocols = ['TLSv1.2', 'TLSv1.3']
    
    def analyze_host(self, hostname, port=443, timeout=10):
        """
        分析主机的TLS配置
        
        Args:
            hostname: 主机名或IP地址
            port: 端口号 (默认443)
            timeout: 连接超时时间
        
        Returns:
            dict: 分析结果
        """
        print(f"正在分析 {hostname}:{port}...")
        
        results = {
            'hostname': hostname,
            'port': port,
            'timestamp': datetime.now().isoformat(),
            'connection_successful': False,
            'protocols': {},
            'ciphers': [],
            'certificate': {},
            'vulnerabilities': [],
            'recommendations': []
        }
        
        try:
            # 测试不同TLS版本
            for protocol in ['SSLv2', 'SSLv3', 'TLSv1', 'TLSv1.1', 'TLSv1.2', 'TLSv1.3']:
                try:
                    context = ssl.create_default_context()
                    
                    if protocol == 'SSLv2':
                        context = ssl.SSLContext(ssl.PROTOCOL_SSLv23)
                        context.options |= ssl.OP_NO_SSLv3 | ssl.OP_NO_TLSv1 | ssl.OP_NO_TLSv1_1 | ssl.OP_NO_TLSv1_2
                    elif protocol == 'SSLv3':
                        context = ssl.SSLContext(ssl.PROTOCOL_SSLv23)
                        context.options |= ssl.OP_NO_SSLv2 | ssl.OP_NO_TLSv1 | ssl.OP_NO_TLSv1_1 | ssl.OP_NO_TLSv1_2
                    elif protocol == 'TLSv1':
                        context = ssl.SSLContext(ssl.PROTOCOL_TLSv1)
                    elif protocol == 'TLSv1.1':
                        context = ssl.SSLContext(ssl.PROTOCOL_TLSv1_1)
                    elif protocol == 'TLSv1.2':
                        context = ssl.SSLContext(ssl.PROTOCOL_TLSv1_2)
                    elif protocol == 'TLSv1.3':
                        context = ssl.SSLContext(ssl.PROTOCOL_TLS)
                        context.minimum_version = ssl.TLSVersion.TLSv1_3
                        context.maximum_version = ssl.TLSVersion.TLSv1_3
                    
                    context.check_hostname = False
                    context.verify_mode = ssl.CERT_NONE
                    
                    with socket.create_connection((hostname, port), timeout=timeout) as sock:
                        with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                            results['protocols'][protocol] = {
                                'supported': True,
                                'version': ssock.version(),
                                'cipher': ssock.cipher()
                            }
                            results['connection_successful'] = True
                            
                except Exception as e:
                    results['protocols'][protocol] = {
                        'supported': False,
                        'error': str(e)
                    }
            
            # 获取证书信息
            if results['connection_successful']:
                try:
                    context = ssl.create_default_context()
                    context.check_hostname = False
                    context.verify_mode = ssl.CERT_NONE
                    
                    with socket.create_connection((hostname, port), timeout=timeout) as sock:
                        with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                            cert = ssock.getpeercert()
                            results['certificate'] = self._analyze_certificate(cert)
                            
                except Exception as e:
                    results['certificate']['error'] = str(e)
            
            # 分析漏洞
            results['vulnerabilities'] = self._analyze_vulnerabilities(results)
            results['recommendations'] = self._generate_recommendations(results)
            
        except Exception as e:
            results['error'] = str(e)
        
        return results
    
    def _analyze_certificate(self, cert):
        """
        分析SSL证书
        
        Args:
            cert: SSL证书对象
        
        Returns:
            dict: 证书分析结果
        """
        if not cert:
            return {'error': 'No certificate found'}
        
        analysis = {
            'subject': cert.get('subject', {}),
            'issuer': cert.get('issuer', {}),
            'version': cert.get('version'),
            'serial_number': cert.get('serialNumber'),
            'not_before': cert.get('notBefore'),
            'not_after': cert.get('notAfter'),
            'signature_algorithm': cert.get('signatureAlgorithm'),
            'key_size': None,
            'is_valid': True,
            'issues': []
        }
        
        # 检查证书有效期
        try:
            not_after = datetime.strptime(cert['notAfter'], '%b %d %H:%M:%S %Y %Z')
            not_before = datetime.strptime(cert['notBefore'], '%b %d %H:%M:%S %Y %Z')
            
            now = datetime.now()
            if now > not_after:
                analysis['is_valid'] = False
                analysis['issues'].append('证书已过期')
            elif now < not_before:
                analysis['is_valid'] = False
                analysis['issues'].append('证书尚未生效')
            elif (not_after - now).days < 30:
                analysis['issues'].append('证书将在30天内过期')
            
            analysis['days_until_expiry'] = (not_after - now).days
            
        except Exception as e:
            analysis['issues'].append(f'证书日期解析错误: {str(e)}')
        
        # 检查签名算法
        sig_alg = cert.get('signatureAlgorithm', '')
        if 'md5' in sig_alg.lower():
            analysis['issues'].append('使用MD5签名算法，存在安全风险')
        elif 'sha1' in sig_alg.lower():
            analysis['issues'].append('使用SHA1签名算法，已过时')
        
        return analysis
    
    def _analyze_vulnerabilities(self, results):
        """
        分析安全漏洞
        
        Args:
            results: 分析结果
        
        Returns:
            list: 漏洞列表
        """
        vulnerabilities = []
        
        # 检查支持的协议
        for protocol, info in results['protocols'].items():
            if info.get('supported', False):
                if protocol in self.weak_protocols:
                    vulnerabilities.append({
                        'type': 'weak_protocol',
                        'severity': 'high',
                        'protocol': protocol,
                        'description': self.weak_protocols[protocol]
                    })
        
        # 检查密码套件
        for protocol, info in results['protocols'].items():
            if info.get('supported', False) and info.get('cipher'):
                cipher_name = info['cipher'][0]
                if cipher_name in self.weak_ciphers:
                    vulnerabilities.append({
                        'type': 'weak_cipher',
                        'severity': 'medium',
                        'cipher': cipher_name,
                        'protocol': protocol,
                        'description': self.weak_ciphers[cipher_name]
                    })
        
        # 检查证书问题
        cert = results.get('certificate', {})
        if cert.get('issues'):
            for issue in cert['issues']:
                vulnerabilities.append({
                    'type': 'certificate_issue',
                    'severity': 'medium',
                    'description': issue
                })
        
        # 检查是否支持现代TLS版本
        modern_supported = any(
            results['protocols'].get(proto, {}).get('supported', False)
            for proto in self.secure_protocols
        )
        
        if not modern_supported:
            vulnerabilities.append({
                'type': 'no_modern_tls',
                'severity': 'high',
                'description': '不支持现代TLS版本 (TLS 1.2/1.3)'
            })
        
        return vulnerabilities
    
    def _generate_recommendations(self, results):
        """
        生成安全建议
        
        Args:
            results: 分析结果
        
        Returns:
            list: 建议列表
        """
        recommendations = []
        
        # 协议建议
        weak_protocols_supported = [
            proto for proto, info in results['protocols'].items()
            if info.get('supported', False) and proto in self.weak_protocols
        ]
        
        if weak_protocols_supported:
            recommendations.append({
                'category': 'protocols',
                'priority': 'high',
                'description': f'禁用弱协议: {", ".join(weak_protocols_supported)}'
            })
        
        # 现代协议建议
        if not any(results['protocols'].get(proto, {}).get('supported', False) 
                  for proto in self.secure_protocols):
            recommendations.append({
                'category': 'protocols',
                'priority': 'high',
                'description': '启用TLS 1.2和TLS 1.3支持'
            })
        
        # 证书建议
        cert = results.get('certificate', {})
        if cert.get('issues'):
            recommendations.append({
                'category': 'certificate',
                'priority': 'medium',
                'description': '修复证书问题: ' + '; '.join(cert['issues'])
            })
        
        # 一般建议
        recommendations.extend([
            {
                'category': 'general',
                'priority': 'medium',
                'description': '定期更新TLS配置和证书'
            },
            {
                'category': 'general',
                'priority': 'low',
                'description': '考虑使用HSTS (HTTP Strict Transport Security)'
            }
        ])
        
        return recommendations
    
    def scan_multiple_hosts(self, hostnames, port=443):
        """
        扫描多个主机
        
        Args:
            hostnames: 主机名列表
            port: 端口号
        
        Returns:
            list: 所有主机的分析结果
        """
        results = []
        
        for hostname in hostnames:
            try:
                result = self.analyze_host(hostname, port)
                results.append(result)
            except Exception as e:
                results.append({
                    'hostname': hostname,
                    'port': port,
                    'error': str(e),
                    'timestamp': datetime.now().isoformat()
                })
        
        return results
    
    def generate_report(self, results):
        """
        生成安全报告
        
        Args:
            results: 分析结果 (单个结果或结果列表)
        
        Returns:
            str: 格式化的报告
        """
        if isinstance(results, dict):
            results = [results]
        
        report = []
        report.append("=" * 60)
        report.append("TLS 安全分析报告")
        report.append("=" * 60)
        report.append(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append(f"扫描主机数: {len(results)}")
        report.append("")
        
        for i, result in enumerate(results, 1):
            report.append(f"--- 主机 {i}: {result.get('hostname', 'Unknown')} ---")
            
            if result.get('error'):
                report.append(f"❌ 连接失败: {result['error']}")
                continue
            
            if not result.get('connection_successful'):
                report.append("❌ 无法建立TLS连接")
                continue
            
            # 协议支持情况
            report.append("支持的协议:")
            for protocol, info in result.get('protocols', {}).items():
                if info.get('supported'):
                    status = "✅" if protocol in self.secure_protocols else "⚠️"
                    report.append(f"  {status} {protocol}")
                else:
                    report.append(f"  ❌ {protocol}")
            
            # 漏洞信息
            vulnerabilities = result.get('vulnerabilities', [])
            if vulnerabilities:
                report.append(f"\n发现 {len(vulnerabilities)} 个安全问题:")
                for vuln in vulnerabilities:
                    severity_icon = {"high": "🔴", "medium": "🟡", "low": "🟢"}.get(vuln['severity'], "⚪")
                    report.append(f"  {severity_icon} {vuln['description']}")
            else:
                report.append("\n✅ 未发现安全问题")
            
            # 建议
            recommendations = result.get('recommendations', [])
            if recommendations:
                report.append(f"\n安全建议:")
                for rec in recommendations:
                    priority_icon = {"high": "🔴", "medium": "🟡", "low": "🟢"}.get(rec['priority'], "⚪")
                    report.append(f"  {priority_icon} {rec['description']}")
            
            report.append("")
        
        return "\n".join(report)

def demo():
    """TLS分析器演示"""
    print("🔐 TLS 安全分析工具演示")
    print("=" * 40)
    
    analyzer = TLSAnalyzer()
    
    # 测试主机列表
    test_hosts = [
        'www.google.com',
        'www.github.com',
        'www.example.com'
    ]
    
    print("正在扫描测试主机...")
    results = analyzer.scan_multiple_hosts(test_hosts)
    
    # 生成报告
    report = analyzer.generate_report(results)
    print(report)
    
    # 保存报告到文件
    with open('tls_security_report.txt', 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"\n报告已保存到: tls_security_report.txt")

if __name__ == "__main__":
    demo()
