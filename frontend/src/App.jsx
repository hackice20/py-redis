import React from 'react';
import { useRedis } from './hooks/useRedis';
import Sidebar from './components/Sidebar';
import Header from './components/Header';
import DataBrowser from './components/DataBrowser';

function App() {
  const { 
    store, 
    info, 
    handleSet, 
    handleDelete, 
    handleFlush 
  } = useRedis();

  return (
    <div className="dashboard">
      <Sidebar 
        info={info} 
        totalKeys={Object.keys(store).length} 
        onFlush={handleFlush} 
      />
      <main className="main-content">
        <Header onAdd={handleSet} />
        <DataBrowser 
          store={store} 
          onSaveEdit={handleSet} 
          onDelete={handleDelete} 
        />
      </main>
    </div>
  );
}

export default App;
