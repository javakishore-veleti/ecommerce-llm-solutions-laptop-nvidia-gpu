import { Component } from '@angular/core';
import { LucideAngularModule, Brain, AlertTriangle, Cpu, BookOpen, ArrowRight } from 'lucide-angular';

@Component({
  selector: 'app-ds-llm-from-scratch',
  standalone: true,
  imports: [LucideAngularModule],
  templateUrl: './llm-from-scratch.html',
  styleUrl: './llm-from-scratch.scss',
})
export class LlmFromScratch {
  readonly Brain = Brain;
  readonly AlertTriangle = AlertTriangle;
  readonly Cpu = Cpu;
  readonly BookOpen = BookOpen;
  readonly ArrowRight = ArrowRight;
}
