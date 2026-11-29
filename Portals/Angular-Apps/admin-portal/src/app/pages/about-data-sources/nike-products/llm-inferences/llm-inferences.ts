import { Component } from '@angular/core';
import { NgClass } from '@angular/common';
import { LucideAngularModule } from 'lucide-angular';
import {
  Cpu,
  Brain,
  Database,
  Server,
  ArrowRight,
  Workflow,
  Download,
  Layers,
  BarChart3,
  Search,
  Tag,
  Globe,
  Zap,
  ShoppingBag,
  HardDrive,
  Play,
} from 'lucide-angular';

interface LocalModelInference {
  family: string;
  model: string;
  params: string;
  quantization: string;
  vramUsage: string;
  color: string;
  useCases: string[];
  approach: string;
}

@Component({
  selector: 'app-ds-nike-llm-inferences',
  standalone: true,
  imports: [LucideAngularModule, NgClass],
  templateUrl: './llm-inferences.html',
  styleUrl: './llm-inferences.scss',
})
export class NikeLlmInferencesComponent {
  readonly Cpu = Cpu;
  readonly Brain = Brain;
  readonly Database = Database;
  readonly Server = Server;
  readonly ArrowRight = ArrowRight;
  readonly Workflow = Workflow;
  readonly Download = Download;
  readonly Layers = Layers;
  readonly BarChart3 = BarChart3;
  readonly Search = Search;
  readonly Tag = Tag;
  readonly Globe = Globe;
  readonly Zap = Zap;
  readonly ShoppingBag = ShoppingBag;
  readonly HardDrive = HardDrive;
  readonly Play = Play;

  sections = [
    { id: 'what-is-inference', label: 'What Is LLM Inference?' },
    { id: 'nike-use-cases', label: 'Nike Dataset Inference Use Cases' },
    { id: 'tech-stack', label: 'Tech Stack & Architecture' },
    { id: 'local-model-designs', label: 'Local Model Family Designs' },
    { id: 'workflows', label: 'Data Ingestion Workflows' },
  ];

  nikeUseCases = [
    {
      title: 'Size Availability Summarization',
      icon: this.Tag,
      description: 'A SQL GROUP BY can tell you counts, but not a human-readable narrative. Given a style_color, the LLM reads the 42-country stock_level rows and produces: "Nike Air Max 90 (HQ4307-001) is listed on nike.com as available in US/UK/DE but shows OOS in JP/KR for sizes 10–12 as of Nov 13." The LLM adds context a raw query cannot.',
    },
    {
      title: 'Cross-Country Price Comparison',
      icon: this.Globe,
      description: 'The dataset has prices in 25 local currencies (USD, EUR, GBP, JPY, etc.) but no common-currency column. The LLM normalizes prices to a single currency (e.g., USD) using exchange rates, ranks the 42 countries, and answers: "Style IB1873-001 is cheapest in Turkiye at ~$68 USD equivalent vs $130 in US."',
    },
    {
      title: 'OOS Rate by Country Report',
      icon: this.BarChart3,
      description: 'Generate a per-country OOS breakdown from the scraped snapshot: "At collection time, Australia had 8% of sizes marked OOS, while Singapore had 35% OOS — largest gaps in sizes US 11–13." Based on website-listed stock_level, not warehouse data.',
    },
    {
      title: 'Natural Language Product Search',
      icon: this.Search,
      description: 'Users search in plain English: "lightweight black running shoe under $120 in men\'s size 10." SQL alone can\'t match against free-text descriptions. The LLM + ChromaDB approach embeds product descriptions for semantic matching, then filters on structured fields (price, size, gender, availability) to return ranked results.',
    },
    {
      title: 'GTIN-to-Product Q&A',
      icon: this.ShoppingBag,
      description: 'A retailer scans a barcode (14-digit GTIN) and asks "What is this product and where is it sold?" A SQL lookup returns raw rows, but the LLM joins the sizes table to the products table, aggregates across countries, and responds: "This is Nike Air Force 1 Low, Men\'s size US 10, sold in 38 countries, priced $110–$145 depending on market."',
    },
    {
      title: 'Availability Change Detection (Multi-Snapshot)',
      icon: this.Zap,
      description: 'Requires collecting the Nike dataset at regular intervals (e.g., weekly). With two or more snapshots, the LLM diffs the stock_level values and reports: "Between Nov 6 and Nov 13, 3 styles in France changed from HIGH to OOS across all sizes." Not possible with the single Nov 13 snapshot alone — this is a future capability once periodic Airflow collection is set up.',
    },
  ];

  techStack = [
    { category: 'Data Storage', tools: 'PostgreSQL (structured), ChromaDB (embeddings)', purpose: 'Store 66K size rows + product embeddings for RAG' },
    { category: 'Local Inference', tools: 'Ollama, vLLM, llama.cpp, TGI', purpose: 'Serve GGUF/GPTQ quantized models on RTX 5070 Ti — inference server is configurable via .env' },
    { category: 'Agent Framework', tools: 'LangChain, LangGraph, Strands SDK', purpose: 'Orchestrate tool calls between LLM and data sources' },
    { category: 'Embedding Model', tools: 'nomic-embed-text, all-MiniLM-L6-v2', purpose: 'Generate product description vectors for semantic search' },
    { category: 'Workflow Orchestration', tools: 'Apache Airflow', purpose: 'Schedule dataset downloads, ingestion, and LLM batch jobs' },
    { category: 'Monitoring', tools: 'Prometheus + Grafana, Jaeger', purpose: 'Track inference latency, token throughput, GPU utilization' },
    { category: 'API Layer', tools: 'FastAPI microservices', purpose: 'Expose inference endpoints at :8001–:8004' },
    { category: 'Quantization', tools: 'GGUF Q4_K_M via llama.cpp', purpose: 'Compress 7B models to ~4.5 GB for 12 GB VRAM' },
  ];

  architecturePatterns = [
    { name: 'RAG (Retrieval-Augmented Generation)', description: 'Embed Nike size/product data in ChromaDB, retrieve relevant rows, feed to LLM for grounded answers' },
    { name: 'Tool-Calling Agent', description: 'LLM decides which tool to call (SQL query, vector search, API call) based on user question' },
    { name: 'Structured Output', description: 'Force LLM to return JSON with specific fields (price, stock_level, country) for downstream processing' },
    { name: 'Chain-of-Thought Prompting', description: 'Multi-step reasoning: first identify product, then lookup sizes, then compare prices, then summarize' },
    { name: 'Batch Inference Pipeline', description: 'Process all 66K rows through LLM for bulk enrichment (e.g., generate size recommendations per product)' },
  ];

  localModelDesigns: LocalModelInference[] = [
    {
      family: 'Mistral 7B',
      model: 'Mistral-7B-Instruct-v0.3',
      params: '7B',
      quantization: 'GGUF Q4_K_M (~4.4 GB)',
      vramUsage: '~5.5 GB',
      color: 'indigo',
      useCases: ['Price comparison queries', 'Size availability summaries', 'Structured JSON extraction'],
      approach: 'Serve via Ollama, vLLM, or llama.cpp (configurable). Use system prompt with Nike schema context. RAG pipeline retrieves relevant size rows from ChromaDB, Mistral generates natural language answer. Best for instruction-following tasks with structured data.',
    },
    {
      family: 'DeepSeek 7B',
      model: 'DeepSeek-V2-Lite / DeepSeek-Coder-7B',
      params: '7B',
      quantization: 'GGUF Q4_K_M (~4.4 GB)',
      vramUsage: '~5.5 GB',
      color: 'emerald',
      useCases: ['SQL query generation from natural language', 'Data analysis scripts', 'Complex reasoning over pricing data'],
      approach: 'Serve via Ollama, vLLM, or llama.cpp. Strong at generating SQL queries against the Nike sizes table. User asks "which country has cheapest price for style X?" → DeepSeek generates SQL → executes against PostgreSQL → LLM summarizes result. MoE architecture efficient on GPU.',
    },
    {
      family: 'Llama 3.1 8B',
      model: 'Llama-3.1-8B-Instruct',
      params: '8B',
      quantization: 'GGUF Q4_K_M (~4.9 GB)',
      vramUsage: '~6 GB',
      color: 'blue',
      useCases: ['General product Q&A', 'Multi-step reasoning', 'Report generation'],
      approach: 'Serve via Ollama, vLLM, or llama.cpp. Best general-purpose model for the Nike dataset. Use as the primary agent LLM in LangChain. Handles multi-turn conversations about products, generates inventory reports, and supports tool calling for database lookups.',
    },
    {
      family: 'Phi-3 Mini',
      model: 'Phi-3-mini-4k-instruct',
      params: '3.8B',
      quantization: 'GGUF Q4_K_M (~2.4 GB)',
      vramUsage: '~3.5 GB',
      color: 'purple',
      useCases: ['Fast size lookups', 'Simple availability checks', 'Edge/low-latency queries'],
      approach: 'Serve via Ollama, vLLM, or llama.cpp. Smallest model — leaves VRAM headroom for large ChromaDB indices. Use for simple, fast queries: "Is style X available in size 10 in US?" Ideal for high-throughput, low-complexity inference where speed matters over depth.',
    },
    {
      family: 'Gemma 2 9B',
      model: 'Gemma-2-9B-it',
      params: '9B',
      quantization: 'GGUF Q4_K_M (~5.5 GB)',
      vramUsage: '~6.5 GB',
      color: 'rose',
      useCases: ['Multilingual product queries', 'Cross-country analysis', 'Embedding generation'],
      approach: 'Serve via Ollama, vLLM, or llama.cpp. Strong multilingual capability — useful for Nike data that spans 42 countries with local-language descriptions. Generate embeddings for semantic search across languages. Good for "find similar products" across markets.',
    },
    {
      family: 'Qwen 2.5 7B',
      model: 'Qwen2.5-7B-Instruct',
      params: '7B',
      quantization: 'GGUF Q4_K_M (~4.4 GB)',
      vramUsage: '~5.5 GB',
      color: 'amber',
      useCases: ['Multilingual size queries', 'Asian market analysis', 'Code generation for data pipelines'],
      approach: 'Serve via Ollama, vLLM, or llama.cpp. Excellent for Asian market analysis (JP, KR, CN, TW, TH, VN, SG, MY, PH, ID, IN). Strong at generating Python/SQL code for data processing. Use for "analyze Nike pricing trends across Asian markets" type queries.',
    },
  ];

  airflowDags = [
    { dagId: 'nike_sizes_download_dag', label: '#1 — Download CSV from HuggingFace', description: 'Downloads nike_sample_sizes_2026-11-13.csv to ~/runtime_data/datasets/NikeProducts/2026-11-13-Dataset/. Creates dataset and dataset_ingest rows in MasterData DB.', color: 'amber' },
    { dagId: 'nike_sizes_postgres_ingest_dag', label: '#2 — Ingest into PostgreSQL', description: 'Parses CSV, creates nike_sizes table, inserts 66,431 rows into MasterData PostgreSQL DB.', color: 'blue' },
    { dagId: 'nike_chromadb_collection_dag', label: '#3 — Create ChromaDB Collection', description: 'Creates the ChromaDB collection "nike_products" with metadata schema (style_color, product_name, country, price, currency, stock_level). Idempotent — skips if collection exists.', color: 'teal' },
    { dagId: 'nike_chromadb_embeddings_dag', label: '#4 — Generate ChromaDB Embeddings', description: 'Generates embeddings via the configured embedding model and inference server (Ollama, vLLM, or llama.cpp — set in .env), stores vectors in the ChromaDB collection created by DAG #3. Used for semantic search and RAG.', color: 'emerald' },
    { dagId: 'nike_pgvector_embeddings_dag', label: '#5 — Generate PgVector Embeddings', description: 'Generates same embeddings, stores in PgVector extension in PostgreSQL. Runs in parallel with DAGs #3–#4. Supports local, AWS RDS, Azure, or GCP — configured via .env.', color: 'purple' },
  ];

  scrollToSection(id: string): void {
    document.getElementById(id)?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
}
