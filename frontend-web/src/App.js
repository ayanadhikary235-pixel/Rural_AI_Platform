import React from "react";
import { getCropAdvice } from "./api";

function App() {
  const submit = async () => {
    const res = await getCropAdvice({
      ph: 6.5,
      moisture: 40,
      nitrogen: 20,
      rainfall: 100
    });
    alert(JSON.stringify(res));
  };

  return (
    <div>
      <h1>Rural AI Platform</h1>
      <button onClick={submit}>Get Advice</button>
    </div>
  );
}

export default App;
