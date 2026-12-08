class NetworkDevice:

    def __init__(self, device_id, latency, status):
        self.device_id = device_id
        self.latency = latency
        self.status = status

    @property
    def latency(self):
        return self._latency
    
    @latency.setter
    def latency(self, value):
        if isinstance(value, bool) or not isinstance(value, (int,float)):
            raise TypeError("Latency must be a number")
        if value <= 0:
            raise ValueError("Latency must be a positive number")
        self._latency = value

    def is_healthy(self):
        return self.status=='healthy'

    def update_latency(self,new_latency):
        self.latency = new_latency

    def get_report(self):
        return {
            "id": self.device_id,
            "latency": self.latency,
            "status": self.status
        }

device = NetworkDevice(
    device_id="AP-001",
    latency=45,
    status="healthy"
)

print(device.is_healthy())
print(device.get_report())

class WirelessAccessPoint(NetworkDevice):

    def __init__(self, device_id, latency, status, firmware_version):
        super().__init__(device_id, latency, status)
        self.firmware_version = firmware_version


child = WirelessAccessPoint(
    device_id="AP-002",
    latency=45,
    status="warning",
    firmware_version="1.0.0"
)

print(child.is_healthy())
print(child.get_report())
