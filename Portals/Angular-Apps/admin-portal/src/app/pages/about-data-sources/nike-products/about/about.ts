import { Component } from '@angular/core';
import { LucideAngularModule } from 'lucide-angular';
import {
  ShoppingBag,
  Database,
  Globe,
  Layers,
  ArrowRight,
  ExternalLink,
  Brain,
  Cpu,
  Tag,
  BarChart3,
} from 'lucide-angular';

@Component({
  selector: 'app-ds-nike-products-about',
  standalone: true,
  imports: [LucideAngularModule],
  templateUrl: './about.html',
  styleUrl: './about.scss',
})
export class NikeProductsAboutComponent {
  readonly ShoppingBag = ShoppingBag;
  readonly Database = Database;
  readonly Globe = Globe;
  readonly Layers = Layers;
  readonly ArrowRight = ArrowRight;
  readonly ExternalLink = ExternalLink;
  readonly Brain = Brain;
  readonly Cpu = Cpu;
  readonly Tag = Tag;
  readonly BarChart3 = BarChart3;

  sampleDataset = {
    name: 'Nike Products Sample',
    provider: 'HuggingFace',
    url: 'https://huggingface.co/datasets/votiakov/nike-products-sample',
    description: 'A curated sample of Nike product listings with titles, descriptions, prices, images, and categories.',
    format: 'Parquet / CSV',
    license: 'Community / Research',
  };

  fullDataset = {
    name: 'Nike Full Product Catalog',
    provider: 'CartPie',
    url: 'https://cartpie.com/datasets/nike',
    stats: [
      { label: 'Total Listings', value: '460,000+' },
      { label: 'Unique Products', value: '57,000+' },
      { label: 'Countries', value: '42' },
      { label: 'Size Entries', value: '3,900,000+' },
    ],
    description: 'Comprehensive Nike product catalog spanning 42 countries with full pricing, sizing, and availability data.',
    format: 'CSV / JSON',
    license: 'Commercial Dataset',
  };

  useCases = [
    {
      title: 'Product Catalog Enrichment',
      icon: this.Tag,
      color: 'indigo',
      description: 'Generate SEO descriptions, extract attributes (size, color, material, gender), and auto-categorize products using LLM agents.',
    },
    {
      title: 'Price & Market Analysis',
      icon: this.BarChart3,
      color: 'emerald',
      description: 'Compare pricing across 42 countries, detect pricing patterns, and build price prediction models.',
    },
    {
      title: 'Semantic Product Search',
      icon: this.Layers,
      color: 'purple',
      description: 'Embed product descriptions in ChromaDB for natural language product discovery and similarity search.',
    },
    {
      title: 'Fine-Tuning Training Data',
      icon: this.Brain,
      color: 'amber',
      description: 'Use product title/description pairs as QLoRA training data for domain-specific product understanding.',
    },
  ];

  llmApproaches = [
    {
      title: 'Local Inference (Ollama / vLLM)',
      description: 'Load Nike data into ChromaDB, use Mistral 7B or DeepSeek 7B via Ollama to generate product descriptions, categorize items, and extract attributes.',
    },
    {
      title: 'QLoRA Fine-Tuning (Unsloth)',
      description: 'Fine-tune Llama 3.1 8B or Mistral 7B on Nike product pairs — teach the model Nike-specific catalog vocabulary, sizing conventions, and product taxonomy.',
    },
    {
      title: 'Cloud Augmentation',
      description: 'Use AWS Bedrock (Claude/Llama) or GCP Vertex (Gemini) for complex multi-product analysis, cross-country pricing insights, and large-batch enrichment.',
    },
  ];
}
