import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:8000";

export default function App() {
  const [scenario, setScenario] = useState("");
  const [result, setResult] = useState(null);

  // -------------------
  // Generate COREP
  // -------------------
  const generate = async () => {
    const res = await axios.post(`${API}/generate`, {
      scenario,
      question: "How to report own funds?"
    });

    setResult(res.data);
  };

  // -------------------
  // Download Excel / PDF
  // -------------------
  const download = async (type) => {
    if (!result) return;

    const res = await axios.post(
      `${API}/export/${type}`,
      {
        // ✅ THIS IS THE FIX
        template: {
          CET1: result.CET1,
          AT1: result.AT1,
          Tier2: result.Tier2,
          TotalOwnFunds: result.TotalOwnFunds
        }
      },
      { responseType: "blob" }
    );

    const url = window.URL.createObjectURL(new Blob([res.data]));
    const a = document.createElement("a");
    a.href = url;
    a.download = `corep_report.${type === "excel" ? "xlsx" : "pdf"}`;
    a.click();
  };

  return (
    <div className="app">
      <h1>COREP Reporting Assistant</h1>

      <textarea
        placeholder="Enter scenario..."
        onChange={(e) => setScenario(e.target.value)}
      />

      <button onClick={generate}>Generate COREP</button>

      {result && (
        <div className="card">
          <p>CET1: {result.CET1}</p>
          <p>AT1: {result.AT1}</p>
          <p>Tier2: {result.Tier2}</p>
          <p>Total: {result.TotalOwnFunds}</p>

          <div className="btns">
            <button onClick={() => download("excel")}>Excel</button>
            <button onClick={() => download("pdf")}>PDF</button>
          </div>
        </div>
      )}
    </div>
  );
}
