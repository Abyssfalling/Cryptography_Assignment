#!/usr/bin/env python3
"""
Collision Analysis Module
Statistical analysis and evaluation of hash function collisions
"""

import time
import math
import statistics
from typing import List, Dict, Tuple
from collections import defaultdict, Counter

class CollisionAnalyzer:
    """Collision Analysis Class"""
    
    def __init__(self):
        self.results = defaultdict(list)
    
    def analyze_collisions(self, collision_data: List[Dict]) -> Dict:
        """Analyze collision data and compute statistics"""
        analysis = {
            'total_collisions': len(collision_data),
            'success_rate': 0,
            'average_attempts': 0,
            'average_time': 0,
            'efficiency_stats': {},
            'bit_distribution': {},
            'method_performance': {}
        }
        
        if not collision_data:
            return analysis
        
        # Calculate success rate
        successful_collisions = [c for c in collision_data if c.get('success', False)]
        analysis['success_rate'] = len(successful_collisions) / len(collision_data) * 100
        
        if successful_collisions:
            # Calculate average attempts
            attempts = [c.get('attempts', 0) for c in successful_collisions if isinstance(c.get('attempts'), (int, float))]
            if attempts:
                analysis['average_attempts'] = statistics.mean(attempts)
            
            # Calculate average time
            times = [c.get('time', 0) for c in successful_collisions if isinstance(c.get('time'), (int, float))]
            if times:
                analysis['average_time'] = statistics.mean(times)
            
            # Calculate efficiency statistics
            efficiencies = [c.get('efficiency', 0) for c in successful_collisions if isinstance(c.get('efficiency'), (int, float)) and c.get('efficiency', 0) > 0]
            if efficiencies:
                analysis['efficiency_stats'] = {
                    'mean': statistics.mean(efficiencies),
                    'median': statistics.median(efficiencies),
                    'stdev': statistics.stdev(efficiencies) if len(efficiencies) > 1 else 0,
                    'min': min(efficiencies),
                    'max': max(efficiencies)
                }
        
        # Analyze by bit size
        bit_groups = defaultdict(list)
        for collision in collision_data:
            bit_size = collision.get('bits', 0)
            bit_groups[bit_size].append(collision)
        
        for bit_size, collisions in bit_groups.items():
            successful = [c for c in collisions if c.get('success', False)]
            analysis['bit_distribution'][bit_size] = {
                'total': len(collisions),
                'successful': len(successful),
                'success_rate': len(successful) / len(collisions) * 100 if collisions else 0
            }
        
        # Analyze by method
        method_groups = defaultdict(list)
        for collision in collision_data:
            method = collision.get('method', 'Unknown')
            method_groups[method].append(collision)
        
        for method, collisions in method_groups.items():
            successful = [c for c in collisions if c.get('success', False)]
            if successful:
                avg_attempts = statistics.mean([c.get('attempts', 0) for c in successful if isinstance(c.get('attempts'), (int, float))])
                avg_time = statistics.mean([c.get('time', 0) for c in successful if isinstance(c.get('time'), (int, float))])
                avg_efficiency = statistics.mean([c.get('efficiency', 0) for c in successful if isinstance(c.get('efficiency'), (int, float)) and c.get('efficiency', 0) > 0])
            else:
                avg_attempts = avg_time = avg_efficiency = 0
            
            analysis['method_performance'][method] = {
                'total': len(collisions),
                'successful': len(successful),
                'success_rate': len(successful) / len(collisions) * 100 if collisions else 0,
                'avg_attempts': avg_attempts,
                'avg_time': avg_time,
                'avg_efficiency': avg_efficiency
            }
        
        return analysis
    
    def chi_squared_test(self, observed: List[int], expected: List[int]) -> Tuple[float, float]:
        """Perform chi-squared test for goodness of fit"""
        if len(observed) != len(expected):
            raise ValueError("Observed and expected lists must have the same length")
        
        chi_squared = 0
        for obs, exp in zip(observed, expected):
            if exp > 0:
                chi_squared += (obs - exp) ** 2 / exp
        
        # Degrees of freedom
        df = len(observed) - 1
        
        # Approximate p-value (simplified)
        p_value = 1 - (chi_squared / (df + chi_squared))
        
        return chi_squared, p_value
    
    def avalanche_effect_test(self, hash_func, test_messages: List[bytes], bits: int = 8) -> Dict:
        """Test avalanche effect of hash function"""
        results = {
            'total_tests': len(test_messages),
            'bit_changes': [],
            'average_bit_changes': 0,
            'avalanche_ratio': 0
        }
        
        if not test_messages:
            return results
        
        bit_changes = []
        
        for message in test_messages:
            # Calculate original hash
            original_hash = hash_func.hash(message)
            original_bits = self._bytes_to_bits(original_hash[:bits//8])
            
            # Flip each bit and calculate hash
            for bit_pos in range(len(message) * 8):
                modified_message = self._flip_bit(message, bit_pos)
                modified_hash = hash_func.hash(modified_message)
                modified_bits = self._bytes_to_bits(modified_hash[:bits//8])
                
                # Count bit changes
                changes = sum(1 for a, b in zip(original_bits, modified_bits) if a != b)
                bit_changes.append(changes)
        
        results['bit_changes'] = bit_changes
        results['average_bit_changes'] = statistics.mean(bit_changes) if bit_changes else 0
        
        # Calculate avalanche ratio (should be close to 0.5 for good hash functions)
        total_bits = bits
        expected_changes = total_bits / 2
        results['avalanche_ratio'] = results['average_bit_changes'] / total_bits if total_bits > 0 else 0
        
        return results
    
    def _bytes_to_bits(self, data: bytes) -> List[int]:
        """Convert bytes to list of bits"""
        bits = []
        for byte in data:
            for i in range(8):
                bits.append((byte >> i) & 1)
        return bits
    
    def _flip_bit(self, data: bytes, bit_pos: int) -> bytes:
        """Flip a specific bit in the data"""
        byte_pos = bit_pos // 8
        bit_in_byte = bit_pos % 8
        
        if byte_pos >= len(data):
            return data
        
        modified = bytearray(data)
        modified[byte_pos] ^= (1 << bit_in_byte)
        return bytes(modified)
    
    def generate_report(self, analysis: Dict) -> str:
        """Generate a comprehensive analysis report"""
        report = []
        report.append("=" * 80)
        report.append("COLLISION ANALYSIS REPORT")
        report.append("=" * 80)
        
        # Overall statistics
        report.append(f"\nOverall Statistics:")
        report.append(f"  Total collisions tested: {analysis['total_collisions']}")
        report.append(f"  Success rate: {analysis['success_rate']:.2f}%")
        report.append(f"  Average attempts: {analysis['average_attempts']:.2f}")
        report.append(f"  Average time: {analysis['average_time']:.3f}s")
        
        # Efficiency statistics
        if analysis['efficiency_stats']:
            eff = analysis['efficiency_stats']
            report.append(f"\nEfficiency Statistics:")
            report.append(f"  Mean: {eff['mean']:.2f} ops/s")
            report.append(f"  Median: {eff['median']:.2f} ops/s")
            report.append(f"  Standard deviation: {eff['stdev']:.2f}")
            report.append(f"  Range: {eff['min']:.2f} - {eff['max']:.2f} ops/s")
        
        # Bit size distribution
        if analysis['bit_distribution']:
            report.append(f"\nBit Size Distribution:")
            for bit_size in sorted(analysis['bit_distribution'].keys()):
                stats = analysis['bit_distribution'][bit_size]
                report.append(f"  {bit_size}-bit: {stats['successful']}/{stats['total']} ({stats['success_rate']:.1f}%)")
        
        # Method performance
        if analysis['method_performance']:
            report.append(f"\nMethod Performance:")
            for method in sorted(analysis['method_performance'].keys()):
                stats = analysis['method_performance'][method]
                report.append(f"  {method}:")
                report.append(f"    Success rate: {stats['success_rate']:.1f}%")
                report.append(f"    Avg attempts: {stats['avg_attempts']:.2f}")
                report.append(f"    Avg time: {stats['avg_time']:.3f}s")
                report.append(f"    Avg efficiency: {stats['avg_efficiency']:.2f} ops/s")
        
        report.append("\n" + "=" * 80)
        return "\n".join(report)

def test_collision_analyzer():
    """Test collision analyzer"""
    print("Testing Collision Analyzer")
    print("=" * 50)
    
    analyzer = CollisionAnalyzer()
    
    # Sample collision data
    sample_data = [
        {'bits': 8, 'method': 'Birthday Attack', 'success': True, 'attempts': 256, 'time': 0.001, 'efficiency': 256000},
        {'bits': 8, 'method': 'Pollard Method', 'success': True, 'attempts': 128, 'time': 0.0005, 'efficiency': 256000},
        {'bits': 12, 'method': 'Birthday Attack', 'success': True, 'attempts': 4096, 'time': 0.01, 'efficiency': 409600},
        {'bits': 12, 'method': 'Pollard Method', 'success': False, 'attempts': 0, 'time': 0, 'efficiency': 0},
        {'bits': 16, 'method': 'Birthday Attack', 'success': True, 'attempts': 65536, 'time': 0.1, 'efficiency': 655360},
        {'bits': 16, 'method': 'Pollard Method', 'success': False, 'attempts': 0, 'time': 0, 'efficiency': 0}
    ]
    
    # Analyze data
    analysis = analyzer.analyze_collisions(sample_data)
    
    # Generate report
    report = analyzer.generate_report(analysis)
    print(report)

if __name__ == "__main__":
    test_collision_analyzer()

