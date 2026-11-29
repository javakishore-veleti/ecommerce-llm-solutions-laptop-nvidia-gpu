import { Component } from '@angular/core';
import { NgClass } from '@angular/common';
import { LucideAngularModule } from 'lucide-angular';
import {
  Download,
  ExternalLink,
  Database,
  Star,
  ShoppingCart,
  MessageSquare,
  Brain,
  Tag,
  BookOpen,
  Zap,
} from 'lucide-angular';

export interface DatasetSource {
  name: string;
  provider: string;
  url: string;
  description: string;
  format: string;
  size: string;
  useCase: string;
  license: string;
  llmApproach: string;
}

export interface DatasetCategory {
  id: string;
  title: string;
  icon: any;
  color: string;
  expanded: boolean;
  sources: DatasetSource[];
}

export interface FreeApi {
  name: string;
  rateLimit: string;
  description: string;
  url: string;
}

@Component({
  selector: 'app-ds-downloading-datasets',
  standalone: true,
  imports: [NgClass, LucideAngularModule],
  templateUrl: './downloading-datasets.html',
  styleUrl: './downloading-datasets.scss',
})
export class DownloadingDatasetsComponent {
  readonly Download = Download;
  readonly ExternalLink = ExternalLink;
  readonly Database = Database;
  readonly StarIcon = Star;
  readonly ShoppingCartIcon = ShoppingCart;
  readonly MessageSquareIcon = MessageSquare;
  readonly BrainIcon = Brain;
  readonly TagIcon = Tag;
  readonly BookOpenIcon = BookOpen;
  readonly ZapIcon = Zap;

  categories: DatasetCategory[] = [
    {
      id: 'reviews-sentiment',
      title: 'Product Reviews & Sentiment',
      icon: Star,
      color: 'amber',
      expanded: true,
      sources: [
        {
          name: 'Amazon Product Reviews',
          provider: 'HuggingFace',
          url: 'https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023',
          description: '233M+ product reviews spanning multiple categories from Amazon.',
          format: 'JSON / Parquet',
          size: '~34 GB',
          useCase: 'Review summarization, sentiment analysis, aspect-based opinion mining.',
          license: 'CC BY 4.0',
          llmApproach:
            'Fine-tune a 7B model (Mistral / Llama-3 / DeepSeek) with QLoRA + Unsloth on a sampled 100K English subset. Export to GGUF for Ollama local inference, or deploy via AWS Bedrock / HuggingFace Inference API for production.',
        },
        {
          name: 'Yelp Reviews',
          provider: 'HuggingFace',
          url: 'https://huggingface.co/datasets/Yelp/yelp_review_full',
          description: 'Full-star Yelp reviews covering restaurants, services, and more.',
          format: 'JSON',
          size: '~196 MB',
          useCase: 'Sentiment classification (1–5 stars), review quality scoring.',
          license: 'Yelp Dataset License',
          llmApproach:
            'Train a small classifier head on top of a frozen Ollama-served embedding model. Use LangChain to build a pipeline that scores incoming reviews and routes low-star feedback to support queues.',
        },
        {
          name: 'Multi-Domain Sentiment',
          provider: 'HuggingFace',
          url: 'https://huggingface.co/datasets/mteb/amazon_reviews_multi',
          description: 'Multi-language product reviews across six languages and multiple domains. Filter to English subset for this project.',
          format: 'JSON',
          size: '~600 MB (English subset ~100 MB)',
          useCase: 'Sentiment classification. Use English-only subset unless building multilingual model.',
          license: 'CC BY 4.0',
          llmApproach:
            'Filter to English rows only. QLoRA fine-tune Mistral-7B or DeepSeek-7B with Unsloth for sentiment classification. Embed into ChromaDB for similarity-based sentiment retrieval.',
        },
        {
          name: 'AWS Product Reviews (English)',
          provider: 'HuggingFace',
          url: 'https://huggingface.co/datasets/amazon_us_reviews',
          description: 'Large-scale Amazon US product reviews in English. Multiple product categories with star ratings, review text, and metadata.',
          format: 'Parquet / TSV',
          size: '~20 GB (sample subsets available)',
          useCase: 'Review summarization, sentiment analysis, product recommendation training.',
          license: 'Amazon License',
          llmApproach:
            'Sample 50K–100K English reviews. QLoRA fine-tune Llama-3.1-8B or Mistral-7B with Unsloth for review summarization. Build a LangChain RAG pipeline with ChromaDB for review-based product QA. Serve via Ollama locally or AWS Bedrock for production.',
        },
      ],
    },
    {
      id: 'product-catalogs',
      title: 'eCommerce Product Catalogs',
      icon: ShoppingCart,
      color: 'indigo',
      expanded: false,
      sources: [
        {
          name: 'Amazon Product Metadata (UCSD)',
          provider: 'HuggingFace',
          url: 'https://huggingface.co/datasets/McAuley-Lab/Amazon-C4',
          description: '15M+ product listings with titles, descriptions, images, and metadata.',
          format: 'JSON / Parquet',
          size: '~5 GB',
          useCase: 'Product description generation, semantic search, catalog enrichment.',
          license: 'CC BY 4.0',
          llmApproach:
            'QLoRA fine-tune Mistral-7B or DeepSeek-7B with Unsloth on description-generation pairs. Build a ChromaDB vector store for hybrid search (BM25 + semantic) via LangChain RAG. Serve locally via Ollama or via cloud (Bedrock, Vertex, Claude API).',
        },
        {
          name: 'Nike Products Sample',
          provider: 'HuggingFace',
          url: 'https://huggingface.co/datasets/votiakov/nike-products-sample',
          description: 'Sample Nike product catalog with titles, descriptions, prices, images, and categories. Good for quick prototyping before scaling to the full dataset.',
          format: 'JSON / Parquet',
          size: '~5 MB',
          useCase: 'Product description generation, catalog enrichment, semantic search prototyping.',
          license: 'CC BY 4.0',
          llmApproach:
            'Ideal small dataset for rapid prototyping. QLoRA fine-tune Phi-3-mini or Mistral-7B with Unsloth on product title → description pairs. Build a ChromaDB vector store for semantic search. Test with Ollama locally, then compare against Claude API or AWS Bedrock for quality benchmarking.',
        },
        {
          name: 'Nike Full Product Catalog (CartPie)',
          provider: 'CartPie',
          url: 'https://cartpie.com/datasets/nike',
          description: '460,000+ listings of 57,000+ products across 42 countries with 3,900,000+ sizes. The most comprehensive Nike product dataset available.',
          format: 'CSV / JSON',
          size: 'Large (460K+ listings)',
          useCase: 'Multi-country catalog enrichment, size/fit recommendation, pricing analysis, product description generation at scale.',
          license: 'CartPie License',
          llmApproach:
            'Filter to English-language listings. QLoRA fine-tune Mistral-7B or Llama-3.1-8B with Unsloth on product title → description pairs across categories. Build a ChromaDB vector store with multi-country product embeddings for cross-market semantic search. Train a size recommendation model using the 3.9M+ size records. Serve via Ollama locally or deploy to AWS Bedrock for production.',
        },
        {
          name: 'Instacart Market Basket',
          provider: 'Kaggle',
          url: 'https://www.kaggle.com/datasets/psparks/instacart-market-basket-analysis',
          description: '3.4M anonymized orders with product sequences and reorder patterns.',
          format: 'CSV',
          size: '~1 GB',
          useCase: 'Product recommendation, next-basket prediction, affinity analysis.',
          license: 'Instacart Non-Commercial',
          llmApproach:
            'Build a LangChain agent that uses order-sequence embeddings stored in ChromaDB to recommend complementary products. Fine-tune a small GPT-2 variant on order sequences for next-item generation.',
        },
        {
          name: 'Brazilian eCommerce (Olist)',
          provider: 'Kaggle',
          url: 'https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce',
          description: '100K real orders from a Brazilian marketplace with full order lifecycle.',
          format: 'CSV',
          size: '~50 MB',
          useCase: 'End-to-end pipeline practice: order status prediction, NLP on reviews.',
          license: 'CC BY 4.0',
          llmApproach:
            'Ideal starter dataset. Use Ollama locally to summarize customer reviews, build a LangChain QA chain over order CSVs, and prototype a ChromaDB-backed product FAQ bot.',
        },
        {
          name: 'Wayfair WANDS',
          provider: 'HuggingFace',
          url: 'https://huggingface.co/datasets/wayfair/wands',
          description: '42K query-product pairs with relevance labels from Wayfair search logs.',
          format: 'JSON',
          size: '~50 MB',
          useCase: 'Search relevance ranking, query understanding, product retrieval.',
          license: 'CC BY 4.0',
          llmApproach:
            'Fine-tune a bi-encoder (MiniLM or E5-small) on query-product relevance pairs using QLoRA. Store product embeddings in ChromaDB and use LangChain to re-rank results for a local search demo.',
        },
        {
          name: 'eBay ML Dataset',
          provider: 'Kaggle',
          url: 'https://www.kaggle.com/datasets/PromptCloudHQ/ebay-products',
          description: '1M+ eBay product listings with titles, prices, and category labels.',
          format: 'CSV',
          size: '~500 MB',
          useCase: 'Catalog enrichment, title optimization, price prediction classification.',
          license: 'CC BY-SA 4.0',
          llmApproach:
            'QLoRA fine-tune a Llama-3-8B on listing title → enhanced description pairs with Unsloth. Export GGUF and serve via Ollama for a real-time listing enrichment API.',
        },
        {
          name: 'Flipkart Products',
          provider: 'Kaggle',
          url: 'https://www.kaggle.com/datasets/PromptCloudHQ/flipkart-products',
          description: '20K+ Flipkart product listings with descriptions and specifications.',
          format: 'CSV',
          size: '~75 MB',
          useCase: 'Product description generation, spec extraction, category tagging.',
          license: 'CC BY-SA 4.0',
          llmApproach:
            'Small enough to fine-tune rapidly with Unsloth QLoRA on a single GPU. Build a LangChain chain that takes raw specs and generates polished marketing copy using an Ollama-served GGUF model.',
        },
      ],
    },
    {
      id: 'customer-support',
      title: 'Customer Support',
      icon: MessageSquare,
      color: 'emerald',
      expanded: false,
      sources: [
        {
          name: 'Bitext Support Dataset',
          provider: 'HuggingFace',
          url: 'https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset',
          description: '27K intent-response pairs covering 27 customer service intents.',
          format: 'JSON / Parquet',
          size: '~15 MB',
          useCase: 'Customer support chatbot training, intent classification.',
          license: 'CC BY 4.0',
          llmApproach:
            'QLoRA fine-tune Mistral-7B-Instruct or Llama-3.1-8B with Unsloth on intent-response pairs. Export to GGUF for Ollama local serving. Build a LangChain/LangGraph agent with ChromaDB intent embeddings. Compare quality against Claude API and AWS Bedrock.',
        },
        {
          name: 'ShareGPT Conversations',
          provider: 'HuggingFace',
          url: 'https://huggingface.co/datasets/anon8231489123/ShareGPT_Vicuna_unfiltered',
          description: 'Real multi-turn AI conversations shared by users, unfiltered.',
          format: 'JSON',
          size: '~1.5 GB',
          useCase: 'Conversational fine-tuning, multi-turn dialogue modeling.',
          license: 'CC BY 4.0',
          llmApproach:
            'Use Unsloth to convert to chat format and QLoRA fine-tune for multi-turn conversation. This builds the backbone for a shopping assistant that maintains context across a full conversation flow.',
        },
      ],
    },
    {
      id: 'instruction-finetuning',
      title: 'Instruction Fine-Tuning',
      icon: Brain,
      color: 'purple',
      expanded: false,
      sources: [
        {
          name: 'OpenOrca',
          provider: 'HuggingFace',
          url: 'https://huggingface.co/datasets/Open-Orca/OpenOrca',
          description: 'Large instruction dataset with chain-of-thought reasoning traces.',
          format: 'Parquet',
          size: '~4.5 GB',
          useCase: 'Foundation instruction following, reasoning capability training.',
          license: 'MIT',
          llmApproach:
            'Gold standard for QLoRA + Unsloth instruction fine-tuning. Sample 50K high-quality rows, train on RTX 5070 Ti, export to GGUF. Serve via Ollama locally, or deploy via HuggingFace Inference API / AWS Bedrock for production comparison.',
        },
        {
          name: 'Alpaca GPT-4',
          provider: 'HuggingFace',
          url: 'https://huggingface.co/datasets/vicgalle/alpaca-gpt4',
          description: '52K instruction-following examples generated by GPT-4.',
          format: 'JSON',
          size: '~44 MB',
          useCase: 'Quick-start instruction fine-tuning with high-quality synthetic data.',
          license: 'CC BY 4.0',
          llmApproach:
            'Ideal for a first Unsloth QLoRA run — small enough to iterate fast. Fine-tune a Llama-3-8B in under 2 hours on this GPU, then mix with eCommerce-specific data for a domain-adapted model.',
        },
        {
          name: 'SlimOrca Dedup',
          provider: 'HuggingFace',
          url: 'https://huggingface.co/datasets/Open-Orca/SlimOrca-Dedup',
          description: 'Deduplicated, curated subset of OpenOrca for efficient training.',
          format: 'Parquet',
          size: '~370 MB',
          useCase: 'Optimized instruction fine-tuning with less noise and redundancy.',
          license: 'MIT',
          llmApproach:
            'Best efficiency-to-quality ratio for limited GPU memory. Run Unsloth QLoRA at 4-bit on the full set, combine with eCommerce catalog data for a production-ready shopping assistant base model.',
        },
      ],
    },
    {
      id: 'classification-ner',
      title: 'Classification & NER',
      icon: Tag,
      color: 'blue',
      expanded: false,
      sources: [
        {
          name: 'Shopping Queries (ESCI)',
          provider: 'HuggingFace',
          url: 'https://huggingface.co/datasets/tasksource/esci',
          description: 'Amazon query-product relevance dataset with ESCI labels.',
          format: 'JSON / Parquet',
          size: '~130 MB',
          useCase: 'Search re-ranking, query relevance classification.',
          license: 'Apache 2.0',
          llmApproach:
            'QLoRA fine-tune a cross-encoder (DeBERTa-v3) with Unsloth on ESCI labels. Integrate into a LangChain retrieval pipeline where ChromaDB fetches candidates and the fine-tuned model re-ranks them.',
        },
        {
          name: 'Product Category Classification',
          provider: 'Kaggle',
          url: 'https://www.kaggle.com/datasets/saurabhshahane/ecommerce-text-classification',
          description: 'eCommerce product text with 4 category labels for classification.',
          format: 'CSV',
          size: '~30 MB',
          useCase: 'Auto-categorization of product listings.',
          license: 'CC0 Public Domain',
          llmApproach:
            'Fine-tune a lightweight BERT or DistilBERT classifier with QLoRA. Wrap the trained model in a LangChain tool that auto-tags incoming product data, then store categorized embeddings in ChromaDB.',
        },
      ],
    },
    {
      id: 'knowledge-rag',
      title: 'Knowledge & RAG',
      icon: BookOpen,
      color: 'rose',
      expanded: false,
      sources: [
        {
          name: 'Wikipedia',
          provider: 'HuggingFace',
          url: 'https://huggingface.co/datasets/wikimedia/wikipedia',
          description: 'Full Wikipedia dump — the universal knowledge base.',
          format: 'Parquet',
          size: '~1 GB (simple English)',
          useCase: 'RAG knowledge layer for product context, brand info, general QA.',
          license: 'CC BY-SA 4.0',
          llmApproach:
            'Chunk and embed the Simple English Wikipedia into ChromaDB using a local embedding model served by Ollama. Build a LangChain RAG chain that grounds product queries with factual context.',
        },
        {
          name: 'MS MARCO Passages',
          provider: 'HuggingFace',
          url: 'https://huggingface.co/datasets/ms_marco',
          description: '1M passages with real Bing search queries and relevance judgments.',
          format: 'JSON',
          size: '~1.6 GB',
          useCase: 'Dense retriever training, passage re-ranking for search.',
          license: 'MS Research License',
          llmApproach:
            'Fine-tune a bi-encoder retriever with QLoRA on query-passage pairs. Store trained passage embeddings in ChromaDB and use LangChain to build a semantic search pipeline that outperforms BM25 alone.',
        },
        {
          name: 'SQuAD 2.0',
          provider: 'HuggingFace',
          url: 'https://huggingface.co/datasets/rajpurkar/squad_v2',
          description: '100K+ reading comprehension QA pairs with unanswerable questions.',
          format: 'JSON',
          size: '~45 MB',
          useCase: 'QA fine-tuning, extractive reading comprehension.',
          license: 'CC BY-SA 4.0',
          llmApproach:
            'QLoRA fine-tune Mistral-7B or DeepSeek-7B with Unsloth for extractive QA. Export to GGUF for Ollama. Plug into a LangChain RAG chain over product docs. A/B test against Claude API and Azure OpenAI for QA quality.',
        },
      ],
    },
  ];

  freeApis: FreeApi[] = [
    {
      name: 'Best Buy API',
      rateLimit: '50K calls/day',
      description: 'Real product catalog with pricing, availability, and reviews. Best for live catalog work and training data augmentation.',
      url: 'https://developer.bestbuy.com/',
    },
    {
      name: 'Walmart Open API',
      rateLimit: 'Free with registration',
      description: 'Live Walmart product search and catalog data. Use for training live search and recommendation models.',
      url: 'https://developer.walmart.com/',
    },
    {
      name: 'eBay Browse API',
      rateLimit: '5K calls/day',
      description: 'Live marketplace listings, pricing, and category data for training and augmentation.',
      url: 'https://developer.ebay.com/api-docs/buy/browse/overview.html',
    },
    {
      name: 'Fake Store API',
      rateLimit: 'Unlimited',
      description: 'Synthetic store API for rapid prototyping. No authentication required, instant start.',
      url: 'https://fakestoreapi.com/',
    },
    {
      name: 'DummyJSON',
      rateLimit: 'Unlimited',
      description: 'JSON placeholder with products, carts, users, and orders. Ideal for development and UI testing.',
      url: 'https://dummyjson.com/',
    },
  ];

  get totalSources(): number {
    return this.categories.reduce((sum, cat) => sum + cat.sources.length, 0);
  }

  get totalCategories(): number {
    return this.categories.length;
  }

  get uniqueProviders(): number {
    const providers = new Set<string>();
    this.categories.forEach(cat => cat.sources.forEach(s => providers.add(s.provider)));
    return providers.size;
  }

  toggleCategory(cat: DatasetCategory): void {
    cat.expanded = !cat.expanded;
  }

  scrollToCategory(id: string): void {
    const el = document.getElementById('cat-' + id);
    if (el) {
      el.scrollIntoView({ behavior: 'smooth', block: 'start' });
      const cat = this.categories.find(c => c.id === id);
      if (cat) {
        cat.expanded = true;
      }
    }
  }
}
