import { useState, useCallback } from 'react';
import { Upload, FileText, X, Settings, Eye } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Progress } from '@/components/ui/progress';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { Badge } from '@/components/ui/badge';
import { Separator } from '@/components/ui/separator';
import { Switch } from '@/components/ui/switch';
import { Label } from '@/components/ui/label';
import { Input } from '@/components/ui/input';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select';
import type { AnalysisConfig } from '@/types';
import { useFilePreview } from '@/hooks/useFilePreview';
import { FilePreview } from './FilePreview';

interface FileUploadProps {
  onUpload: (file: File, config: AnalysisConfig) => void;
  isUploading: boolean;
  isProcessing: boolean;
  progress: number;
  error: string | null;
}

const ALLOWED_TYPES = [
  'text/csv',
  'application/json',
  'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
  'application/vnd.ms-excel',
  'application/pdf',
  'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
  'text/plain',
];

const ALLOWED_EXTENSIONS = '.csv, .json, .xlsx, .xls, .pdf, .docx, .txt';

export function FileUpload({
  onUpload,
  isUploading,
  isProcessing,
  progress,
  error,
}: FileUploadProps) {
  const [file, setFile] = useState<File | null>(null);
  const [showSettings, setShowSettings] = useState(false);
  const [showPreview, setShowPreview] = useState(false);
  const [config, setConfig] = useState<AnalysisConfig>({
    text_column: '',
    language: 'auto',
    min_length: 3,
    remove_stopwords: true,
    normalize_arabic: true,
    extract_topics: true,
    num_topics: 5,
  });
  const [dragActive, setDragActive] = useState(false);

  const { preview, isLoading: isPreviewLoading, loadPreview, reset: resetPreview } = useFilePreview();

  const handleDrag = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === 'dragenter' || e.type === 'dragover') {
      setDragActive(true);
    } else if (e.type === 'dragleave') {
      setDragActive(false);
    }
  }, []);

  const handleDrop = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);

    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      const droppedFile = e.dataTransfer.files[0];
      handleFile(droppedFile);
    }
  }, []);

  const handleFileInput = useCallback((e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      handleFile(e.target.files[0]);
    }
  }, []);

  const handleFile = (selectedFile: File) => {
    setFile(selectedFile);
    resetPreview();
  };

  const handlePreview = async () => {
    if (file) {
      await loadPreview(file, 5);
      setShowPreview(true);
    }
  };

  const handleUpload = () => {
    if (file) {
      onUpload(file, config);
    }
  };

  const clearFile = () => {
    setFile(null);
    resetPreview();
    setShowPreview(false);
  };

  // File type validation is handled during upload
  // eslint-disable-next-line @typescript-eslint/no-unused-vars
  const _isValidFileType = (file: File): boolean => {
    return ALLOWED_TYPES.includes(file.type) || 
      ALLOWED_EXTENSIONS.split(', ').some(ext => 
        file.name.toLowerCase().endsWith(ext)
      );
  };

  return (
    <Card className="w-full">
      <CardHeader>
        <CardTitle className="flex items-center justify-between">
          <span>Upload Reviews File</span>
          <Button
            variant="ghost"
            size="sm"
            onClick={() => setShowSettings(!showSettings)}
          >
            <Settings className="h-4 w-4 mr-2" />
            Settings
          </Button>
        </CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        {/* Drop Zone */}
        {!file ? (
          <div
            className={`relative border-2 border-dashed rounded-lg p-8 text-center transition-colors ${
              dragActive
                ? 'border-primary bg-primary/5'
                : 'border-muted-foreground/25 hover:border-muted-foreground/50'
            }`}
            onDragEnter={handleDrag}
            onDragLeave={handleDrag}
            onDragOver={handleDrag}
            onDrop={handleDrop}
          >
            <input
              type="file"
              className="absolute inset-0 w-full h-full opacity-0 cursor-pointer"
              onChange={handleFileInput}
              accept={ALLOWED_EXTENSIONS}
            />
            <Upload className="mx-auto h-12 w-12 text-muted-foreground mb-4" />
            <p className="text-lg font-medium mb-2">
              Drag & drop your file here
            </p>
            <p className="text-sm text-muted-foreground mb-4">
              or click to browse
            </p>
            <Badge variant="secondary">
              Supported: {ALLOWED_EXTENSIONS}
            </Badge>
          </div>
        ) : (
          <div className="border rounded-lg p-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-3">
                <FileText className="h-8 w-8 text-primary" />
                <div>
                  <p className="font-medium">{file.name}</p>
                  <p className="text-sm text-muted-foreground">
                    {(file.size / 1024 / 1024).toFixed(2)} MB
                  </p>
                </div>
              </div>
              <div className="flex items-center gap-2">
                <Button
                  variant="outline"
                  size="sm"
                  onClick={handlePreview}
                  disabled={isPreviewLoading}
                >
                  <Eye className="h-4 w-4 mr-2" />
                  Preview
                </Button>
                <Button
                  variant="ghost"
                  size="icon"
                  onClick={clearFile}
                  disabled={isUploading || isProcessing}
                >
                  <X className="h-4 w-4" />
                </Button>
              </div>
            </div>

            {/* Preview */}
            {showPreview && preview && (
              <FilePreview preview={preview} onClose={() => setShowPreview(false)} />
            )}

            {/* Progress */}
            {(isUploading || isProcessing) && (
              <div className="mt-4 space-y-2">
                <div className="flex justify-between text-sm">
                  <span>
                    {isUploading ? 'Uploading...' : 'Processing...'}
                  </span>
                  <span>{progress}%</span>
                </div>
                <Progress value={progress} className="h-2" />
              </div>
            )}

            {/* Actions */}
            {!isUploading && !isProcessing && (
              <div className="mt-4 flex justify-end">
                <Button onClick={handleUpload}>
                  <Upload className="h-4 w-4 mr-2" />
                  Start Analysis
                </Button>
              </div>
            )}
          </div>
        )}

        {/* Settings Panel */}
        {showSettings && (
          <>
            <Separator />
            <div className="space-y-4">
              <h4 className="font-medium">Analysis Configuration</h4>
              
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div className="space-y-2">
                  <Label htmlFor="text_column">Text Column Name</Label>
                  <Input
                    id="text_column"
                    placeholder="review_text (auto-detect if empty)"
                    value={config.text_column}
                    onChange={(e) =>
                      setConfig({ ...config, text_column: e.target.value })
                    }
                  />
                </div>

                <div className="space-y-2">
                  <Label htmlFor="language">Language</Label>
                  <Select
                    value={config.language}
                    onValueChange={(value: 'auto' | 'ar' | 'en') =>
                      setConfig({ ...config, language: value })
                    }
                  >
                    <SelectTrigger>
                      <SelectValue />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem value="auto">Auto Detect</SelectItem>
                      <SelectItem value="ar">Arabic</SelectItem>
                      <SelectItem value="en">English</SelectItem>
                    </SelectContent>
                  </Select>
                </div>

                <div className="space-y-2">
                  <Label htmlFor="num_topics">Number of Topics</Label>
                  <Input
                    id="num_topics"
                    type="number"
                    min={2}
                    max={20}
                    value={config.num_topics}
                    onChange={(e) =>
                      setConfig({
                        ...config,
                        num_topics: parseInt(e.target.value) || 5,
                      })
                    }
                  />
                </div>

                <div className="space-y-2">
                  <Label htmlFor="min_length">Minimum Text Length</Label>
                  <Input
                    id="min_length"
                    type="number"
                    min={1}
                    value={config.min_length}
                    onChange={(e) =>
                      setConfig({
                        ...config,
                        min_length: parseInt(e.target.value) || 3,
                      })
                    }
                  />
                </div>
              </div>

              <div className="flex flex-wrap gap-6">
                <div className="flex items-center space-x-2">
                  <Switch
                    id="remove_stopwords"
                    checked={config.remove_stopwords}
                    onCheckedChange={(checked) =>
                      setConfig({ ...config, remove_stopwords: checked })
                    }
                  />
                  <Label htmlFor="remove_stopwords">Remove Stopwords</Label>
                </div>

                <div className="flex items-center space-x-2">
                  <Switch
                    id="normalize_arabic"
                    checked={config.normalize_arabic}
                    onCheckedChange={(checked) =>
                      setConfig({ ...config, normalize_arabic: checked })
                    }
                  />
                  <Label htmlFor="normalize_arabic">Normalize Arabic</Label>
                </div>

                <div className="flex items-center space-x-2">
                  <Switch
                    id="extract_topics"
                    checked={config.extract_topics}
                    onCheckedChange={(checked) =>
                      setConfig({ ...config, extract_topics: checked })
                    }
                  />
                  <Label htmlFor="extract_topics">Extract Topics</Label>
                </div>
              </div>
            </div>
          </>
        )}

        {/* Error */}
        {error && (
          <Alert variant="destructive">
            <AlertDescription>{error}</AlertDescription>
          </Alert>
        )}
      </CardContent>
    </Card>
  );
}
