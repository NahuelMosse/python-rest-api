from app.environment import environment
from app.modules.health.domain.health_status import HealthStatus


class HealthUseCase:
    def execute(self) -> HealthStatus:
        return HealthStatus(status="ok", env=environment.env)
