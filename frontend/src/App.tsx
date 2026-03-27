import { FormEvent, useState } from "react";

import { classifyLedger, generateFinancialStatement, submitFeedback } from "./api";
import type {
  FeedbackResponse,
  GenerateFsResponse,
  LedgerClassificationResponse
} from "./types";

type BusyState = "idle" | "classifying" | "generating_fs" | "sending_feedback";

export default function App() {
  const [tenantId, setTenantId] = useState("tenant-acme");
  const [ledgerName, setLedgerName] = useState("Prepaid Insurance");
  const [period, setPeriod] = useState("2025-26");
  const [predictedCategory, setPredictedCategory] = useState("Current Asset");
  const [actualCategory, setActualCategory] = useState("Expense");
  const [notes, setNotes] = useState("");

  const [busyState, setBusyState] = useState<BusyState>("idle");
  const [error, setError] = useState<string>("");
  const [classificationResult, setClassificationResult] =
    useState<LedgerClassificationResponse | null>(null);
  const [fsResult, setFsResult] = useState<GenerateFsResponse | null>(null);
  const [feedbackResult, setFeedbackResult] = useState<FeedbackResponse | null>(null);

  async function handleClassify(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setFeedbackResult(null);
    setBusyState("classifying");
    try {
      const response = await classifyLedger({
        tenant_id: tenantId.trim(),
        ledger_name: ledgerName.trim()
      });
      setClassificationResult(response);
      setPredictedCategory(response.result.category);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Unknown error while classifying.");
    } finally {
      setBusyState("idle");
    }
  }

  async function handleGenerateFs(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setBusyState("generating_fs");
    try {
      const response = await generateFinancialStatement({
        tenant_id: tenantId.trim(),
        period: period.trim(),
        trial_balance: []
      });
      setFsResult(response);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Unknown error while generating statement.");
    } finally {
      setBusyState("idle");
    }
  }

  async function handleFeedback(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setBusyState("sending_feedback");
    try {
      const response = await submitFeedback({
        tenant_id: tenantId.trim(),
        ledger_name: ledgerName.trim(),
        predicted_category: predictedCategory.trim(),
        actual_category: actualCategory.trim(),
        notes: notes.trim() || undefined
      });
      setFeedbackResult(response);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Unknown error while sending feedback.");
    } finally {
      setBusyState("idle");
    }
  }

  return (
    <div className="page">
      <header>
        <h1>Financial Intelligence Platform</h1>
        <p>CoA Classification, Statement Generation, and Feedback Loop</p>
      </header>

      <section className="card">
        <h2>Classify Ledger</h2>
        <form onSubmit={handleClassify}>
          <label>
            Tenant ID
            <input value={tenantId} onChange={(e) => setTenantId(e.target.value)} required />
          </label>
          <label>
            Ledger Name
            <input value={ledgerName} onChange={(e) => setLedgerName(e.target.value)} required />
          </label>
          <button type="submit" disabled={busyState !== "idle"}>
            {busyState === "classifying" ? "Classifying..." : "Classify"}
          </button>
        </form>
      </section>

      {classificationResult && (
        <section className="card result">
          <h2>Classification Result</h2>
          <p>
            <strong>Category:</strong> {classificationResult.result.category}
          </p>
          <p>
            <strong>Confidence:</strong> {classificationResult.result.confidence}
          </p>
          <p>
            <strong>Explanation:</strong> {classificationResult.result.explanation}
          </p>
          <p>
            <strong>Rules:</strong> {classificationResult.result.applied_rules.join(", ")}
          </p>
        </section>
      )}

      <section className="card">
        <h2>Generate Financial Statement</h2>
        <form onSubmit={handleGenerateFs}>
          <label>
            Period
            <input value={period} onChange={(e) => setPeriod(e.target.value)} required />
          </label>
          <button type="submit" disabled={busyState !== "idle"}>
            {busyState === "generating_fs" ? "Generating..." : "Generate"}
          </button>
        </form>
      </section>

      {fsResult && (
        <section className="card result">
          <h2>Statement Output</h2>
          <pre>{JSON.stringify(fsResult.statement, null, 2)}</pre>
        </section>
      )}

      <section className="card">
        <h2>Submit Feedback</h2>
        <form onSubmit={handleFeedback}>
          <label>
            Predicted Category
            <input
              value={predictedCategory}
              onChange={(e) => setPredictedCategory(e.target.value)}
              required
            />
          </label>
          <label>
            Actual Category
            <input value={actualCategory} onChange={(e) => setActualCategory(e.target.value)} required />
          </label>
          <label>
            Notes
            <textarea value={notes} onChange={(e) => setNotes(e.target.value)} rows={3} />
          </label>
          <button type="submit" disabled={busyState !== "idle"}>
            {busyState === "sending_feedback" ? "Submitting..." : "Submit Feedback"}
          </button>
        </form>
      </section>

      {feedbackResult && (
        <section className="card result">
          <h2>Feedback Status</h2>
          <p>
            <strong>{feedbackResult.status}</strong>: {feedbackResult.message}
          </p>
        </section>
      )}

      {error && (
        <section className="card error">
          <h2>Error</h2>
          <p>{error}</p>
        </section>
      )}
    </div>
  );
}
