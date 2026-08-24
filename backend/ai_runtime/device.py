import openvino as ov


class OmniDeviceManager:

    def __init__(self):
        self.core = ov.Core()
        self.devices = self.core.available_devices

    def available_devices(self):
        return list(self.devices)

    def has_gpu(self):
        return any(
            device.startswith("GPU")
            for device in self.devices
        )

    def best_device(self):
        if self.has_gpu():
            return "GPU"

        return "CPU"

    def info(self):
        return {
            "available_devices": self.available_devices(),
            "gpu_available": self.has_gpu(),
            "selected_device": self.best_device()
        }


device_manager = OmniDeviceManager()