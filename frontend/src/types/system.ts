export interface BackendComponentStatus {
  status: 'up' | 'down'
  version: string
}

export interface DatabaseComponentStatus {
  status: 'ready' | 'unavailable'
  detail: string
}

export interface AiServiceComponentStatus {
  status: 'available' | 'unavailable'
  service_state: 'SERVICE_UP' | 'SERVICE_UNAVAILABLE'
  model_status: 'MODEL_NOT_LOADED' | 'MODEL_READY' | 'UNKNOWN'
  device: string
  detail: string
}

export interface SystemStatusResponse {
  project: string
  phase: string
  status: 'ok' | 'degraded'
  timestamp: string
  components: {
    backend: BackendComponentStatus
    database: DatabaseComponentStatus
    ai_service: AiServiceComponentStatus
  }
}
