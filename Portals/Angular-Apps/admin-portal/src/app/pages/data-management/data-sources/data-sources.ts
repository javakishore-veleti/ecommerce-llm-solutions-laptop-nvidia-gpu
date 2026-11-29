import { Component } from '@angular/core';
import { LucideAngularModule, Download, ExternalLink, Database, MessageSquare, ShoppingCart, Star, Users, FileText, Brain, Globe, Tag, BookOpen } from 'lucide-angular';

interface DataSource {
  name: string;
  provider: string;
  url: string;
  description: string;
  format: string;
  size: string;
  useCase: string;
  license: string;
}

interface SourceCategory {
  title: string;
  description: string;
  icon: any;
  color: string;
  sources: DataSource[];
  expanded: boolean;
}

@Component({
  selector: 'app-data-sources',
  imports: [LucideAngularModule],
  templateUrl: './data-sources.html',
  styleUrl: './data-sources.scss',
})
export class DataSources {
  readonly DownloadIcon = Download;
  readonly ExternalLinkIcon = ExternalLink;
  readonly DatabaseIcon = Database;
  readonly MessageSquareIcon = MessageSquare;
  readonly ShoppingCartIcon = ShoppingCart;
  readonly StarIcon = Star;
  readonly UsersIcon = Users;
  readonly FileTextIcon = FileText;
  readonly BrainIcon = Brain;
  readonly GlobeIcon = Globe;
  readonly TagIcon = Tag;
  readonly BookOpenIcon = BookOpen;

  categories: SourceCategory[] = [
    {
      title: 'Product Reviews & Sentiment',
      description: 'Customer reviews and sentiment data for fine-tuning product recommendation and sentiment analysis models',
      icon: this.StarIcon,
      color: 'amber',
      expanded: true,
      sources: [
        {
          name: 'Amazon Product Reviews',
          provider: 'Hugging Face',
          url: 'https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023',
          description: 'Massive multi-category Amazon product reviews dataset with ratings, review text, and metadata. Ideal for sentiment analysis and recommendation fine-tuning.',
          format: 'Parquet / JSON',
          size: '~34 GB (full), subsets available',
          useCase: 'Sentiment Analysis, Product Recommendations',
          license: 'Research Only',
        },
        {
          name: 'Yelp Reviews Dataset',
          provider: 'Hugging Face',
          url: 'https://huggingface.co/datasets/Yelp/yelp_review_full',
          description: 'Full Yelp academic dataset with 5-star rating reviews. Great for training text classification and sentiment models.',
          format: 'Parquet',
          size: '~196 MB',
          useCase: 'Sentiment Classification, Review Summarization',
          license: 'Yelp Academic License',
        },
        {
          name: 'Multi-Domain Sentiment Dataset',
          provider: 'Hugging Face',
          url: 'https://huggingface.co/datasets/mteb/amazon_reviews_multi',
          description: 'Amazon reviews across multiple languages and product domains. Useful for multilingual sentiment fine-tuning.',
          format: 'Parquet',
          size: '~600 MB',
          useCase: 'Multilingual Sentiment, Cross-domain Transfer',
          license: 'Apache 2.0',
        },
      ],
    },
    {
      title: 'eCommerce Product Catalogs',
      description: 'Product listing and catalog data for training product search, categorization, and description generation models',
      icon: this.ShoppingCartIcon,
      color: 'indigo',
      expanded: false,
      sources: [
        {
          name: 'Amazon Products Dataset 2023',
          provider: 'Kaggle',
          url: 'https://www.kaggle.com/datasets/asaniczka/amazon-products-dataset-2023-1-4m-products',
          description: '1.4M+ Amazon products with titles, descriptions, prices, ratings, and categories. Excellent for product search and categorization.',
          format: 'CSV',
          size: '~1.1 GB',
          useCase: 'Product Categorization, Search, Description Generation',
          license: 'CC0 Public Domain',
        },
        {
          name: 'Flipkart Products',
          provider: 'Kaggle',
          url: 'https://www.kaggle.com/datasets/PromptCloudHQ/flipkart-products',
          description: 'Product listings from Flipkart eCommerce platform with detailed product specifications and descriptions.',
          format: 'CSV',
          size: '~75 MB',
          useCase: 'Product Description Generation, Attribute Extraction',
          license: 'CC BY-SA 4.0',
        },
        {
          name: 'WANDS: Product Search Relevance',
          provider: 'Hugging Face',
          url: 'https://huggingface.co/datasets/wands/wands',
          description: 'Wayfair product search relevance dataset with query-product pairs and relevance labels. Ideal for search ranking models.',
          format: 'Parquet',
          size: '~50 MB',
          useCase: 'Search Relevance, Query Understanding',
          license: 'MIT',
        },
      ],
    },
    {
      title: 'Customer Support & Conversations',
      description: 'Customer service dialogues and FAQ data for training chatbot and support automation models',
      icon: this.MessageSquareIcon,
      color: 'emerald',
      expanded: false,
      sources: [
        {
          name: 'Bitext Customer Support Dataset',
          provider: 'Hugging Face',
          url: 'https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset',
          description: '27K customer support intent-response pairs across 27 intents. Ready for fine-tuning customer support chatbots.',
          format: 'Parquet',
          size: '~15 MB',
          useCase: 'Support Chatbot, Intent Classification',
          license: 'Apache 2.0',
        },
        {
          name: 'E-commerce Customer Support QA',
          provider: 'Kaggle',
          url: 'https://www.kaggle.com/datasets/lakshmi25npathi/online-retail-dataset',
          description: 'Transactional data from a UK-based online retailer including invoice details and product descriptions.',
          format: 'CSV / XLSX',
          size: '~45 MB',
          useCase: 'Customer Behavior Analysis, FAQ Generation',
          license: 'CC BY 4.0',
        },
        {
          name: 'ShareGPT Conversations',
          provider: 'Hugging Face',
          url: 'https://huggingface.co/datasets/anon8231489123/ShareGPT_Vicuna_unfiltered',
          description: 'Large collection of real user conversations with AI assistants. Useful for general conversational fine-tuning before domain-specific tuning.',
          format: 'JSON',
          size: '~1.5 GB',
          useCase: 'Conversational AI, Instruction Following',
          license: 'Open',
        },
      ],
    },
    {
      title: 'Instruction & Fine-Tuning Datasets',
      description: 'General instruction-following datasets for building the foundational capabilities of your fine-tuned LLM',
      icon: this.BrainIcon,
      color: 'purple',
      expanded: false,
      sources: [
        {
          name: 'OpenOrca',
          provider: 'Hugging Face',
          url: 'https://huggingface.co/datasets/Open-Orca/OpenOrca',
          description: 'Large-scale instruction dataset with augmented reasoning chains. Excellent base for QLoRA fine-tuning on 7B models within 12GB VRAM.',
          format: 'Parquet',
          size: '~4.5 GB',
          useCase: 'Instruction Tuning, Reasoning',
          license: 'MIT',
        },
        {
          name: 'Alpaca GPT-4 Dataset',
          provider: 'Hugging Face',
          url: 'https://huggingface.co/datasets/vicgalle/alpaca-gpt4',
          description: '52K instruction-following examples generated with GPT-4. High quality and compact — fits well for laptop GPU fine-tuning.',
          format: 'Parquet',
          size: '~44 MB',
          useCase: 'Instruction Following, General QA',
          license: 'Apache 2.0',
        },
        {
          name: 'SlimOrca Dedup',
          provider: 'Hugging Face',
          url: 'https://huggingface.co/datasets/Open-Orca/SlimOrca-Dedup',
          description: 'Deduplicated, curated subset of OpenOrca. Smaller and cleaner — ideal for resource-constrained fine-tuning on laptop GPU.',
          format: 'Parquet',
          size: '~370 MB',
          useCase: 'Efficient Instruction Tuning',
          license: 'MIT',
        },
      ],
    },
    {
      title: 'Text Classification & NER',
      description: 'Labeled datasets for training named entity recognition, text categorization, and information extraction models',
      icon: this.TagIcon,
      color: 'blue',
      expanded: false,
      sources: [
        {
          name: 'Shopping Queries Dataset',
          provider: 'Hugging Face',
          url: 'https://huggingface.co/datasets/tasksource/esci',
          description: 'Amazon ESCI dataset with shopping queries labeled for exact/substitute/complement/irrelevant relevance. Key for eCommerce search.',
          format: 'Parquet',
          size: '~130 MB',
          useCase: 'Query Classification, Search Relevance',
          license: 'Apache 2.0',
        },
        {
          name: 'Product Category Classification',
          provider: 'Kaggle',
          url: 'https://www.kaggle.com/datasets/saurabhshahane/ecommerce-text-classification',
          description: 'eCommerce text snippets classified into 4 categories. Simple and effective for product categorization baselines.',
          format: 'CSV',
          size: '~30 MB',
          useCase: 'Product Categorization, Text Classification',
          license: 'CC0 Public Domain',
        },
        {
          name: 'Retail Product Descriptions NER',
          provider: 'Hugging Face',
          url: 'https://huggingface.co/datasets/spacy/healthsea',
          description: 'Named entity recognition on product and health supplement descriptions. Useful for extracting product attributes.',
          format: 'Parquet',
          size: '~5 MB',
          useCase: 'Entity Extraction, Attribute Mining',
          license: 'MIT',
        },
      ],
    },
    {
      title: 'Knowledge & Reference Data',
      description: 'Structured knowledge bases and reference datasets for RAG pipelines and knowledge-grounded generation',
      icon: this.BookOpenIcon,
      color: 'rose',
      expanded: false,
      sources: [
        {
          name: 'Wikipedia (Simple English)',
          provider: 'Hugging Face',
          url: 'https://huggingface.co/datasets/legacy-datasets/wikipedia',
          description: 'Full Wikipedia dump in simple English. Great for building a knowledge retrieval layer in RAG pipelines.',
          format: 'Parquet',
          size: '~1 GB (simple), ~21 GB (full)',
          useCase: 'RAG Knowledge Base, Pretraining',
          license: 'CC BY-SA 3.0',
        },
        {
          name: 'MS MARCO Passages',
          provider: 'Hugging Face',
          url: 'https://huggingface.co/datasets/microsoft/ms_marco',
          description: 'Real Bing search queries with human-annotated passage answers. Excellent for training retrieval and QA models.',
          format: 'Parquet',
          size: '~1.6 GB',
          useCase: 'Retrieval, Question Answering, RAG',
          license: 'MIT',
        },
        {
          name: 'SQuAD 2.0',
          provider: 'Hugging Face',
          url: 'https://huggingface.co/datasets/rajpurkar/squad_v2',
          description: 'Reading comprehension dataset with 100K+ questions, including unanswerable ones. Good for QA fine-tuning.',
          format: 'Parquet',
          size: '~45 MB',
          useCase: 'Question Answering, Reading Comprehension',
          license: 'CC BY-SA 4.0',
        },
      ],
    },
  ];

  get totalSources(): number {
    return this.categories.reduce((sum, cat) => sum + cat.sources.length, 0);
  }

  toggleCategory(category: SourceCategory): void {
    category.expanded = !category.expanded;
  }
}
