import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';

@Component({
  selector: 'app-customer-categories',
  imports: [RouterLink],
  templateUrl: './customer-categories.html',
  styleUrl: './customer-categories.scss',
})
export class CustomerCategories {
  customerTypes = ['Individual', 'Business', 'Fleet', 'Partner', 'CompanyEmployee', 'PartnerEmployee'];
}
