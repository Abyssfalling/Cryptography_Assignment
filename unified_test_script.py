#!/usr/bin/env python3
"""
Unified Test Script
Comprehensive testing and analysis of all attack methods
"""

import sys
import os
import time
import statistics
from collections import defaultdict

# Add project path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from implementations.hash_functions import get_hash_function, get_reduced_hash
from attacks.optimized_birthday_attack import OptimizedBirthdayAttack
from attacks.simple_pollard import SimplePollardRho
from attacks.differential_attack import DifferentialAttack, LinearAttack
from attacks.simple_length_extension import SimpleLengthExtensionAttack
from analysis.collision_analysis import CollisionAnalyzer

class UnifiedTester:
    """Unified Tester Class"""
    
    def __init__(self):
        self.results = defaultdict(list)
        self.md5 = get_hash_function("MD5")
        
    def run_single_test(self, attack_class, method_name, bits, max_attempts=10000):
        """Run single test"""
        try:
            start_time = time.time()
            
            if attack_class == OptimizedBirthdayAttack:
                attack = attack_class(self.md5, max_attempts)
                result = attack.find_collision_enhanced(bits)
                if result and len(result) >= 4:
                    success, attempts, collision, _ = result
                    operations = attempts if isinstance(attempts, (int, float)) else 0
                else:
                    success, attempts, collision = False, 0, None
                    operations = 0
                
            elif attack_class == SimplePollardRho:
                attack = attack_class(self.md5, max_attempts)
                if method_name == "pollard":
                    result = attack.find_collision_pollard(bits)
                elif method_name == "floyd":
                    result = attack.find_collision_floyd(bits)
                elif method_name == "hash_table":
                    result = attack.find_collision_hash_table(bits)
                else:
                    result = attack.find_collision_hash_table(bits)
                
                if result and len(result) >= 4:
                    success, iterations, collision, elapsed = result
                    operations = iterations if isinstance(iterations, (int, float)) else 0
                else:
                    success, iterations, collision = False, 0, None
                    operations = 0
                    
            elif attack_class == DifferentialAttack:
                attack = attack_class(self.md5, max_attempts)
                result = attack.find_differential_collision(bits)
                if result and len(result) >= 4:
                    success, attempts, collision, elapsed = result
                    operations = attempts if isinstance(attempts, (int, float)) else 0
                else:
                    success, attempts, collision = False, 0, None
                    operations = 0
                    
            elif attack_class == LinearAttack:
                attack = attack_class(self.md5, max_attempts)
                result = attack.find_linear_collision(bits)
                if result and len(result) >= 4:
                    success, attempts, collision, elapsed = result
                    operations = attempts if isinstance(attempts, (int, float)) else 0
                else:
                    success, attempts, collision = False, 0, None
                    operations = 0
            else:
                return None
            
            elapsed = time.time() - start_time
            efficiency = float(operations) / elapsed if elapsed > 0 and isinstance(operations, (int, float)) else 0
            
            return {
                'success': success,
                'operations': operations,
                'time': elapsed,
                'efficiency': efficiency,
                'error': None
            }
            
        except Exception as e:
            return {
                'success': False,
                'operations': 0,
                'time': 0,
                'efficiency': 0,
                'error': str(e)
            }
    
    def run_comprehensive_tests(self, test_rounds=3):
        """Run comprehensive tests"""
        print("Starting comprehensive tests...")
        
        test_configs = [
            (OptimizedBirthdayAttack, "enhanced", "Optimized Birthday Attack"),
            (SimplePollardRho, "hash_table", "Simplified Pollard"),
            (DifferentialAttack, "differential", "Differential Attack"),
            (LinearAttack, "linear", "Linear Attack")
        ]
        
        test_bits = [8, 12, 16, 20, 24]
        
        for bits in test_bits:
            print(f"\nTesting {bits}-bit hash...")
            
            for attack_class, method, name in test_configs:
                print(f"  Testing {name}...")
                
                for round_num in range(test_rounds):
                    result = self.run_single_test(attack_class, method, bits)
                    if result:
                        self.results[f"{name}_{bits}"].append(result)
    
    def analyze_results(self):
        """Analyze test results"""
        print("\nAnalyzing test results...")
        
        analysis = {}
        
        for test_name, test_results in self.results.items():
            if not test_results:
                continue
                
            # Calculate success rate
            success_count = sum(1 for result in test_results if result['success'])
            success_rate = success_count / len(test_results) * 100
            
            # Calculate average operations
            successful_tests = [r for r in test_results if r['success']]
            if successful_tests:
                # Ensure operations is numeric type
                operations_list = [float(r['operations']) for r in successful_tests if isinstance(r['operations'], (int, float))]
                time_list = [float(r['time']) for r in successful_tests if isinstance(r['time'], (int, float))]
                efficiency_list = [float(r['efficiency']) for r in successful_tests if isinstance(r['efficiency'], (int, float)) and r['efficiency'] > 0]
                
                avg_operations = statistics.mean(operations_list) if operations_list else 0
                avg_time = statistics.mean(time_list) if time_list else 0
                avg_efficiency = statistics.mean(efficiency_list) if efficiency_list else 0
            else:
                avg_operations = 0
                avg_time = 0
                avg_efficiency = 0
            
            analysis[test_name] = {
                'success_rate': success_rate,
                'avg_operations': avg_operations,
                'avg_time': avg_time,
                'avg_efficiency': avg_efficiency,
                'total_tests': len(test_results)
            }
        
        return analysis
    
    def print_results_table(self, analysis):
        """Print results table"""
        print("\n" + "="*100)
        print("Unified Test Results Analysis")
        print("="*100)
        
        # Group by attack method
        attack_groups = defaultdict(dict)
        for test_name, data in analysis.items():
            parts = test_name.split('_')
            if len(parts) >= 2:
                attack_name = parts[0]
                bits = int(parts[1])
                attack_groups[attack_name][bits] = data
        
        # Print success rate table
        print("\n📊 Attack Success Rate Analysis (%)")
        print("-" * 80)
        print(f"{'Attack Method':<15} {'8-bit':<8} {'12-bit':<8} {'16-bit':<8} {'20-bit':<8} {'24-bit':<8}")
        print("-" * 80)
        
        for attack_name in sorted(attack_groups.keys()):
            row = f"{attack_name:<15}"
            for bits in [8, 12, 16, 20, 24]:
                if bits in attack_groups[attack_name]:
                    success_rate = attack_groups[attack_name][bits]['success_rate']
                    row += f"{success_rate:>6.1f}% "
                else:
                    row += f"{'N/A':>6} "
            print(row)
        
        # Print operations count table
        print("\n📈 Average Operations Analysis")
        print("-" * 80)
        print(f"{'Attack Method':<15} {'8-bit':<10} {'12-bit':<10} {'16-bit':<10} {'20-bit':<10} {'24-bit':<10}")
        print("-" * 80)
        
        for attack_name in sorted(attack_groups.keys()):
            row = f"{attack_name:<15}"
            for bits in [8, 12, 16, 20, 24]:
                if bits in attack_groups[attack_name]:
                    avg_ops = attack_groups[attack_name][bits]['avg_operations']
                    if avg_ops > 0:
                        row += f"{avg_ops:>8.0f} "
                    else:
                        row += f"{'N/A':>8} "
                else:
                    row += f"{'N/A':>8} "
            print(row)
        
        # Print efficiency table
        print("\n🚀 Average Efficiency Analysis (ops/s)")
        print("-" * 80)
        print(f"{'Attack Method':<15} {'8-bit':<12} {'12-bit':<12} {'16-bit':<12} {'20-bit':<12} {'24-bit':<12}")
        print("-" * 80)
        
        for attack_name in sorted(attack_groups.keys()):
            row = f"{attack_name:<15}"
            for bits in [8, 12, 16, 20, 24]:
                if bits in attack_groups[attack_name]:
                    avg_eff = attack_groups[attack_name][bits]['avg_efficiency']
                    if avg_eff > 0:
                        if avg_eff > 1000:
                            row += f"{avg_eff:>10.0f} "
                        else:
                            row += f"{avg_eff:>10.1f} "
                    else:
                        row += f"{'N/A':>10} "
                else:
                    row += f"{'N/A':>10} "
            print(row)
    
    def identify_optimization_targets(self, analysis):
        """Identify optimization targets"""
        print("\n🔍 Optimization Target Identification")
        print("-" * 80)
        
        optimization_targets = []
        
        for test_name, data in analysis.items():
            if data['success_rate'] < 50:  # Success rate below 50%
                optimization_targets.append({
                    'test': test_name,
                    'issue': 'Low success rate',
                    'current_rate': data['success_rate'],
                    'priority': 'High'
                })
            elif data['avg_efficiency'] < 1000:  # Efficiency below 1000
                optimization_targets.append({
                    'test': test_name,
                    'issue': 'Low efficiency',
                    'current_efficiency': data['avg_efficiency'],
                    'priority': 'Medium'
                })
        
        if optimization_targets:
            print(f"{'Test':<25} {'Issue':<15} {'Current Value':<12} {'Priority':<8}")
            print("-" * 80)
            for target in optimization_targets:
                if 'current_rate' in target:
                    print(f"{target['test']:<25} {target['issue']:<15} {target['current_rate']:>8.1f}% {target['priority']:<8}")
                else:
                    print(f"{target['test']:<25} {target['issue']:<15} {target['current_efficiency']:>8.1f} {target['priority']:<8}")
        else:
            print("All tests performing well, no optimization needed!")
        
        return optimization_targets

def main():
    """Main function"""
    print("Unified Test Script Starting")
    print("="*50)
    
    tester = UnifiedTester()
    
    # Run tests
    tester.run_comprehensive_tests(test_rounds=2)  # Reduce test rounds for speed
    
    # Analyze results
    analysis = tester.analyze_results()
    
    # Print results
    tester.print_results_table(analysis)
    
    # Identify optimization targets
    optimization_targets = tester.identify_optimization_targets(analysis)
    
    print("\n" + "="*100)
    print("Testing completed!")
    print("="*100)
    
    return analysis, optimization_targets

if __name__ == "__main__":
    analysis, targets = main()

