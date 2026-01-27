import { useState } from 'react';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { Button } from '@/components/ui/button';
import { Toaster } from '@/components/ui/sonner';
import { Header } from '@/components/layout/Header';
import { Footer } from '@/components/layout/Footer';
import { FileUpload } from '@/components/upload/FileUpload';
import { SingleTextAnalysis } from '@/components/analysis/SingleTextAnalysis';
import { StatsCards } from '@/components/dashboard/StatsCards';
import { SentimentChart } from '@/components/dashboard/SentimentChart';
import { TopicsChart } from '@/components/dashboard/TopicsChart';
import { TimeSeriesChart } from '@/components/dashboard/TimeSeriesChart';
import { ReviewsTable } from '@/components/results/ReviewsTable';
import { TopicsList } from '@/components/results/TopicsList';
import { ExportOptions } from '@/components/results/ExportOptions';
import { useAnalysis } from '@/hooks/useAnalysis';
import { ThemeProvider } from '@/hooks/use-theme';
import { FileText, BarChart3, MessageSquare, Sparkles, RotateCcw } from 'lucide-react';
import './App.css';

function AppContent() {
  const [activeTab, setActiveTab] = useState('upload');
  const {
    isUploading,
    isProcessing,
    progress,
    jobId,
    result,
    error,
    uploadFile,
    reset,
  } = useAnalysis();

  const handleReset = () => {
    reset();
    setActiveTab('upload');
  };

  return (
    <div className="min-h-screen flex flex-col bg-background">
      <Header />

      <main className="flex-1 container py-8">
        {/* Hero Section */}
        {!result && (
          <div className="text-center mb-12">
            <h1 className="text-4xl font-bold mb-4 bg-gradient-to-r from-primary to-primary/60 bg-clip-text text-transparent">
              Sentiment & Topic Analysis Dashboard
            </h1>
            <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
              Analyze customer reviews, extract insights, and discover topics using 
              advanced NLP and machine learning. Supports Arabic and English text.
            </p>
          </div>
        )}

        {/* Main Content */}
        {!result ? (
          <Tabs value={activeTab} onValueChange={setActiveTab} className="max-w-4xl mx-auto">
            <TabsList className="grid w-full grid-cols-2">
              <TabsTrigger value="upload" className="flex items-center gap-2">
                <FileText className="h-4 w-4" />
                Upload File
              </TabsTrigger>
              <TabsTrigger value="analyze" className="flex items-center gap-2">
                <MessageSquare className="h-4 w-4" />
                Single Text
              </TabsTrigger>
            </TabsList>

            <TabsContent value="upload" className="mt-6">
              <FileUpload
                onUpload={uploadFile}
                isUploading={isUploading}
                isProcessing={isProcessing}
                progress={progress}
                error={error}
              />

              {isProcessing && (
                <Alert className="mt-4">
                  <AlertDescription>
                    Processing your file... This may take a few minutes depending on the file size.
                    Job ID: <code className="bg-muted px-1 rounded">{jobId}</code>
                  </AlertDescription>
                </Alert>
              )}
            </TabsContent>

            <TabsContent value="analyze" className="mt-6">
              <SingleTextAnalysis />
            </TabsContent>
          </Tabs>
        ) : (
          /* Results Dashboard */
          <div className="space-y-8">
            {/* Results Header */}
            <div className="flex items-center justify-between">
              <div>
                <h2 className="text-2xl font-bold flex items-center gap-2">
                  <BarChart3 className="h-6 w-6 text-primary" />
                  Analysis Results
                </h2>
                <p className="text-muted-foreground">
                  Job ID: <code className="bg-muted px-1 rounded">{result.job_id}</code>
                </p>
              </div>
              <Button variant="outline" onClick={handleReset}>
                <RotateCcw className="h-4 w-4 mr-2" />
                New Analysis
              </Button>
            </div>

            {/* Stats Cards */}
            <StatsCards summary={result.summary} />

            {/* Charts Row */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              <SentimentChart summary={result.summary} />
              <TopicsChart topics={result.topics} />
            </div>

            {/* Time Series */}
            {result.time_series && result.time_series.length > 0 && (
              <TimeSeriesChart data={result.time_series} />
            )}

            {/* Tabs for Details */}
            <Tabs defaultValue="reviews" className="w-full">
              <TabsList>
                <TabsTrigger value="reviews" className="flex items-center gap-2">
                  <MessageSquare className="h-4 w-4" />
                  Reviews
                </TabsTrigger>
                <TabsTrigger value="topics" className="flex items-center gap-2">
                  <Sparkles className="h-4 w-4" />
                  Topics
                </TabsTrigger>
                <TabsTrigger value="export" className="flex items-center gap-2">
                  <FileText className="h-4 w-4" />
                  Export
                </TabsTrigger>
              </TabsList>

              <TabsContent value="reviews" className="mt-6">
                <ReviewsTable reviews={result.reviews} />
              </TabsContent>

              <TabsContent value="topics" className="mt-6">
                <TopicsList topics={result.topics} />
              </TabsContent>

              <TabsContent value="export" className="mt-6">
                <div className="max-w-md">
                  <ExportOptions jobId={result.job_id} />
                </div>
              </TabsContent>
            </Tabs>
          </div>
        )}
      </main>

      <Footer />
      <Toaster />
    </div>
  );
}

function App() {
  return (
    <ThemeProvider defaultTheme="system" storageKey="sentiment-dashboard-theme">
      <AppContent />
    </ThemeProvider>
  );
}

export default App;
