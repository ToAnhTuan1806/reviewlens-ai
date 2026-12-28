import { act } from 'react'
import { createRoot } from 'react-dom/client'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { SystemStatusPage } from '@/pages/SystemStatusPage'
import type { SystemStatusResponse } from '@/types/system'

declare global {
  var IS_REACT_ACT_ENVIRONMENT: boolean | undefined
}

describe('SystemStatusPage', () => {
  beforeEach(() => {
    globalThis.IS_REACT_ACT_ENVIRONMENT = true
  })

  afterEach(() => {
    vi.unstubAllGlobals()
    document.body.innerHTML = ''
  })

  it('displays actual status from /api/v1/system/status including MODEL_NOT_LOADED', async () => {
    const payload: SystemStatusResponse = {
      project: 'ReviewLens AI',
      phase: 'RL-BASE',
      status: 'ok',
      timestamp: '2026-12-28T00:00:00Z',
      components: {
        backend: { status: 'up', version: '0.1.0' },
        database: { status: 'ready', detail: 'SELECT 1 succeeded' },
        ai_service: {
          status: 'available',
          service_state: 'SERVICE_UP',
          model_status: 'MODEL_NOT_LOADED',
          device: 'cpu',
          detail: 'AI service reachable; no trained model artifacts loaded',
        },
      },
    }

    vi.stubGlobal(
      'fetch',
      vi.fn().mockResolvedValue(
        new Response(JSON.stringify(payload), {
          status: 200,
          headers: { 'Content-Type': 'application/json' },
        }),
      ),
    )

    const container = document.createElement('div')
    document.body.appendChild(container)
    const root = createRoot(container)
    const queryClient = new QueryClient({ defaultOptions: { queries: { retry: false } } })

    await act(async () => {
      root.render(
        <QueryClientProvider client={queryClient}>
          <SystemStatusPage />
        </QueryClientProvider>,
      )
    })

    await vi.waitFor(() => {
      expect(container.textContent).toContain('CONNECTED')
    })

    expect(container.textContent).toContain('ReviewLens AI')
    expect(container.textContent).toContain('READY')
    expect(container.textContent).toContain('SERVICE_UP')
    expect(container.textContent).toContain('NOT LOADED (MODEL_NOT_LOADED)')

    await act(async () => {
      root.unmount()
    })
  })

  it('displays real failure state instead of fabricated health when backend fails', async () => {
    vi.stubGlobal('fetch', vi.fn().mockRejectedValue(new Error('Network offline')))

    const container = document.createElement('div')
    document.body.appendChild(container)
    const root = createRoot(container)
    const queryClient = new QueryClient({ defaultOptions: { queries: { retry: false } } })

    await act(async () => {
      root.render(
        <QueryClientProvider client={queryClient}>
          <SystemStatusPage />
        </QueryClientProvider>,
      )
    })

    await vi.waitFor(() => {
      expect(container.textContent).toContain('BACKEND UNREACHABLE')
    })

    expect(container.textContent).toContain('Network offline')
    expect(container.textContent).not.toContain('CONNECTED')

    await act(async () => {
      root.unmount()
    })
  })
})
