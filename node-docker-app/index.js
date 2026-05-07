const express = require('express');
const app = express();
const port = 3000;

app.get('/', (req, res) => {
  res.send('Practical 5: Node.js app running in Docker!');
});

app.listen(port, () => {
  console.log(`Node app listening at http://localhost:${port}`);
});