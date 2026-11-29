import { Component } from '@angular/core';
import { NgClass } from '@angular/common';
import { LucideAngularModule } from 'lucide-angular';
import {
  Workflow,
  ArrowRight,
  Download,
  Database,
  Server,
  Layers,
  Cpu,
} from 'lucide-angular';

interface NikeDag {
  seq: number;
  name: string;
  dagId: string;
  description: string;
  trigger: string;
  inputs: string;
  outputs: string;
  tags: string[];
  color: string;
}

@Component({
  selector: 'app-ds-nike-airflow-dags',
  standalone: true,
  imports: [LucideAngularModule, NgClass],
  templateUrl: './airflow-dags.html',
  styleUrl: './airflow-dags.scss',
})
export class NikeAirflowDagsComponent {
  readonly Workflow = Workflow;
  readonly ArrowRight = ArrowRight;
  readonly Download = Download;
  readonly Database = Database;
  readonly Server = Server;
  readonly Layers = Layers;
  readonly Cpu = Cpu;

  sharedPipeline = [
    { label: '#1 Download', color: 'amber' },
    { label: '#2 PostgreSQL Ingest', color: 'blue' },
  ];

  vectorStorePaths = [
    {
      name: 'ChromaDB (local)',
      dags: [
        { label: '#3 Create Collection', color: 'teal' },
        { label: '#4 Generate Embeddings', color: 'emerald' },
      ],
    },
    {
      name: 'PgVector (PostgreSQL)',
      dags: [
        { label: '#5 Generate Embeddings', color: 'purple' },
      ],
    },
  ];

  futureVectorStores = [
    'OpenSearch / AWS OpenSearch Serverless',
    'AWS Bedrock Knowledge Bases',
    'MongoDB Atlas Vector Search',
    'Pinecone',
    'Weaviate',
  ];

  nikeDags: NikeDag[] = [
    {
      seq: 1,
      name: '#1 — Download Nike Dataset',
      dagId: 'nike_products_66k_01_download_dag',
      description: 'Downloads nike_sample_sizes_2026-11-13.csv from HuggingFace to local storage. Creates dataset and dataset_ingest rows in MasterData DB. Verifies file integrity with SHA-256 hash.',
      trigger: 'Manual or scheduled (on new dataset version)',
      inputs: 'HuggingFace dataset URL, target local path from .env',
      outputs: '~/runtime_data/datasets/NikeProducts/2026-11-13-Dataset/nike_sample_sizes_2026-11-13.csv',
      tags: ['nike', 'download', 'huggingface', 'dataset-ingestion'],
      color: 'amber',
    },
    {
      seq: 2,
      name: '#2 — Ingest into PostgreSQL',
      dagId: 'nike_products_66k_02_postgres_ingest_dag',
      description: 'Parses the downloaded CSV, creates the nike_products_66k PostgreSQL schema and nike_products_66k.sizes table, and inserts 66,431 rows. Schema-per-dataset design allows future datasets to have their own isolated schema.',
      trigger: 'Triggered after DAG #1 (nike_products_66k_01_download_dag) succeeds via sensor',
      inputs: 'Local CSV path from dataset_ingest table',
      outputs: 'nike_products_66k.sizes table in PostgreSQL (66,431 rows)',
      tags: ['nike', 'postgresql', 'ingest', 'structured-data'],
      color: 'blue',
    },
    {
      seq: 3,
      name: '#3 — Create ChromaDB Collection',
      dagId: 'nike_products_66k_03_chromadb_collection_dag',
      description: 'Creates (or verifies) the ChromaDB collection "nike_products_66k_products" with the required metadata schema — fields for style_color, product_name, country, price, currency, and stock_level. Collection name is dataset-specific. Does not generate embeddings; only sets up the collection so that DAG #4 can write vectors into it. Idempotent.',
      trigger: 'Triggered after DAG #2 succeeds (parallel path A — runs alongside DAG #5)',
      inputs: 'ChromaDB host/port from .env, collection name, metadata field definitions',
      outputs: 'ChromaDB collection "nike_products_66k_products" (empty, schema-ready)',
      tags: ['nike', 'chromadb', 'schema', 'vector-store'],
      color: 'teal',
    },
    {
      seq: 4,
      name: '#4 — Generate ChromaDB Embeddings',
      dagId: 'nike_products_66k_04_chromadb_embeddings_dag',
      description: 'Reads product data from nike_products_66k.sizes in PostgreSQL, generates embeddings via the configured embedding model and inference server (Ollama, vLLM, or llama.cpp — set in .env), and stores vectors in the ChromaDB "nike_products_66k_products" collection created by DAG #3. Used for local semantic search and RAG pipelines.',
      trigger: 'Triggered after DAG #3 (nike_products_66k_03_chromadb_collection_dag) succeeds via sensor',
      inputs: 'nike_products_66k.sizes table from PostgreSQL, ChromaDB collection from DAG #3',
      outputs: 'ChromaDB collection "nike_products_66k_products" populated with product description embeddings',
      tags: ['nike', 'chromadb', 'embeddings', 'ollama', 'vllm', 'rag'],
      color: 'emerald',
    },
    {
      seq: 5,
      name: '#5 — Generate PgVector Embeddings',
      dagId: 'nike_products_66k_05_pgvector_embeddings_dag',
      description: 'An alternative vector store path to ChromaDB. Generates the same embeddings but stores them in nike_products_66k.product_embeddings table using PgVector extension. PgVector host can be separate from MasterData PostgreSQL (e.g., AWS RDS, Azure, GCP Cloud SQL) — configured via PGVECTOR_* env vars.',
      trigger: 'Triggered after DAG #2 succeeds (parallel path B — runs alongside DAGs #3–#4)',
      inputs: 'nike_products_66k.sizes table from PostgreSQL',
      outputs: 'nike_products_66k.product_embeddings table with vector column in PostgreSQL (PgVector)',
      tags: ['nike', 'pgvector', 'embeddings', 'postgresql', 'cloud-compatible'],
      color: 'purple',
    },
  ];
}
