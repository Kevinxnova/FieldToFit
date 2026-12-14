import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import App from './App'
import { currentLanguage, loadEnglish } from './locale/language'
import { saveReadingPosition } from './components/workspace/readingPosition'

try {
for (const storage of [localStorage, sessionStorage]) {
  for (const key of Object.keys(storage)) {
    if (key.startsWith('metis-') && storage.getItem(key.replace(/^metis-/, 'fieldtofit-')) === null) {
      storage.setItem(key.replace(/^metis-/, 'fieldtofit-'), storage.getItem(key)!);
    }
  }
}

} catch { /* Reading stays available when storage access is blocked. */ }

function mount() {
  // The HTML is already usable. A reader may have scrolled while the
  // entry script or the English catalog was still in flight.
  if (window.scrollY > 0 && !location.hash && document.querySelector('.home-document')) {
    saveReadingPosition()
  }
  createRoot(document.getElementById('root')!).render(
    <StrictMode>
      <App />
    </StrictMode>,
  )
}

if (currentLanguage() === 'en') {
  // Leave the readable HTML and its links intact until the English UI is ready.
  void loadEnglish().then(mount, () => {
    const retry = document.createElement('button')
    retry.type = 'button'
    retry.textContent = 'English controls could not load. Retry'
    retry.onclick = () => window.location.reload()
    document.body.prepend(retry)
  })
} else {
  mount()
}
