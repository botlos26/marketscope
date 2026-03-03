/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        bg: '#0d0d0d',
        card: '#1a1a1a',
        border: '#2a2a2a',
        accent: '#6366f1',
        muted: '#6b7280',
      },
    },
  },
  plugins: [],
}
