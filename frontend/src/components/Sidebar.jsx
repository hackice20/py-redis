import React from 'react';

const Sidebar = ({ info, totalKeys, onFlush }) => {
  return (
    <aside className="sidebar">
      <div className="logo">
        <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" className="logo-icon">
          <ellipse cx="12" cy="5" rx="9" ry="3"></ellipse>
          <path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"></path>
          <path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"></path>
        </svg>
        <h2>Redis Insights</h2>
      </div>
      <div className="stats-card">
        <h3>Server Info</h3>
        <p>{info || "Connecting..."}</p>
        <div className="stat-metric">
          <span className="stat-value">{totalKeys}</span>
          <span className="stat-label">Total Keys</span>
        </div>
      </div>
      <button className="danger-btn" onClick={onFlush}>Flush DB</button>
    </aside>
  );
};

export default Sidebar;
