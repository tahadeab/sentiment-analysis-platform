import { useState } from 'react';
import { Sparkles, ChevronDown, ChevronUp, MessageSquare } from 'lucide-react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Progress } from '@/components/ui/progress';
import { Collapsible, CollapsibleContent, CollapsibleTrigger } from '@/components/ui/collapsible';
import type { TopicResult } from '@/types';

interface TopicsListProps {
  topics: TopicResult[];
}

export function TopicsList({ topics }: TopicsListProps) {
  const [expandedTopics, setExpandedTopics] = useState<Set<number>>(new Set());

  const toggleTopic = (topicId: number) => {
    const newExpanded = new Set(expandedTopics);
    if (newExpanded.has(topicId)) {
      newExpanded.delete(topicId);
    } else {
      newExpanded.add(topicId);
    }
    setExpandedTopics(newExpanded);
  };

  return (
    <Card className="w-full">
      <CardHeader>
        <CardTitle className="flex items-center gap-2">
          <Sparkles className="h-5 w-5 text-primary" />
          Topics ({topics.length})
        </CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        {topics.map((topic) => (
          <Collapsible
            key={topic.topic_id}
            open={expandedTopics.has(topic.topic_id)}
            onOpenChange={() => toggleTopic(topic.topic_id)}
          >
            <div className="border rounded-lg p-4">
              <div className="flex items-start justify-between">
                <div className="flex-1">
                  <div className="flex items-center gap-2 mb-2">
                    <h4 className="font-medium">{topic.name}</h4>
                    <Badge variant="secondary">{topic.count} reviews</Badge>
                  </div>
                  <div className="flex flex-wrap gap-1 mb-3">
                    {topic.keywords.map((keyword, idx) => (
                      <Badge key={idx} variant="outline" className="text-xs">
                        {keyword}
                      </Badge>
                    ))}
                  </div>
                  <div className="space-y-1">
                    <div className="flex justify-between text-sm">
                      <span className="text-muted-foreground">Prevalence</span>
                      <span>{(topic.percentage * 100).toFixed(1)}%</span>
                    </div>
                    <Progress value={topic.percentage * 100} className="h-2" />
                  </div>
                </div>
                <CollapsibleTrigger asChild>
                  <Button variant="ghost" size="sm">
                    {expandedTopics.has(topic.topic_id) ? (
                      <ChevronUp className="h-4 w-4" />
                    ) : (
                      <ChevronDown className="h-4 w-4" />
                    )}
                  </Button>
                </CollapsibleTrigger>
              </div>

              <CollapsibleContent>
                <div className="mt-4 pt-4 border-t">
                  <h5 className="text-sm font-medium mb-2 flex items-center gap-2">
                    <MessageSquare className="h-4 w-4" />
                    Representative Reviews
                  </h5>
                  <div className="space-y-2">
                    {topic.representative_texts.map((text, idx) => (
                      <p
                        key={idx}
                        className="text-sm text-muted-foreground bg-muted p-2 rounded"
                      >
                        "{text.length > 150 ? text.substring(0, 150) + '...' : text}"
                      </p>
                    ))}
                  </div>
                </div>
              </CollapsibleContent>
            </div>
          </Collapsible>
        ))}
      </CardContent>
    </Card>
  );
}
