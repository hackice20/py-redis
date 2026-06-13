import { useState, useEffect, useCallback } from 'react';
import { fetchRedisState, executeRedisCommand } from '../api/redisApi';

export function useRedis(pollingIntervalMs = 2000) {
  const [store, setStore] = useState({});
  const [info, setInfo] = useState('');
  const [error, setError] = useState(null);

  const fetchState = useCallback(async () => {
    try {
      const data = await fetchRedisState();
      setStore(data.store);
      setInfo(data.info);
      setError(null);
    } catch (e) {
      console.error("Failed to fetch state", e);
      setError("Failed to fetch state from server");
    }
  }, []);

  useEffect(() => {
    fetchState();
    const interval = setInterval(fetchState, pollingIntervalMs);
    return () => clearInterval(interval);
  }, [fetchState, pollingIntervalMs]);

  const handleCommand = async (commandStr) => {
    if (!commandStr.trim()) return;
    try {
      await executeRedisCommand(commandStr);
      await fetchState();
    } catch (e) {
      console.error(`Command failed: ${commandStr}`, e);
    }
  };

  const handleSet = async (key, value) => {
    await handleCommand(`SET ${key} ${value}`);
  };

  const handleDelete = async (key) => {
    await handleCommand(`DEL ${key}`);
  };

  const handleFlush = async () => {
    for (const key of Object.keys(store)) {
      await handleCommand(`DEL ${key}`);
    }
    await fetchState();
  };

  return {
    store,
    info,
    error,
    handleSet,
    handleDelete,
    handleFlush,
    refreshState: fetchState
  };
}
