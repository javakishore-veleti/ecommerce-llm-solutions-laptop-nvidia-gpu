import { Component } from '@angular/core';
import { LucideAngularModule } from 'lucide-angular';
import {
  Bot,
  Server,
  Database,
  MessageSquare,
  Search,
  ShoppingCart,
  RotateCcw,
  Shield,
  Cpu,
  ArrowRight,
  Workflow,
} from 'lucide-angular';

@Component({
  selector: 'app-ds-customer-agent',
  standalone: true,
  imports: [LucideAngularModule],
  templateUrl: './customer-agent.html',
  styleUrl: './customer-agent.scss',
})
export class CustomerAgentComponent {
  readonly Bot = Bot;
  readonly Server = Server;
  readonly Database = Database;
  readonly MessageSquare = MessageSquare;
  readonly Search = Search;
  readonly ShoppingCart = ShoppingCart;
  readonly RotateCcw = RotateCcw;
  readonly Shield = Shield;
  readonly Cpu = Cpu;
  readonly ArrowRight = ArrowRight;
  readonly Workflow = Workflow;

  agentTools = [
    {
      name: 'SearchProducts',
      description: 'Semantic search over product catalog via ChromaDB',
      source: 'Customer Service API',
    },
    {
      name: 'CheckInventory',
      description: 'Query real-time stock levels',
      source: 'MasterData Service API',
    },
    {
      name: 'GetOrderStatus',
      description: 'Look up order by number',
      source: 'Customer Service API',
    },
    {
      name: 'ProcessReturn',
      description: 'Initiate return for an order',
      source: 'Workflows Service API',
    },
    {
      name: 'GetPolicies',
      description: 'Retrieve return/shipping/refund policies',
      source: 'RAG over policy documents',
    },
  ];

  capabilities = [
    'Order status and tracking inquiries',
    'Return/refund policy questions',
    'Product compatibility/sizing questions',
    'Shipping and delivery estimates',
    'Personalized product recommendations',
    'Subscription management questions',
  ];

  dataFlowSteps = [
    'Customer Question',
    'LangChain Agent',
    'Decides which tool to call',
    'Calls FastAPI service',
    'Gets structured data',
    'LLM generates natural language response',
    'Returns to customer',
  ];

  agentVersions = [
    { name: 'LangChain / LangGraph', description: 'ReAct agent with tool calling, LangGraph for multi-step support workflows and conditional routing', status: 'Primary', color: 'indigo' },
    { name: 'AWS Strands SDK', description: 'AWS-native agent framework with built-in tool use, model routing, and observability', status: 'Planned', color: 'amber' },
    { name: 'Anthropic Claude SDK', description: 'Claude agent SDK with native tool use, computer use, and structured outputs', status: 'Planned', color: 'purple' },
    { name: 'Google Gemini ADK', description: 'Gemini Agent Development Kit with grounding, function calling, and multimodal support', status: 'Planned', color: 'emerald' },
  ];
}
