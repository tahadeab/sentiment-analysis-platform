import { useState, useMemo } from 'react';
import { Search, Filter, ChevronLeft, ChevronRight } from 'lucide-react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { Button } from '@/components/ui/button';
import { Badge } from '@/components/ui/badge';
import { ScrollArea } from '@/components/ui/scroll-area';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select';
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table';
import type { ReviewResult } from '@/types';
import { SentimentBadge } from '@/components/analysis/SentimentBadge';

interface ReviewsTableProps {
  reviews: ReviewResult[];
}

const ITEMS_PER_PAGE = 10;

export function ReviewsTable({ reviews }: ReviewsTableProps) {
  const [search, setSearch] = useState('');
  const [filter, setFilter] = useState<'all' | 'positive' | 'neutral' | 'negative'>('all');
  const [page, setPage] = useState(1);

  const filteredReviews = useMemo(() => {
    let result = reviews;

    // Apply sentiment filter
    if (filter !== 'all') {
      result = result.filter((r) => r.sentiment_label === filter);
    }

    // Apply search
    if (search.trim()) {
      const searchLower = search.toLowerCase();
      result = result.filter(
        (r) =>
          r.original_text.toLowerCase().includes(searchLower) ||
          r.product_id?.toLowerCase().includes(searchLower) ||
          r.source?.toLowerCase().includes(searchLower)
      );
    }

    return result;
  }, [reviews, filter, search]);

  const totalPages = Math.ceil(filteredReviews.length / ITEMS_PER_PAGE);
  const paginatedReviews = filteredReviews.slice(
    (page - 1) * ITEMS_PER_PAGE,
    page * ITEMS_PER_PAGE
  );

  return (
    <Card className="w-full">
      <CardHeader>
        <CardTitle className="flex items-center justify-between">
          <span>Reviews ({filteredReviews.length})</span>
          <div className="flex items-center gap-2">
            <div className="relative">
              <Search className="absolute left-2 top-1/2 h-4 w-4 -translate-y-1/2 text-muted-foreground" />
              <Input
                placeholder="Search reviews..."
                value={search}
                onChange={(e) => {
                  setSearch(e.target.value);
                  setPage(1);
                }}
                className="pl-8 w-64"
              />
            </div>
            <Select
              value={filter}
              onValueChange={(value: 'all' | 'positive' | 'neutral' | 'negative') => {
                setFilter(value);
                setPage(1);
              }}
            >
              <SelectTrigger className="w-32">
                <Filter className="h-4 w-4 mr-2" />
                <SelectValue />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="all">All</SelectItem>
                <SelectItem value="positive">Positive</SelectItem>
                <SelectItem value="neutral">Neutral</SelectItem>
                <SelectItem value="negative">Negative</SelectItem>
              </SelectContent>
            </Select>
          </div>
        </CardTitle>
      </CardHeader>
      <CardContent>
        <ScrollArea className="h-[400px]">
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>Review</TableHead>
                <TableHead className="w-24">Sentiment</TableHead>
                <TableHead className="w-20">Score</TableHead>
                <TableHead className="w-20">Lang</TableHead>
                {reviews[0]?.product_id && <TableHead>Product</TableHead>}
                {reviews[0]?.source && <TableHead>Source</TableHead>}
              </TableRow>
            </TableHeader>
            <TableBody>
              {paginatedReviews.map((review, idx) => (
                <TableRow key={idx}>
                  <TableCell className="max-w-md">
                    <p className="truncate" title={review.original_text}>
                      {review.original_text}
                    </p>
                  </TableCell>
                  <TableCell>
                    <SentimentBadge label={review.sentiment_label} />
                  </TableCell>
                  <TableCell>
                    <span
                      className={
                        review.sentiment_score > 0
                          ? 'text-green-600'
                          : review.sentiment_score < 0
                          ? 'text-red-600'
                          : 'text-gray-600'
                      }
                    >
                      {review.sentiment_score > 0 ? '+' : ''}
                      {review.sentiment_score.toFixed(2)}
                    </span>
                  </TableCell>
                  <TableCell>
                    <Badge variant="outline">{review.language}</Badge>
                  </TableCell>
                  {review.product_id && (
                    <TableCell className="text-sm text-muted-foreground">
                      {review.product_id}
                    </TableCell>
                  )}
                  {review.source && (
                    <TableCell className="text-sm text-muted-foreground">
                      {review.source}
                    </TableCell>
                  )}
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </ScrollArea>

        {/* Pagination */}
        {totalPages > 1 && (
          <div className="flex items-center justify-between mt-4">
            <p className="text-sm text-muted-foreground">
              Showing {(page - 1) * ITEMS_PER_PAGE + 1} to{' '}
              {Math.min(page * ITEMS_PER_PAGE, filteredReviews.length)} of{' '}
              {filteredReviews.length} reviews
            </p>
            <div className="flex items-center gap-2">
              <Button
                variant="outline"
                size="sm"
                onClick={() => setPage((p) => Math.max(1, p - 1))}
                disabled={page === 1}
              >
                <ChevronLeft className="h-4 w-4" />
              </Button>
              <span className="text-sm">
                Page {page} of {totalPages}
              </span>
              <Button
                variant="outline"
                size="sm"
                onClick={() => setPage((p) => Math.min(totalPages, p + 1))}
                disabled={page === totalPages}
              >
                <ChevronRight className="h-4 w-4" />
              </Button>
            </div>
          </div>
        )}
      </CardContent>
    </Card>
  );
}
