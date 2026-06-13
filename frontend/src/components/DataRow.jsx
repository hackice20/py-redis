import React, { useState } from 'react';

const DataRow = ({ dbKey, dbValue, onSave, onDelete }) => {
  const [isEditing, setIsEditing] = useState(false);
  const [editValue, setEditValue] = useState(dbValue);

  const handleSave = () => {
    onSave(dbKey, editValue);
    setIsEditing(false);
  };

  const handleCancel = () => {
    setEditValue(dbValue);
    setIsEditing(false);
  };

  return (
    <tr>
      <td className="key-cell">{dbKey}</td>
      <td className="value-cell">
        {isEditing ? (
          <input 
            type="text" 
            className="edit-input"
            value={editValue} 
            onChange={(e) => setEditValue(e.target.value)}
            autoFocus
          />
        ) : (
          <span className="value-text">{dbValue}</span>
        )}
      </td>
      <td className="actions-cell">
        {isEditing ? (
          <>
            <button className="action-btn save" onClick={handleSave}>Save</button>
            <button className="action-btn cancel" onClick={handleCancel}>Cancel</button>
          </>
        ) : (
          <>
            <button className="action-btn edit" onClick={() => setIsEditing(true)}>Edit</button>
            <button className="action-btn delete" onClick={() => onDelete(dbKey)}>Delete</button>
          </>
        )}
      </td>
    </tr>
  );
};

export default DataRow;
