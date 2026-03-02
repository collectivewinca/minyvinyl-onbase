export type ApiConfig = {
  baseUrl: string;
  agentApiKey?: string;
};

export class MinyClient {
  constructor(private readonly config: ApiConfig) {}

  async listStrategies() {
    const response = await fetch(`${this.config.baseUrl}/strategies`);
    if (!response.ok) throw new Error("Failed to list strategies");
    return response.json();
  }

  async strategyDetail(strategyId: string) {
    const response = await fetch(`${this.config.baseUrl}/strategies/${strategyId}`, {
      headers: this.config.agentApiKey ? { "x-agent-api-key": this.config.agentApiKey } : {},
    });
    if (!response.ok) throw new Error("Failed to get strategy detail");
    return response.json();
  }
}
