import time
import random
import os

class HardwareTester:
    def __init__(self, device_id):
        self.device_id = device_id
        self.results = {}

    def check_connection(self):
        """Simulates a ping check to the device."""
        print(f"[{self.device_id}] Checking connectivity...")
        # Simulation of a ping command
        response_time = random.uniform(10, 100) # ms
        if response_time < 90:
            self.results['Connectivity'] = 'PASS'
            return True
        else:
            self.results['Connectivity'] = 'FAIL'
            return False

    def check_voltage_levels(self):
        """Simulates checking voltage sensors."""
        print(f"[{self.device_id}] Reading voltage sensors...")
        voltage = random.uniform(3.1, 3.5) # Expected 3.3V
        if 3.2 <= voltage <= 3.4:
            self.results['Voltage'] = 'PASS'
        else:
            self.results['Voltage'] = 'FAIL'

    def run_full_diagnostic(self):
        print("--- Starting Diagnostic Sequence ---")
        if self.check_connection():
            self.check_voltage_levels()
        else:
            print("Skipping further tests due to connectivity loss.")
        self.generate_report()

    def generate_report(self):
        print("\n--- TEST REPORT ---")
        for test, result in self.results.items():
            status_icon = "✅" if result == 'PASS' else "❌"
            print(f"{test}: {status_icon} {result}")
        print("-------------------")

if __name__ == "__main__":
    # Simulate a test run on a Linux environment
    dut = HardwareTester(device_id="DEV_LINUX_01")
    dut.run_full_diagnostic()
