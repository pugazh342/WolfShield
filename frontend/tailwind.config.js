/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'cyber-black': '#0f172a',
        'cyber-gray': '#1e293b',
        'neon-blue': '#38bdf8',
        'neon-red': '#f87171',
        'neon-green': '#4ade80',
      },
      fontFamily: {
        mono: ['"Courier New"', 'monospace'],
      }
    },
  },
  plugins: [],
}