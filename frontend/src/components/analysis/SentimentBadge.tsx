import { ThumbsUp, ThumbsDown, Minus } from 'lucide-react';
import { Badge } from '@/components/ui/badge';
import { cn } from '@/lib/utils';

interface SentimentBadgeProps {
  label: 'positive' | 'neutral' | 'negative';
  className?: string;
  showIcon?: boolean;
}

export function SentimentBadge({ label, className, showIcon = true }: SentimentBadgeProps) {
  const config = {
    positive: {
      icon: ThumbsUp,
      className: 'bg-green-100 text-green-800 hover:bg-green-100 border-green-200',
      darkClassName: 'dark:bg-green-900/30 dark:text-green-400 dark:border-green-800',
      label: 'Positive',
    },
    neutral: {
      icon: Minus,
      className: 'bg-gray-100 text-gray-800 hover:bg-gray-100 border-gray-200',
      darkClassName: 'dark:bg-gray-900/30 dark:text-gray-400 dark:border-gray-800',
      label: 'Neutral',
    },
    negative: {
      icon: ThumbsDown,
      className: 'bg-red-100 text-red-800 hover:bg-red-100 border-red-200',
      darkClassName: 'dark:bg-red-900/30 dark:text-red-400 dark:border-red-800',
      label: 'Negative',
    },
  };

  const { icon: Icon, ...styles } = config[label];

  return (
    <Badge
      variant="outline"
      className={cn(
        styles.className,
        styles.darkClassName,
        'font-medium',
        className
      )}
    >
      {showIcon && <Icon className="h-3 w-3 mr-1" />}
      {styles.label}
    </Badge>
  );
}
