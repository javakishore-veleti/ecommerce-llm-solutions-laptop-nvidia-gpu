import { Component } from '@angular/core';
import { LucideAngularModule, Brain, Zap, CheckCircle, ArrowRight, Layers, Settings } from 'lucide-angular';

@Component({
  selector: 'app-ds-llm-fine-tuning',
  imports: [LucideAngularModule],
  templateUrl: './llm-fine-tuning.html',
  styleUrl: './llm-fine-tuning.scss',
})
export class LlmFineTuning {
  readonly BrainIcon = Brain;
  readonly ZapIcon = Zap;
  readonly CheckCircleIcon = CheckCircle;
  readonly ArrowRightIcon = ArrowRight;
  readonly LayersIcon = Layers;
  readonly SettingsIcon = Settings;
}
