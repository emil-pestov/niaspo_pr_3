const http = require('http');
const port = process.env.PORT || 3000;

http.createServer((req, res) => {
  res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
  res.end('<h1>Node.js контейнер успешно развёрнут на Render!</h1>');
}).listen(port, '0.0.0.0', () => {
  console.log(`Server running on port ${port}`);
});
