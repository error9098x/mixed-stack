import React from 'react';

function App() {
  const fetchData = async () => {
    const response = await fetch('/api/data');
    const data = await response.json();
    console.log(data);
  };

  return (
    <div>
      <h1>Mixed Stack App</h1>
      <button onClick={fetchData}>Fetch Data</button>
    </div>
  );
}

export default App;
