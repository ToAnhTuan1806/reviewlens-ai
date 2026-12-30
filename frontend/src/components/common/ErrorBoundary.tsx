import { Component, type ErrorInfo, type ReactNode } from 'react'
import { Button } from '@/components/ui/button'

interface Props {
  children: ReactNode
}

interface State {
  hasError: boolean
  message: string
}

export class ErrorBoundary extends Component<Props, State> {
  state: State = {
    hasError: false,
    message: '',
  }

  static getDerivedStateFromError(error: Error): State {
    return {
      hasError: true,
      message: error.message || 'Unexpected rendering error',
    }
  }

  componentDidCatch(error: Error, info: ErrorInfo) {
    console.error('ErrorBoundary caught error:', error, info)
  }

  handleReset = () => {
    this.setState({ hasError: false, message: '' })
  }

  render() {
    if (this.state.hasError) {
      return (
        <div className="mx-auto my-12 max-w-lg rounded-lg border border-red-200 bg-white p-6">
          <h1 className="text-base font-semibold text-red-700">Application Error</h1>
          <p className="mt-2 text-sm text-neutral-700">{this.state.message}</p>
          <Button className="mt-4" variant="outline" onClick={this.handleReset}>
            Reload View
          </Button>
        </div>
      )
    }

    return this.props.children
  }
}
