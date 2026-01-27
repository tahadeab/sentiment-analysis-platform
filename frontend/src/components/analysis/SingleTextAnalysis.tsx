import { useState } from 'react';
import { Send, Sparkles, Languages, Tag, Hash } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Textarea } from '@/components/ui/textarea';
import { Badge } from '@/components/ui/badge';
import { Progress } from '@/components/ui/progress';
import { Alert, AlertDescription } from '@/components/ui/alert';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select';
import { useSingleAnalysis } from '@/hooks/useSingleAnalysis';
import { SentimentBadge } from './SentimentBadge';

const SAMPLE_TEXTS = [
  { text: 'الخدمة كانت ممتازة وسرعة التوصيل رائعة جداً', lang: 'ar', label: 'positive' },
  { text: 'المنتج سيء جداً ولا أنصح به أبداً', lang: 'ar', label: 'negative' },
  { text: 'The product quality is amazing, highly recommended!', lang: 'en', label: 'positive' },
  { text: 'Very disappointed with the customer service', lang: 'en', label: 'negative' },
];

export function SingleTextAnalysis() {
  const [text, setText] = useState('');
  const [language, setLanguage] = useState<'auto' | 'ar' | 'en'>('auto');
  const { isAnalyzing, result, error, analyze, reset } = useSingleAnalysis();

  const handleAnalyze = async () => {
    await analyze(text, language);
  };

  const loadSample = (sample: typeof SAMPLE_TEXTS[0]) => {
    setText(sample.text);
    setLanguage(sample.lang as 'ar' | 'en');
    reset();
  };

  const getConfidenceColor = (confidence: number) => {
    if (confidence >= 0.8) return 'bg-green-500';
    if (confidence >= 0.6) return 'bg-yellow-500';
    return 'bg-orange-500';
  };

  return (
    <Card className="w-full">
      <CardHeader>
        <CardTitle className="flex items-center gap-2">
          <Sparkles className="h-5 w-5 text-primary" />
          Single Text Analysis
        </CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        {/* Sample Texts */}
        <div className="flex flex-wrap gap-2">
          <span className="text-sm text-muted-foreground">Try a sample:</span>
          {SAMPLE_TEXTS.map((sample, idx) => (
            <button
              key={idx}
              onClick={() => loadSample(sample)}
              className="text-xs text-primary hover:underline"
            >
              {sample.label} ({sample.lang})
            </button>
          ))}
        </div>

        {/* Input */}
        <div className="space-y-2">
          <Textarea
            placeholder="Enter text to analyze..."
            value={text}
            onChange={(e) => setText(e.target.value)}
            className="min-h-[120px] resize-none"
            disabled={isAnalyzing}
          />
          <div className="flex items-center justify-between">
            <Select
              value={language}
              onValueChange={(value: 'auto' | 'ar' | 'en') => setLanguage(value)}
              disabled={isAnalyzing}
            >
              <SelectTrigger className="w-40">
                <Languages className="h-4 w-4 mr-2" />
                <SelectValue />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="auto">Auto Detect</SelectItem>
                <SelectItem value="ar">Arabic</SelectItem>
                <SelectItem value="en">English</SelectItem>
              </SelectContent>
            </Select>
            <span className="text-sm text-muted-foreground">
              {text.length} characters
            </span>
          </div>
        </div>

        {/* Analyze Button */}
        <Button
          onClick={handleAnalyze}
          disabled={!text.trim() || isAnalyzing}
          className="w-full"
        >
          {isAnalyzing ? (
            <>
              <div className="mr-2 h-4 w-4 animate-spin rounded-full border-2 border-current border-t-transparent" />
              Analyzing...
            </>
          ) : (
            <>
              <Send className="mr-2 h-4 w-4" />
              Analyze Text
            </>
          )}
        </Button>

        {/* Error */}
        {error && (
          <Alert variant="destructive">
            <AlertDescription>{error}</AlertDescription>
          </Alert>
        )}

        {/* Results */}
        {result && (
          <div className="space-y-4 border rounded-lg p-4 bg-muted/30">
            <div className="flex items-center justify-between">
              <h4 className="font-medium">Analysis Result</h4>
              <Badge variant="outline">
                <Languages className="h-3 w-3 mr-1" />
                {result.language}
              </Badge>
            </div>

            {/* Sentiment */}
            <div className="space-y-2">
              <div className="flex items-center justify-between">
                <span className="text-sm text-muted-foreground">Sentiment</span>
                <SentimentBadge label={result.label} />
              </div>
              <div className="space-y-1">
                <div className="flex justify-between text-sm">
                  <span>Confidence</span>
                  <span>{(result.confidence * 100).toFixed(1)}%</span>
                </div>
                <Progress
                  value={result.confidence * 100}
                  className={`h-2 ${getConfidenceColor(result.confidence)}`}
                />
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-muted-foreground">Sentiment Score</span>
                <span className={result.score > 0 ? 'text-green-600' : result.score < 0 ? 'text-red-600' : 'text-gray-600'}>
                  {result.score > 0 ? '+' : ''}{result.score.toFixed(3)}
                </span>
              </div>
            </div>

            {/* Keywords */}
            {result.keywords && result.keywords.length > 0 && (
              <div className="space-y-2">
                <div className="flex items-center gap-2 text-sm text-muted-foreground">
                  <Hash className="h-4 w-4" />
                  <span>Keywords</span>
                </div>
                <div className="flex flex-wrap gap-2">
                  {result.keywords.map((keyword, idx) => (
                    <Badge key={idx} variant="secondary">
                      {keyword}
                    </Badge>
                  ))}
                </div>
              </div>
            )}

            {/* Topics */}
            {result.topics && result.topics.length > 0 && (
              <div className="space-y-2">
                <div className="flex items-center gap-2 text-sm text-muted-foreground">
                  <Tag className="h-4 w-4" />
                  <span>Topics</span>
                </div>
                <div className="flex flex-wrap gap-2">
                  {result.topics.map((topic, idx) => (
                    <Badge key={idx} variant="outline">
                      {topic}
                    </Badge>
                  ))}
                </div>
              </div>
            )}
          </div>
        )}
      </CardContent>
    </Card>
  );
}
