import { Component } from '@angular/core';
import { LucideAngularModule } from 'lucide-angular';
import {
  Bot,
  Server,
  Database,
  ShoppingBag,
  Search,
  Tag,
  FileText,
  Cpu,
  ArrowRight,
  Workflow,
  Shield,
  Layers,
} from 'lucide-angular';

@Component({
  selector: 'app-ds-product-agent',
  standalone: true,
  imports: [LucideAngularModule],
  templateUrl: './product-agent.html',
  styleUrl: './product-agent.scss',
})
export class ProductAgentComponent {
  readonly Bot = Bot;
  readonly Server = Server;
  readonly Database = Database;
  readonly ShoppingBag = ShoppingBag;
  readonly Search = Search;
  readonly Tag = Tag;
  readonly FileText = FileText;
  readonly Cpu = Cpu;
  readonly ArrowRight = ArrowRight;
  readonly Workflow = Workflow;
  readonly Shield = Shield;
  readonly Layers = Layers;

  agentTools = [
    {
      name: 'EnrichProduct',
      description: 'Generate SEO-optimized product descriptions from raw catalog data',
      source: 'MasterData Service API',
    },
    {
      name: 'CategorizeProduct',
      description: 'Auto-classify products into taxonomy categories using LLM reasoning',
      source: 'MasterData Service API',
    },
    {
      name: 'ExtractAttributes',
      description: 'Parse unstructured product text into structured attributes (size, color, material)',
      source: 'RAG over product catalog',
    },
    {
      name: 'GenerateTags',
      description: 'Create searchable tags and keywords from product title and description',
      source: 'MasterData Service API',
    },
    {
      name: 'CompareProducts',
      description: 'Semantic similarity search to find related or duplicate products',
      source: 'ChromaDB Vector Store',
    },
    {
      name: 'ValidateListing',
      description: 'Check product listings for missing fields, inconsistencies, or policy violations',
      source: 'Workflows Service API',
    },
  ];

  capabilities = [
    'Bulk product description generation from raw catalog data',
    'Automated taxonomy classification (category, subcategory, type)',
    'Attribute extraction from unstructured text (size, color, material, gender)',
    'SEO keyword and tag generation for product listings',
    'Duplicate and near-duplicate product detection',
    'Listing quality validation and completeness scoring',
  ];

  dataFlowSteps = [
    'Raw Product Data',
    'LangChain Agent',
    'Selects enrichment tool',
    'Calls MasterData API',
    'LLM generates structured output',
    'Enriched catalog entry',
    'Stored in PostgreSQL + ChromaDB',
  ];

  agentVersions = [
    { name: 'LangChain / LangGraph', description: 'ReAct agent with tool calling for multi-step product enrichment pipelines', status: 'Primary', color: 'indigo' },
    { name: 'AWS Strands SDK', description: 'AWS-native agent with SageMaker integration for large-scale catalog processing', status: 'Planned', color: 'amber' },
    { name: 'Anthropic Claude SDK', description: 'Claude agent with structured outputs for high-accuracy attribute extraction', status: 'Planned', color: 'purple' },
    { name: 'Google Gemini ADK', description: 'Gemini agent with multimodal support for image-based product analysis', status: 'Planned', color: 'emerald' },
  ];
}
