import { Component } from '@angular/core';
import { NgClass } from '@angular/common';
import { LucideAngularModule } from 'lucide-angular';
import {
  Bot,
  Server,
  Database,
  Brain,
  Cpu,
  ArrowRight,
  Workflow,
  Shield,
  Layers,
  Zap,
  Users,
  ShoppingBag,
  Star,
} from 'lucide-angular';

@Component({
  selector: 'app-ds-fine-tuned-agents',
  standalone: true,
  imports: [LucideAngularModule, NgClass],
  templateUrl: './fine-tuned-agents.html',
  styleUrl: './fine-tuned-agents.scss',
})
export class FineTunedAgentsComponent {
  readonly Bot = Bot;
  readonly Server = Server;
  readonly Database = Database;
  readonly Brain = Brain;
  readonly Cpu = Cpu;
  readonly ArrowRight = ArrowRight;
  readonly Workflow = Workflow;
  readonly Shield = Shield;
  readonly Layers = Layers;
  readonly Zap = Zap;
  readonly Users = Users;
  readonly ShoppingBag = ShoppingBag;
  readonly Star = Star;

  fineTunedAgents = [
    {
      name: 'Customer Support Agent (QLoRA)',
      baseModel: 'Llama 3.1 8B / Mistral 7B',
      dataset: 'eCommerce support conversations + FAQ pairs',
      technique: 'QLoRA 4-bit + Unsloth',
      icon: this.Users,
      color: 'indigo',
      capabilities: [
        'Domain-specific customer support responses',
        'Policy-aware refund/return handling',
        'Product recommendation with context',
      ],
    },
    {
      name: 'Product Enrichment Agent (QLoRA)',
      baseModel: 'Mistral 7B / DeepSeek 7B',
      dataset: 'Nike catalog + product attribute pairs',
      technique: 'QLoRA 4-bit + Unsloth',
      icon: this.ShoppingBag,
      color: 'emerald',
      capabilities: [
        'Accurate product categorization',
        'SEO-optimized description generation',
        'Structured attribute extraction',
      ],
    },
    {
      name: 'Review Analysis Agent (QLoRA)',
      baseModel: 'Phi-3 / Gemma 2',
      dataset: 'Amazon product reviews (English) + aspect labels',
      technique: 'QLoRA 4-bit + Unsloth',
      icon: this.Star,
      color: 'purple',
      capabilities: [
        'Fine-grained sentiment classification',
        'Aspect-based opinion extraction',
        'Review summarization and trend detection',
      ],
    },
  ];

  pipelineSteps = [
    { step: '1', label: 'Select Base Model', description: 'Choose from Mistral 7B, DeepSeek 7B, Llama 3.1 8B, Phi-3, Gemma 2, or Qwen 2.5' },
    { step: '2', label: 'Prepare Dataset', description: 'Format eCommerce data into instruction/response pairs (1K–50K examples)' },
    { step: '3', label: 'QLoRA Fine-Tune', description: 'Train with Unsloth on RTX 5070 Ti (12 GB VRAM, 4-bit quantization)' },
    { step: '4', label: 'Export GGUF', description: 'Convert to GGUF Q4_K_M format for efficient local inference' },
    { step: '5', label: 'Deploy to Ollama', description: 'Create Modelfile and serve via Ollama for agent tool access' },
    { step: '6', label: 'Wire into Agent', description: 'Connect fine-tuned model as the LLM backend in LangChain/Strands/Claude/Gemini agent' },
  ];

  comparisonRows = [
    { aspect: 'Response Quality', baseLlm: 'Generic, often off-topic', fineTuned: 'Domain-specific, highly relevant' },
    { aspect: 'Product Knowledge', baseLlm: 'Limited to training data', fineTuned: 'Knows your catalog and policies' },
    { aspect: 'Sentiment Accuracy', baseLlm: '~70% on eCommerce reviews', fineTuned: '~90%+ with fine-tuned model' },
    { aspect: 'Latency', baseLlm: 'Same (GGUF Q4_K_M)', fineTuned: 'Same (GGUF Q4_K_M)' },
    { aspect: 'VRAM Usage', baseLlm: '~5–6 GB', fineTuned: '~5–6 GB (same quantization)' },
  ];

  agentVersions = [
    { name: 'LangChain / LangGraph', description: 'Swap base model for fine-tuned model in existing ReAct agents — zero code change via Ollama', status: 'Primary', color: 'indigo' },
    { name: 'AWS Strands SDK', description: 'Deploy fine-tuned model to SageMaker endpoint, wire as Strands tool backend', status: 'Planned', color: 'amber' },
    { name: 'Anthropic Claude SDK', description: 'Use fine-tuned model for domain tasks, Claude for complex reasoning — hybrid approach', status: 'Planned', color: 'purple' },
    { name: 'Google Gemini ADK', description: 'Fine-tuned model for local tasks, Gemini API for multimodal and grounding', status: 'Planned', color: 'emerald' },
  ];
}
