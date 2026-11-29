import { Component } from '@angular/core';
import { LucideAngularModule, Play, Server, Gauge, Cpu, ArrowRight, Terminal } from 'lucide-angular';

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
}
