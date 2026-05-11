"""Generate a Telecel Fibre QR code PDF."""
import qrcode
from qrcode.constants import ERROR_CORRECT_H
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
from io import BytesIO

URL = "https://forms.gle/2w1ms2MxvQ7f1oBP6"
OUTPUT = "telecel_fibre_qr.pdf"

RED = HexColor("#E2001A")
DARK = HexColor("#1a1a1a")
MUTED = HexColor("#555555")

# ── Build QR code in memory ──
qr = qrcode.QRCode(
    version=None,
    error_correction=ERROR_CORRECT_H,
    box_size=20,
    border=2,
)
qr.add_data(URL)
qr.make(fit=True)
qr_img = qr.make_image(fill_color="#1a1a1a", back_color="white").convert("RGB")
buf = BytesIO()
qr_img.save(buf, format="PNG")
buf.seek(0)
qr_reader = ImageReader(buf)

# ── PDF setup ──
page_w, page_h = A4
c = canvas.Canvas(OUTPUT, pagesize=A4)

# Top red banner
banner_h = 150
c.setFillColor(RED)
c.rect(0, page_h - banner_h, page_w, banner_h, fill=1, stroke=0)

# Telecel wordmark (top-left of banner)
c.setFillColor(white)
c.setFont("Helvetica-Bold", 28)
c.drawString(50, page_h - 55, "Telecel")
c.setFont("Helvetica", 11)
c.drawString(50, page_h - 75, "Fibre Broadband")

# Headline (centered in banner)
c.setFillColor(white)
c.setFont("Helvetica-Bold", 38)
headline = "Ultra Fast Internet Connection"
text_w = c.stringWidth(headline, "Helvetica-Bold", 38)
c.drawString((page_w - text_w) / 2, page_h - banner_h + 55, headline)

# Sub-headline under banner
c.setFillColor(DARK)
c.setFont("Helvetica-Bold", 20)
sub = "Scan to Register Your Interest"
text_w = c.stringWidth(sub, "Helvetica-Bold", 20)
c.drawString((page_w - text_w) / 2, page_h - banner_h - 60, sub)

# Tagline
c.setFillColor(MUTED)
c.setFont("Helvetica", 13)
tag = "Discover why Telecel Fibre Broadband is the right choice for you."
text_w = c.stringWidth(tag, "Helvetica", 13)
c.drawString((page_w - text_w) / 2, page_h - banner_h - 85, tag)

# ── QR code (centered) ──
qr_size = 280
qr_x = (page_w - qr_size) / 2
qr_y = page_h - banner_h - 100 - qr_size - 20

# Red frame around QR
frame_pad = 14
c.setFillColor(RED)
c.roundRect(
    qr_x - frame_pad,
    qr_y - frame_pad,
    qr_size + 2 * frame_pad,
    qr_size + 2 * frame_pad,
    12,
    fill=1,
    stroke=0,
)
# White inner background
c.setFillColor(white)
c.roundRect(
    qr_x - frame_pad + 6,
    qr_y - frame_pad + 6,
    qr_size + 2 * frame_pad - 12,
    qr_size + 2 * frame_pad - 12,
    8,
    fill=1,
    stroke=0,
)
# Draw QR
c.drawImage(qr_reader, qr_x, qr_y, width=qr_size, height=qr_size, mask='auto')

# Instructions below QR
c.setFillColor(DARK)
c.setFont("Helvetica-Bold", 14)
instr = "Point your phone camera at the QR code"
text_w = c.stringWidth(instr, "Helvetica-Bold", 14)
c.drawString((page_w - text_w) / 2, qr_y - 50, instr)

# Benefits row
c.setFillColor(MUTED)
c.setFont("Helvetica", 11)
benefits = "Lightning-Fast Speeds  •  Rock-Solid Reliability  •  Ghana's Trusted Network"
text_w = c.stringWidth(benefits, "Helvetica", 11)
c.drawString((page_w - text_w) / 2, qr_y - 75, benefits)

# Bottom red bar with footer
footer_h = 50
c.setFillColor(RED)
c.rect(0, 0, page_w, footer_h, fill=1, stroke=0)
c.setFillColor(white)
c.setFont("Helvetica-Bold", 11)
footer_text = "© 2025 Telecel Ghana  •  All rights reserved"
text_w = c.stringWidth(footer_text, "Helvetica-Bold", 11)
c.drawString((page_w - text_w) / 2, 20, footer_text)

c.save()
print(f"PDF saved: {OUTPUT}")
print(f"QR target: {URL}")
