from locust import HttpUser, task, between

class APIUser(HttpUser):
    host="http://localhost:8080/swagger/index.html#/"
    wait_time = between(1,2)

    def on_start(self):
        self.client.auth=("test1","test123")

    @task
    def get(self):
        self.client.get("/")
