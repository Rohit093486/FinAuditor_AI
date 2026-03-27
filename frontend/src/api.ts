import type {
  ClassifyLedgerRequest,
  FeedbackRequest,
  FeedbackResponse,
  GenerateFsRequest,
  GenerateFsResponse,
  LedgerClassificationResponse
} from "./types";

const API_BASE = "/api/v1";

async function parseResponse<T>(response: Response): Promise<T> {
  if (!response.ok) {
    const body = await response.text();
    throw new Error(body || `HTTP ${response.status}`);
  }
  return (await response.json()) as T;
}

export async function classifyLedger(
  payload: ClassifyLedgerRequest
): Promise<LedgerClassificationResponse> {
  const response = await fetch(`${API_BASE}/classify-ledger`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });
  return parseResponse<LedgerClassificationResponse>(response);
}

export async function generateFinancialStatement(
  payload: GenerateFsRequest
): Promise<GenerateFsResponse> {
  const response = await fetch(`${API_BASE}/generate-fs`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });
  return parseResponse<GenerateFsResponse>(response);
}

export async function submitFeedback(
  payload: FeedbackRequest
): Promise<FeedbackResponse> {
  const response = await fetch(`${API_BASE}/feedback`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });
  return parseResponse<FeedbackResponse>(response);
}
