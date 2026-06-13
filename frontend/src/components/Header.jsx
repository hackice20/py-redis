import React, { useState } from 'react';

const Header = ({ onAdd }) => {
  const [newKey, setNewKey] = useState('');
  const [newValue, setNewValue] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    onAdd(newKey, newValue);
    setNewKey('');
    setNewValue('');
  };

  return (
    <header className="top-header">
      <h1>Data Browser</h1>
      <form className="add-form" onSubmit={handleSubmit}>
        <input 
          type="text" 
          placeholder="Key" 
          value={newKey} 
          onChange={e => setNewKey(e.target.value)} 
          required
        />
        <input 
          type="text" 
          placeholder="Value" 
          value={newValue} 
          onChange={e => setNewValue(e.target.value)} 
          required
        />
        <button type="submit" className="primary-btn">Add Record</button>
      </form>
    </header>
  );
};

export default Header;
