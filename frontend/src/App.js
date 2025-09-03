// frontend/src/App.js
import React, { useEffect, useState } from "react";
import axios from "axios";
import Papa from "papaparse";
import "./App.css";

function App() {
  const [payload, setPayload] = useState({ fraud: [], churn: [], maintenance: [] });
  const [streamConnected, setStreamConnected] = useState(false);

  // fetch aggregated snapshot
  const fetchSnapshot = async () => {
    try {
      const res = await axios.get("http://127.0.0.1:8004/dashboard/alerts");
      setPayload(res.data);
    } catch (err) {
      console.error("snapshot fetch error", err);
    }
  };

  useEffect(() => {
    fetchSnapshot();
    // connect to SSE stream
    const evtSource = new EventSource("http://127.0.0.1:8004/dashboard/stream");
    evtSource.onopen = () => setStreamConnected(true);
    evtSource.onmessage = (e) => {
      try {
        const data = JSON.parse(e.data);
        setPayload(data);
      } catch (err) {
        console.error("stream parse error", err);
      }
    };
    evtSource.onerror = () => {
      setStreamConnected(false);
      // keep snapshot polling as fallback
    };
    return () => {
      evtSource.close();
    };
  }, []);

  // helper to export CSV
  const exportCSV = (key) => {
    const data = payload[key] || [];
    if (data.length === 0) {
      alert("No records to export for " + key);
      return;
    }
    const csv = Papa.unparse(data);
    const blob = new Blob([csv], { type: "text/csv;charset=utf-8;" });
    const link = document.createElement("a");
    const url = URL.createObjectURL(blob);
    link.href = url;
    link.download = `${key}_alerts.csv`;
    link.click();
    URL.revokeObjectURL(url);
  };

  // helper to post test records to services
  const postTest = async (service) => {
    try {
      if (service === "fraud") {
        await axios.post("http://127.0.0.1:8001/check", {
          transaction_id: "tx_" + Date.now(),
          subscriber_id: "sub_" + Math.floor(Math.random() * 9000 + 100),
          amount: Math.floor(Math.random() * 20000),
          calls: Math.floor(Math.random() * 20),
        });
      } else if (service === "churn") {
        await axios.post("http://127.0.0.1:8002/predict", {
          subscriber_id: "sub_" + Math.floor(Math.random() * 9000 + 100),
          calls: Math.floor(Math.random() * 50),
          complaints: Math.floor(Math.random() * 5),
          avg_usage: Math.floor(Math.random() * 100),
        });
      } else if (service === "maintenance") {
        await axios.post("http://127.0.0.1:8003/check", {
          device_id: "dev_" + Math.floor(Math.random() * 900 + 100),
          temperature: Math.floor(Math.random() * 120),
          errors: Math.floor(Math.random() * 6),
        });
      }
      // after posting one sample, fetch snapshot quickly
      setTimeout(fetchSnapshot, 500);
    } catch (err) {
      console.error("post test error", err);
      alert("Error posting test record. Check if service is running.");
    }
  };

  return (
    <div style={{ padding: 20, fontFamily: "Arial, sans-serif" }}>
      <h1>Vodacom Lesotho AI Suite — Dashboard</h1>
      <p>Stream connected: {streamConnected ? "✅" : "❌ (using snapshots)"}</p>

      <div style={{ display: "flex", gap: 20 }}>
        {/* Fraud */}
        <div style={{ flex: 1, border: "1px solid #ddd", padding: 12, borderRadius: 6 }}>
          <h3>Fraud Alerts</h3>
          <button onClick={() => postTest("fraud")}>Send random fraud test</button>{" "}
          <button onClick={() => exportCSV("fraud")}>Export CSV</button>
          <ul>
            {(payload.fraud || []).slice(0, 10).map((r) => (
              <li key={r.id || r.transaction_id}>
                <strong>{r.subscriber_id}</strong> — amount {r.amount} — score {Number(r.anomaly_score).toFixed(2)} — {r.reason} — {r.ts}
              </li>
            ))}
          </ul>
        </div>

        {/* Churn */}
        <div style={{ flex: 1, border: "1px solid #ddd", padding: 12, borderRadius: 6 }}>
          <h3>Churn Alerts</h3>
          <button onClick={() => postTest("churn")}>Send random churn test</button>{" "}
          <button onClick={() => exportCSV("churn")}>Export CSV</button>
          <ul>
            {(payload.churn || []).slice(0, 10).map((r) => (
              <li key={r.id}>
                <strong>{r.subscriber_id}</strong> — churn_prob {Number(r.churn_prob).toFixed(2)} — avg_usage {r.avg_usage} — {r.ts}
              </li>
            ))}
          </ul>
        </div>

        {/* Maintenance */}
        <div style={{ flex: 1, border: "1px solid #ddd", padding: 12, borderRadius: 6 }}>
          <h3>Maintenance Alerts</h3>
          <button onClick={() => postTest("maintenance")}>Send random maintenance test</button>{" "}
          <button onClick={() => exportCSV("maintenance")}>Export CSV</button>
          <ul>
            {(payload.maintenance || []).slice(0, 10).map((r) => (
              <li key={r.id}>
                <strong>{r.device_id}</strong> — temp {r.temperature}° — errors {r.errors} — predicted_failure: {String(r.predicted_failure)} — {r.ts}
              </li>
            ))}
          </ul>
        </div>
      </div>
    </div>
  );
}

export default App;