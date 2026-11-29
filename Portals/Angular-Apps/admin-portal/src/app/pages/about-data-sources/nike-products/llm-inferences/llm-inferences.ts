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
  FileText,
  Table,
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

interface DatasetTable {
  name: string;
  description: string;
  columns: { name: string; type: string; description: string }[];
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
  readonly FileText = FileText;
  readonly Table = Table;

  sections = [
    { id: 'what-is-inference', label: 'What Is LLM Inference?' },
    { id: 'nike-use-cases', label: 'Nike Dataset Inference Use Cases' },
    { id: 'tech-stack', label: 'Tech Stack & Architecture' },
    { id: 'local-model-designs', label: 'Local Model Family Designs' },
    { id: 'workflows', label: 'Data Ingestion Workflows' },
    { id: 'dataset-tables', label: 'Dataset Management Tables' },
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
    { category: 'Local Inference', tools: 'Ollama, vLLM, llama.cpp', purpose: 'Serve GGUF quantized models on RTX 5070 Ti' },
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
      approach: 'Load via Ollama. Use system prompt with Nike schema context. RAG pipeline retrieves relevant size rows from ChromaDB, Mistral generates natural language answer. Best for instruction-following tasks with structured data.',
    },
    {
      family: 'DeepSeek 7B',
      model: 'DeepSeek-V2-Lite / DeepSeek-Coder-7B',
      params: '7B',
      quantization: 'GGUF Q4_K_M (~4.4 GB)',
      vramUsage: '~5.5 GB',
      color: 'emerald',
      useCases: ['SQL query generation from natural language', 'Data analysis scripts', 'Complex reasoning over pricing data'],
      approach: 'Strong at generating SQL queries against the Nike sizes table. User asks "which country has cheapest price for style X?" → DeepSeek generates SQL → executes against PostgreSQL → LLM summarizes result. MoE architecture efficient on GPU.',
    },
    {
      family: 'Llama 3.1 8B',
      model: 'Llama-3.1-8B-Instruct',
      params: '8B',
      quantization: 'GGUF Q4_K_M (~4.9 GB)',
      vramUsage: '~6 GB',
      color: 'blue',
      useCases: ['General product Q&A', 'Multi-step reasoning', 'Report generation'],
      approach: 'Best general-purpose model for the Nike dataset. Use as the primary agent LLM in LangChain. Handles multi-turn conversations about products, generates inventory reports, and supports tool calling for database lookups.',
    },
    {
      family: 'Phi-3 Mini',
      model: 'Phi-3-mini-4k-instruct',
      params: '3.8B',
      quantization: 'GGUF Q4_K_M (~2.4 GB)',
      vramUsage: '~3.5 GB',
      color: 'purple',
      useCases: ['Fast size lookups', 'Simple availability checks', 'Edge/low-latency queries'],
      approach: 'Smallest model — leaves VRAM headroom for large ChromaDB indices. Use for simple, fast queries: "Is style X available in size 10 in US?" Ideal for high-throughput, low-complexity inference where speed matters over depth.',
    },
    {
      family: 'Gemma 2 9B',
      model: 'Gemma-2-9B-it',
      params: '9B',
      quantization: 'GGUF Q4_K_M (~5.5 GB)',
      vramUsage: '~6.5 GB',
      color: 'rose',
      useCases: ['Multilingual product queries', 'Cross-country analysis', 'Embedding generation'],
      approach: 'Strong multilingual capability — useful for Nike data that spans 42 countries with local-language descriptions. Generate embeddings for semantic search across languages. Good for "find similar products" across markets.',
    },
    {
      family: 'Qwen 2.5 7B',
      model: 'Qwen2.5-7B-Instruct',
      params: '7B',
      quantization: 'GGUF Q4_K_M (~4.4 GB)',
      vramUsage: '~5.5 GB',
      color: 'amber',
      useCases: ['Multilingual size queries', 'Asian market analysis', 'Code generation for data pipelines'],
      approach: 'Excellent for Asian market analysis (JP, KR, CN, TW, TH, VN, SG, MY, PH, ID, IN). Strong at generating Python/SQL code for data processing. Use for "analyze Nike pricing trends across Asian markets" type queries.',
    },
  ];

  workflowSteps = [
    { step: '1', label: 'Trigger Airflow DAG', description: 'Manual or scheduled trigger to download nike_sample_sizes_2026-11-13.csv from HuggingFace' },
    { step: '2', label: 'Download to Local Storage', description: 'Save to ~/runtime_data/datasets/NikeProducts/2026-11-13-Dataset/ folder' },
    { step: '3', label: 'Insert dataset Row', description: 'Create entry in dataset table in MasterData DB with metadata (name, source, version, row count)' },
    { step: '4', label: 'Insert dataset_ingest Row', description: 'Record ingestion: storage location (local path), timestamp, file hash, status' },
    { step: '5', label: 'Insert dataset_wf_exec Row', description: 'Link workflow execution ID to dataset, purpose = "download", status tracking' },
    { step: '6', label: 'Load into PostgreSQL', description: 'Parse CSV, create nike_sizes table, insert 66,431 rows into MasterData DB' },
    { step: '7', label: 'Generate Embeddings', description: 'Embed product descriptions via nomic-embed-text, store in ChromaDB for RAG' },
    { step: '8', label: 'Mark Complete', description: 'Update dataset_ingest status to "completed", dataset_wf_exec to "success"' },
  ];

  datasetTables: DatasetTable[] = [
    {
      name: 'dataset',
      description: 'Master registry of all datasets — Nike products, AWS reviews, or any future dataset. One row per dataset version.',
      columns: [
        { name: 'id', type: 'UUID', description: 'Primary key' },
        { name: 'name', type: 'VARCHAR', description: 'Dataset name (e.g., "Nike Products Sizes Sample")' },
        { name: 'source', type: 'VARCHAR', description: 'Source provider (HuggingFace, CartPie, AWS, Kaggle)' },
        { name: 'source_url', type: 'VARCHAR', description: 'Original download URL' },
        { name: 'version', type: 'VARCHAR', description: 'Dataset version (e.g., "2026-11-13")' },
        { name: 'file_name', type: 'VARCHAR', description: 'Original file name (e.g., "nike_sample_sizes_2026-11-13.csv")' },
        { name: 'file_format', type: 'VARCHAR', description: 'CSV, Parquet, JSON, etc.' },
        { name: 'row_count', type: 'INTEGER', description: 'Number of rows in the dataset (e.g., 66431)' },
        { name: 'category', type: 'VARCHAR', description: 'Dataset category (product-catalog, reviews, pricing)' },
        { name: 'description', type: 'TEXT', description: 'Human-readable dataset description' },
        { name: 'status', type: 'VARCHAR', description: 'active, archived, superseded' },
        { name: 'created_at', type: 'TIMESTAMP', description: 'Row creation timestamp' },
        { name: 'updated_at', type: 'TIMESTAMP', description: 'Last update timestamp' },
      ],
    },
    {
      name: 'dataset_ingest',
      description: 'Tracks where each dataset is stored — local disk, AWS S3, Azure Blob, GCP Cloud Storage, file server, or any other location. Multiple rows per dataset if stored in multiple locations.',
      columns: [
        { name: 'id', type: 'UUID', description: 'Primary key' },
        { name: 'dataset_id', type: 'UUID (FK)', description: 'References dataset.id' },
        { name: 'storage_type', type: 'VARCHAR', description: 'local, aws_s3, azure_blob, gcp_storage, file_server, other' },
        { name: 'storage_path', type: 'VARCHAR', description: 'Full path or URI (e.g., ~/runtime_data/datasets/NikeProducts/2026-11-13-Dataset/)' },
        { name: 'bucket_name', type: 'VARCHAR', description: 'S3 bucket / Azure container / GCS bucket (nullable for local)' },
        { name: 'file_hash', type: 'VARCHAR', description: 'SHA-256 hash of the downloaded file for integrity verification' },
        { name: 'file_size_bytes', type: 'BIGINT', description: 'File size in bytes' },
        { name: 'ingested_at', type: 'TIMESTAMP', description: 'When the ingestion completed' },
        { name: 'status', type: 'VARCHAR', description: 'pending, downloading, completed, failed, deleted' },
        { name: 'error_message', type: 'TEXT', description: 'Error details if status = failed' },
        { name: 'created_at', type: 'TIMESTAMP', description: 'Row creation timestamp' },
      ],
    },
    {
      name: 'dataset_wf_exec',
      description: 'Links workflow executions to datasets — tracks which Airflow DAG run processed which dataset, and for what purpose (download, transform, llm_inference, llm_fine_tuning, embedding_generation).',
      columns: [
        { name: 'id', type: 'UUID', description: 'Primary key' },
        { name: 'dataset_id', type: 'UUID (FK)', description: 'References dataset.id' },
        { name: 'dataset_ingest_id', type: 'UUID (FK)', description: 'References dataset_ingest.id (nullable)' },
        { name: 'workflow_name', type: 'VARCHAR', description: 'Airflow DAG name (e.g., "nike_sizes_download_dag")' },
        { name: 'workflow_run_id', type: 'VARCHAR', description: 'Airflow DAG run ID' },
        { name: 'purpose', type: 'VARCHAR', description: 'download, transform, llm_inference, llm_fine_tuning, embedding_generation, validation' },
        { name: 'started_at', type: 'TIMESTAMP', description: 'Workflow execution start time' },
        { name: 'completed_at', type: 'TIMESTAMP', description: 'Workflow execution end time (nullable if running)' },
        { name: 'status', type: 'VARCHAR', description: 'queued, running, success, failed, cancelled' },
        { name: 'output_summary', type: 'TEXT', description: 'Summary of what the workflow produced (e.g., "Downloaded 66431 rows, loaded into nike_sizes table")' },
        { name: 'error_message', type: 'TEXT', description: 'Error details if status = failed' },
        { name: 'created_at', type: 'TIMESTAMP', description: 'Row creation timestamp' },
      ],
    },
  ];

  scrollToSection(id: string): void {
    document.getElementById(id)?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
}
