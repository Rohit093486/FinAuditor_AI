export interface ClassifyLedgerRequest {
  tenant_id: string;
  ledger_name: string;
}

export interface SimilarMapping {
  ledger_name: string;
  category: string;
  score: number;
}

export interface LedgerClassificationResponse {
  tenant_id: string;
  ledger_name: string;
  result: {
    category: string;
    confidence: number;
    explanation: string;
    applied_rules: string[];
    retrieved_examples: SimilarMapping[];
  };
}

export interface GenerateFsRequest {
  tenant_id: string;
  period: string;
  trial_balance: Record<string, unknown>[];
}

export interface GenerateFsResponse {
  tenant_id: string;
  period: string;
  statement: Record<string, unknown>;
}

export interface FeedbackRequest {
  tenant_id: string;
  ledger_name: string;
  predicted_category: string;
  actual_category: string;
  notes?: string;
}

export interface FeedbackResponse {
  status: string;
  message: string;
}
