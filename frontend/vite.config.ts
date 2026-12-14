import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { fileURLToPath, URL } from 'node:url'
import { readFileSync } from 'node:fs'

export default defineConfig({
  build: { manifest: true },
  plugins: [react({jsxImportSource:'@fieldtofit/locale'}), {
    name: 'fieldtofit-first-read',
    transformIndexHtml(html, {bundle}) {
      // Share one stylesheet between the first HTML frame and client navigation.
      const css = readFileSync(new URL('./src/components/workspace/ForYouHero.css', import.meta.url), 'utf8')
      const english = Object.values(bundle ?? {}).find(chunk =>
        chunk.type === 'chunk' && chunk.facadeModuleId?.endsWith('/locale/en.json'))
      // The server activates this hint only for English documents from this build.
      const hint = english ? `<!--english-entry:/${english.fileName}-->` : ''
      return html.replace('</head>', () => `<style id="home-critical">${css}</style>${hint}</head>`)
    },
  }],
  resolve: {alias: {'@fieldtofit/locale':fileURLToPath(new URL('./src/locale', import.meta.url))}},
  server: {
    proxy: {
      '/api': 'http://127.0.0.1:8000',
    },
  },
})
