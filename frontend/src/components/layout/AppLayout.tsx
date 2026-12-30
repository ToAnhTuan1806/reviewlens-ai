import { Link, Outlet, useLocation } from 'react-router'

export function AppLayout() {
  const { pathname } = useLocation()

  return (
    <div className="min-h-screen bg-neutral-50 text-neutral-900">
      <header className="border-b border-neutral-200 bg-white">
        <div className="mx-auto flex max-w-4xl items-center justify-between px-4 py-3">
          <div className="flex items-center gap-3">
            <Link to="/" className="text-base font-semibold tracking-tight text-neutral-900">
              ReviewLens AI
            </Link>
            <span className="rounded border border-neutral-200 bg-neutral-100 px-2 py-0.5 text-xs text-neutral-600">
              RL-BASE Foundation
            </span>
          </div>
          <nav aria-label="Primary" className="flex items-center gap-4 text-sm">
            <Link
              to="/"
              className={
                pathname === '/'
                  ? 'font-medium text-neutral-900'
                  : 'text-neutral-600 hover:text-neutral-900'
              }
            >
              System Status
            </Link>
          </nav>
        </div>
      </header>
      <main className="mx-auto max-w-4xl px-4 py-8">
        <Outlet />
      </main>
    </div>
  )
}
