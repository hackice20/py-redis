import React from 'react';
import DataRow from './DataRow';

const DataBrowser = ({ store, onSaveEdit, onDelete }) => {
  const entries = Object.entries(store);

  return (
    <div className="table-container">
      <table className="data-table">
        <thead>
          <tr>
            <th>Key</th>
            <th>Value</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          {entries.length === 0 ? (
            <tr>
              <td colSpan="3" className="empty-state">No keys found in database.</td>
            </tr>
          ) : (
            entries.map(([key, val]) => (
              <DataRow 
                key={key}
                dbKey={key}
                dbValue={val}
                onSave={onSaveEdit}
                onDelete={onDelete}
              />
            ))
          )}
        </tbody>
      </table>
    </div>
  );
};

export default DataBrowser;
