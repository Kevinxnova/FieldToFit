import { Component, type ReactNode, Suspense, useEffect, useRef, useState } from 'react';
import { useLocation } from '@fieldtofit/locale/router';

type Props = { anchor: string; fallback: ReactNode; children: ReactNode };

// A missing optional chunk should leave the ordinary destination link usable.
class PreviewBoundary extends Component<Pick<Props, 'children' | 'fallback'>> {
  state = { failed: false };
  static getDerivedStateFromError() { return { failed: true }; }
  render() { return this.state.failed ? this.props.fallback : this.props.children; }
}

export function ReadingPreview({anchor, fallback, children}: Props) {
  const container = useRef<HTMLDivElement>(null);
  const {hash} = useLocation();
  const [active, setActive] = useState(false);
  useEffect(() => {
    if (active || !container.current) return;
    if (hash === '#' + anchor || !('IntersectionObserver' in window)) {
      setActive(true);
      return;
    }
    const observer = new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting) setActive(true);
    }, { rootMargin: '500px 0px' });
    observer.observe(container.current);
    return () => observer.disconnect();
  }, [active, anchor, hash]);
  return <div ref={container} className={'reading-preview preview-' + anchor}>
    {active ?
      <PreviewBoundary fallback={fallback}>
        <Suspense fallback={fallback}>{children}</Suspense>
      </PreviewBoundary> : fallback}
  </div>;
}
