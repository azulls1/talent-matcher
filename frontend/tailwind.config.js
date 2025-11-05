/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ['./src/**/*.{html,ts}'],
  theme: {
    extend: {
      colors: {
        forest:    '#04202C',
        evergreen: '#304040',
        pine:      '#5B7065',
        fog:       '#C9D1C8',
        moss:      '#9EADA3',
        bark:      '#1A3036',
        midnight:  '#021519',
        gray: {
          50:  '#F7F8F7',
          100: '#EFF2F0',
          200: '#DFE4E0',
          300: '#C9D1C8',
          400: '#9EADA3',
          500: '#7D8F84',
          600: '#5B7065',
          700: '#304040',
          800: '#1A3036',
          900: '#04202C',
          950: '#021519',
        },
      },
      fontFamily: {
        display: ['Sora', 'sans-serif'],
        body:    ['DM Sans', 'system-ui', '-apple-system', 'sans-serif'],
        mono:    ['JetBrains Mono', 'ui-monospace', 'monospace'],
      },
      borderRadius: {
        sm:   '4px',
        md:   '8px',
        lg:   '12px',
        xl:   '16px',
        full: '9999px',
      },
      transitionTimingFunction: {
        apple:  'cubic-bezier(0.25, 0.1, 0.25, 1)',
        spring: 'cubic-bezier(0.34, 1.56, 0.64, 1)',
      },
    },
  },
  plugins: [],
};
