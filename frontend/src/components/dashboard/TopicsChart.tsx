import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  Cell,
} from 'recharts';
import type { TopicResult } from '@/types';

interface TopicsChartProps {
  topics: TopicResult[];
}

const COLORS = [
  '#4F46E5', '#7C3AED', '#DB2777', '#DC2626', '#EA580C',
  '#D97706', '#059669', '#0891B2', '#2563EB', '#7C2D12',
];

export function TopicsChart({ topics }: TopicsChartProps) {
  const data = useMemo(() => {
    return topics
      .slice(0, 10)
      .map((topic) => ({
        name: topic.name.length > 20 ? topic.name.substring(0, 20) + '...' : topic.name,
        fullName: topic.name,
        count: topic.count,
        percentage: topic.percentage * 100,
        keywords: topic.keywords.slice(0, 3).join(', '),
      }))
      .reverse();
  }, [topics]);

  const CustomTooltip = ({ active, payload }: { active?: boolean; payload?: Array<{ payload: { fullName: string; count: number; percentage: number; keywords: string } }> }) => {
    if (active && payload && payload.length) {
      const item = payload[0].payload;
      return (
        <div className="bg-background border rounded-lg p-3 shadow-lg max-w-xs">
          <p className="font-medium">{item.fullName}</p>
          <p className="text-sm text-muted-foreground mt-1">
            {item.count} reviews ({item.percentage.toFixed(1)}%)
          </p>
          <p className="text-xs text-muted-foreground mt-1">
            Keywords: {item.keywords}
          </p>
        </div>
      );
    }
    return null;
  };

  return (
    <Card>
      <CardHeader>
        <CardTitle>Top Topics</CardTitle>
      </CardHeader>
      <CardContent>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart
            data={data}
            layout="vertical"
            margin={{ top: 5, right: 30, left: 40, bottom: 5 }}
          >
            <CartesianGrid strokeDasharray="3 3" horizontal={false} />
            <XAxis type="number" />
            <YAxis
              dataKey="name"
              type="category"
              width={120}
              tick={{ fontSize: 12 }}
            />
            <Tooltip content={<CustomTooltip />} />
            <Bar dataKey="count" radius={[0, 4, 4, 0]}>
              {data.map((_, index) => (
                <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </CardContent>
    </Card>
  );
}
