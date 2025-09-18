/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        // Spring Theme (Light Mode) - Fresh blooms, new growth, gentle warmth
        spring: {
          // Fresh Spring Green
          primary: {
            50: '#f0fdf4',   // Lightest mint
            100: '#dcfce7',  // Soft mint
            200: '#bbf7d0',  // Light spring green
            300: '#86efac',  // Fresh green
            400: '#4ade80',  // Vibrant spring
            500: '#22c55e',  // Main spring green
            600: '#16a34a',  // Deep spring
            700: '#15803d',  // Forest spring
            800: '#166534',  // Dark spring
            900: '#14532d',  // Deepest spring
          },
          // Cherry Blossom Pink
          secondary: {
            50: '#fdf2f8',   // Softest blush
            100: '#fce7f3',  // Light blush
            200: '#fbcfe8',  // Gentle pink
            300: '#f9a8d4',  // Cherry blossom
            400: '#f472b6',  // Bright pink
            500: '#ec4899',  // Main pink
            600: '#db2777',  // Deep pink
            700: '#be185d',  // Rich pink
            800: '#9d174d',  // Dark pink
            900: '#831843',  // Deepest pink
          },
          // Sky Blue
          accent: {
            50: '#f0f9ff',   // Lightest sky
            100: '#e0f2fe',  // Soft sky
            200: '#bae6fd',  // Light blue
            300: '#7dd3fc',  // Spring sky
            400: '#38bdf8',  // Bright blue
            500: '#0ea5e9',  // Main sky blue
            600: '#0284c7',  // Deep sky
            700: '#0369a1',  // Rich blue
            800: '#075985',  // Dark blue
            900: '#0c4a6e',  // Deepest blue
          },
        },
        
        // Summer Theme (Dark Mode) - Warm evenings, sunset colors, vibrant nights
        summer: {
          // Sunset Orange
          primary: {
            50: '#fff7ed',   // Lightest peach
            100: '#ffedd5',  // Soft peach
            200: '#fed7aa',  // Light orange
            300: '#fdba74',  // Warm orange
            400: '#fb923c',  // Bright orange
            500: '#f97316',  // Main sunset orange
            600: '#ea580c',  // Deep orange
            700: '#c2410c',  // Rich orange
            800: '#9a3412',  // Dark orange
            900: '#7c2d12',  // Deepest orange
          },
          // Tropical Teal
          secondary: {
            50: '#f0fdfa',   // Lightest mint
            100: '#ccfbf1',  // Soft mint
            200: '#99f6e4',  // Light teal
            300: '#5eead4',  // Tropical teal
            400: '#2dd4bf',  // Bright teal
            500: '#14b8a6',  // Main teal
            600: '#0d9488',  // Deep teal
            700: '#0f766e',  // Rich teal
            800: '#115e59',  // Dark teal
            900: '#134e4a',  // Deepest teal
          },
          // Warm Purple
          accent: {
            50: '#faf5ff',   // Lightest lavender
            100: '#f3e8ff',  // Soft lavender
            200: '#e9d5ff',  // Light purple
            300: '#d8b4fe',  // Warm purple
            400: '#c084fc',  // Bright purple
            500: '#a855f7',  // Main purple
            600: '#9333ea',  // Deep purple
            700: '#7c3aed',  // Rich purple
            800: '#6b21a8',  // Dark purple
            900: '#581c87',  // Deepest purple
          },
        },
        
        // Shared Warm Neutrals for both themes
        neutral: {
          50: '#fafaf9',   // Warm white
          100: '#f5f5f4',  // Light warm gray
          200: '#e7e5e4',  // Soft gray
          300: '#d6d3d1',  // Medium gray
          400: '#a8a29e',  // Warm gray
          500: '#78716c',  // Main gray
          600: '#57534e',  // Deep gray
          700: '#44403c',  // Rich gray
          800: '#292524',  // Dark gray
          900: '#1c1917',  // Deepest gray
        },
      },
    },
  },
  plugins: [],
}