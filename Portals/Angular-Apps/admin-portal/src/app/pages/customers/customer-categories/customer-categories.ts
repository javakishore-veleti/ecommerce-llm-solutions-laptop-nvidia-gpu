import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';
import { LucideAngularModule, User, Building2, Car, Handshake, UserCheck, Users } from 'lucide-angular';

@Component({
  selector: 'app-customer-categories',
  imports: [RouterLink, LucideAngularModule],
  templateUrl: './customer-categories.html',
  styleUrl: './customer-categories.scss',
})
export class CustomerCategories {
  readonly icons: Record<string, any> = {
    Individual: User,
    Business: Building2,
    Fleet: Car,
    Partner: Handshake,
    CompanyEmployee: UserCheck,
    PartnerEmployee: Users,
  };

  readonly colors: Record<string, string> = {
    Individual: 'bg-blue-50 text-blue-600',
    Business: 'bg-purple-50 text-purple-600',
    Fleet: 'bg-amber-50 text-amber-600',
    Partner: 'bg-emerald-50 text-emerald-600',
    CompanyEmployee: 'bg-rose-50 text-rose-600',
    PartnerEmployee: 'bg-cyan-50 text-cyan-600',
  };

  readonly descriptions: Record<string, string> = {
    Individual: 'Personal accounts for individual consumers',
    Business: 'Business and enterprise customer accounts',
    Fleet: 'Fleet management and vehicle accounts',
    Partner: 'Partner organization accounts',
    CompanyEmployee: 'Internal company employee accounts',
    PartnerEmployee: 'Partner company employee accounts',
  };

  customerTypes = ['Individual', 'Business', 'Fleet', 'Partner', 'CompanyEmployee', 'PartnerEmployee'];
}
