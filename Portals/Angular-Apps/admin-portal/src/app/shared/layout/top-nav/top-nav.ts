import { Component } from '@angular/core';
import { Router } from '@angular/router';
import { AuthService } from '../../../services/auth';
import { LucideAngularModule, Bell, Search, LogOut, ChevronDown } from 'lucide-angular';

@Component({
  selector: 'app-top-nav',
  imports: [LucideAngularModule],
  templateUrl: './top-nav.html',
  styleUrl: './top-nav.scss',
})
export class TopNav {
  readonly BellIcon = Bell;
  readonly SearchIcon = Search;
  readonly LogOutIcon = LogOut;
  readonly ChevronDownIcon = ChevronDown;

  showUserMenu = false;

  constructor(
    private authService: AuthService,
    private router: Router
  ) {}

  get username(): string {
    return this.authService.getUsername() || 'Admin';
  }

  get initials(): string {
    return this.username.substring(0, 2).toUpperCase();
  }

  toggleUserMenu(): void {
    this.showUserMenu = !this.showUserMenu;
  }

  logout(): void {
    this.showUserMenu = false;
    this.authService.logout();
    this.router.navigate(['/sign-in']);
  }
}
