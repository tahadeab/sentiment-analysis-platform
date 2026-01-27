import { Heart, Code2 } from 'lucide-react';

export function Footer() {
  return (
    <footer className="border-t bg-muted/50">
      <div className="container py-8">
        <div className="flex flex-col md:flex-row items-center justify-between gap-4">
          <div className="flex items-center gap-2">
            <Code2 className="h-5 w-5 text-primary" />
            <span className="font-semibold">Sentiment & Topic Analysis Dashboard</span>
          </div>

          <p className="text-sm text-muted-foreground text-center">
            Built with{' '}
            <Heart className="inline h-4 w-4 text-red-500 fill-red-500" />{' '}
            using React, FastAPI & Transformers
          </p>

          <div className="flex items-center gap-4 text-sm text-muted-foreground">
            <a href="#" className="hover:text-primary transition-colors">
              Privacy
            </a>
            <a href="#" className="hover:text-primary transition-colors">
              Terms
            </a>
            <a href="#" className="hover:text-primary transition-colors">
              Contact
            </a>
          </div>
        </div>

        <div className="mt-6 pt-6 border-t text-center text-xs text-muted-foreground">
          <p>© 2025 SentimentAI. All rights reserved. | v1.0.0</p>
        </div>
      </div>
    </footer>
  );
}
