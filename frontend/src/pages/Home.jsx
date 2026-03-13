import { useState, useEffect } from "react";
import API from "../api";

export default function Home() {
  const [bp, setBp] = useState("");
  const [sugar, setSugar] = useState("");
  const [result, setResult] = useState("");

  const submitData = async () => {
    const token = localStorage.getItem("token");

    const res = await API.post(
      "/predict",
      { bp, sugar },
      { headers: { Authorization: `Bearer ${token}` } }
    );

    setResult(res.data.risk);
  };

  return (
    <div className="min-h-screen bg-gray-100 p-10">
      <h1 className="text-3xl font-bold mb-6">Health Dashboard</h1>

      <div className="bg-white p-6 rounded shadow-md w-96">
        <input
          placeholder="Blood Pressure"
          className="w-full border p-2 mb-3"
          onChange={(e) => setBp(e.target.value)}
        />

        <input
          placeholder="Sugar Level"
          className="w-full border p-2 mb-3"
          onChange={(e) => setSugar(e.target.value)}
        />

        <button
          onClick={submitData}
          className="w-full bg-purple-600 text-white p-2 rounded"
        >
          Predict Risk
        </button>

        {result && (
          <h2 className="mt-4 text-xl font-bold">
            Risk Score: {result}
          </h2>
        )}
      </div>
    </div>
  );
}