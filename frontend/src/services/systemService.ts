import { apiRequest } from '@/services/apiClient'
import type { SystemStatusResponse } from '@/types/system'

export function fetchSystemStatus(): Promise<SystemStatusResponse> {
  return apiRequest<SystemStatusResponse>('/v1/system/status')
}
