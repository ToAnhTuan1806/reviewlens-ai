import { describe, expect, it, vi } from 'vitest'
import { ApiError, apiRequest, buildApiUrl } from '@/services/apiClient'

describe('apiClient', () => {
  it('builds relative API URLs cleanly without hardcoded hostnames', () => {
    expect(buildApiUrl('/v1/system/status', '/api')).toBe('/api/v1/system/status')
    expect(buildApiUrl('v1/system/status', '/api/')).toBe('/api/v1/system/status')
  })

  it('parses structured JSON errors into ApiError', async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn().mockResolvedValue(
        new Response(
          JSON.stringify({
            error: { code: 'SERVICE_UNAVAILABLE', message: 'Database unreachable' },
          }),
          { status: 503, headers: { 'Content-Type': 'application/json' } },
        ),
      ),
    )

    await expect(apiRequest('/v1/system/status')).rejects.toMatchObject({
      name: 'ApiError',
      status: 503,
      code: 'SERVICE_UNAVAILABLE',
      message: 'Database unreachable',
    } satisfies Partial<ApiError>)
  })
})
