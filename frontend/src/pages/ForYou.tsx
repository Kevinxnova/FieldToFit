import { lazy } from 'react';
import { useSearchParams } from '@fieldtofit/locale/router';
import { ForYouHome } from './ForYouHome';

const LegacyCatalog = lazy(() => import('./Platform').then(m => ({ default: m.LegacyCatalog })));

export function ForYou() {
  const [params] = useSearchParams();
  return params.get('object') ? <LegacyCatalog /> : <ForYouHome />;
}
