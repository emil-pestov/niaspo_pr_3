const http = require('http');

setTimeout(() => {
  http.get('http://server:1234/', (res) => {
    let data = '';
    res.on('data', chunk => data += chunk);
    res.on('end', () => console.log(data));
  });
}, 2000);
