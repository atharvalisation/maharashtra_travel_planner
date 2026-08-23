# -*- coding: utf-8 -*-
"""
Export Routes for PDF and JSON itinerary downloads.
Uses ReportLab to build formatted travel itineraries.
"""
import io
import json
from flask import Blueprint, send_file, jsonify
from models import Trip, Itinerary
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

export_bp = Blueprint('export', __name__)

@export_bp.route('/itinerary/<int:trip_id>/json')
def export_json(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    if not trip.itinerary:
        return jsonify({'error': 'No itinerary generated for this trip yet'}), 404

    data = {
        'trip': trip.to_dict(),
        'itinerary': trip.itinerary.to_dict()
    }
    
    response = jsonify(data)
    response.headers['Content-Disposition'] = f'attachment; filename="itinerary_trip_{trip_id}.json"'
    return response

@export_bp.route('/itinerary/<int:trip_id>/pdf')
def export_pdf(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    if not trip.itinerary:
        return "Itinerary not generated yet.", 404

    itin = trip.itinerary
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=colors.HexColor('#0F172A'),
        alignment=1
    )
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        leading=14,
        textColor=colors.HexColor('#64748B'),
        alignment=1
    )
    h2_style = ParagraphStyle(
        'SectionH2',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=16,
        textColor=colors.HexColor('#D97706'),
        spaceBefore=12,
        spaceAfter=6
    )
    body_style = styles['Normal']
    body_style.fontSize = 9
    body_style.leading = 11

    story = []

    # 1. Header
    story.append(Paragraph("MAHARASHTRA SMART AI TRAVEL PLANNER", subtitle_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph(f"{trip.title}", title_style))
    story.append(Paragraph(f"Destination: <b>{trip.destination.name}</b> ({trip.destination.region}) | Duration: <b>{trip.num_days} Days</b> | Group: <b>{trip.travel_group_type} ({trip.num_travelers} Travelers)</b>", subtitle_style))
    story.append(Spacer(1, 14))

    # 2. Trip & Budget Summary Table
    story.append(Paragraph("Trip & Budget Breakdown", h2_style))
    summary_data = [
        ["Total Budget Allocated", f"INR {trip.budget:,.2f}", "Budget Status", itin.budget_status],
        ["Estimated Total Cost", f"INR {itin.total_estimated_cost:,.2f}", "Cost Per Person", f"INR {round(itin.total_estimated_cost / max(trip.num_travelers, 1), 2):,.2f}"],
        ["Accommodation", f"INR {itin.hotel_cost:,.2f}", "Selected Hotel", itin.hotel.name if itin.hotel else "Standard Stay"],
        ["Food & Dining", f"INR {itin.food_cost:,.2f}", "Local Transport", f"INR {itin.transport_cost:,.2f}"],
        ["Attraction Entry Fees", f"INR {itin.entry_fee_cost:,.2f}", "Activities & Safaris", f"INR {itin.activity_cost:,.2f}"]
    ]
    t_summary = Table(summary_data, colWidths=[130, 135, 130, 145])
    t_summary.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#F8FAFC')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#1E293B')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (2, 0), (2, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(t_summary)
    story.append(Spacer(1, 12))

    # 3. Day by Day Schedule
    story.append(Paragraph("Day-by-Day Chronological Itinerary", h2_style))
    
    # Organize items by day
    days_dict = {}
    for item in itin.items:
        if item.day_number not in days_dict:
            days_dict[item.day_number] = []
        days_dict[item.day_number].append(item)

    for day_num, items in sorted(days_dict.items()):
        story.append(Paragraph(f"<b>Day {day_num}</b>", ParagraphStyle('DayHeader', parent=h2_style, fontSize=11, textColor=colors.HexColor('#1E293B'), spaceBefore=8, spaceAfter=4)))
        
        table_data = [["Timing", "Type", "Activity / Destination", "Est. Cost", "Notes"]]
        for itm in items:
            table_data.append([
                f"{itm.start_time}-{itm.end_time}",
                itm.item_type,
                Paragraph(itm.name, body_style),
                f"INR {int(itm.estimated_cost)}" if itm.estimated_cost else "Free",
                Paragraph(itm.notes or "", body_style)
            ])

        t_day = Table(table_data, colWidths=[65, 60, 165, 60, 190])
        t_day.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0F172A')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E2E8F0')),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8FAFC')]),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('TOPPADDING', (0, 0), (-1, -1), 3),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ]))
        story.append(t_day)
        story.append(Spacer(1, 8))

    doc.build(story)
    buffer.seek(0)
    
    return send_file(
        buffer,
        as_attachment=True,
        download_name=f"Maharashtra_Travel_Itinerary_Trip_{trip_id}.pdf",
        mimetype='application/pdf'
    )
