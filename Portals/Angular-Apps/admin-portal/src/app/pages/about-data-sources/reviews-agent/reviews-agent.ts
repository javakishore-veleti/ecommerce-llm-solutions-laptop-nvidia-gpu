import { Component } from '@angular/core';
import { LucideAngularModule } from 'lucide-angular';
import {
  Bot,
  Server,
  Database,
  MessageSquare,
  Search,
  Star,
  TrendingUp,
  Cpu,
  ArrowRight,
  Workflow,
  Shield,
  BarChart3,
} from 'lucide-angular';

@Component({
  selector: 'app-ds-reviews-agent',
  standalone: true,
  imports: [LucideAngularModule],
  templateUrl: './reviews-agent.html',
  styleUrl: './reviews-agent.scss',
})
export class ReviewsAgentComponent {
  readonly Bot = Bot;
  readonly Server = Server;
  readonly Database = Database;
  readonly MessageSquare = MessageSquare;
  readonly Search = Search;
  readonly Star = Star;
  readonly TrendingUp = TrendingUp;
  readonly Cpu = Cpu;
  readonly ArrowRight = ArrowRight;
  readonly Workflow = Workflow;
  readonly Shield = Shield;
  readonly BarChart3 = BarChart3;

  agentTools = [
    {
      name: 'AnalyzeSentiment',
      description: 'Classify review sentiment as positive, negative, neutral, or mixed',
      source: 'Customer Service API',
    },
    {
      name: 'ExtractAspects',
      description: 'Identify specific aspects mentioned (quality, fit, shipping, price, durability)',
      source: 'RAG over review corpus',
    },
    {
      name: 'SummarizeReviews',
      description: 'Generate concise summaries from multiple reviews for a product',
      source: 'Customer Service API',
    },
    {
      name: 'DetectFakeReviews',
      description: 'Flag suspicious reviews based on patterns, language, and rating anomalies',
      source: 'Workflows Service API',
    },
    {
      name: 'GenerateResponse',
      description: 'Draft merchant responses to customer reviews (positive and negative)',
      source: 'Customer Service API',
    },
    {
      name: 'TrendAnalysis',
      description: 'Track sentiment trends over time for products or categories',
      source: 'MasterData Service API',
    },
  ];

  capabilities = [
    'Per-review sentiment classification (5-class: very positive to very negative)',
    'Aspect-based sentiment analysis (quality, fit, shipping, price, durability)',
    'Multi-review summarization for product detail pages',
    'Fake/spam review detection and flagging',
    'Automated merchant response drafting',
    'Sentiment trend tracking across products and time periods',
  ];

  dataFlowSteps = [
    'Customer Review',
    'LangChain Agent',
    'Selects analysis tool',
    'Calls Customer Service API',
    'LLM extracts insights',
    'Structured sentiment data',
    'Stored in PostgreSQL + ChromaDB',
  ];

  agentVersions = [
    { name: 'LangChain / LangGraph', description: 'ReAct agent with multi-step review analysis and conditional routing for escalation', status: 'Primary', color: 'indigo' },
    { name: 'AWS Strands SDK', description: 'AWS-native agent with Comprehend integration for large-scale sentiment processing', status: 'Planned', color: 'amber' },
    { name: 'Anthropic Claude SDK', description: 'Claude agent with nuanced sentiment understanding and structured aspect outputs', status: 'Planned', color: 'purple' },
    { name: 'Google Gemini ADK', description: 'Gemini agent with multilingual review analysis and grounding capabilities', status: 'Planned', color: 'emerald' },
  ];
}
