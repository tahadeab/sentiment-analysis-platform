"""Export service for generating reports."""
import io
import logging
from datetime import datetime
from typing import Dict, List, Optional

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from app.core.config import EXPORTS_DIR, settings
from app.core.database import JobModel

logger = logging.getLogger(__name__)


class ExportService:
    """Service for exporting analysis results."""
    
    async def export_pdf(
        self,
        job: JobModel,
        sections: List[str],
    ) -> str:
        """Export analysis results as PDF report."""
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        from reportlab.lib.enums import TA_CENTER, TA_RIGHT, TA_LEFT
        
        import matplotlib.pyplot as plt
        import arabic_reshaper
        from bidi.algorithm import get_display
        
        # Register Arabic font
        try:
            pdfmetrics.registerFont(TTFont('Arabic', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
        except:
            pass
        
        output_path = EXPORTS_DIR / f"report_{job.id}.pdf"
        
        doc = SimpleDocTemplate(
            str(output_path),
            pagesize=A4,
            rightMargin=50,
            leftMargin=50,
            topMargin=50,
            bottomMargin=50,
        )
        
        styles = getSampleStyleSheet()
        story = []
        
        # Title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            spaceAfter=30,
            alignment=TA_CENTER,
        )
        story.append(Paragraph("Analysis Report", title_style))
        story.append(Spacer(1, 20))
        
        # Metadata
        story.append(Paragraph(f"<b>File:</b> {job.filename}", styles['Normal']))
        story.append(Paragraph(f"<b>Generated:</b> {datetime.now().strftime('%Y-%m-%d %H:%M')}", styles['Normal']))
        story.append(Paragraph(f"<b>Job ID:</b> {job.id}", styles['Normal']))
        story.append(Spacer(1, 20))
        
        if "summary" in sections and job.results:
            story.append(Paragraph("Summary Statistics", styles['Heading2']))
            story.append(Spacer(1, 10))
            
            summary = job.results.get("summary", {})
            summary_data = [
                ["Metric", "Value"],
                ["Total Reviews", str(summary.get("total", 0))],
                ["Positive %", f"{summary.get('positive', 0) * 100:.1f}%"],
                ["Neutral %", f"{summary.get('neutral', 0) * 100:.1f}%"],
                ["Negative %", f"{summary.get('negative', 0) * 100:.1f}%"],
                ["Topics Found", str(summary.get("topics_count", 0))],
                ["Avg Confidence", f"{summary.get('avg_confidence', 0):.2f}"],
            ]
            
            summary_table = Table(summary_data, colWidths=[3*inch, 2*inch])
            summary_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4F46E5')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ]))
            story.append(summary_table)
            story.append(Spacer(1, 20))
        
        if "topics" in sections and job.results:
            story.append(PageBreak())
            story.append(Paragraph("Topics", styles['Heading2']))
            story.append(Spacer(1, 10))
            
            topics = job.results.get("topics", [])
            for topic in topics[:10]:  # Top 10 topics
                story.append(Paragraph(f"<b>{topic['name']}</b>", styles['Heading3']))
                story.append(Paragraph(f"Count: {topic['count']} ({topic['percentage']*100:.1f}%)", styles['Normal']))
                story.append(Paragraph(f"Keywords: {', '.join(topic['keywords'][:5])}", styles['Normal']))
                story.append(Spacer(1, 10))
        
        if "reviews" in sections and job.results:
            story.append(PageBreak())
            story.append(Paragraph("Sample Reviews", styles['Heading2']))
            story.append(Spacer(1, 10))
            
            reviews = job.results.get("reviews", [])
            
            # Top positive
            story.append(Paragraph("Top Positive Reviews:", styles['Heading3']))
            positive_reviews = [r for r in reviews if r['sentiment_label'] == 'positive']
            positive_reviews.sort(key=lambda x: x['confidence'], reverse=True)
            
            for review in positive_reviews[:3]:
                text = review['original_text'][:200] + "..." if len(review['original_text']) > 200 else review['original_text']
                story.append(Paragraph(f"• {text}", styles['Normal']))
                story.append(Paragraph(f"  <i>Confidence: {review['confidence']:.2f}</i>", styles['Normal']))
                story.append(Spacer(1, 5))
            
            story.append(Spacer(1, 10))
            
            # Top negative
            story.append(Paragraph("Top Negative Reviews:", styles['Heading3']))
            negative_reviews = [r for r in reviews if r['sentiment_label'] == 'negative']
            negative_reviews.sort(key=lambda x: x['confidence'], reverse=True)
            
            for review in negative_reviews[:3]:
                text = review['original_text'][:200] + "..." if len(review['original_text']) > 200 else review['original_text']
                story.append(Paragraph(f"• {text}", styles['Normal']))
                story.append(Paragraph(f"  <i>Confidence: {review['confidence']:.2f}</i>", styles['Normal']))
                story.append(Spacer(1, 5))
        
        # Build PDF
        doc.build(story)
        
        return str(output_path)
    
    async def export_csv(
        self,
        job: JobModel,
        include_reviews: bool = True,
        include_topics: bool = True,
    ) -> str:
        """Export analysis results as CSV."""
        output_path = EXPORTS_DIR / f"data_{job.id}.csv"
        
        if not job.results:
            raise ValueError("No results to export")
        
        if include_reviews:
            reviews = job.results.get("reviews", [])
            df = pd.DataFrame(reviews)
            df.to_csv(output_path, index=False, encoding="utf-8-sig")
        elif include_topics:
            topics = job.results.get("topics", [])
            df = pd.DataFrame(topics)
            df.to_csv(output_path, index=False, encoding="utf-8-sig")
        else:
            # Export summary only
            summary = job.results.get("summary", {})
            df = pd.DataFrame([summary])
            df.to_csv(output_path, index=False, encoding="utf-8-sig")
        
        return str(output_path)
    
    def create_visualizations(self, results: Dict) -> Dict[str, str]:
        """Create visualization charts."""
        visualizations = {}
        
        # Sentiment distribution pie chart
        summary = results.get("summary", {})
        if summary:
            fig = go.Figure(data=[go.Pie(
                labels=['Positive', 'Neutral', 'Negative'],
                values=[summary.get('positive', 0), summary.get('neutral', 0), summary.get('negative', 0)],
                marker_colors=['#22c55e', '#6b7280', '#ef4444'],
            )])
            fig.update_layout(title_text='Sentiment Distribution')
            visualizations['sentiment_pie'] = fig.to_json()
        
        # Topics bar chart
        topics = results.get("topics", [])
        if topics:
            topic_names = [t['name'][:20] for t in topics[:10]]
            topic_counts = [t['count'] for t in topics[:10]]
            
            fig = go.Figure(data=[go.Bar(
                x=topic_names,
                y=topic_counts,
                marker_color='#4F46E5',
            )])
            fig.update_layout(
                title_text='Top Topics',
                xaxis_title='Topic',
                yaxis_title='Count',
            )
            visualizations['topics_bar'] = fig.to_json()
        
        # Time series
        time_series = results.get("time_series", [])
        if time_series:
            dates = [t['date'] for t in time_series]
            positive = [t['positive'] for t in time_series]
            neutral = [t['neutral'] for t in time_series]
            negative = [t['negative'] for t in time_series]
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=dates, y=positive, name='Positive', line=dict(color='#22c55e')))
            fig.add_trace(go.Scatter(x=dates, y=neutral, name='Neutral', line=dict(color='#6b7280')))
            fig.add_trace(go.Scatter(x=dates, y=negative, name='Negative', line=dict(color='#ef4444')))
            fig.update_layout(
                title_text='Sentiment Over Time',
                xaxis_title='Date',
                yaxis_title='Count',
            )
            visualizations['time_series'] = fig.to_json()
        
        return visualizations


# Global instance
export_service = ExportService()
