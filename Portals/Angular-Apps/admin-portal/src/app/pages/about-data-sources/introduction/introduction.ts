import { Component } from '@angular/core';
import { LucideAngularModule, Cpu, Brain, Database, Zap, Server, BookOpen } from 'lucide-angular';

@Component({
  selector: 'app-ds-introduction',
  imports: [LucideAngularModule],
  templateUrl: './introduction.html',
  styleUrl: './introduction.scss',
})
export class Introduction {
  readonly CpuIcon = Cpu;
  readonly BrainIcon = Brain;
  readonly DatabaseIcon = Database;
  readonly ZapIcon = Zap;
  readonly ServerIcon = Server;
  readonly BookOpenIcon = BookOpen;
}
