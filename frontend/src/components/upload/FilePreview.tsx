import { X, Table } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { ScrollArea } from '@/components/ui/scroll-area';
import {
  Table as UITable,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table';
import { Badge } from '@/components/ui/badge';
import type { PreviewResponse } from '@/types';

interface FilePreviewProps {
  preview: PreviewResponse;
  onClose: () => void;
}

export function FilePreview({ preview, onClose }: FilePreviewProps) {
  return (
    <div className="mt-4 border rounded-lg bg-muted/30">
      <div className="flex items-center justify-between p-3 border-b">
        <div className="flex items-center gap-2">
          <Table className="h-4 w-4" />
          <span className="font-medium">Data Preview</span>
          <Badge variant="secondary">{preview.total_rows} rows</Badge>
        </div>
        <Button variant="ghost" size="icon" className="h-6 w-6" onClick={onClose}>
          <X className="h-4 w-4" />
        </Button>
      </div>

      <ScrollArea className="h-64">
        <UITable>
          <TableHeader>
            <TableRow>
              {preview.columns.map((col) => (
                <TableHead key={col} className="whitespace-nowrap">
                  {col}
                  <Badge variant="outline" className="ml-2 text-xs">
                    {preview.column_stats[col]?.dtype}
                  </Badge>
                </TableHead>
              ))}
            </TableRow>
          </TableHeader>
          <TableBody>
            {preview.sample_rows.map((row, idx) => (
              <TableRow key={idx}>
                {preview.columns.map((col) => (
                  <TableCell key={col} className="max-w-xs truncate">
                    {String(row[col] ?? '').substring(0, 100)}
                  </TableCell>
                ))}
              </TableRow>
            ))}
          </TableBody>
        </UITable>
      </ScrollArea>

      <div className="p-3 border-t text-sm text-muted-foreground">
        <div className="flex flex-wrap gap-4">
          {preview.columns.map((col) => (
            <span key={col}>
              {col}: {preview.column_stats[col]?.non_null} non-null
              {preview.column_stats[col]?.null_percent > 0 && (
                <span className="text-amber-500">
                  {' '}
                  ({preview.column_stats[col]?.null_percent}% null)
                </span>
              )}
            </span>
          ))}
        </div>
      </div>
    </div>
  );
}
