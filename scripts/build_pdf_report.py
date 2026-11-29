#!/usr/bin/env python3
"""Build a publication-grade PDF from report.md using pandoc and weasyprint."""

import re
import subprocess
import sys
from pathlib import Path

import weasyprint

REPORT_DIR = Path("/Users/Aissa/Desktop/s9/embbeded_system/projet/security/reports/broker-communication.md")
REPORT_MD = REPORT_DIR / "report.md"
REPORT_PDF = REPORT_DIR / "report.pdf"

# High-resolution, professional SVG architecture diagram
SVG_DIAGRAM = """
<div class="diagram-container" style="text-align: center; margin: 25px 0;">
<svg width="740" height="420" viewBox="0 0 740 420" xmlns="http://www.w3.org/2000/svg" style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background: #fafbfc; border: 1px solid #e1e4e8; border-radius: 8px;">
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#0969da"/>
    </marker>
    <marker id="arrow-red" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#cf222e"/>
    </marker>
    <marker id="arrow-dark" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#24292f"/>
    </marker>
  </defs>

  <!-- Title -->
  <text x="370" y="24" text-anchor="middle" font-size="14" font-weight="bold" fill="#24292f">EnviroMesh Two-Tier IoT Infrastructure &amp; Adversarial Attack Topology</text>

  <!-- FIELD TIER -->
  <rect x="20" y="45" width="200" height="155" rx="6" fill="#f6f8fa" stroke="#d0d7de" stroke-width="1.5"/>
  <rect x="20" y="45" width="200" height="26" rx="6" fill="#eaeef2"/>
  <text x="120" y="62" text-anchor="middle" font-size="11" font-weight="bold" fill="#24292f">1. Field Sensor Layer</text>

  <rect x="30" y="80" width="180" height="50" rx="4" fill="#ffffff" stroke="#d0d7de"/>
  <text x="120" y="98" text-anchor="middle" font-size="10" font-weight="bold" fill="#0969da">LoRa Node (G11, G41)</text>
  <text x="120" y="114" text-anchor="middle" font-size="9" fill="#57606a">SX1278 SPI 433 MHz RF</text>

  <rect x="30" y="140" width="180" height="50" rx="4" fill="#ffffff" stroke="#d0d7de"/>
  <text x="120" y="158" text-anchor="middle" font-size="10" font-weight="bold" fill="#0969da">Wi-Fi Node (G31, G51)</text>
  <text x="120" y="174" text-anchor="middle" font-size="9" fill="#57606a">Plaintext MQTT (TCP 1883)</text>

  <!-- EDGE GATEWAY TIER -->
  <rect x="270" y="45" width="200" height="155" rx="6" fill="#f0fdf4" stroke="#86efac" stroke-width="1.5"/>
  <rect x="270" y="45" width="200" height="26" rx="6" fill="#dcfce7"/>
  <text x="370" y="62" text-anchor="middle" font-size="11" font-weight="bold" fill="#166534">2. Gateway (192.168.236.180)</text>

  <rect x="280" y="78" width="180" height="34" rx="4" fill="#ffffff" stroke="#86efac"/>
  <text x="370" y="94" text-anchor="middle" font-size="9.5" font-weight="bold" fill="#15803d">Local Ingestion Service</text>
  <text x="370" y="105" text-anchor="middle" font-size="8.5" fill="#57606a">LoRa SPI &amp; Local MQTT Listener</text>

  <rect x="280" y="118" width="180" height="34" rx="4" fill="#ffffff" stroke="#86efac"/>
  <text x="370" y="134" text-anchor="middle" font-size="9.5" font-weight="bold" fill="#15803d">SQLite Buffer (WAL Mode)</text>
  <text x="370" y="145" text-anchor="middle" font-size="8.5" fill="#57606a">Outage Protection &amp; Queue</text>

  <rect x="280" y="158" width="180" height="34" rx="4" fill="#ffffff" stroke="#86efac"/>
  <text x="370" y="174" text-anchor="middle" font-size="9.5" font-weight="bold" fill="#15803d">MQTT Forwarder Service</text>
  <text x="370" y="185" text-anchor="middle" font-size="8.5" fill="#57606a">Paho 2.1.0 Batch Publisher</text>

  <!-- ATTACKER STATION -->
  <rect x="520" y="45" width="200" height="155" rx="6" fill="#fef2f2" stroke="#fca5a5" stroke-width="1.5"/>
  <rect x="520" y="45" width="200" height="26" rx="6" fill="#fee2e2"/>
  <text x="620" y="62" text-anchor="middle" font-size="11" font-weight="bold" fill="#991b1b">3. Kali Linux (192.168.236.40)</text>

  <rect x="530" y="78" width="180" height="34" rx="4" fill="#ffffff" stroke="#fca5a5"/>
  <text x="620" y="94" text-anchor="middle" font-size="9.5" font-weight="bold" fill="#b91c1c">Ettercap 0.8.3.1 (MitM)</text>
  <text x="620" y="105" text-anchor="middle" font-size="8.5" fill="#57606a">ARP Remote Poisoning</text>

  <rect x="530" y="118" width="180" height="34" rx="4" fill="#ffffff" stroke="#fca5a5"/>
  <text x="620" y="134" text-anchor="middle" font-size="9.5" font-weight="bold" fill="#b91c1c">Wireshark 4.x Packet Sniffer</text>
  <text x="620" y="145" text-anchor="middle" font-size="8.5" fill="#57606a">Decodes Plaintext JSON</text>

  <rect x="530" y="158" width="180" height="34" rx="4" fill="#ffffff" stroke="#fca5a5"/>
  <text x="620" y="174" text-anchor="middle" font-size="9.5" font-weight="bold" fill="#b91c1c">Python Attack Toolchain</text>
  <text x="620" y="185" text-anchor="middle" font-size="8.5" fill="#57606a">payload.py &amp; brute.py</text>

  <!-- CORE TIER -->
  <rect x="120" y="250" width="500" height="155" rx="6" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.5"/>
  <rect x="120" y="250" width="500" height="26" rx="6" fill="#dbeafe"/>
  <text x="370" y="267" text-anchor="middle" font-size="11" font-weight="bold" fill="#1e40af">4. EnviroMesh Core Server (192.168.236.194)</text>

  <rect x="135" y="285" width="220" height="50" rx="4" fill="#ffffff" stroke="#93c5fd"/>
  <text x="245" y="303" text-anchor="middle" font-size="10" font-weight="bold" fill="#1d4ed8">Central EMQX Broker v5.8.8-ce</text>
  <text x="245" y="318" text-anchor="middle" font-size="8.5" fill="#57606a">TCP: 1883 | TLS: 8883 | HTTP: 18083</text>
  <text x="245" y="328" text-anchor="middle" font-size="8" fill="#57606a">Built-in DB &amp; ACL Engine</text>

  <rect x="385" y="285" width="220" height="50" rx="4" fill="#ffffff" stroke="#93c5fd"/>
  <text x="495" y="303" text-anchor="middle" font-size="10" font-weight="bold" fill="#1d4ed8">FastAPI Backend Subscriber</text>
  <text x="495" y="318" text-anchor="middle" font-size="8.5" fill="#57606a">Subscribes: enviromesh/gateway/+/telemetry</text>
  <text x="495" y="328" text-anchor="middle" font-size="8" fill="#57606a">mqtt_subscriber.py (QoS 1)</text>

  <rect x="135" y="345" width="220" height="48" rx="4" fill="#ffffff" stroke="#93c5fd"/>
  <text x="245" y="364" text-anchor="middle" font-size="10" font-weight="bold" fill="#1d4ed8">Telemetry Validator Service</text>
  <text x="245" y="378" text-anchor="middle" font-size="8.5" fill="#57606a">Physical Range Check (-40 to 85 °C)</text>
  <text x="245" y="388" text-anchor="middle" font-size="8" fill="#57606a">telemetry_validator.py</text>

  <rect x="385" y="345" width="220" height="48" rx="4" fill="#ffffff" stroke="#93c5fd"/>
  <text x="495" y="364" text-anchor="middle" font-size="10" font-weight="bold" fill="#1d4ed8">TimescaleDB Hypertable</text>
  <text x="495" y="378" text-anchor="middle" font-size="8.5" fill="#57606a">sensor_telemetry &amp; Deduplication</text>
  <text x="495" y="388" text-anchor="middle" font-size="8" fill="#57606a">database_writer.py</text>

  <!-- ARROWS / DATA FLOWS -->
  <!-- Sensors to Gateway -->
  <line x1="220" y1="120" x2="264" y2="120" stroke="#0969da" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="242" y="114" text-anchor="middle" font-size="8" font-weight="bold" fill="#0969da">Ingest</text>

  <!-- Gateway to Core EMQX -->
  <path d="M 370 200 L 370 230 L 245 230 L 245 279" fill="none" stroke="#15803d" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="320" y="225" text-anchor="middle" font-size="8.5" font-weight="bold" fill="#15803d">Forward (TCP 1883 / TLS 8883)</text>

  <!-- Core internal connections -->
  <line x1="355" y1="310" x2="379" y2="310" stroke="#1e40af" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="495" y1="335" x2="495" y2="339" stroke="#1e40af" stroke-width="1.5"/>
  <line x1="495" y1="339" x2="245" y2="339" stroke="#1e40af" stroke-width="1.5"/>
  <line x1="245" y1="339" x2="245" y2="341" stroke="#1e40af" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="355" y1="369" x2="379" y2="369" stroke="#1e40af" stroke-width="1.5" marker-end="url(#arrow)"/>

  <!-- ATTACK VECTORS (Red Dashed) -->
  <!-- Kali ARP to Gateway -->
  <path d="M 520 110 L 476 110" fill="none" stroke="#cf222e" stroke-width="1.8" stroke-dasharray="4,3" marker-end="url(#arrow-red)"/>
  <text x="498" y="104" text-anchor="middle" font-size="7.5" font-weight="bold" fill="#cf222e">ARP Spoof</text>

  <!-- Kali Injection to Core -->
  <path d="M 620 200 L 620 238 L 275 238 L 275 279" fill="none" stroke="#cf222e" stroke-width="1.8" stroke-dasharray="4,3" marker-end="url(#arrow-red)"/>
  <text x="560" y="233" text-anchor="middle" font-size="8" font-weight="bold" fill="#cf222e">Unauthorized Publish &amp; REST Brute-Force</text>
</svg>
<div style="font-size: 9pt; font-style: italic; color: #57606a; margin-top: 6px;">Figure 1.1 – EnviroMesh Hierarchical IoT Communication Architecture and Laboratory Attack Surfaces.</div>
</div>
"""

CSS_STYLING = """
@page {
    size: A4;
    margin: 20mm 18mm 22mm 18mm;
    @top-left {
        content: "EnviroMesh Cybersecurity Technical Report";
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        font-size: 8pt;
        color: #656d76;
        border-bottom: 0.5px solid #d0d7de;
        padding-bottom: 4px;
        margin-bottom: 8px;
    }
    @top-right {
        content: "EMQX & IoT Vulnerability Assessment";
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        font-size: 8pt;
        color: #656d76;
        border-bottom: 0.5px solid #d0d7de;
        padding-bottom: 4px;
        margin-bottom: 8px;
    }
    @bottom-left {
        content: "Controlled Laboratory Security Evaluation — Academic Research";
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        font-size: 8pt;
        color: #656d76;
        border-top: 0.5px solid #d0d7de;
        padding-top: 4px;
    }
    @bottom-right {
        content: "Page " counter(page) " of " counter(pages);
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        font-size: 8pt;
        color: #656d76;
        border-top: 0.5px solid #d0d7de;
        padding-top: 4px;
    }
}

body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "DejaVu Sans", "Helvetica Neue", Arial, sans-serif;
    font-size: 10pt;
    line-height: 1.55;
    color: #1f2328;
    background-color: #ffffff;
}

/* Headings */
h1 {
    font-size: 19pt;
    line-height: 1.25;
    color: #092c5a;
    border-bottom: 2px solid #0969da;
    padding-bottom: 8px;
    margin-top: 0;
    margin-bottom: 14px;
}

h2 {
    font-size: 14pt;
    color: #092c5a;
    border-bottom: 1px solid #d0d7de;
    padding-bottom: 5px;
    margin-top: 24px;
    margin-bottom: 10px;
    page-break-after: avoid;
    break-after: avoid;
}

h3 {
    font-size: 11.5pt;
    color: #1f2328;
    margin-top: 18px;
    margin-bottom: 8px;
    page-break-after: avoid;
    break-after: avoid;
}

h4 {
    font-size: 10.5pt;
    color: #24292f;
    margin-top: 14px;
    margin-bottom: 6px;
    page-break-after: avoid;
    break-after: avoid;
}

p {
    margin-top: 0;
    margin-bottom: 10px;
    text-align: justify;
}

/* Metadata block styling */
p strong:first-child {
    color: #092c5a;
}

/* Images & Captions */
p img {
    display: block;
    max-width: 95%;
    max-height: 380px;
    margin: 12px auto 6px auto;
    border: 1px solid #d0d7de;
    border-radius: 4px;
    box-shadow: 0 1px 3px rgba(31, 35, 40, 0.12);
    page-break-inside: avoid;
    break-inside: avoid;
}

em {
    color: #57606a;
}

/* Image captions in paragraph */
p:has(img) + p em,
p > em:first-child {
    font-size: 8.5pt;
    text-align: center;
    display: block;
    margin-bottom: 12px;
}

/* Tables */
table {
    width: 100%;
    border-collapse: collapse;
    margin: 14px 0;
    font-size: 8.5pt;
    page-break-inside: avoid;
    break-inside: avoid;
}

th {
    background-color: #f6f8fa;
    color: #24292f;
    font-weight: 600;
    text-align: left;
    padding: 7px 10px;
    border: 1px solid #d0d7de;
}

td {
    padding: 6px 10px;
    border: 1px solid #d0d7de;
    vertical-align: top;
}

tr:nth-child(even) td {
    background-color: #fafbfc;
}

/* Code Blocks */
pre {
    background-color: #f6f8fa;
    border: 1px solid #d0d7de;
    border-radius: 5px;
    padding: 10px 12px;
    font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
    font-size: 8pt;
    line-height: 1.45;
    overflow-x: auto;
    margin: 12px 0;
    page-break-inside: avoid;
    break-inside: avoid;
}

code {
    font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
    font-size: 8.5pt;
    background-color: #eff1f3;
    padding: 1.5px 4.5px;
    border-radius: 3px;
    color: #cf222e;
}

pre code {
    background-color: transparent;
    padding: 0;
    border-radius: 0;
    color: #24292f;
    font-size: 8pt;
}

/* Blockquotes / Alerts */
blockquote {
    border-left: 3.5px solid #0969da;
    padding: 6px 14px;
    margin: 12px 0;
    color: #57606a;
    background-color: #f6f8fa;
    border-radius: 0 4px 4px 0;
    page-break-inside: avoid;
    break-inside: avoid;
}

blockquote p {
    margin-bottom: 0;
}

/* Lists */
ul, ol {
    margin-top: 0;
    margin-bottom: 10px;
    padding-left: 22px;
}

li {
    margin-bottom: 4px;
}

/* Horizontal rule */
hr {
    border: 0;
    height: 1px;
    background: #d0d7de;
    margin: 20px 0;
}

/* MathML math elements */
math {
    font-family: "Latin Modern Math", "Cambria Math", "STIX Two Math", serif;
}
"""

def generate_pdf():
    print(f"[*] Reading markdown source: {REPORT_MD}")
    
    # Run pandoc to convert markdown to HTML with MathML support
    cmd = [
        "pandoc",
        "--mathml",
        "-f", "markdown",
        "-t", "html5",
        str(REPORT_MD),
    ]
    
    print("[*] Running pandoc to convert Markdown to HTML5 with MathML...")
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    body_html = res.stdout

    # Replace mermaid block with our crafted SVG architecture diagram
    mermaid_pattern = re.compile(r'<pre class="mermaid"><code>.*?</code></pre>', re.DOTALL)
    if mermaid_pattern.search(body_html):
        print("[*] Found Mermaid code block. Substituting with high-resolution vector SVG architecture diagram...")
        body_html = mermaid_pattern.sub(SVG_DIAGRAM, body_html)
    else:
        print("[!] No mermaid block found to replace.")

    # Assemble complete HTML5 document with embedded styling
    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Security Assessment of MQTT Broker and IoT Communication Infrastructure</title>
<style>
{CSS_STYLING}
</style>
</head>
<body>
{body_html}
</body>
</html>
"""

    print(f"[*] Compiling PDF using WeasyPrint to: {REPORT_PDF}")
    # base_url is set to REPORT_DIR so relative image paths (./screenshots/...) resolve accurately
    doc = weasyprint.HTML(string=full_html, base_url=str(REPORT_DIR))
    doc.write_pdf(str(REPORT_PDF))

    size_kb = REPORT_PDF.stat().st_size / 1024
    print(f"[✔] PDF generation complete! Output saved at: {REPORT_PDF} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    generate_pdf()
