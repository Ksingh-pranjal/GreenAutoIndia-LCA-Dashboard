import React, { useEffect } from 'react';
import { AlertTriangle, RefreshCw, X } from 'lucide-react';

export class ErrorBoundary extends React.Component {
  constructor(props) {
    super(props);
    this.state = { hasError: false, errorMessage: '' };
  }

  static getDerivedStateFromError(error) {
    return {
      hasError: true,
      errorMessage: error?.message || 'Unexpected rendering error',
    };
  }

  componentDidCatch(error, info) {
    console.error('UI ErrorBoundary caught error:', error, info);
  }

  componentDidUpdate(prevProps) {
    if (prevProps.resetKey !== this.props.resetKey && this.state.hasError) {
      this.setState({ hasError: false, errorMessage: '' });
    }
  }

  render() {
    if (this.state.hasError) {
      return (
        <div className="panel" style={{ margin: '12px 0' }}>
          <div className="error-box" style={{ marginBottom: 12 }}>
            <AlertTriangle size={18} />
            <div>
              <b>{this.props.fallbackTitle || 'Section failed to render'}</b>
              <div style={{ fontSize: 12, marginTop: 4 }}>{this.state.errorMessage}</div>
            </div>
          </div>
          <button
            type="button"
            className="btn secondary"
            onClick={() => this.setState({ hasError: false, errorMessage: '' })}
          >
            <RefreshCw size={14} /> Retry section
          </button>
        </div>
      );
    }
    return this.props.children;
  }
}

export function DismissibleModal({
  open,
  onClose,
  title,
  eyebrow,
  width = 'min(680px, 100%)',
  closeOnBackdrop = true,
  hasUnsavedChanges = false,
  confirmMessage = 'Discard unsaved changes and close?',
  children,
}) {
  useEffect(() => {
    if (!open) return undefined;
    const prevOverflow = document.body.style.overflow;
    document.body.style.overflow = 'hidden';

    const handleKey = (e) => {
      if (e.key === 'Escape') {
        if (hasUnsavedChanges && !window.confirm(confirmMessage)) return;
        onClose?.();
      }
    };
    window.addEventListener('keydown', handleKey);
    return () => {
      document.body.style.overflow = prevOverflow;
      window.removeEventListener('keydown', handleKey);
    };
  }, [open, onClose, hasUnsavedChanges, confirmMessage]);

  if (!open) return null;

  const attemptClose = () => {
    if (hasUnsavedChanges && !window.confirm(confirmMessage)) return;
    onClose?.();
  };

  return (
    <div
      className="modal-backdrop"
      role="dialog"
      aria-modal="true"
      onClick={(e) => {
        if (e.target === e.currentTarget && closeOnBackdrop) {
          attemptClose();
        }
      }}
    >
      <div
        className="declaration-modal"
        style={{ width, maxHeight: '88vh', overflowY: 'auto' }}
        onClick={(e) => e.stopPropagation()}
      >
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 12, marginBottom: 8 }}>
          <div>
            {eyebrow && <div className="eyebrow">{eyebrow}</div>}
            {title && <h2 style={{ margin: '4px 0' }}>{title}</h2>}
          </div>
          <button
            type="button"
            className="icon-btn"
            onClick={attemptClose}
            aria-label="Close modal"
            title="Close (Esc)"
          >
            <X size={18} />
          </button>
        </div>
        {children}
      </div>
    </div>
  );
}
