(function () {
const quotes = document.querySelectorAll('#homepage-quotes blockquote');
if (quotes.length > 1) {
  const button = document.querySelector('.quote-box button');
  let current = Array.from(quotes).findIndex(quote => !quote.hidden);

  button.addEventListener('click', () => {
    const offset = 1 + Math.floor(Math.random() * (quotes.length - 1));
    quotes[current].hidden = true;
    current = (current + offset) % quotes.length;
    quotes[current].hidden = false;
  });
  button.hidden = false;
}
}());
