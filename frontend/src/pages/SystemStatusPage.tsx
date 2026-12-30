import { RefreshCw } from 'lucide-react'
import { ErrorState } from '@/components/common/ErrorState'
import { LoadingState } from '@/components/common/LoadingState'
import { Badge } from '@/components/ui/badge'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { useSystemStatus } from '@/hooks/useSystemStatus'

function formatModelLabel(modelStatus?: string): string {
  if (modelStatus === 'MODEL_NOT_LOADED') return 'NOT LOADED (MODEL_NOT_LOADED)'
  if (modelStatus === 'MODEL_READY') return 'READY (MODEL_READY)'
  return 'UNKNOWN'
}

export function SystemStatusPage() {
  const { data, isLoading, isFetching, isError, error, refetch } = useSystemStatus()

  const backendUp = Boolean(data && data.components.backend.status === 'up')
  const dbReady = Boolean(data && data.components.database.status === 'ready')
  const aiAvailable = Boolean(data && data.components.ai_service.status === 'available')
  const modelStatus = data?.components.ai_service.model_status

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-semibold tracking-tight text-neutral-900">
            ReviewLens AI
          </h1>
          <p className="mt-1 text-sm text-neutral-600">
            Customer Review Sentiment &amp; Topic Analysis Platform — Foundation Status Shell
          </p>
        </div>
        <Button
          variant="outline"
          size="sm"
          onClick={() => void refetch()}
          disabled={isFetching}
        >
          <RefreshCw className={`h-3.5 w-3.5 ${isFetching ? 'animate-spin' : ''}`} aria-hidden="true" />
          Refresh Status
        </Button>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Project Foundation</CardTitle>
        </CardHeader>
        <CardContent className="flex flex-wrap items-center justify-between gap-2 text-sm">
          <span className="text-neutral-700">
            Phase: <strong>RL-BASE</strong> (Temporary neutral shell; business modules &amp; final Design System pending)
          </span>
          <Badge variant={data?.status === 'ok' ? 'ok' : isError ? 'error' : 'warn'}>
            {isLoading ? 'CHECKING' : isError ? 'BACKEND UNREACHABLE' : data?.status.toUpperCase()}
          </Badge>
        </CardContent>
      </Card>

      {isLoading && <LoadingState message="Checking live Backend, Database, and AI Service status..." />}

      {isError && (
        <ErrorState
          title="Backend Connectivity Unavailable"
          message={
            error instanceof Error
              ? error.message
              : 'Could not reach /api/v1/system/status.'
          }
          onRetry={() => void refetch()}
        />
      )}

      <div className="grid gap-4 sm:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle>Backend Connectivity</CardTitle>
          </CardHeader>
          <CardContent className="space-y-2 text-sm">
            <Badge variant={backendUp ? 'ok' : isError ? 'error' : 'neutral'}>
              {isLoading ? 'CHECKING' : backendUp ? 'CONNECTED' : 'UNREACHABLE'}
            </Badge>
            <p className="text-neutral-600">
              {data
                ? `API v${data.components.backend.version} responded at ${data.timestamp}`
                : 'No live response received from Backend API.'}
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Database Readiness</CardTitle>
          </CardHeader>
          <CardContent className="space-y-2 text-sm">
            <Badge variant={dbReady ? 'ok' : data || isError ? 'error' : 'neutral'}>
              {isLoading
                ? 'CHECKING'
                : data
                  ? data.components.database.status.toUpperCase()
                  : 'UNKNOWN'}
            </Badge>
            <p className="text-neutral-600">
              {data ? data.components.database.detail : 'Requires Backend connectivity to verify SELECT 1.'}
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>AI Service Availability</CardTitle>
          </CardHeader>
          <CardContent className="space-y-2 text-sm">
            <Badge variant={aiAvailable ? 'ok' : data || isError ? 'error' : 'neutral'}>
              {isLoading
                ? 'CHECKING'
                : data
                  ? data.components.ai_service.service_state
                  : 'UNKNOWN'}
            </Badge>
            <p className="text-neutral-600">
              {data
                ? `${data.components.ai_service.detail} (device: ${data.components.ai_service.device})`
                : 'Requires Backend connectivity to inspect AI Service.'}
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>AI Model Status</CardTitle>
          </CardHeader>
          <CardContent className="space-y-2 text-sm">
            <Badge
              variant={
                modelStatus === 'MODEL_READY'
                  ? 'ok'
                  : modelStatus === 'MODEL_NOT_LOADED'
                    ? 'warn'
                    : 'neutral'
              }
            >
              {isLoading ? 'CHECKING' : formatModelLabel(modelStatus)}
            </Badge>
            <p className="text-neutral-600">
              {modelStatus === 'MODEL_NOT_LOADED'
                ? 'Service is running without trained model artifacts; inference returns HTTP 503.'
                : modelStatus === 'MODEL_READY'
                  ? 'Trained model artifacts are loaded.'
                  : 'Model status cannot be verified while upstream service is unavailable.'}
            </p>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}
