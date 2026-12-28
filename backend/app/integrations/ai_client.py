import httpx

from app.common.schemas import AiServiceComponentStatus
from app.core.config import Settings


class AiServiceClient:
    def __init__(self, base_url: str, timeout_seconds: float = 5.0) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout_seconds = timeout_seconds

    def get_model_status(self) -> AiServiceComponentStatus:
        url = f"{self.base_url}/api/v1/models/status"
        try:
            with httpx.Client(timeout=self.timeout_seconds) as client:
                response = client.get(url)
            if response.status_code != 200:
                return AiServiceComponentStatus(
                    status="unavailable",
                    service_state="SERVICE_UNAVAILABLE",
                    model_status="UNKNOWN",
                    device="unknown",
                    detail=f"AI Service returned HTTP {response.status_code}",
                )
            data = response.json()
            service_state = data.get("service_state", "SERVICE_UP")
            model_status = data.get("model_status", "MODEL_NOT_LOADED")
            device = str(data.get("device", "unknown"))
            detail = str(data.get("detail", "AI Service reachable"))
            return AiServiceComponentStatus(
                status="available" if service_state == "SERVICE_UP" else "unavailable",
                service_state=service_state,
                model_status=model_status,
                device=device,
                detail=detail,
            )
        except Exception as exc:
            return AiServiceComponentStatus(
                status="unavailable",
                service_state="SERVICE_UNAVAILABLE",
                model_status="UNKNOWN",
                device="unknown",
                detail=f"AI Service unreachable ({type(exc).__name__})",
            )


def get_ai_service_client(settings: Settings) -> AiServiceClient:
    return AiServiceClient(
        base_url=settings.ai_service_url,
        timeout_seconds=settings.ai_service_timeout_seconds,
    )
