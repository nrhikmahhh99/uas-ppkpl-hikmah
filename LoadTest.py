from locust import HttpUser, task, between

class SimulatorLoadTest(HttpUser):
    wait_time = between(1, 3)

    @task
    def load_simulator_page(self):
        self.client.get("/simulator/1HGCM82633A123456")