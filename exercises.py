from collections import Counter
# Exercise 1.1

network_devices = [
    {"id": "AP-001", "latency": 45, "status": "healthy"},
    {"id": "AP-002", "latency": 120, "status": "warning"},
    {"id": "AP-003", "latency": 250, "status": "critical"},
    {"id": "AP-004", "latency": 30, "status": "healthy"},
    {"id": "AP-005", "latency": 180, "status": "warning"},
    {"id": "AP-006", "latency": 310, "status": "critical"},
]

def get_critical_devices(devices):
    return list(filter(lambda device: device['status'] == 'critical', devices))

print(get_critical_devices(network_devices))

# Exercise 1.2

def calculate_average_latency(devices):
    total = sum(device['latency'] for device in devices)
    return total / len(devices)

print(calculate_average_latency(network_devices))

# Exercise 1.3

def get_device_summary(devices):
    status_count = Counter(device['status'] for device in devices)
    return {
       "total": len(devices),
       **status_count
   }
print(get_device_summary(network_devices))