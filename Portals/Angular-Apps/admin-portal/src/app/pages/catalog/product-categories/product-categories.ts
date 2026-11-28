import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';
import { LucideAngularModule, Package, Layers, Flag } from 'lucide-angular';

@Component({
  selector: 'app-product-categories',
  imports: [RouterLink, LucideAngularModule],
  templateUrl: './product-categories.html',
  styleUrl: './product-categories.scss',
})
export class ProductCategories {
  readonly PackageIcon = Package;
  readonly LayersIcon = Layers;
  readonly FlagIcon = Flag;
}
