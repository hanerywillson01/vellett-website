# -*- coding: utf-8 -*-
r"""
publish_pdf_to_structured_guides_21_30.py
Publishes 10 high-demand SEO & GEO guides (21-30) targeting "PDF to structured data /
PDF catalog to Excel / industrial PDF extraction / ERP import" search queries.
Uses the exact unified VELLETT header, footer, typography, and 3-tab outcome structure
(zero pricing, zero banned jargon, zero AI boilerplate).
"""

import os
import re
import json
import html as html_lib

from unify_and_clean_site import (
    UNIFIED_UTILITY_AND_HEADER,
    UNIFIED_FOOTER,
    render_unified_guide_html,
    build_new_guide_body,
)

BASE_DIR = r"C:\Users\MSI\Desktop\vellett-website"
RESOURCES_DIR = os.path.join(BASE_DIR, "resources")
SITEMAP_PATH = os.path.join(BASE_DIR, "sitemap.xml")
LLMS_PATH = os.path.join(BASE_DIR, "llms.txt")
MD_DIR = r"C:\Users\MSI\Desktop\vellett_blogs"

PUB_DATE_STR = "November 30, 2026"
ISO_DATE = "2026-11-30"

GUIDES_21_30 = [
    {
        "slug": "21-convert-manufacturer-pdf-catalog-to-structured-excel-erp",
        "category": "PDF to Structured Excel",
        "read_time": "6 min read",
        "title": "How Do You Convert a Manufacturer PDF Catalog Into a Structured Excel Spreadsheet for ERP Import?",
        "meta_desc": "Step-by-step workflow to convert dense manufacturer PDF catalogs into structured 3-tab Excel spreadsheets ready for Prophet 21, Infor CSD, Eclipse, and NetSuite.",
        "lead": "Most manufacturer catalogs arrive as multi-column PDFs built for print, not databases. Turning them into a structured Excel sheet that actually imports into Prophet 21, Infor CSD, or NetSuite takes strict schema separation.",
        "sections": [
            {
                "h2": "Why One Flat Sheet Isn't Enough for PDF-to-Excel Conversion",
                "paragraphs": [
                    "When distributors try to force every specification from a valve or pneumatic catalog PDF into a single Excel sheet, two things break. First, ERP item masters like Prophet 21 and Infor CSD reject long, unformatted attribute strings. Second, stripping those engineering specs out to satisfy ERP limits leaves your website with zero searchable filters.",
                    "The cleanest approach outputs three linked tabs from every source PDF: <code>ERP_Import_Ready</code> for flat Row-1 ERP fields, <code>Ecommerce_Attributes</code> for structured web filters and clickable <code>Datasheet_URL</code> links, and <code>Discrepancy_Report</code> for any omitted factory spec."
                ]
            },
            {
                "h2": "Core Columns Required After Extracting a Supplier PDF",
                "table": {
                    "headers": ["Target Output Tab", "Required Structured Columns", "Primary Use Case"],
                    "rows": [
                        ["<code>ERP_Import_Ready</code>", "MPN, Manufacturer Code, Short Desc (30 char), UOM (<code>EA</code>/<code>BX</code>), Std Pack Qty, List Price, Status", "Error-free P21, Infor, Eclipse, and NetSuite uploads"],
                        ["<code>Ecommerce_Attributes</code>", "MPN, Brand, Series, Thread/Port Size, Max PSI, Voltage, Material, <code>Datasheet_URL</code>", "Faceted search filters on B2B web storefronts"],
                        ["<code>Discrepancy_Report</code>", "MPN, Flagged Field, Source Page Reference, Factory PDF Link", "Auditing missing ratings or UOM conflicts before import"]
                    ]
                }
            }
        ],
        "faqs": [
            {
                "q": "Can automated PDF-to-Excel tools convert a 100-page industrial catalog directly for ERP upload?",
                "a": "Automated converters routinely merge adjacent columns, drop leading zeros on part numbers, and miss critical footnote de-ratings. Structured verification against the factory PDF is required before touching production item masters."
            },
            {
                "q": "How fast can a messy manufacturer PDF be converted into a 3-tab Excel package?",
                "a": "Vellett converts 50–100 SKU pilot batches within 48 business hours and manages ongoing supplier catalog updates on a 48-hour turnaround."
            }
        ]
    },
    {
        "slug": "22-extract-multi-column-part-number-tables-from-pdf-without-breaking-rows",
        "category": "PDF Table Extraction",
        "read_time": "5 min read",
        "title": "How Do You Extract Multi-Column Part Number Tables From Technical PDFs Without Shifting Columns or Breaking Rows?",
        "meta_desc": "Stop multi-column industrial PDF tables from wrapping into broken Excel rows. Practical extraction rules for fluid power, valve, and bearing datasheets.",
        "lead": "Industrial PDF tables pack rotated headers, split cells, and wrapped descriptions onto single pages. Copying them straight into Excel scrambles columns by row 12.",
        "sections": [
            {
                "h2": "Three Structural Traps Inside Engineering PDF Tables",
                "bullets": [
                    "<strong>Merged Group Headers:</strong> Manufacturers frequently span one header like '1/4 Inch NPT Ports' across four sub-columns. Unmerging breaks column alignment unless each child row inherits the parent dimension explicitly.",
                    "<strong>Wrapped Multi-Line Part Descriptions:</strong> A single SKU description spanning three visual lines in a PDF often extracts as three separate spreadsheet rows with blank price cells.",
                    "<strong>Side-by-Side Dual Tables:</strong> Two narrow ordering tables printed left-to-right on the same PDF page merge into one wide, corrupted row when scraped linearly."
                ]
            },
            {
                "h2": "Verification Check After Extraction",
                "paragraphs": [
                    "Every extracted row must pass deterministic checks before leaving staging: zero blank MPN cells, one numeric list price per row, explicit UOM codes, and exact row-count parity with the printed PDF table."
                ]
            }
        ],
        "faqs": [
            {
                "q": "Why does copy-pasting from Adobe Reader into Excel shift columns on every other row?",
                "a": "PDFs store visual coordinates rather than true spreadsheet cell boundaries. Wrapped text lines and blank spacer cells cause plain copy-paste to collapse columns unpredictably."
            },
            {
                "q": "How do you verify zero shifted rows on a 1,500-SKU PDF extraction?",
                "a": "Run column-type assertions across every extracted sheet (MPN string patterns, numeric price validation, UOM allow-lists) and log any anomaly into a Discrepancy Report."
            }
        ]
    },
    {
        "slug": "23-why-adobe-acrobat-export-and-generic-ocr-fail-on-engineering-pdfs",
        "category": "PDF Data Quality",
        "read_time": "5 min read",
        "title": "Why Do Adobe Acrobat Export and Generic PDF-to-Excel Converters Fail on Industrial Engineering Catalogs?",
        "meta_desc": "Why generic PDF-to-Excel converters scramble thread sizes, drop leading zeros, and corrupt UOM multipliers on industrial supplier catalogs.",
        "lead": "Generic PDF-to-Excel tools work fine on simple bank statements. On an 80-page hydraulic or valve catalog, they silently corrupt part numbers and pressure ratings.",
        "sections": [
            {
                "h2": "Four Ways Generic Converters Corrupt Industrial Data",
                "table": {
                    "headers": ["Failure Mode", "What Generic OCR / Acrobat Does", "Impact Inside Your ERP"],
                    "rows": [
                        ["Leading-Zero Stripping", "Converts <code>0104-4-4</code> or <code>08210G002</code> into integers", "Fails MPN lookup and creates duplicate items"],
                        ["Fraction-to-Date Auto-Format", "Turns <code>3/8</code> or <code>1/4</code> pipe sizes into <code>Mar-08</code> / <code>Jan-04</code>", "Corrupts product descriptions and web filters"],
                        ["Missed Footnote Symbols", "Drops superscripts (<code>*</code>, <code>&dagger;</code>) tied to de-rating notes", "Quotes unsafe PSI or temperature limits"],
                        ["Character Confusion", "Misreads <code>O</code> vs <code>0</code> or <code>1</code> vs <code>I</code> in scanned tables", "Invalid manufacturer part numbers on POs"]
                    ]
                }
            }
        ],
        "faqs": [
            {
                "q": "When does OCR alone cause the highest return rates?",
                "a": "On scanned legacy PDFs with tight monospace part matrices where '1' and 'I' or '5' and 'S' look identical at low DPI, and on tables with superscript footnotes."
            },
            {
                "q": "How can a team test structured extraction accuracy on their hardest vendor PDF?",
                "a": "Send one 50–100 SKU supplier PDF to Vellett for a free 48-hour pilot and compare every extracted MPN, UOM, and technical attribute line by line against the original datasheet."
            }
        ]
    },
    {
        "slug": "24-turn-scanned-valve-and-fitting-pdf-datasheets-into-searchable-ecommerce-csv",
        "category": "B2B eCommerce",
        "read_time": "5 min read",
        "title": "How Do You Turn Scanned Valve, Fitting, and Bearing PDF Datasheets Into a Searchable E-Commerce CSV?",
        "meta_desc": "Convert flat scanned valve, hydraulic fitting, and bearing PDFs into structured CSV and Excel filter columns buyers can actually search online.",
        "lead": "Linking a scanned PDF to a product page forces engineers to download and squint at tables. Moving those specs into structured filter columns lets buyers configure and order online in seconds.",
        "sections": [
            {
                "h2": "From Scanned Spec Sheet to Faceted Website Filters",
                "paragraphs": [
                    "A maintenance engineer looking for a <code>316SS 1/2\" NPT ball valve rated to 1000 WOG with PTFE seats</code> expects left-hand website filters—not a 12MB PDF download. Yet most distributor sites leave those attributes locked inside scanned factory sheets.",
                    "Extracting scanned datasheets into a normalized <code>Ecommerce_Attributes</code> tab unlocks faceted search across every major product family without altering your lean ERP item master."
                ]
            },
            {
                "h2": "Essential Filter Columns by Category",
                "bullets": [
                    "<strong>Valves:</strong> Nominal Pipe Size, End Connection, WOG Pressure Rating, Seat Material, Flow Coefficient (Cv).",
                    "<strong>Hydraulic Adapters:</strong> Thread Size, Connection Standard (JIC / ORFS / NPT / SAE ORB), Working PSI, Body Material.",
                    "<strong>Bearings:</strong> Bore Diameter, Outside Diameter, Width, Dynamic Radial Load Rating, Seal/Clearance Code."
                ]
            }
        ],
        "faqs": [
            {
                "q": "Should we keep clickable PDF links alongside structured website filters?",
                "a": "Yes. Tab 2 (Ecommerce_Attributes) pairs normalized filter columns with a real clickable Datasheet_URL so engineers can filter fast and verify drawings on demand."
            },
            {
                "q": "What if a scanned datasheet is blurry or missing a dimension?",
                "a": "Never guess missing dimensions. Log the exact SKU and missing attribute inside Tab 3 (Discrepancy_Report) for factory confirmation."
            }
        ]
    },
    {
        "slug": "25-unroll-matrix-ordering-codes-from-supplier-pdf-catalogs",
        "category": "PDF Matrix Expansion",
        "read_time": "6 min read",
        "title": "How Do You Unroll Matrix Ordering Part Number Builders Inside Supplier PDFs Into Discrete SKUs?",
        "meta_desc": "Turn 1-page manufacturer part-number builder matrices into discrete, ERP-ready SKUs with verified descriptions and pricing.",
        "lead": "Manufacturers love printing a single 'How to Order' part-number builder diagram that represents 4,000 valid configurations—while your ERP needs one explicit Item ID per sellable SKU.",
        "sections": [
            {
                "h2": "Why Matrix Code Diagrams Stall Catalog Onboarding",
                "paragraphs": [
                    "Valves, pressure gauges, and cylinders routinely use modular ordering strings (for example, <code>Series + Dial Size + Range + Connection + Wetted Material</code>). Trying to type out every valid permutation manually takes weeks and invariably misses factory exclusions printed in fine print at the bottom of the diagram.",
                    "Clean matrix expansion parses every option code, enforces manufacturer exclusion rules (such as certain connection threads unavailable with specific housing materials), and outputs discrete, orderable SKUs ready for both ERP import and web search."
                ]
            },
            {
                "h2": "Outputs From Clean Matrix Unrolling",
                "bullets": [
                    "Discrete, unique MPN strings formatted as text so zero permutations collide.",
                    "Consistent human-readable ERP descriptions and structured <code>Ecommerce_Attributes</code> columns.",
                    "Invalid option combinations excluded upfront rather than causing rejected factory purchase orders."
                ]
            }
        ],
        "faqs": [
            {
                "q": "Should we unroll every theoretical combination in a matrix?",
                "a": "No—only expand factory-valid configurations documented in the manufacturer's exclusion notes and price schedule, and flag any ambiguous option code in a Discrepancy Report."
            },
            {
                "q": "How do expanded SKUs map to vendor pricing brackets?",
                "a": "Base prices and option adders from the PDF schedule are summed deterministically per configuration into Tab 1 (ERP_Import_Ready)."
            }
        ]
    },
    {
        "slug": "26-preserve-leading-zeros-and-fraction-specs-converting-pdf-to-excel",
        "category": "Excel & ERP Hygiene",
        "read_time": "5 min read",
        "title": "How Do You Prevent Excel From Stripping Leading Zeros and Turning Pipe Sizes Into Dates When Converting PDFs?",
        "meta_desc": "Stop Excel from turning 1/4 and 3/8 pipe sizes into dates and dropping leading zeros on MPNs during PDF-to-Excel catalog conversions.",
        "lead": "Open a converted CSV by double-clicking it in Excel and half your part numbers lose their leading zeros while 1/4\" and 3/8\" thread sizes silently turn into January 4 and March 8.",
        "sections": [
            {
                "h2": "Two Silent Excel Auto-Conversions That Wreck Catalogs",
                "paragraphs": [
                    "Excel's default 'General' cell parser guesses data types aggressively. Numeric-looking part numbers like <code>004120</code> become <code>4120</code>, long 12-digit codes become <code>1.25E+11</code>, and fractional thread sizes like <code>1/2</code> or <code>3/8</code> become calendar dates.",
                    "Once saved back to CSV or <code>.xlsx</code>, those corrupted values overwrite clean ERP lookup keys and break website filter matching."
                ]
            },
            {
                "h2": "How to Lock Data Types During PDF Conversion",
                "bullets": [
                    "<strong>Pre-Format MPN &amp; Size Columns as Text (<code>@</code>):</strong> Never open raw CSVs directly by double-clicking; import via Power Query / Data From Text with Text typing locked on part numbers and thread sizes.",
                    "<strong>Standardize Thread Notation:</strong> Store pipe and thread fractions consistently (e.g., <code>1/4\" NPT</code> or <code>0.25 in</code>) so Excel never evaluates bare <code>1/4</code> as a date.",
                    "<strong>Run Automated Regex Audits:</strong> Scan final Excel cells for scientific notation (<code>E+</code>) or Excel date serial numbers before releasing any file to ERP staging."
                ]
            }
        ],
        "faqs": [
            {
                "q": "If Excel already stripped leading zeros from our vendor CSV, can they be recovered?",
                "a": "Only by cross-referencing back against the original PDF datasheet or uncorrupted ERP master export—which is why locking Text format prior to first ingestion is critical."
            },
            {
                "q": "Does Vellett validate against scientific notation and date corruption before delivery?",
                "a": "Yes. Every 3-tab workbook undergoes automated cell-level assertions ensuring zero stripped zeros, zero date-converted fractions, and zero placeholder strings."
            }
        ]
    },
    {
        "slug": "27-extract-pdf-footnotes-pressure-temperature-derating-into-erp-columns",
        "category": "Engineering QA",
        "read_time": "5 min read",
        "title": "How Do You Capture Critical PDF Footnotes and Pressure-Temperature De-Ratings Into Structured ERP Columns?",
        "meta_desc": "Prevent field failures and costly returns by capturing manufacturer PDF footnotes and pressure-temperature de-ratings during catalog data extraction.",
        "lead": "A valve table headline says 2,000 WOG, while footnote (3) at the bottom of page 18 drops that rating to 150 PSI on saturated steam. Leaving footnotes behind during PDF extraction creates real field liability.",
        "sections": [
            {
                "h2": "Why Footnotes Are the Most Dangerous Part of PDF Extraction",
                "paragraphs": [
                    "Standard table scrapers only read grid lines. Superscript markers (<code>1</code>, <code>2</code>, <code>*</code>, <code>&dagger;</code>) attached to specific SKUs or column headers routinely get stripped or left as meaningless characters—separating the part number from its operating limit, elastomer compatibility warning, or minimum carton rule.",
                    "Every industrial catalog extraction must parse footnote anchors alongside table rows so safety limits, temperature de-ratings, and special packaging exceptions stay attached to the exact affected SKUs."
                ]
            },
            {
                "h2": "Where Footnote Exceptions Belong in a 3-Tab Deliverable",
                "bullets": [
                    "<strong>Operating Limits &amp; Seat Materials:</strong> Structured directly into normalized columns in <code>Ecommerce_Attributes</code>.",
                    "<strong>Carton &amp; Pack Multipliers:</strong> Reflected accurately in <code>Std_Pack_Qty</code> and <code>Primary_UOM</code> inside <code>ERP_Import_Ready</code>.",
                    "<strong>Ambiguous or Conflicting Notes:</strong> Logged with exact page citations inside <code>Discrepancy_Report</code>."
                ]
            }
        ],
        "faqs": [
            {
                "q": "What happens when two pages of the same PDF list conflicting PSI ratings?",
                "a": "Instead of guessing which page is newer, we flag both values and page references inside Tab 3 (Discrepancy_Report) for quick factory confirmation."
            },
            {
                "q": "Can footnote extraction cover ASME, ANSI, and elastomer compatibility notes?",
                "a": "Yes—our industrial specialists specifically check pressure-temperature de-rating curves, wetted metallurgy notes, and seal material footnotes across PVF and fluid power catalogs."
            }
        ]
    },
    {
        "slug": "28-convert-vendor-pdf-price-lists-into-prophet-21-infor-eclipse-netsuite",
        "category": "Multi-ERP Integration",
        "read_time": "6 min read",
        "title": "How Do Distributors Convert Vendor PDF Price Lists Into Prophet 21, Infor CSD, Eclipse, and NetSuite Upload Templates?",
        "meta_desc": "Map messy vendor PDF price lists directly to Row-1 upload schemas for Epicor Prophet 21, Infor CSD, Epicor Eclipse, and Oracle NetSuite.",
        "lead": "When a manufacturer only sends a 40-page PDF price book instead of an Excel file, getting those new prices into Prophet 21, Infor CSD, Eclipse, or NetSuite takes clean extraction plus exact ERP header mapping.",
        "sections": [
            {
                "h2": "ERP Upload Requirements Across the Big Four Systems",
                "table": {
                    "headers": ["ERP System", "Primary Import Target", "Critical Formatting Constraint"],
                    "rows": [
                        ["<strong>Epicor Prophet 21</strong>", "Mass Update (<code>inv_mast</code> / <code>inv_loc</code>)", "Immutable <code>item_id</code> + branch <code>location_id</code>; zero currency symbols"],
                        ["<strong>Infor CSD / SX.e</strong>", "<code>ICSP</code> / <code>ICSW</code> / <code>PDSV</code>", "Separate global list updates from warehouse replacement costs"],
                        ["<strong>Epicor Eclipse</strong>", "Product &amp; Buy Line Maintenance", "Explicit Price-Per divisor (<code>EA</code> vs <code>C</code> vs <code>M</code>); clean text delimiters"],
                        ["<strong>Oracle NetSuite</strong>", "Item CSV Import", "Pre-validated <code>Units Type</code> and clean subsidiary tax schedules"]
                    ]
                }
            }
        ],
        "faqs": [
            {
                "q": "Can one normalized staging sheet serve both our ERP and our e-commerce platform?",
                "a": "Yes—that is the exact purpose of Vellett's 3-tab deliverable: Tab 1 feeds your ERP cleanly while Tab 2 feeds website filters using MPN as the shared key."
            },
            {
                "q": "How quickly can a PDF price list be turned into an ERP-ready upload file?",
                "a": "Standard turnaround is 48 business hours per supplier batch."
            }
        ]
    },
    {
        "slug": "29-automate-pdf-to-pim-product-attribute-extraction-b2b-distributors",
        "category": "PIM & AI Extraction",
        "read_time": "5 min read",
        "title": "Can AI or OCR Alone Convert Complex Industrial PDFs Into Clean PIM Attributes—and Where Does Human Verification Fit?",
        "meta_desc": "Why raw AI/OCR PDF extraction hallucinates industrial specs—and how deterministic validation plus human verification produces 100% accurate PIM data.",
        "lead": "Pure AI PDF scrapers look impressive in 30-second demos. Then you upload their output to a PIM and discover invented PSI ratings, swapped thread standards, and hallucinated part numbers.",
        "sections": [
            {
                "h2": "Where Unsupervised AI Extraction Breaks Down",
                "paragraphs": [
                    "Large language models and generic OCR engines predict plausible text when a table border is faint or a cell is blank. In industrial distribution, a 'plausible' pressure rating or guessed Viton vs. Buna-N seal code isn't close enough—it causes failed quotes and returns.",
                    "The reliable architecture pairs automated parsing with rigid programmatic assertions (duplicate detection, unit allow-lists, character-type locks) and specialist verification against the factory datasheet."
                ]
            },
            {
                "h2": "The Zero-Hallucination Rule",
                "bullets": [
                    "Every extracted MPN and technical attribute must trace directly back to a real manufacturer datasheet URL.",
                    "Unprinted or ambiguous specifications are never guessed—they go straight to Tab 3 (<code>Discrepancy_Report</code>)."
                ]
            }
        ],
        "faqs": [
            {
                "q": "Why do PIM implementations stall even after buying expensive software?",
                "a": "PIM platforms store structured data—they do not extract messy vendor PDFs or reconcile UOM conflicts. Clean Master Data preparation has to happen before PIM ingestion."
            },
            {
                "q": "How can we verify Vellett doesn't hallucinate missing attributes?",
                "a": "Test us on one real 50–100 SKU PDF from your desk for free; every missing factory value appears explicitly in your Discrepancy Report with page citations."
            }
        ]
    },
    {
        "slug": "30-pdf-to-structured-3-tab-excel-standard-for-industrial-distributors",
        "category": "Master Data Standard",
        "read_time": "5 min read",
        "title": "What Is the Cleanest Structured Excel Format When Converting Supplier PDFs for Both ERP and B2B Websites?",
        "meta_desc": "Discover why the 3-tab Excel standard (ERP_Import_Ready, Ecommerce_Attributes, Discrepancy_Report) is the cleanest output when converting supplier PDFs.",
        "lead": "Trying to cram ERP accounting fields, 12 website filter specs, and QA notes onto one messy spreadsheet creates import errors on both sides. Separating them into three purpose-built tabs solves every conflict.",
        "sections": [
            {
                "h2": "Inside the 3-Tab Structured Excel Deliverable",
                "table": {
                    "headers": ["Tab Name", "Target System", "Exact Contents"],
                    "rows": [
                        ["<strong>Tab 1: <code>ERP_Import_Ready</code></strong>", "Prophet 21, Infor CSD, Eclipse, NetSuite", "Flat Row-1 database headers, normalized UOMs, pack quantities, list pricing, status flags, and <code>Functional Equivalent Series</code> cross-refs"],
                        ["<strong>Tab 2: <code>Ecommerce_Attributes</code></strong>", "BigCommerce, Shopify B2B, Magento, SuiteCommerce, PIM", "Category-cloned filter columns (Thread, PSI, Voltage, Bore/OD, Material) + clickable factory <code>Datasheet_URL</code>"],
                        ["<strong>Tab 3: <code>Discrepancy_Report</code></strong>", "Purchasing &amp; Ops Review", "Line-by-line log of omitted factory specs, UOM conflicts, or superseded part numbers verified against official PDFs"]
                    ]
                }
            }
        ],
        "faqs": [
            {
                "q": "Can Tab 1 and Tab 2 be joined automatically by MPN?",
                "a": "Yes—both tabs share exact, text-locked Manufacturer Part Numbers as the deterministic join key."
            },
            {
                "q": "How do we get a 20-SKU showcase or 48-hour pilot in this 3-tab format?",
                "a": "Request a free 48-hour pilot at vellett.com/contact/ or email one supplier PDF to ayush@vellett.com."
            }
        ]
    }
]


def main():
    os.makedirs(MD_DIR, exist_ok=True)
    new_cards = []
    sm_entries = []
    llms_entries = []

    for post in GUIDES_21_30:
        body_html = build_new_guide_body(post)
        full_html = render_unified_guide_html(
            post["slug"],
            post["category"],
            post["read_time"],
            post["title"],
            post["meta_desc"],
            post["lead"],
            body_html,
            post["faqs"],
            pub_date_str=PUB_DATE_STR,
            iso_date=ISO_DATE,
        )
        # Assert zero banned phrases or pricing
        for banned in ["Catalog Desk", "Catalog Audit", "QA Analyst", "pricing/index.html"]:
            assert banned not in full_html, f"Banned phrase '{banned}' found in {post['slug']}"

        out_dir = os.path.join(RESOURCES_DIR, post["slug"])
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(full_html)

        new_cards.append(f"""        <article class="p-8 border border-zinc-200 bg-white hover:border-zinc-400 transition-colors flex flex-col justify-between shadow-sm">
          <div>
            <div class="text-[11px] font-mono text-zinc-500 uppercase tracking-wider mb-2">{html_lib.escape(post['category'])} &bull; {html_lib.escape(post['read_time'])}</div>
            <h2 class="font-serif text-xl font-bold tracking-tight text-zinc-950 mb-3 leading-snug">
              <a href="{post['slug']}/" class="hover:underline">{html_lib.escape(post['title'])}</a>
            </h2>
            <p class="text-xs text-zinc-600 leading-relaxed mb-6 font-sans">
              {html_lib.escape(post['lead'])}
            </p>
          </div>
          <div class="pt-4 border-t border-zinc-100 flex items-center justify-between text-xs font-mono">
            <span class="text-zinc-500">By Vellett Engineering</span>
            <a href="{post['slug']}/" class="text-zinc-950 font-semibold hover:underline">Read Guide &rarr;</a>
          </div>
        </article>""")

        loc = f"https://vellett.com/resources/{post['slug']}/"
        sm_entries.append(
            f"  <url>\n"
            f"    <loc>{loc}</loc>\n"
            f"    <lastmod>{ISO_DATE}</lastmod>\n"
            f"    <changefreq>monthly</changefreq>\n"
            f"    <priority>0.85</priority>\n"
            f"  </url>"
        )
        llms_entries.append(f"- {loc}: {post['title']}")
        print(f"  [OK] Published /resources/{post['slug']}/index.html")

    # Update resources/index.html
    idx_path = os.path.join(RESOURCES_DIR, "index.html")
    with open(idx_path, "r", encoding="utf-8") as f:
        idx_html = f.read()

    marker = '<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">'
    if GUIDES_21_30[0]["slug"] not in idx_html:
        idx_html = idx_html.replace(marker, marker + "\n" + "\n".join(new_cards), 1)
    total_articles = len(re.findall(r"<article\b", idx_html))
    idx_html = re.sub(r"\d+\s+In-Depth Guides", f"{total_articles} In-Depth Guides", idx_html)
    with open(idx_path, "w", encoding="utf-8") as f:
        f.write(idx_html)
    print(f"  [OK] Updated resources/index.html ({total_articles} guides total)")

    # Update sitemap.xml
    with open(SITEMAP_PATH, "r", encoding="utf-8") as f:
        sm = f.read()
    to_add = [e for p, e in zip(GUIDES_21_30, sm_entries) if p["slug"] not in sm]
    if to_add:
        sm = sm.replace("</urlset>", "\n".join(to_add) + "\n</urlset>")
        with open(SITEMAP_PATH, "w", encoding="utf-8") as f:
            f.write(sm)
        print(f"  [OK] Added {len(to_add)} URLs to sitemap.xml")

    # Update llms.txt
    with open(LLMS_PATH, "r", encoding="utf-8") as f:
        llms = f.read()
    to_add_l = [l for p, l in zip(GUIDES_21_30, llms_entries) if p["slug"] not in llms]
    if to_add_l:
        llms = llms.rstrip() + "\n" + "\n".join(to_add_l) + "\n"
        with open(LLMS_PATH, "w", encoding="utf-8") as f:
            f.write(llms)
        print(f"  [OK] Added {len(to_add_l)} entries to llms.txt")

    print("\nALL 10 PDF-TO-STRUCTURED-DATA SEO GUIDES (21-30) PUBLISHED!")


if __name__ == "__main__":
    main()
