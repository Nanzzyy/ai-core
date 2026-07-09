from plugins.docker.api import DockerBackendClient
from plugins.docker.models import ContainerSummary
from core.exceptions import HermesError

class DockerPlugin:
    name = "docker"
    version = "1.0.0"
    description = "Docker orchestration provider via AI-Core"
    status = "Ready"
    mode = "Read/Write"

    def __init__(self, client: DockerBackendClient):
        self.client = client

    def execute(self, args: list[str]) -> None:
        if not args:
            print(f"Plugin: {self.name} (v{self.version}) - {self.description}")
            print("Usage: hermes docker <command> [args]")
            print("Commands: list, logs <id> [tail], start <id>, stop <id>, restart <id>")
            return

        command = args[0]
        sub_args = args[1:]

        try:
            if command == "list":
                self._handle_list()
            elif command == "logs":
                self._handle_logs(sub_args)
            elif command in ["start", "stop", "restart"]:
                self._handle_lifecycle(command, sub_args)
            else:
                print(f"Unknown Docker subcommand: '{command}'")
        except HermesError as e:
            print(f"Docker Operational Error: {str(e)}")

    def _handle_list(self) -> None:
        containers = [ContainerSummary(**item) for item in self.client.list_containers()]
        print(f"{'ID':<15} {'NAME':<45} {'IMAGE':<40} {'STATE':<15}")
        print("-" * 115)
        for c in containers:
            print(f"{c.id[:12]:<15} {c.name:<45} {c.image:<40} {c.state:<15}")

    def _handle_logs(self, args: list[str]) -> None:
        if len(args) < 1:
            print("Error: Missing container_id. Usage: hermes docker logs <container_id> [tail]")
            return
        tail = int(args[1]) if len(args) > 1 else 100
        res = self.client.get_logs(args[0], tail=tail)
        for line in res.get("lines", []):
            print(line)

    def _handle_lifecycle(self, action: str, args: list[str]) -> None:
        if len(args) < 1:
            print(f"Error: Missing container_id. Usage: hermes docker {action} <container_id>")
            return
        container_id = args[0]
        print(f"Sending {action} signal to container [{container_id[:12]}] via AI-Core...")
        
        if action == "start":
            res = self.client.start_container(container_id)
        elif action == "stop":
            res = self.client.stop_container(container_id)
        elif action == "restart":
            res = self.client.restart_container(container_id)
            
        print(f"Status: {res.get('status')} - Detail: {res.get('message', 'OK')}")


    def ping(self) -> int:
        import time
        start = time.time()
        self.client.list_containers()
        return int((time.time() - start) * 1000)
