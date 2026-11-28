import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';
import { LucideAngularModule, Users, ShoppingBag, CreditCard, Globe, TrendingUp, ArrowUpRight, ArrowRight, Activity, Package, UserPlus } from 'lucide-angular';

@Component({
  selector: 'app-home',
  imports: [RouterLink, LucideAngularModule],
  templateUrl: './home.html',
  styleUrl: './home.scss',
})
export class Home {
  readonly UsersIcon = Users;
  readonly ShoppingBagIcon = ShoppingBag;
  readonly CreditCardIcon = CreditCard;
  readonly GlobeIcon = Globe;
  readonly TrendingUpIcon = TrendingUp;
  readonly ArrowUpRightIcon = ArrowUpRight;
  readonly ArrowRightIcon = ArrowRight;
  readonly ActivityIcon = Activity;
  readonly PackageIcon = Package;
  readonly UserPlusIcon = UserPlus;
}
