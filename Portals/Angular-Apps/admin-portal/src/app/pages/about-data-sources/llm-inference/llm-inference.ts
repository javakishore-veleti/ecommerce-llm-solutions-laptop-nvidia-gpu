import { Component } from '@angular/core';
import { LucideAngularModule, Play, Server, Gauge, Cpu, ArrowRight, Terminal, Cloud, Globe, Layers } from 'lucide-angular';

interface LocalModel {
  family: string;
  examples: string;
  paramRange: string;
  quantFormat: string;
  fitsVram: boolean;
  notes: string;
}

interface InferenceBackend {
  name: string;
  type: 'local' | 'cloud';
  description: string;
  status: string;
  color: string;
}

@Component({
  selector: 'app-ds-llm-inference',
  standalone: true,
  imports: [LucideAngularModule],
  templateUrl: './llm-inference.html',
  styleUrl: './llm-inference.scss',
})
export class LlmInferenceComponent {
  readonly Play = Play;
  readonly Server = Server;
  readonly Gauge = Gauge;
  readonly Cpu = Cpu;
  readonly ArrowRight = ArrowRight;
  readonly Terminal = Terminal;
  readonly Cloud = Cloud;
  readonly Globe = Globe;
  readonly Layers = Layers;

  localModels: LocalModel[] = [
    { family: 'Mistral / Mixtral', examples: 'Mistral-7B-Instruct, Mixtral-8x7B', paramRange: '7B – 47B', quantFormat: 'GGUF Q4_K_M', fitsVram: true, notes: 'Excellent instruction following, strong code generation' },
    { family: 'DeepSeek', examples: 'DeepSeek-V2-Lite, DeepSeek-Coder-7B', paramRange: '1.3B – 16B', quantFormat: 'GGUF Q4_K_M', fitsVram: true, notes: 'Strong reasoning and code, MoE architecture efficient on GPU' },
    { family: 'Meta Llama 3', examples: 'Llama-3-8B-Instruct, Llama-3.1-8B', paramRange: '8B – 70B', quantFormat: 'GGUF Q4_K_M', fitsVram: true, notes: 'Best open-weight general-purpose model family' },
    { family: 'Microsoft Phi', examples: 'Phi-3-mini-4k, Phi-3-medium-14B', paramRange: '3.8B – 14B', quantFormat: 'GGUF Q4_K_M', fitsVram: true, notes: 'Small but punches above weight, great for constrained VRAM' },
    { family: 'Google Gemma', examples: 'Gemma-2-9B-it, Gemma-7B', paramRange: '2B – 9B', quantFormat: 'GGUF Q4_K_M', fitsVram: true, notes: 'Lightweight, strong on benchmarks for size class' },
    { family: 'Qwen 2.5', examples: 'Qwen2.5-7B-Instruct, Qwen2.5-Coder', paramRange: '0.5B – 72B', quantFormat: 'GGUF Q4_K_M', fitsVram: true, notes: 'Excellent multilingual and coding capability' },
  ];

  inferenceBackends: InferenceBackend[] = [
    { name: 'Ollama', type: 'local', description: 'Local GGUF model server with REST API — simplest setup for this laptop GPU', status: 'Primary', color: 'emerald' },
    { name: 'vLLM', type: 'local', description: 'High-throughput local inference with PagedAttention — best for batch workloads', status: 'Planned', color: 'sky' },
    { name: 'llama.cpp (direct)', type: 'local', description: 'Raw GGUF inference with fine-grained GPU layer control', status: 'Planned', color: 'slate' },
    { name: 'AWS Bedrock', type: 'cloud', description: 'Managed inference for Claude, Llama, Mistral, Titan — no GPU needed', status: 'Planned', color: 'amber' },
    { name: 'Azure AI (OpenAI)', type: 'cloud', description: 'GPT-4o, GPT-4o-mini via Azure — enterprise compliance', status: 'Planned', color: 'blue' },
    { name: 'GCP Vertex AI', type: 'cloud', description: 'Gemini Pro/Flash, PaLM — Google Cloud managed endpoints', status: 'Planned', color: 'red' },
    { name: 'HuggingFace Inference API', type: 'cloud', description: 'Serverless inference for any HF model — great for prototyping', status: 'Planned', color: 'yellow' },
    { name: 'Anthropic Claude API', type: 'cloud', description: 'Claude Sonnet/Opus via direct API — top-tier reasoning', status: 'Planned', color: 'purple' },
  ];

  get localBackends(): InferenceBackend[] {
    return this.inferenceBackends.filter(b => b.type === 'local');
  }

  get cloudBackends(): InferenceBackend[] {
    return this.inferenceBackends.filter(b => b.type === 'cloud');
  }
}
