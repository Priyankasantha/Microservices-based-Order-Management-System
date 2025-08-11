const express = require('express');
const app = express();
const PORT = 4001;

app.use(express.json());

const users = [];

// POST /users – Create user
app.post('/users', (req, res) => {
  const user = req.body;
  users.push(user);
  res.status(201).json(user);
});

// GET /users/:id – Get user by ID
app.get('/users/:id', (req, res) => {
  const user = users.find(u => u.id === req.params.id);
  if (user) {
    res.json(user);
  } else {
    res.status(404).json({ message: 'User not found' });
  }
});

app.listen(PORT, () => {
  console.log(`User Service running on port ${PORT}`);
});