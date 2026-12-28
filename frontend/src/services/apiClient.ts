const DEFAULT_API_BASE = '/api'

export class ApiError extends Error {
  readonly status: number
  readonly code: string

  constructor(message: string, status: number, code = 'API_ERROR') {
    super(message)
    this.name = 'ApiError'
    this.status = status
    this.code = code
  }
}

export function buildApiUrl(path: string, baseUrl?: string): string {
  const rawBase = baseUrl ?? import.meta.env.VITE_API_BASE_URL ?? DEFAULT_API_BASE
  const normalizedBase = rawBase.endsWith('/') ? rawBase.slice(0, -1) : rawBase
  const normalizedPath = path.startsWith('/') ? path : `/${path}`
  return `${normalizedBase}${normalizedPath}`
}

export async function apiRequest<T>(path: string, init?: RequestInit): Promise<T> {
  const url = buildApiUrl(path)
  const response = await fetch(url, {
    ...init,
    headers: {
      Accept: 'application/json',
      ...(init?.headers ?? {}),
    },
  })

  if (!response.ok) {
    let message = `Request failed with HTTP ${response.status}`
    let code = 'HTTP_ERROR'
    try {
      const body = (await response.json()) as {
        error?: { message?: string; code?: string }
        detail?: string
      }
      if (body.error?.message) {
        message = body.error.message
      } else if (typeof body.detail === 'string') {
        message = body.detail
      }
      if (body.error?.code) {
        code = body.error.code
      }
    } catch {
      // Non-JSON error body
    }
    throw new ApiError(message, response.status, code)
  }

  return (await response.json()) as T
}
