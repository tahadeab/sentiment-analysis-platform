import { FileText, ThumbsUp, ThumbsDown, Minus, TrendingUp, Sparkles } from 'lucide-react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import type { SummaryStats } from '@/types';

interface StatsCardsProps {
  summary: SummaryStats;
}

export function StatsCards({ summary }: StatsCardsProps) {
  const stats = [
    {
      title: 'Total Reviews',
      value: summary.total.toLocaleString(),
      icon: FileText,
      color: 'text-blue-600',
      bgColor: 'bg-blue-100 dark:bg-blue-900/30',
    },
    {
      title: 'Positive',
      value: `${(summary.positive * 100).toFixed(1)}%`,
      icon: ThumbsUp,
      color: 'text-green-600',
      bgColor: 'bg-green-100 dark:bg-green-900/30',
      subValue: Math.round(summary.total * summary.positive).toLocaleString(),
    },
    {
      title: 'Neutral',
      value: `${(summary.neutral * 100).toFixed(1)}%`,
      icon: Minus,
      color: 'text-gray-600',
      bgColor: 'bg-gray-100 dark:bg-gray-900/30',
      subValue: Math.round(summary.total * summary.neutral).toLocaleString(),
    },
    {
      title: 'Negative',
      value: `${(summary.negative * 100).toFixed(1)}%`,
      icon: ThumbsDown,
      color: 'text-red-600',
      bgColor: 'bg-red-100 dark:bg-red-900/30',
      subValue: Math.round(summary.total * summary.negative).toLocaleString(),
    },
    {
      title: 'Topics Found',
      value: summary.topics_count,
      icon: Sparkles,
      color: 'text-purple-600',
      bgColor: 'bg-purple-100 dark:bg-purple-900/30',
    },
    {
      title: 'Avg Confidence',
      value: `${(summary.avg_confidence * 100).toFixed(1)}%`,
      icon: TrendingUp,
      color: 'text-amber-600',
      bgColor: 'bg-amber-100 dark:bg-amber-900/30',
    },
  ];

  return (
    <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4">
      {stats.map((stat, idx) => (
        <Card key={idx}>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">{stat.title}</CardTitle>
            <div className={`p-2 rounded-lg ${stat.bgColor}`}>
              <stat.icon className={`h-4 w-4 ${stat.color}`} />
            </div>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{stat.value}</div>
            {stat.subValue && (
              <p className="text-xs text-muted-foreground">
                {stat.subValue} reviews
              </p>
            )}
          </CardContent>
        </Card>
      ))}
    </div>
  );
}
