import { Component } from '@angular/core';
import { Router, RouterOutlet } from '@angular/router';
import { TopNav } from './shared/layout/top-nav/top-nav';
import { LeftNav } from './shared/layout/left-nav/left-nav';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet, TopNav, LeftNav],
  templateUrl: './app.html',
  styleUrl: './app.scss'
})
export class App {
  title = 'Admin Portal';

  constructor(private router: Router) {}

  get isSignInPage(): boolean {
    return this.router.url === '/sign-in';
  }
}
