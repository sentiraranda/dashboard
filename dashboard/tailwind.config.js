/* Build: npx tailwindcss@3.4.17 -c dashboard/tailwind.config.js -i dashboard/tailwind.input.css -o dashboard/tailwind.css --minify
   Re-run after adding Tailwind classes to index.html (classes in JS template strings are picked up too),
   and raise the ?v= of tailwind.css in index.html so browsers do not keep the old one. */
module.exports = {
  content: ['./dashboard/index.html'],
  theme: { extend: {
    colors: { marca: { tinta: '#1d1d1b', naranja: '#f39200', marron: '#8a4b00', crema: '#fff6e0' } },
    fontFamily: { sans: ['Montserrat', 'system-ui', 'sans-serif'] },
  } },
};
