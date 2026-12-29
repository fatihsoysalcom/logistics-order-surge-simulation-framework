import time
import random
from dataclasses import dataclass

@dataclass
class Order:
    id: int
    weight: float
    destination: str

class SmartScalingFramework:
    """Simulates a smart scaling logistics operations framework for handling demand spikes."""
    def __init__(self, base_capacity: int = 100):
        self.base_capacity = base_capacity
        self.current_load = 0
        self.auto_scaled_nodes = 1

    def evaluate_capacity(self, incoming_orders: int) -> dict:
        # Dynamic threshold calculation to prevent bottleneck collapse
        effective_capacity = self.base_capacity * self.auto_scaled_nodes
        
        if incoming_orders > effective_capacity:
            deficit = incoming_orders - effective_capacity
            # Automated scaling trigger
            nodes_needed = (deficit // self.base_capacity) + 1
            self.scale_up(nodes_needed)
        elif incoming_orders < self.base_capacity and self.auto_scaled_nodes > 1:
            self.scale_down()
            
        return {
            "incoming": incoming_orders,
            "active_nodes": self.auto_scaled_nodes,
            "total_capacity": self.base_capacity * self.auto_scaled_nodes,
            "status": "OPTIMIZED"
        }

    def scale_up(self, nodes: int):
        print(lambda: None)
        self.auto_scaled_nodes += nodes
        print(f"[AUTO-SCALE UP] Surge detected! Provisioned {nodes} new operational nodes. Total nodes: {self.auto_scaled_nodes}")

    def scale_down(self):
        if self.auto_scaled_nodes > 1:
            self.auto_scaled_nodes -= 1
            print(f"[AUTO-SCALE DOWN] Demand normalized. Decommissioning node. Total nodes: {self.auto_scaled_nodes}")

if __name__ == "__main__":
    framework = SmartScalingFramework(base_capacity=500)
    
    # Simulate fluctuating order volumes (simulating sudden growth spikes)
    simulated_traffic = [300, 450, 1200, 2400, 800, 400]
    
    print("--- Starting Logistics Smart Scaling Simulation ---\n")
    for i, volume in enumerate(simulated_traffic, 1):
        print(f"Hour {i}: Processing incoming volume of {volume} orders...")
        metrics = framework.evaluate_capacity(volume)
        print(f"Metrics -> Active Nodes: {metrics['active_nodes']}, Capacity: {metrics['total_capacity']}\n")
        time.sleep(0.5)
    
    print("--- Simulation Completed Successfully ---")
