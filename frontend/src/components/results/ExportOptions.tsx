import { useState } from 'react';
import { Download, FileText, Table } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Checkbox } from '@/components/ui/checkbox';
import { Label } from '@/components/ui/label';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { exportResults } from '@/services/api';

interface ExportOptionsProps {
  jobId: string;
}

export function ExportOptions({ jobId }: ExportOptionsProps) {
  const [format, setFormat] = useState<'pdf' | 'csv'>('pdf');
  const [sections, setSections] = useState({
    summary: true,
    reviews: true,
    topics: true,
    visualizations: true,
  });
  const [isExporting, setIsExporting] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleExport = async () => {
    setIsExporting(true);
    setError(null);

    try {
      const selectedSections = Object.entries(sections)
        .filter(([, checked]) => checked)
        .map(([key]) => key);

      const blob = await exportResults({
        job_id: jobId,
        format,
        sections: selectedSections,
      });

      // Download file
      const url = window.URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = url;
      link.download = `analysis_report_${jobId}.${format}`;
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      window.URL.revokeObjectURL(url);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Export failed');
    } finally {
      setIsExporting(false);
    }
  };

  const toggleSection = (section: keyof typeof sections) => {
    setSections((prev) => ({ ...prev, [section]: !prev[section] }));
  };

  return (
    <Card>
      <CardHeader>
        <CardTitle className="flex items-center gap-2">
          <Download className="h-5 w-5 text-primary" />
          Export Results
        </CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        {/* Format Selection */}
        <div className="grid grid-cols-2 gap-4">
          <button
            onClick={() => setFormat('pdf')}
            className={`flex flex-col items-center justify-center p-4 border rounded-lg transition-colors ${
              format === 'pdf'
                ? 'border-primary bg-primary/5'
                : 'border-muted hover:border-muted-foreground/50'
            }`}
          >
            <FileText className="h-8 w-8 mb-2 text-red-500" />
            <span className="font-medium">PDF Report</span>
            <span className="text-xs text-muted-foreground">Formatted document</span>
          </button>
          <button
            onClick={() => setFormat('csv')}
            className={`flex flex-col items-center justify-center p-4 border rounded-lg transition-colors ${
              format === 'csv'
                ? 'border-primary bg-primary/5'
                : 'border-muted hover:border-muted-foreground/50'
            }`}
          >
            <Table className="h-8 w-8 mb-2 text-green-500" />
            <span className="font-medium">CSV Data</span>
            <span className="text-xs text-muted-foreground">Raw data export</span>
          </button>
        </div>

        {/* Sections */}
        <div className="space-y-3">
          <h4 className="font-medium">Include Sections</h4>
          <div className="grid grid-cols-2 gap-3">
            <div className="flex items-center space-x-2">
              <Checkbox
                id="summary"
                checked={sections.summary}
                onCheckedChange={() => toggleSection('summary')}
              />
              <Label htmlFor="summary">Summary Stats</Label>
            </div>
            <div className="flex items-center space-x-2">
              <Checkbox
                id="reviews"
                checked={sections.reviews}
                onCheckedChange={() => toggleSection('reviews')}
              />
              <Label htmlFor="reviews">Reviews Data</Label>
            </div>
            <div className="flex items-center space-x-2">
              <Checkbox
                id="topics"
                checked={sections.topics}
                onCheckedChange={() => toggleSection('topics')}
              />
              <Label htmlFor="topics">Topics Analysis</Label>
            </div>
            <div className="flex items-center space-x-2">
              <Checkbox
                id="visualizations"
                checked={sections.visualizations}
                onCheckedChange={() => toggleSection('visualizations')}
                disabled={format === 'csv'}
              />
              <Label htmlFor="visualizations" className={format === 'csv' ? 'text-muted-foreground' : ''}>
                Visualizations
              </Label>
            </div>
          </div>
        </div>

        {/* Error */}
        {error && (
          <Alert variant="destructive">
            <AlertDescription>{error}</AlertDescription>
          </Alert>
        )}

        {/* Export Button */}
        <Button
          onClick={handleExport}
          disabled={isExporting || !Object.values(sections).some(Boolean)}
          className="w-full"
        >
          {isExporting ? (
            <>
              <div className="mr-2 h-4 w-4 animate-spin rounded-full border-2 border-current border-t-transparent" />
              Exporting...
            </>
          ) : (
            <>
              <Download className="mr-2 h-4 w-4" />
              Export as {format.toUpperCase()}
            </>
          )}
        </Button>
      </CardContent>
    </Card>
  );
}
