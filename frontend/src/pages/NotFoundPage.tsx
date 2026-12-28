import { Link } from 'react-router'
import { Button } from '@/components/ui/button'

export function NotFoundPage() {
  return (
    <div className="mx-auto max-w-md rounded-lg border border-neutral-200 bg-white p-6 text-center">
      <p className="text-xs font-medium uppercase tracking-wide text-neutral-500">404</p>
      <h1 className="mt-1 text-lg font-semibold text-neutral-900">Page Not Found</h1>
      <p className="mt-2 text-sm text-neutral-600">
        The requested route does not exist in the RL-BASE foundation shell.
      </p>
      <div className="mt-4">
        <Link to="/">
          <Button variant="outline" size="sm">
            Back to System Status
          </Button>
        </Link>
      </div>
    </div>
  )
}
