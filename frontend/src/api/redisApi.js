import axios from 'axios';

const api = axios.create({
  baseURL: '/api',
});

export const fetchRedisState = async () => {
  const response = await api.get('/state');
  return response.data;
};

export const executeRedisCommand = async (command) => {
  const response = await api.post('/command', { command });
  return response.data;
};
