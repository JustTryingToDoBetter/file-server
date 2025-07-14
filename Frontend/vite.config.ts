import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [
    react()                // ← this is all you need for React + JSX
  ],
  server: {
    port: 3000,
    proxy: { '/api': 'http://localhost:8000' }
  }
})
