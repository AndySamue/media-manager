import { Component, OnInit, signal } from '@angular/core';
import { RouterLink } from '@angular/router';
import { Media } from '../media';
import { MediaItem } from '../media.model';

@Component({
  selector: 'app-media-list',
  standalone: true,
  imports: [RouterLink],
  templateUrl: './media-list.html',
  styleUrl: './media-list.css'
})
export class MediaList implements OnInit {
  items = signal<MediaItem[]>([]);
  loading = signal(true);
  error = signal('');

  constructor(private mediaService: Media) {}

  ngOnInit(): void {
    this.cargarMedia();
  }

  cargarMedia(): void {
    this.loading.set(true);
    this.mediaService.getMedia().subscribe({
      next: (data) => { this.items.set(data); this.loading.set(false); },
      error: (err) => { this.error.set('No se pudo conectar con el backend.'); this.loading.set(false); console.error(err); }
    });
  }
}
