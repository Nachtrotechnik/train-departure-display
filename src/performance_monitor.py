# Train Departure Display System - Performance Monitoring Module

"""
Performance Monitoring Module for Train Departure Display System

This module provides comprehensive performance monitoring, profiling, and
testing capabilities for the train departure display system. It's designed
to help optimize performance, especially for Raspberry Pi deployment.

Key Features:
- Memory usage monitoring
- API response time tracking
- CPU utilization monitoring
- Performance profiling
- Automated performance testing

Performance Characteristics:
- Memory monitoring: O(1) - constant time checks
- Profiling: O(n) where n = function call count
- Testing: O(k) where k = number of test iterations

Dependencies:
- psutil: System and process monitoring
- time: Timing measurements
- memory_profiler: Memory usage profiling
- cProfile: Performance profiling

Author: Train Departure Display Team
Version: 1.0.0
Last Updated: 2024
"""

import time
import psutil
import logging
from functools import wraps
from typing import Dict, List, Optional, Callable, Any
import gc

# Configure logging for performance monitoring
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class PerformanceMonitor:
    """Comprehensive performance monitoring for the train departure system."""
    
    def __init__(self):
        self.metrics = {
            'api_calls': [],
            'memory_usage': [],
            'cpu_usage': [],
            'function_times': {},
            'error_counts': {}
        }
        self.start_time = time.time()
    
    def log_api_call(self, endpoint: str, response_time: float, success: bool):
        """Log API call performance metrics."""
        self.metrics['api_calls'].append({
            'endpoint': endpoint,
            'response_time': response_time,
            'success': success,
            'timestamp': time.time()
        })
        
        if success:
            logger.info(f"API call to {endpoint} took {response_time:.2f}s")
        else:
            logger.warning(f"API call to {endpoint} failed after {response_time:.2f}s")
    
    def log_memory_usage(self):
        """Log current memory usage."""
        process = psutil.Process()
        memory_info = process.memory_info()
        memory_percent = psutil.virtual_memory().percent
        
        self.metrics['memory_usage'].append({
            'rss': memory_info.rss,  # Resident Set Size
            'vms': memory_info.vms,  # Virtual Memory Size
            'percent': memory_percent,
            'timestamp': time.time()
        })
        
        logger.info(f"Memory usage: {memory_percent:.1f}% ({memory_info.rss / 1024 / 1024:.1f}MB)")
        
        # Trigger garbage collection if memory usage is high
        if memory_percent > 80:
            logger.warning("High memory usage detected, triggering garbage collection")
            gc.collect()
    
    def log_cpu_usage(self):
        """Log current CPU usage."""
        cpu_percent = psutil.cpu_percent(interval=1)
        self.metrics['cpu_usage'].append({
            'percent': cpu_percent,
            'timestamp': time.time()
        })
        
        logger.info(f"CPU usage: {cpu_percent:.1f}%")
    
    def profile_function(self, func_name: str):
        """Decorator to profile function execution time."""
        def decorator(func: Callable) -> Callable:
            @wraps(func)
            def wrapper(*args, **kwargs) -> Any:
                start_time = time.time()
                try:
                    result = func(*args, **kwargs)
                    execution_time = time.time() - start_time
                    
                    if func_name not in self.metrics['function_times']:
                        self.metrics['function_times'][func_name] = []
                    
                    self.metrics['function_times'][func_name].append(execution_time)
                    logger.info(f"{func_name} executed in {execution_time:.3f}s")
                    
                    return result
                except Exception as e:
                    execution_time = time.time() - start_time
                    logger.error(f"{func_name} failed after {execution_time:.3f}s: {e}")
                    raise
            return wrapper
        return decorator
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Generate a comprehensive performance summary."""
        uptime = time.time() - self.start_time
        
        # Calculate API call statistics
        api_calls = self.metrics['api_calls']
        successful_calls = [call for call in api_calls if call['success']]
        avg_response_time = sum(call['response_time'] for call in successful_calls) / len(successful_calls) if successful_calls else 0
        
        # Calculate memory statistics
        memory_usage = self.metrics['memory_usage']
        avg_memory = sum(usage['percent'] for usage in memory_usage) / len(memory_usage) if memory_usage else 0
        max_memory = max(usage['percent'] for usage in memory_usage) if memory_usage else 0
        
        # Calculate CPU statistics
        cpu_usage = self.metrics['cpu_usage']
        avg_cpu = sum(usage['percent'] for usage in cpu_usage) / len(cpu_usage) if cpu_usage else 0
        max_cpu = max(usage['percent'] for usage in cpu_usage) if cpu_usage else 0
        
        # Calculate function execution times
        function_stats = {}
        for func_name, times in self.metrics['function_times'].items():
            if times:
                function_stats[func_name] = {
                    'avg_time': sum(times) / len(times),
                    'min_time': min(times),
                    'max_time': max(times),
                    'call_count': len(times)
                }
        
        return {
            'uptime_seconds': uptime,
            'uptime_hours': uptime / 3600,
            'api_calls': {
                'total': len(api_calls),
                'successful': len(successful_calls),
                'failed': len(api_calls) - len(successful_calls),
                'success_rate': len(successful_calls) / len(api_calls) if api_calls else 0,
                'avg_response_time': avg_response_time
            },
            'memory': {
                'avg_usage_percent': avg_memory,
                'max_usage_percent': max_memory,
                'current_usage_percent': psutil.virtual_memory().percent
            },
            'cpu': {
                'avg_usage_percent': avg_cpu,
                'max_usage_percent': max_cpu,
                'current_usage_percent': psutil.cpu_percent()
            },
            'functions': function_stats
        }
    
    def print_performance_report(self):
        """Print a formatted performance report."""
        summary = self.get_performance_summary()
        
        print("\n" + "="*60)
        print("🚂 TRAIN DEPARTURE DISPLAY - PERFORMANCE REPORT")
        print("="*60)
        
        print(f"⏱️  Uptime: {summary['uptime_hours']:.1f} hours")
        
        print(f"\n🌐 API Performance:")
        print(f"   Total calls: {summary['api_calls']['total']}")
        print(f"   Success rate: {summary['api_calls']['success_rate']:.1%}")
        print(f"   Avg response time: {summary['api_calls']['avg_response_time']:.2f}s")
        
        print(f"\n💾 Memory Usage:")
        print(f"   Average: {summary['memory']['avg_usage_percent']:.1f}%")
        print(f"   Maximum: {summary['memory']['max_usage_percent']:.1f}%")
        print(f"   Current: {summary['memory']['current_usage_percent']:.1f}%")
        
        print(f"\n🖥️  CPU Usage:")
        print(f"   Average: {summary['cpu']['avg_usage_percent']:.1f}%")
        print(f"   Maximum: {summary['cpu']['max_usage_percent']:.1f}%")
        print(f"   Current: {summary['cpu']['current_usage_percent']:.1f}%")
        
        if summary['functions']:
            print(f"\n⚡ Function Performance:")
            for func_name, stats in summary['functions'].items():
                print(f"   {func_name}:")
                print(f"     Calls: {stats['call_count']}")
                print(f"     Avg time: {stats['avg_time']:.3f}s")
                print(f"     Min time: {stats['min_time']:.3f}s")
                print(f"     Max time: {stats['max_time']:.3f}s")
        
        print("="*60)


class PerformanceTester:
    """Automated performance testing for the train departure system."""
    
    def __init__(self, monitor: PerformanceMonitor):
        self.monitor = monitor
        self.test_results = []
    
    def test_api_performance(self, api_function: Callable, iterations: int = 10) -> Dict[str, Any]:
        """Test API function performance over multiple iterations."""
        logger.info(f"Testing {api_function.__name__} performance over {iterations} iterations")
        
        times = []
        successes = 0
        
        for i in range(iterations):
            start_time = time.time()
            try:
                result = api_function()
                execution_time = time.time() - start_time
                times.append(execution_time)
                successes += 1
                
                # Log to monitor
                self.monitor.log_api_call(
                    api_function.__name__, 
                    execution_time, 
                    True
                )
                
            except Exception as e:
                execution_time = time.time() - start_time
                logger.error(f"Iteration {i+1} failed: {e}")
                
                # Log to monitor
                self.monitor.log_api_call(
                    api_function.__name__, 
                    execution_time, 
                    False
                )
        
        test_result = {
            'function': api_function.__name__,
            'iterations': iterations,
            'successes': successes,
            'failures': iterations - successes,
            'success_rate': successes / iterations,
            'avg_time': sum(times) / len(times) if times else 0,
            'min_time': min(times) if times else 0,
            'max_time': max(times) if times else 0,
            'times': times
        }
        
        self.test_results.append(test_result)
        return test_result
    
    def test_memory_stability(self, test_function: Callable, iterations: int = 50) -> Dict[str, Any]:
        """Test memory usage stability over multiple iterations."""
        logger.info(f"Testing memory stability over {iterations} iterations")
        
        initial_memory = psutil.virtual_memory().percent
        memory_samples = []
        
        for i in range(iterations):
            # Run the test function
            try:
                test_function()
            except Exception as e:
                logger.error(f"Memory test iteration {i+1} failed: {e}")
            
            # Sample memory usage
            current_memory = psutil.virtual_memory().percent
            memory_samples.append(current_memory)
            
            # Log memory usage
            self.monitor.log_memory_usage()
            
            # Small delay to allow memory to stabilize
            time.sleep(0.1)
        
        final_memory = psutil.virtual_memory().percent
        
        test_result = {
            'test_function': test_function.__name__,
            'iterations': iterations,
            'initial_memory': initial_memory,
            'final_memory': final_memory,
            'memory_increase': final_memory - initial_memory,
            'avg_memory': sum(memory_samples) / len(memory_samples),
            'max_memory': max(memory_samples),
            'min_memory': min(memory_samples),
            'memory_samples': memory_samples
        }
        
        self.test_results.append(test_result)
        return test_result
    
    def print_test_summary(self):
        """Print a summary of all performance tests."""
        print("\n" + "="*60)
        print("🧪 PERFORMANCE TEST SUMMARY")
        print("="*60)
        
        for result in self.test_results:
            if 'function' in result:  # API test
                print(f"\n🌐 {result['function']} Test:")
                print(f"   Iterations: {result['iterations']}")
                print(f"   Success rate: {result['success_rate']:.1%}")
                print(f"   Avg time: {result['avg_time']:.3f}s")
                print(f"   Time range: {result['min_time']:.3f}s - {result['max_time']:.3f}s")
            
            elif 'test_function' in result:  # Memory test
                print(f"\n💾 Memory Stability Test ({result['test_function']}):")
                print(f"   Iterations: {result['iterations']}")
                print(f"   Memory increase: {result['memory_increase']:.1f}%")
                print(f"   Avg memory: {result['avg_memory']:.1f}%")
                print(f"   Memory range: {result['min_memory']:.1f}% - {result['max_memory']:.1f}%")


# Global performance monitor instance
performance_monitor = PerformanceMonitor()

# Convenience decorator for function profiling
def profile_function(func_name: str):
    """Decorator to profile function execution time."""
    return performance_monitor.profile_function(func_name)


# Convenience functions for monitoring
def log_memory_usage():
    """Log current memory usage."""
    performance_monitor.log_memory_usage()


def log_cpu_usage():
    """Log current CPU usage."""
    performance_monitor.log_cpu_usage()


def print_performance_report():
    """Print current performance report."""
    performance_monitor.print_performance_report()


def get_performance_summary():
    """Get current performance summary."""
    return performance_monitor.get_performance_summary()


# Example usage and testing functions
def run_performance_tests():
    """Run comprehensive performance tests."""
    tester = PerformanceTester(performance_monitor)
    
    # Import here to avoid circular imports
    from src.api_client import fetch_train_data
    from src.data_processor import create_departures_dataframe, filter_target_lines
    
    print("🚀 Starting performance tests...")
    
    # Test API performance
    api_result = tester.test_api_performance(fetch_train_data, iterations=5)
    
    # Test memory stability
    def test_workflow():
        data = fetch_train_data()
        if data and 'departures' in data:
            df = create_departures_dataframe(data['departures'])
            filtered_df = filter_target_lines(df)
            return filtered_df
        return None
    
    memory_result = tester.test_memory_stability(test_workflow, iterations=20)
    
    # Print results
    tester.print_test_summary()
    performance_monitor.print_performance_report()
    
    return {
        'api_test': api_result,
        'memory_test': memory_result
    }


if __name__ == "__main__":
    # Run performance tests when module is executed directly
    run_performance_tests()
