import { Component } from '@angular/core';
import { LucideAngularModule, Search, Brain, Database, Server, Layers, ArrowRight, Zap, GitBranch } from 'lucide-angular';

@Component({
  selector: 'app-ds-intelligent-search',
  imports: [LucideAngularModule],
  templateUrl: './intelligent-search.html',
  styleUrl: './intelligent-search.scss',
})
export class IntelligentSearch {
  readonly SearchIcon = Search;
  readonly BrainIcon = Brain;
  readonly DatabaseIcon = Database;
  readonly ServerIcon = Server;
  readonly LayersIcon = Layers;
  readonly ArrowRightIcon = ArrowRight;
  readonly ZapIcon = Zap;
  readonly GitBranchIcon = GitBranch;

  agentVersions = [
    { name: 'LangChain / LangGraph', description: 'ReAct agent with tool calling, LangGraph for multi-step search workflows and conditional routing', status: 'Primary', color: 'indigo' },
    { name: 'AWS Strands SDK', description: 'AWS-native agent framework with built-in tool use, model routing, and observability', status: 'Planned', color: 'amber' },
    { name: 'Anthropic Claude SDK', description: 'Claude agent SDK with native tool use, computer use, and structured outputs', status: 'Planned', color: 'purple' },
    { name: 'Google Gemini ADK', description: 'Gemini Agent Development Kit with grounding, function calling, and multimodal search', status: 'Planned', color: 'emerald' },
  ];

  capabilities = [
    'Natural language query understanding ("gift for dad who loves fishing")',
    'Intent classification: browsing vs buying vs comparing',
    'Attribute extraction from conversational queries',
    'Semantic product search via ChromaDB vector store',
    'Cross-sell and upsell recommendations based on context',
    'Size/fit guidance from review analysis',
    'Multi-category search with relevance ranking',
  ];

  tools = [
    { name: 'SemanticSearch', description: 'Vector similarity search over product embeddings in ChromaDB', source: 'ChromaDB Vector Store' },
    { name: 'CategoryFilter', description: 'Filter products by category, price range, brand, attributes', source: 'MasterData Service API' },
    { name: 'ReviewSummary', description: 'Retrieve aggregated review sentiment and highlights per product', source: 'Customer Service API' },
    { name: 'SimilarProducts', description: 'Find visually or semantically similar products via embeddings', source: 'ChromaDB Vector Store' },
    { name: 'PriceCompare', description: 'Compare pricing across product variants and bundles', source: 'MasterData Service API' },
    { name: 'AvailabilityCheck', description: 'Check real-time stock across warehouses/countries (US, CA, MX)', source: 'MasterData Service API' },
  ];
}
