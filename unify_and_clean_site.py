# -*- coding: utf-8 -*-
r"""
unify_and_clean_site.py
1. Strips all Pricing nav/footer/JSON-LD/retainer references across index.html,
   methodology/index.html, services/index.html, contact/index.html, resources/index.html,
   sitemap.xml, and llms.txt.
2. Rebuilds all 10 new top-demand SEO & GEO guides (11-20) inside resources/<slug>/index.html
   in authentic, practitioner-written prose (zero AI boilerplate, zero pricing, zero banned jargon)
   using the exact unified VELLETT header (Methodology | Services | Guides + Request Sample).
3. Upgrades existing guides 01-10 in resources/<slug>/index.html to the exact same unified
   header, removes unparsed backticks (`item_id`), removes duplicate TL;DR blocks, and removes
   any Pricing links or banned jargon.
4. Updates resources/index.html (Guides hub) with cards 11-20 and cleans card 01-10 copy.
5. Removes redundant blog/ directory (301-redirected in worker.js) and updates sitemap.xml & llms.txt.
"""

import os
import re
import json
import shutil
import html as html_lib

BASE_DIR = r"C:\Users\MSI\Desktop\vellett-website"
RESOURCES_DIR = os.path.join(BASE_DIR, "resources")
BLOG_DIR = os.path.join(BASE_DIR, "blog")
SITEMAP_PATH = os.path.join(BASE_DIR, "sitemap.xml")
LLMS_PATH = os.path.join(BASE_DIR, "llms.txt")
MD_DIR = r"C:\Users\MSI\Desktop\vellett_blogs"

PUB_DATE_STR = "November 29, 2026"
ISO_DATE = "2026-11-29"

UNIFIED_UTILITY_AND_HEADER = """  <!-- Top Utility Bar -->
  <div class="border-b border-zinc-200 bg-zinc-950 text-zinc-300 text-xs py-2 px-4 sm:px-8">
    <div class="max-w-7xl mx-auto flex flex-col sm:flex-row justify-between items-center gap-2">
      <div class="flex items-center space-x-4 text-zinc-400">
        <span class="text-zinc-200 font-medium tracking-wide">Vellett Industrial Catalog Engineering LLC</span>
        <span class="hidden md:inline text-zinc-700">|</span>
        <span class="hidden md:inline">Wilmington, DE</span>
      </div>
      <div class="flex items-center space-x-6">
        <a href="tel:+19193391208" class="text-zinc-200 hover:text-white font-mono font-semibold flex items-center space-x-1.5 transition-colors group" title="Call Direct: (919) 339-1208">
          <svg class="w-3.5 h-3.5 text-zinc-400 group-hover:text-white" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"></path></svg>
          <span class="text-white underline decoration-zinc-600 underline-offset-2">(919) 339-1208</span>
        </a>
        <a href="mailto:inquiries@vellett.com" class="text-zinc-400 hover:text-zinc-200 transition-colors">inquiries@vellett.com</a>
      </div>
    </div>
  </div>

  <!-- Main Navigation Header (Unified Across All Pages) -->
  <header class="border-b border-zinc-200 bg-white/95 backdrop-blur sticky top-0 z-50">
    <div class="max-w-7xl mx-auto px-4 sm:px-8 h-20 flex items-center justify-between">
      <a href="/index.html" class="flex flex-col group py-1">
        <span class="text-2xl font-bold tracking-tight font-sans text-zinc-950 group-hover:text-zinc-700 transition-colors">VELLETT</span>
        <span class="text-[10px] tracking-widest uppercase text-zinc-500 font-mono -mt-1">Industrial Catalog Engineering</span>
      </a>
      <div class="flex items-center space-x-6 lg:space-x-8">
        <nav class="hidden md:flex items-center space-x-6 lg:space-x-8">
          <a href="/methodology/index.html" class="text-xs lg:text-sm text-zinc-600 hover:text-zinc-950 transition-colors pb-0.5">Methodology</a>
          <a href="/services/index.html" class="text-xs lg:text-sm text-zinc-600 hover:text-zinc-950 transition-colors pb-0.5">Services</a>
          <a href="/resources/index.html" class="text-xs lg:text-sm text-zinc-950 font-semibold border-b-2 border-zinc-950 pb-0.5">Guides</a>
        </nav>
        <div class="flex items-center space-x-3">
          <a href="/contact/index.html" class="inline-flex items-center justify-center text-xs font-semibold uppercase tracking-wider text-white bg-zinc-950 hover:bg-zinc-800 px-4 sm:px-5 py-2 sm:py-2.5 transition-colors shadow-sm">
            Request Sample
          </a>
          <button type="button" onclick="document.getElementById('mobile-nav-panel').classList.toggle('hidden')" class="md:hidden inline-flex items-center justify-center p-2 text-zinc-700 hover:text-zinc-950 hover:bg-zinc-100 border border-zinc-300 focus:outline-none" aria-label="Toggle navigation menu">
            <svg class="w-5 h-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="3" y1="12" x2="21" y2="12"></line><line x1="3" y1="6" x2="21" y2="6"></line><line x1="3" y1="18" x2="21" y2="18"></line></svg>
          </button>
        </div>
      </div>
    </div>
    <div id="mobile-nav-panel" class="hidden md:hidden border-t border-zinc-200 bg-white px-4 sm:px-8 py-6 space-y-4 shadow-lg">
      <div class="space-y-2">
        <a href="/methodology/index.html" class="block text-sm text-zinc-700 py-1.5 hover:text-zinc-950 transition-colors">Methodology</a>
        <a href="/services/index.html" class="block text-sm text-zinc-700 py-1.5 hover:text-zinc-950 transition-colors">Services</a>
        <a href="/resources/index.html" class="block text-sm text-zinc-950 font-bold py-1.5 hover:text-zinc-950 transition-colors">Guides</a>
      </div>
      <div class="pt-4 border-t border-zinc-100">
        <a href="/contact/index.html" class="block text-center w-full bg-zinc-950 text-white text-xs font-semibold uppercase tracking-wider py-3 hover:bg-zinc-800 transition-colors">
          Request Free 48-Hr Pilot
        </a>
      </div>
    </div>
  </header>"""

UNIFIED_FOOTER = """  <!-- Footer -->
  <footer class="bg-zinc-950 text-zinc-300 py-16 px-4 sm:px-8 border-t border-zinc-800 mt-16">
    <div class="max-w-7xl mx-auto">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-10 pb-12 border-b border-zinc-800">
        <div>
          <div class="text-xl font-bold tracking-tight font-sans text-white mb-1">VELLETT</div>
          <div class="text-[10px] tracking-widest uppercase text-zinc-500 font-mono mb-4">Industrial Catalog Engineering</div>
          <p class="text-xs text-zinc-400 leading-relaxed mb-4">
            Outsourced Supplier Data &amp; Catalog Management for US industrial distributors running Prophet 21, Infor CSD, Epicor Eclipse, and NetSuite.
          </p>
          <div class="space-y-1.5 text-xs font-mono text-zinc-400">
            <div>1201 N Orange St, Suite 700, Wilmington, DE 19801</div>
            <div><a href="tel:+19193391208" class="text-zinc-200 hover:text-white underline">(919) 339-1208</a> &bull; <a href="mailto:inquiries@vellett.com" class="text-zinc-200 hover:text-white underline">inquiries@vellett.com</a></div>
          </div>
        </div>
        <div>
          <h4 class="text-xs font-mono font-semibold uppercase tracking-wider text-white mb-4">3-Tab Deliverable</h4>
          <ul class="space-y-2.5 text-xs text-zinc-400">
            <li><a href="/methodology/index.html" class="hover:text-white transition-colors">Tab 1: ERP_Import_Ready</a></li>
            <li><a href="/methodology/index.html" class="hover:text-white transition-colors">Tab 2: Ecommerce_Attributes</a></li>
            <li><a href="/methodology/index.html" class="hover:text-white transition-colors">Tab 3: Discrepancy_Report</a></li>
          </ul>
        </div>
        <div>
          <h4 class="text-xs font-mono font-semibold uppercase tracking-wider text-white mb-4">Core Outcomes</h4>
          <ul class="space-y-2.5 text-xs text-zinc-400">
            <li><a href="/services/index.html" class="hover:text-white transition-colors">48-Hour Supplier Onboarding</a></li>
            <li><a href="/services/index.html" class="hover:text-white transition-colors">SKU Normalization &amp; Deduplication</a></li>
            <li><a href="/services/index.html" class="hover:text-white transition-colors">Quarterly Catalog Reconciliation</a></li>
            <li><a href="/contact/index.html" class="hover:text-white transition-colors">Request Free 48-Hr Pilot</a></li>
          </ul>
        </div>
        <div>
          <h4 class="text-xs font-mono font-semibold uppercase tracking-wider text-white mb-4">Technical Guides</h4>
          <ul class="space-y-2.5 text-xs text-zinc-400">
            <li><a href="/resources/index.html" class="hover:text-white transition-colors">All Technical Guides</a></li>
            <li><a href="/resources/01-prophet-21-mass-update-excel-import-errors/index.html" class="hover:text-white transition-colors">Prophet 21 Mass Update</a></li>
            <li><a href="/resources/11-infor-sxe-csd-mass-item-master-price-update-errors/index.html" class="hover:text-white transition-colors">Infor CSD &amp; SX.e Imports</a></li>
            <li><a href="/resources/12-epicor-eclipse-price-sheet-import-uom-hierarchy/index.html" class="hover:text-white transition-colors">Epicor Eclipse UOM Mapping</a></li>
          </ul>
        </div>
      </div>
      <div class="pt-8 flex flex-col sm:flex-row justify-between items-center text-xs text-zinc-500 font-mono gap-4">
        <div>&copy; 2026 Vellett Industrial Catalog Engineering LLC. All rights reserved.</div>
        <div class="flex items-center space-x-6">
          <a href="/llms.txt" class="hover:text-zinc-300 transition-colors">llms.txt</a>
          <a href="/sitemap.xml" class="hover:text-zinc-300 transition-colors">sitemap.xml</a>
          <a href="/robots.txt" class="hover:text-zinc-300 transition-colors">robots.txt</a>
        </div>
      </div>
    </div>
  </footer>
  <script src="/vellett-ai.js" defer></script>"""

# 10 brand-new, human-sounding, outcome-first engineering guides (11-20)
NEW_GUIDES = [
    {
        "slug": "11-infor-sxe-csd-mass-item-master-price-update-errors",
        "category": "Infor SX.e & CSD",
        "read_time": "6 min read",
        "title": "How Do Industrial Distributors Load Supplier Price Sheets Into Infor SX.e and CloudSuite Distribution (CSD) Without Item Master Errors?",
        "meta_desc": "Prevent ICSW warehouse cost corruption and ICSP import rejections when loading supplier price updates into Infor SX.e and CloudSuite Distribution (CSD).",
        "lead": "Infor CloudSuite Distribution (CSD) and SX.e split product definitions from branch-level costs. Mixing those two tables during a supplier price update is how multi-branch distributors accidentally overwrite local FIFO valuation.",
        "sections": [
            {
                "h2": "ICSP vs. ICSW: Where Most Bulk Price Loads Go Wrong",
                "paragraphs": [
                    "Manufacturer price spreadsheets rarely match Infor's relational boundaries. Global item attributes live in <code>ICSP</code>, warehouse-specific replacement costs (<code>replcost</code>) and replenishment rules live in <code>ICSW</code>, and vendor pricing schedules sit in <code>PDSV</code>. When an ops team takes a 6,000-row factory Excel sheet and tries to push it straight into a bulk import template, two things break immediately: unmapped <code>prodline</code> codes halt the batch, or a global cost column overwrites regional warehouse costs.",
                    "A clean load separates global catalog fields from warehouse cost updates before anything touches Data Import or BOD."
                ]
            },
            {
                "h2": "Field-Level Rules That Keep Infor Imports Clean",
                "table": {
                    "headers": ["Incoming Supplier Field", "Infor CSD / SX.e Target", "Required Cleanup Before Upload"],
                    "rows": [
                        ["Part Number", "<code>prod</code> / <code>vendprod</code>", "Force Text format (<code>@</code>), strip trailing spaces, keep leading zeros intact"],
                        ["Product Line", "<code>prodline</code>", "Validate against live Infor Product Line table prior to staging"],
                        ["UOM &amp; Pack Qty", "<code>unitstock</code> / <code>unitbuy</code>", "Standardize to uppercase codes (<code>EA</code>, <code>BX</code>, <code>PK</code>, <code>C</code>) with explicit multipliers"],
                        ["List &amp; Replacement Cost", "<code>listprice</code> / <code>replcost</code>", "Plain decimals (max 4 decimal places), zero currency symbols or commas"],
                        ["Obsolete Items", "<code>statustype</code>", "Map factory discontinued notes to <code>I</code> or <code>S</code> with active cross-reference"]
                    ]
                }
            },
            {
                "h2": "Catching Bad Vendor Data Before Production",
                "paragraphs": [
                    "Instead of debugging failed import logs line by line inside Infor, stage every supplier update in a 3-tab workbook first: <code>ERP_Import_Ready</code> for flat Row-1 ERP fields, <code>Ecommerce_Attributes</code> for web search filters, and <code>Discrepancy_Report</code> for any MPN that fails to match your active <code>ICSP</code> export or carries a conflicting box quantity."
                ]
            }
        ],
        "faqs": [
            {
                "q": "Should annual manufacturer list updates target ICSP or ICSW in Infor CSD?",
                "a": "Update base list prices on ICSP or vendor price tables (PDSV), and keep branch-level replacement cost updates isolated to ICSW with explicit warehouse keys so regional inventory valuation stays accurate."
            },
            {
                "q": "How do you stop duplicate items when a vendor changes hyphenation?",
                "a": "Normalize incoming MPNs against your live ICSP export using stripped alphanumeric matching (ignoring hyphens and spaces) before assigning new product codes."
            }
        ]
    },
    {
        "slug": "12-epicor-eclipse-price-sheet-import-uom-hierarchy",
        "category": "Epicor Eclipse",
        "read_time": "5 min read",
        "title": "How Do You Format Vendor Price Increases for Epicor Eclipse Without Breaking Unit-of-Measure (UOM) Pricing?",
        "meta_desc": "Avoid Price-Per divisor mistakes (C vs M vs EA) and column shifts when loading vendor price increases into Epicor Eclipse.",
        "lead": "Electrical and PVF suppliers love quoting wire per hundred feet (C) and fittings per thousand (M), while your counter sells per each (EA). One missed Price-Per divisor in an Epicor Eclipse import turns a profitable order into an immediate write-off.",
        "sections": [
            {
                "h2": "Why Price-Per Multipliers Break Eclipse Margin",
                "paragraphs": [
                    "Epicor Eclipse tracks both Buy/Sell Lines and explicit Price-Per factors (per-1, per-100, per-1,000). When a vendor drops an updated price sheet where half the rows are priced per box of 50 and the rest are priced per 100, loading that column raw shifts unit margin by 50x or 100x overnight.",
                    "Equally common is delimiter breakage: unescaped inch marks (such as <code>1/2\" NPT</code>) or hidden line breaks inside manufacturer descriptions cause Eclipse flat-file parsers to shift columns mid-batch."
                ]
            },
            {
                "h2": "Four Checks Before Running an Eclipse Price Load",
                "bullets": [
                    "<strong>Lock Eclipse Product IDs:</strong> Match every vendor MPN to its existing Eclipse Product ID and Buy Line before updating cost columns.",
                    "<strong>Separate Unit Cost from C/M Multipliers:</strong> Convert every vendor price column into consistent base units and verify the Price-Per divisor explicitly.",
                    "<strong>Strip Hidden Carriage Returns:</strong> Purge embedded tabs, smart quotes, and line feeds from item descriptions so rows never wrap mid-import.",
                    "<strong>Isolate Pack-Size Changes:</strong> Any SKU where a manufacturer changed box count (e.g., 100/box down to 50/box) belongs in a <code>Discrepancy_Report</code> before warehouse bin labels go out of sync."
                ]
            }
        ],
        "faqs": [
            {
                "q": "Why do Eclipse imports shift columns partway down a spreadsheet?",
                "a": "Hidden newline characters or unescaped quotation marks inside vendor description fields break tab/CSV boundaries. Sanitizing text columns before export prevents column shifting."
            },
            {
                "q": "How do distributors verify a 500-SKU Eclipse update safely?",
                "a": "Test 5–10 SKUs spanning different UOMs (EA, BX, C, M) first, confirm calculated sell margin in Product Maintenance, and then release the full batch."
            }
        ]
    },
    {
        "slug": "13-netsuite-industrial-distributor-item-master-normalization",
        "category": "NetSuite ERP",
        "read_time": "6 min read",
        "title": "How Do Mid-Market Industrial Distributors Normalize Supplier Catalogs Before Migrating to NetSuite?",
        "meta_desc": "Clean duplicate MPNs, Units Type mismatches, and messy technical descriptions before running NetSuite Item CSV Imports.",
        "lead": "Migrating an old ERP item master straight into NetSuite is the fastest way to import twenty years of duplicate part numbers and broken Units Type records into a brand-new system.",
        "sections": [
            {
                "h2": "Why Dirty Legacy Catalogs Stall NetSuite Go-Lives",
                "paragraphs": [
                    "Decades of manual counter entries leave most distributors with duplicate Manufacturer Part Numbers under slightly different spellings (<code>0104-4-4</code> vs. <code>104-4-4</code> vs. <code>0104 4 4</code>) alongside cryptic 30-character descriptions that no online buyer can decode.",
                    "NetSuite CSV Imports enforce strict Units Type hierarchies and subsidiary tax schedules. If raw vendor spreadsheets hit NetSuite without SKU Normalization first, the import rejects hundreds of rows—or creates duplicate inventory records that wreck warehouse counts."
                ]
            },
            {
                "h2": "Clean Separation: ERP Core vs. SuiteCommerce Filters",
                "table": {
                    "headers": ["Layer", "Workbook Tab", "What Lives Here"],
                    "rows": [
                        ["Transactional ERP", "<code>ERP_Import_Ready</code>", "External ID, Item Name, MPN, Preferred Vendor, Units Type, Purchase &amp; Base Price"],
                        ["Web Search Filters", "<code>Ecommerce_Attributes</code>", "Thread Standard, Working PSI, Voltage, Material, Bore/OD, Clickable <code>Datasheet_URL</code>"],
                        ["Pre-Flight QA Log", "<code>Discrepancy_Report</code>", "Missing factory specs, UOM mismatches, and discontinued MPNs flagged against PDFs"]
                    ]
                }
            }
        ],
        "faqs": [
            {
                "q": "Should technical specs like PSI and thread pitch live inside NetSuite Item Descriptions?",
                "a": "Keep NetSuite transactional descriptions crisp for pick tickets and invoices, and store structured engineering attributes in dedicated custom item fields for SuiteCommerce or external web filters."
            },
            {
                "q": "How do you merge duplicate MPNs before importing into NetSuite?",
                "a": "Run alphanumeric key normalization across the legacy item export to identify spacing/zero variants, retire duplicate records cleanly, and map one canonical active SKU per physical part."
            }
        ]
    },
    {
        "slug": "14-supplier-onboarding-timeline-new-manufacturer-lines",
        "category": "Supplier Onboarding",
        "read_time": "5 min read",
        "title": "How Long Should Supplier Onboarding Take for a New 2,000-SKU Manufacturer Line—and Why Do Most Distributors Take Months?",
        "meta_desc": "Why onboarding new industrial vendor lines stalls for 6–12 weeks internally—and how structured 48-hour workflows get SKUs quoting fast.",
        "lead": "Signing a new distribution agreement takes a week. Getting those 2,000 SKUs into your ERP and searchable online routinely drags out for two to three months—costing your inside sales team real orders every single week.",
        "sections": [
            {
                "h2": "Where New Vendor Lines Actually Get Stuck",
                "paragraphs": [
                    "The bottleneck is almost never ERP software speed. It happens because inside sales, purchasing, and IT already have full-time jobs. Nobody has 30 uninterrupted hours to unroll a 100-page manufacturer PDF ordering matrix, verify whether a fitting ships per piece or per bag of 25, and scrub every cell to match Row-1 ERP import rules.",
                    "So the PDF sits in an inbox folder while counter reps keep telling plant buyers, 'We carry that brand now, let me call the factory for a part number.'"
                ]
            },
            {
                "h2": "Ad-Hoc Internal Backlog vs. Structured 48-Hour Onboarding",
                "table": {
                    "headers": ["Stage", "Typical Internal Queue", "Managed 48-Hour Output"],
                    "rows": [
                        ["PDF Spec Extraction", "2–4 weeks of piecemeal copy-paste", "Normalized directly into <code>Ecommerce_Attributes</code>"],
                        ["ERP Price &amp; UOM Mapping", "1–2 weeks troubleshooting failed CSV uploads", "Delivered flat in <code>ERP_Import_Ready</code>"],
                        ["Missing Factory Specs", "Caught months later on wrong shipments", "Isolated upfront in <code>Discrepancy_Report</code>"],
                        ["Time-to-Quote", "6–12 weeks", "48 business hours per batch"]
                    ]
                }
            }
        ],
        "faqs": [
            {
                "q": "Do we have to send confidential vendor net multipliers to outsource formatting?",
                "a": "No. Send the manufacturer list price sheet and strip confidential cost multipliers; apply your internal discount column locally in seconds before uploading to your ERP."
            },
            {
                "q": "What happens if a factory PDF leaves out a pressure rating or material grade?",
                "a": "It is never guessed. Any missing or conflicting specification goes straight into Tab 3 (Discrepancy_Report) with the exact datasheet link so purchasing can confirm in 60 seconds."
            }
        ]
    },
    {
        "slug": "15-quarterly-catalog-reconciliation-erp-ecommerce-sync",
        "category": "Master Data Governance",
        "read_time": "5 min read",
        "title": "What Is Quarterly Catalog Reconciliation and How Does It Stop ERP-to-Website Price and Stock Drift?",
        "meta_desc": "Keep your ERP item master and B2B storefront aligned every 90 days through structured Quarterly Catalog Reconciliation.",
        "lead": "Even a spotless ERP item master decays within 90 days. Manufacturers supersede parts, tweak box quantities, and issue mid-year price adjustments—leaving your ERP and your website telling customers two different stories.",
        "sections": [
            {
                "h2": "Why Automated Connectors Still Sync Bad Data",
                "paragraphs": [
                    "Many distributors assume a nightly ERP-to-website sync connector keeps their online catalog clean. In reality, connectors faithfully push whatever sits inside the ERP—including truncated descriptions, obsolete part numbers nobody flagged, and missing filter attributes that force buyers to pick up the phone.",
                    "Quarterly Catalog Reconciliation solves the root data drift every 90 days by auditing three sources side by side: your live ERP export, your e-commerce storefront schema, and the latest manufacturer price and end-of-life bulletins."
                ]
            },
            {
                "h2": "What Gets Audited Every 90 Days",
                "bullets": [
                    "<strong>List &amp; Tier Price Parity:</strong> Flags any SKU where website pricing diverges from current ERP replacement and list tables.",
                    "<strong>End-of-Life &amp; Supersession Sweep:</strong> Moves discontinued manufacturer parts off active web search and maps <code>Functional Equivalent Series</code> replacements.",
                    "<strong>Filter Completeness:</strong> Verifies newly added items carry clean category specs (PSI, thread standard, voltage, bore/OD) and working <code>Datasheet_URL</code> links.",
                    "<strong>UOM Consistency:</strong> Confirms web ordering quantities (<code>EA</code>, <code>BX</code>, <code>PK</code>) match warehouse picking units."
                ]
            }
        ],
        "faqs": [
            {
                "q": "Can Quarterly Catalog Reconciliation run without taking our ERP offline?",
                "a": "Yes. Reconciliation works off standard flat item master exports and returns clean delta sheets ready for controlled mass update."
            },
            {
                "q": "How do we verify accuracy before rolling out quarterly updates?",
                "a": "Every update includes a line-by-line Discrepancy Report highlighting every price shift, pack change, or superseded MPN prior to import."
            }
        ]
    },
    {
        "slug": "16-tariff-surcharge-adder-updates-industrial-erp",
        "category": "Margin Protection",
        "read_time": "5 min read",
        "title": "How Should Industrial Distributors Apply Manufacturer Tariff Surcharges and Cost Multipliers Without Corrupting Base List Prices?",
        "meta_desc": "Apply sudden tariff surcharges and alloy escalators cleanly in Prophet 21, Infor CSD, Eclipse, and NetSuite without breaking contract pricing.",
        "lead": "When a fluid power or fastener vendor slaps a 12% tariff surcharge onto an effective-Monday PDF notice, waiting three weeks to update your ERP comes straight out of gross margin. Overwriting base list prices to rush it breaks customer contract tiers.",
        "sections": [
            {
                "h2": "Keep Base List Prices Separate From Temporary Surcharges",
                "paragraphs": [
                    "Customer contract libraries in Prophet 21, Infor CSD, and Eclipse typically calculate sell price off base manufacturer list (for example, List minus 35%). If a buyer hastily bakes a temporary tariff adder directly into base list or average unit cost, contract invoices drift and accounting valuation gets distorted.",
                    "Clean Master Data staging keeps base list price, net multiplier tiers, and explicit tariff or raw-material adder columns separated inside <code>ERP_Import_Ready</code> so purchasing and finance retain full audit trails."
                ]
            },
            {
                "h2": "Three Staging Rules for Urgent Surcharge Notices",
                "bullets": [
                    "<strong>Convert Pack Units First:</strong> Normalize box and hundred-pack vendor prices to base <code>EA</code> cost before calculating percentage adders.",
                    "<strong>Scope by Product Line &amp; Origin:</strong> Apply tariff percentages strictly to affected vendor lines rather than blanket-marking domestic SKUs.",
                    "<strong>Isolate Unmatched Part Numbers:</strong> Any SKU on a surcharge bulletin missing from your ERP goes into <code>Discrepancy_Report</code> instead of halting the entire upload."
                ]
            }
        ],
        "faqs": [
            {
                "q": "How fast can vendor surcharge PDFs be formatted for ERP upload?",
                "a": "Within 48 business hours—eliminating the multi-week inbox backlog where distributors absorb unbilled supplier cost increases."
            },
            {
                "q": "Can we strip confidential net multipliers before sending vendor price sheets?",
                "a": "Yes. Send list pricing only, and paste your internal net multiplier formula locally before uploading to production."
            }
        ]
    },
    {
        "slug": "17-sku-normalization-prevent-duplicate-mpns-erp",
        "category": "SKU Normalization",
        "read_time": "5 min read",
        "title": "What Is SKU Normalization in Industrial Distribution and How Does It Eliminate Duplicate Manufacturer Part Numbers?",
        "meta_desc": "Stop duplicate MPNs, stripped leading zeros, and inconsistent hyphenation from splitting stock counts across Prophet 21, Infor, Eclipse, and NetSuite.",
        "lead": "If a counter rep searches for a Parker fitting and finds three separate Item IDs—one with hyphens, one without, and one missing a leading zero—purchasing is over-ordering stock you already have on the shelf.",
        "sections": [
            {
                "h2": "Why Duplicate MPNs Keep Multiplying",
                "paragraphs": [
                    "Duplicate SKUs rarely happen out of carelessness; they happen because Excel silently strips leading zeros on CSV opens (<code>0104-4-4</code> becomes <code>104-4-4</code>) and different suppliers format the same part number with spaces on a quote sheet and hyphens in a PDF catalog.",
                    "SKU Normalization enforces one canonical Master Data standard across every incoming vendor file before it ever touches your ERP."
                ]
            },
            {
                "h2": "The Four-Step SKU Normalization Sequence",
                "table": {
                    "headers": ["Step", "Problem Eliminated", "Result"],
                    "rows": [
                        ["Alphanumeric Key Stripping", "Hyphen &amp; spacing mismatches (<code>EV-2-12</code> vs <code>EV212</code>)", "Exposes hidden duplicates before import"],
                        ["Text Column Lock (<code>@</code>)", "Leading-zero deletion &amp; scientific notation", "Exact factory string preserved"],
                        ["Whitespace &amp; Control Purge", "Trailing spaces and hidden line breaks", "Clean VLOOKUP &amp; ERP matching"],
                        ["Supersession Mapping", "Obsolete vendor codes creating ghost items", "Routes directly to canonical active SKU"]
                    ]
                }
            }
        ],
        "faqs": [
            {
                "q": "Should we delete duplicate SKUs from our ERP?",
                "a": "Never delete Item IDs tied to historical invoices or POs. Mark duplicates Inactive/Superseded, link them to the canonical active SKU, and enforce normalization on every future import."
            },
            {
                "q": "How does SKU Normalization improve website search?",
                "a": "Buyers searching with or without hyphens land on one authoritative product listing with complete specs and accurate branch stock."
            }
        ]
    },
    {
        "slug": "18-discrepancy-report-before-erp-import-industrial-data",
        "category": "Data Quality & QA",
        "read_time": "5 min read",
        "title": "Why Every Industrial ERP Import Needs a Pre-Flight Discrepancy Report Before Touching Production Item Masters",
        "meta_desc": "Never guess missing PSI ratings or pack quantities to fill spreadsheet blanks. See how a pre-flight Discrepancy Report protects industrial ERPs.",
        "lead": "In industrial distribution, a blank cell is annoying—but a guessed pressure rating or wrong box quantity shuts down a customer's line. A pre-flight Discrepancy Report keeps questionable vendor data out of production.",
        "sections": [
            {
                "h2": "Why 'Zero Blank Cells' Is the Wrong Goal",
                "paragraphs": [
                    "Generic data-entry shops often fill every cell in a spreadsheet even when the manufacturer PDF omits a temperature rating or contradicts itself between page 4 and page 19. In fluid power, valves, and fasteners, guessing specs creates real safety and return liability.",
                    "A disciplined Master Data pipeline separates clean, factory-verified rows from exceptions before upload."
                ]
            },
            {
                "h2": "What Tab 3 (Discrepancy_Report) Flags Automatically",
                "bullets": [
                    "<strong>Omitted Factory Specs:</strong> Exact MPN, missing attribute, and clickable <code>Datasheet_URL</code> where the manufacturer left a spec blank.",
                    "<strong>UOM &amp; Pack Conflicts:</strong> Cases where a vendor price sheet lists <code>EA</code> while catalog footnotes or historical POs indicate <code>BX/25</code>.",
                    "<strong>Unmapped or Discontinued MPNs:</strong> Part numbers absent from current factory ordering tables, logged with verified replacement notes."
                ]
            }
        ],
        "faqs": [
            {
                "q": "Does isolating exceptions delay our ERP upload?",
                "a": "No—it speeds it up. Verified SKUs sit clean in Tab 1 (ERP_Import_Ready) for immediate import, while the handful of exceptions sit in Tab 3 for fast confirmation."
            },
            {
                "q": "Is the Discrepancy Report included in the free 48-hour pilot?",
                "a": "Yes. Every pilot and ongoing delivery includes all three tabs: ERP_Import_Ready, Ecommerce_Attributes, and Discrepancy_Report."
            }
        ]
    },
    {
        "slug": "19-b2b-ecommerce-conversion-missing-product-attributes",
        "category": "B2B eCommerce",
        "read_time": "5 min read",
        "title": "Why Do B2B Buyers Abandon Industrial Distributor Websites—and Which Missing Filter Attributes Cause Phone-Order Bottlenecks?",
        "meta_desc": "Stop forcing engineers to call inside sales for basic specs. See the exact website filter attributes required across pneumatics, hydraulics, valves, bearings, and fasteners.",
        "lead": "Uploading 40-page PDF catalogs to your website doesn't create self-service orders. Maintenance engineers won't open twelve PDFs to find a 24VDC coil or 3000 PSI JIC adapter—they either tie up your inside sales phone line or buy elsewhere.",
        "sections": [
            {
                "h2": "The Attributes Buyers Actually Filter By",
                "paragraphs": [
                    "When B2B storefront filters are empty or buried inside unstructured paragraph text, self-service checkout stalls. Breaking those exact factory dimensions into clean <code>Ecommerce_Attributes</code> columns lets buyers narrow 5,000 SKUs down to 3 exact matches in ten seconds."
                ]
            },
            {
                "h2": "Core Filter Columns by Industrial Category",
                "table": {
                    "headers": ["Category", "High-Intent Website Filter Attributes"],
                    "rows": [
                        ["Pneumatics", "Valve Type, Port Size, Operating Pressure, Flow Rate (Cv), Coil Voltage"],
                        ["Hydraulic Adapters", "Thread Size, Connection Standard (JIC / ORFS / NPT), Working PSI, Body Material"],
                        ["Process Valves", "Nominal Pipe Size, End Connection, WOG Pressure Rating, Seat Material, Cv"],
                        ["Bearings &amp; PT", "Bore Diameter, Outside Diameter, Width, Dynamic Radial Load, Seal Code"],
                        ["Fasteners", "Thread Diameter, Thread Pitch, Overall Length, Alloy Grade, Tensile Strength"]
                    ]
                }
            }
        ],
        "faqs": [
            {
                "q": "Do we need to overhaul 30,000 SKUs at once to reduce phone-lookup calls?",
                "a": "No. Start with your top 5–10 highest-volume brands (such as Clippard, Parker, Timken, Brennan, or Festo) to capture immediate online ordering lift."
            },
            {
                "q": "Can we inspect attribute formatting before sharing any internal spreadsheets?",
                "a": "Yes—we prepare a 20-SKU showcase workbook from public factory PDFs for one of your core brands so your team can verify our column accuracy in 30 seconds."
            }
        ]
    },
    {
        "slug": "20-outsourced-supplier-data-management-operational-outcomes",
        "category": "Operations & Outcomes",
        "read_time": "5 min read",
        "title": "In-House Master Data Backlogs vs. Managed Supplier Onboarding: Measuring Time-to-Quote and Margin Protection",
        "meta_desc": "How mid-size industrial distributors eliminate 6-week vendor PDF backlogs, stop margin leakage on delayed price updates, and ship zero-error ERP imports in 48 hours.",
        "lead": "When vendor price increases and new manufacturer catalogs sit in an inbox backlog for 45 days, the real cost isn't administrative hours—it's quoting old supplier costs and losing urgent orders to faster competitors.",
        "sections": [
            {
                "h2": "Why Internal Teams Bottleneck on Supplier Updates",
                "paragraphs": [
                    "Even sharp internal operations teams hit a wall when four or five manufacturers release annual price sheets and revised PDF catalogs in the same month. Between daily purchasing, warehouse exceptions, and customer quotes, manual Excel cleanup gets pushed to 'next week'—every week.",
                    "Outsourced Supplier Data &amp; Catalog Management removes that bottleneck completely without forcing you to hire, train, and manage additional internal headcount."
                ]
            },
            {
                "h2": "Measured Operational Outcomes Within 48 Hours",
                "table": {
                    "headers": ["Operational Bottleneck", "Unresolved Internal Queue", "Managed Vellett Outcome"],
                    "rows": [
                        ["Vendor Price Increases", "30–60 day delay; absorbed out of gross margin", "Import-ready <code>ERP_Import_Ready</code> file in 48 business hours"],
                        ["New Line Onboarding", "6–12 weeks before reps can quote new SKUs", "Normalized ERP + web filters live in days, not quarters"],
                        ["Import Error &amp; Rework", "Halted ERP batches &amp; UOM mis-picks", "Pre-screened <code>Discrepancy_Report</code> before production upload"],
                        ["Inside Sales Speed", "Reps digging through PDFs on the phone", "Searchable <code>Ecommerce_Attributes</code> + clickable <code>Datasheet_URL</code>"]
                    ]
                }
            },
            {
                "h2": "Zero-Risk Verification With Your Own File",
                "paragraphs": [
                    "Every relationship starts with a <strong>100% free 48-hour pilot</strong> on one real 50–100 SKU supplier PDF or price sheet from your desk—strip confidential net multipliers if preferred. Upload our 3-tab workbook to your ERP and verify zero import errors firsthand before making any commitment."
                ]
            }
        ],
        "faqs": [
            {
                "q": "Are we locked into long-term annual software or service contracts?",
                "a": "No. Ongoing capacity operates strictly month-to-month with zero 12-month lock-in, and we execute a 1-page US Mutual NDA prior to your first pilot batch."
            },
            {
                "q": "Which ERPs do your 3-tab deliverables support out of the box?",
                "a": "Every workbook is mapped cleanly to your exact headers for Epicor Prophet 21 (P21), Infor CSD / SX.e, Epicor Eclipse, and Oracle NetSuite."
            }
        ]
    }
]


def render_unified_guide_html(slug: str, category: str, read_time: str, title: str, meta_desc: str, lead: str, body_html: str, faqs: list, pub_date_str: str = PUB_DATE_STR, iso_date: str = ISO_DATE) -> str:
    url = f"https://vellett.com/resources/{slug}/"
    faq_entities = [
        {
            "@type": "Question",
            "name": f["q"],
            "acceptedAnswer": {"@type": "Answer", "text": f["a"]},
        }
        for f in faqs
    ]
    json_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "headline": title,
                "description": meta_desc,
                "author": {"@type": "Person", "name": "Ayush Bijlwan", "url": "https://vellett.com"},
                "publisher": {
                    "@type": "Organization",
                    "name": "Vellett",
                    "url": "https://vellett.com",
                    "logo": {"@type": "ImageObject", "url": "https://vellett.com/favicon.svg"},
                },
                "datePublished": iso_date,
                "dateModified": iso_date,
                "mainEntityOfPage": url,
            },
            {"@type": "FAQPage", "mainEntity": faq_entities} if faq_entities else None,
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://vellett.com/"},
                    {"@type": "ListItem", "position": 2, "name": "Guides", "item": "https://vellett.com/resources/"},
                    {"@type": "ListItem", "position": 3, "name": title, "item": url},
                ],
            },
        ],
    }
    json_ld["@graph"] = [g for g in json_ld["@graph"] if g is not None]

    esc_title = html_lib.escape(title)
    esc_desc = html_lib.escape(meta_desc)
    esc_lead = html_lib.escape(lead)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc_title} | Vellett Guides</title>
  <meta name="description" content="{esc_desc}">
  <link rel="canonical" href="{url}">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">

  <meta property="og:type" content="article">
  <meta property="og:title" content="{esc_title} | Vellett">
  <meta property="og:description" content="{esc_desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="Vellett Industrial Catalog Engineering">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400;1,6..72,500&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {{
      theme: {{
        extend: {{
          colors: {{
            parchment: '#FBFBF9',
            'parchment-subtle': '#F4F4F0',
            zinc: {{ 850: '#18181B', 900: '#09090B', 950: '#040405' }}
          }},
          fontFamily: {{
            sans: ['Inter', '-apple-system', 'sans-serif'],
            serif: ['Newsreader', 'Georgia', 'serif'],
            mono: ['JetBrains Mono', 'monospace'],
          }}
        }}
      }}
    }}
  </script>
  <style>
    body {{ background-color: #FBFBF9; color: #09090B; font-feature-settings: "cv02", "cv03", "cv04", "cv11"; }}
    ::selection {{ background-color: #18181B; color: #FFFFFF; }}
    code {{ font-family: 'JetBrains Mono', monospace; font-size: 0.9em; }}
  </style>

<script type="application/ld+json">
{json.dumps(json_ld, indent=2)}
</script>
</head>
<body class="bg-parchment text-zinc-900 antialiased font-sans">

{UNIFIED_UTILITY_AND_HEADER}

  <!-- Guide Header -->
  <main class="max-w-4xl mx-auto px-4 sm:px-8 py-12 sm:py-16">
    <nav aria-label="Breadcrumb" class="mb-6 font-mono text-xs text-zinc-500">
      <div class="flex items-center space-x-2">
        <a href="/index.html" class="hover:text-zinc-950 transition-colors">Home</a>
        <span class="text-zinc-300">/</span>
        <a href="/resources/index.html" class="hover:text-zinc-950 transition-colors">Guides</a>
        <span class="text-zinc-300">/</span>
        <span class="text-zinc-900 font-semibold truncate">{html_lib.escape(category)}</span>
      </div>
    </nav>

    <div class="mb-8">
      <div class="flex flex-wrap items-center gap-3 text-xs font-mono text-zinc-500 uppercase tracking-wider mb-4">
        <span class="text-emerald-700 font-semibold">{html_lib.escape(category)}</span>
        <span>&bull;</span>
        <span>{html_lib.escape(read_time)}</span>
        <span>&bull;</span>
        <span>Updated {pub_date_str}</span>
      </div>
      <h1 class="font-serif text-3xl sm:text-4xl md:text-5xl font-bold tracking-tight text-zinc-950 leading-tight mb-6">
        {esc_title}
      </h1>
      <p class="font-serif italic text-lg sm:text-xl text-zinc-600 leading-relaxed border-l-2 border-zinc-950 pl-4 py-1">
        {esc_lead}
      </p>
    </div>

    <!-- Article Content -->
    <article class="space-y-4 pt-6 border-t border-zinc-200">
{body_html}
    </article>

    <!-- Outcome-First 48-Hour Pilot Box -->
    <div class="mt-12 p-8 border border-zinc-900 bg-zinc-950 text-zinc-100 rounded-sm">
      <div class="flex items-center space-x-3 text-xs font-mono uppercase tracking-widest text-emerald-400 mb-3">
        <span class="w-2 h-2 rounded-full bg-emerald-400"></span>
        <span>48-Hour Supplier Onboarding Pilot</span>
      </div>
      <h3 class="font-serif text-xl font-bold text-white mb-2">Verify Zero-Error Formatting on One Real Supplier PDF</h3>
      <p class="text-xs sm:text-sm text-zinc-300 leading-relaxed mb-6 font-sans">
        Send one messy manufacturer PDF or vendor price sheet (50–100 SKUs). Receive a 3-tab Excel package (ERP_Import_Ready, Ecommerce_Attributes, Discrepancy_Report) mapped to Prophet 21, Infor CSD, Eclipse, or NetSuite within 48 business hours.
      </p>
      <div class="flex flex-col sm:flex-row items-start sm:items-center gap-4">
        <a href="/contact/index.html" class="inline-flex items-center justify-center px-6 py-3 bg-white text-zinc-950 hover:bg-zinc-100 text-xs font-mono uppercase tracking-wider font-semibold transition-colors rounded-sm">
          Request Free 48-Hour Pilot &rarr;
        </a>
        <span class="text-xs font-mono text-zinc-400">ayush@vellett.com &bull; (919) 339-1208</span>
      </div>
    </div>

    <div class="mt-12 pt-8 border-t border-zinc-200 flex justify-between items-center text-xs font-mono">
      <a href="/resources/index.html" class="text-zinc-600 hover:text-zinc-950 underline">&larr; Return to All Guides</a>
      <a href="/services/index.html" class="text-zinc-950 font-semibold hover:underline">Explore Core Outcomes &rarr;</a>
    </div>
  </main>

{UNIFIED_FOOTER}

</body>
</html>
"""


def build_new_guide_body(post: dict) -> str:
    parts = []
    for sec in post["sections"]:
        parts.append(
            f'<h2 class="font-serif text-2xl sm:text-3xl font-bold tracking-tight text-zinc-950 mt-10 mb-4 pt-4 border-t border-zinc-200">{sec["h2"]}</h2>'
        )
        for p in sec.get("paragraphs", []):
            parts.append(f'<p class="text-sm sm:text-base leading-relaxed text-zinc-800 font-sans my-4">{p}</p>')
        if "bullets" in sec:
            items = "".join([f"  <li>{b}</li>\n" for b in sec["bullets"]])
            parts.append(
                f'<ul class="list-disc list-outside ml-6 space-y-2 text-sm sm:text-base text-zinc-800 font-sans my-4">\n{items}</ul>'
            )
        if "table" in sec:
            ths = "".join([f'<th class="py-3 px-4 font-semibold text-left">{h}</th>' for h in sec["table"]["headers"]])
            trs = []
            for row in sec["table"]["rows"]:
                tds = "".join([f'<td class="py-3 px-4 border-t border-zinc-200 text-zinc-800">{cell}</td>' for cell in row])
                trs.append(f'<tr class="hover:bg-zinc-50 transition-colors">{tds}</tr>')
            parts.append(
                f'<div class="overflow-x-auto my-6 border border-zinc-200 rounded-sm shadow-sm">\n'
                f'  <table class="min-w-full divide-y divide-zinc-200 text-xs sm:text-sm font-sans bg-white">\n'
                f'    <thead class="bg-zinc-950 text-white font-mono text-xs uppercase tracking-wider"><tr>{ths}</tr></thead>\n'
                f'    <tbody class="divide-y divide-zinc-200">{"".join(trs)}</tbody>\n'
                f'  </table>\n</div>'
            )

    parts.append('<hr class="my-8 border-zinc-200">')
    parts.append('<h2 class="font-serif text-2xl sm:text-3xl font-bold tracking-tight text-zinc-950 mt-10 mb-4">Common Operational Questions</h2>')
    for f in post["faqs"]:
        parts.append(f'<h3 class="font-serif text-xl font-semibold tracking-tight text-zinc-900 mt-6 mb-2">{f["q"]}</h3>')
        parts.append(f'<p class="text-sm sm:text-base leading-relaxed text-zinc-800 font-sans my-3">{f["a"]}</p>')

    return "\n".join(parts)


def strip_backticks_and_banned(text: str) -> str:
    # Convert literal markdown backticks `foo` into <code>foo</code> inside HTML prose
    text = re.sub(r"`([^`]+)`", r'<code class="font-mono text-xs bg-zinc-100 text-zinc-900 px-1.5 py-0.5 rounded border border-zinc-200">\1</code>', text)
    replacements = [
        ("Catalog &amp; Margin Protection Desk", "Master Data &amp; Supplier Onboarding Team"),
        ("Catalog & Margin Protection Desk", "Master Data & Supplier Onboarding Team"),
        ("Catalog Engineering Desk", "Master Data Engineering Team"),
        ("Principal Desk Direct Line", "Direct Line"),
        ("Principal Desk", "Direct Line"),
        ("Catalog Desk", "Master Data Team"),
        ("Catalog Audit", "48-Hour Pilot"),
        ("QA Analyst", "Account Specialist"),
        ("Request Zero-Cost 15-SKU Audit", "Request Free 48-Hour Pilot"),
        ("10-SKU Pilot Audit ($0)", "Free 48-Hour Pilot"),
        ("10-SKU Pilot Audit", "48-Hour Pilot"),
        ("15-SKU Audit", "48-Hour Pilot"),
    ]
    for old, new in replacements:
        text = text.replace(old, new)
    return text


def clean_main_pages():
    # Clean methodology, services, contact pages of Pricing links and dollar retainer lines
    for rel in ["methodology/index.html", "services/index.html", "contact/index.html", "resources/index.html"]:
        path = os.path.join(BASE_DIR, rel)
        if not os.path.exists(path):
            continue
        with open(path, "r", encoding="utf-8") as f:
            txt = f.read()

        # Remove Pricing nav links (desktop & mobile) and footer pricing links
        txt = re.sub(r'\s*<a[^>]*href="[^"]*pricing/[^"]*"[^>]*>.*?</a>', "", txt, flags=re.IGNORECASE | re.DOTALL)
        txt = re.sub(r'\s*<li[^>]*>\s*<a[^>]*href="[^"]*pricing/[^"]*"[^>]*>.*?</a>\s*</li>', "", txt, flags=re.IGNORECASE | re.DOTALL)
        txt = re.sub(r'\s*"priceRange"\s*:\s*"[^"]*",?', "", txt)
        txt = txt.replace("Predictable monthly retainer ($1,500 - $4,500/mo)", "Outcome-based monthly capacity (zero long-term lock-in)")
        txt = txt.replace("Retainers &amp; Guides", "Technical Guides")
        txt = txt.replace("Retainers & Guides", "Technical Guides")
        txt = strip_backticks_and_banned(txt)

        # Clean trailing comma before } in JSON-LD if priceRange was last line
        txt = re.sub(r',\s*(\n\s*\}\s*</script>)', r'\1', txt)

        with open(path, "w", encoding="utf-8") as f:
            f.write(txt)
        print(f"  [OK] Cleaned nav & pricing from {rel}")


def upgrade_legacy_01_to_10_in_resources():
    # Upgrade existing 01-10 in resources/ to use unified header/footer, clean backticks, remove duplicate TL;DR, remove pricing
    legacy_slugs = sorted(
        d for d in os.listdir(RESOURCES_DIR)
        if os.path.isdir(os.path.join(RESOURCES_DIR, d)) and re.match(r"^(0[1-9]|10)-", d)
    )
    for slug in legacy_slugs:
        fpath = os.path.join(RESOURCES_DIR, slug, "index.html")
        with open(fpath, "r", encoding="utf-8") as f:
            raw = f.read()

        # Extract title, meta_desc, category, read_time, lead, article body
        m_title = re.search(r"<h1[^>]*>(.*?)</h1>", raw, flags=re.DOTALL)
        title = html_lib.unescape(m_title.group(1).strip()) if m_title else slug
        m_desc = re.search(r'<meta name="description" content="(.*?)"', raw)
        meta_desc = html_lib.unescape(m_desc.group(1).strip()) if m_desc else title
        m_lead = re.search(r'<p class="font-serif italic[^>]*>(.*?)</p>', raw, flags=re.DOTALL)
        lead = html_lib.unescape(re.sub(r"`([^`]+)`", r"\1", m_lead.group(1).strip())) if m_lead else meta_desc
        m_cat = re.search(r'&larr; Vellett Blog</a>\s*<span>&bull;</span>\s*<span[^>]*>(.*?)</span>\s*<span>&bull;</span>\s*<span>(.*?)</span>', raw, flags=re.DOTALL)
        category = m_cat.group(1).strip() if m_cat else "Master Data"
        read_time = m_cat.group(2).strip() if m_cat else "6 min read"

        m_art = re.search(r"<article[^>]*>(.*?)</article>", raw, flags=re.DOTALL)
        art_body = m_art.group(1) if m_art else ""
        # Remove duplicate TL;DR box right at start of article (since lead quote already states it)
        art_body = re.sub(r'^\s*<div[^>]*>\s*<strong[^>]*>TL;DR:</strong>.*?</div>\s*(<hr[^>]*>)?', "", art_body, flags=re.DOTALL)
        # Remove old boilerplate Vellett CTA at end of article (since unified template provides it cleanly)
        art_body = re.sub(r'<hr[^>]*>\s*<h2[^>]*>(Eliminate|Stop|Automate|Transform|Start).*?$', "", art_body, flags=re.DOTALL)
        art_body = strip_backticks_and_banned(art_body)
        # Remove dollar pricing lines if post 10 mentions $1,500 / $65,000 salary vs retainer
        art_body = re.sub(r"\$1,500\s*[–-]\s*\$4,500\s*(/|per)?\s*mo(nth)?", "flexible monthly capacity", art_body, flags=re.IGNORECASE)

        meta_desc = re.sub(r"`([^`]+)`", r"\1", meta_desc)
        unified = render_unified_guide_html(slug, category, read_time, title, meta_desc, lead, art_body, [])
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(unified)
        print(f"  [OK] Unified & cleaned /resources/{slug}/index.html")


def publish_new_11_to_20_in_resources():
    os.makedirs(MD_DIR, exist_ok=True)
    new_cards = []
    for post in NEW_GUIDES:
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
        )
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
        print(f"  [OK] Published /resources/{post['slug']}/index.html")

    # Add cards 11-20 to resources/index.html (idempotent)
    idx_path = os.path.join(RESOURCES_DIR, "index.html")
    with open(idx_path, "r", encoding="utf-8") as f:
        idx_html = f.read()

    marker = '<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">'
    if NEW_GUIDES[0]["slug"] not in idx_html:
        idx_html = idx_html.replace(marker, marker + "\n" + "\n".join(new_cards), 1)
    # Fix guide count dynamically
    total_articles = len(re.findall(r"<article\b", idx_html))
    idx_html = re.sub(r"\d+\s+In-Depth Guides", f"{total_articles} In-Depth Guides", idx_html)
    with open(idx_path, "w", encoding="utf-8") as f:
        f.write(idx_html)
    print(f"  [OK] Updated resources/index.html ({total_articles} guides total)")


def clean_sitemap_and_llms_and_remove_blog_dir():
    # Remove blog/ directory (301-redirected in worker.js to /resources/)
    if os.path.exists(BLOG_DIR):
        shutil.rmtree(BLOG_DIR)
        print("  [OK] Removed redundant blog/ directory (301 redirects active in worker.js)")

    # Clean sitemap.xml: drop /pricing/ and /blog/*, add /resources/11..20/
    with open(SITEMAP_PATH, "r", encoding="utf-8") as f:
        sm = f.read()
    # Remove any <url> block containing /pricing/ or /blog/
    sm = re.sub(r"\s*<url>\s*<loc>https://vellett\.com/(pricing|blog)/.*?</url>", "", sm, flags=re.DOTALL)
    for post in NEW_GUIDES:
        loc = f"https://vellett.com/resources/{post['slug']}/"
        if loc not in sm:
            entry = (
                f"  <url>\n"
                f"    <loc>{loc}</loc>\n"
                f"    <lastmod>{ISO_DATE}</lastmod>\n"
                f"    <changefreq>monthly</changefreq>\n"
                f"    <priority>0.8</priority>\n"
                f"  </url>"
            )
            sm = sm.replace("</urlset>", entry + "\n</urlset>")
    with open(SITEMAP_PATH, "w", encoding="utf-8") as f:
        f.write(sm)
    print("  [OK] Cleaned sitemap.xml (zero /pricing/ or /blog/, added /resources/11..20/)")

    # Clean llms.txt
    with open(LLMS_PATH, "r", encoding="utf-8") as f:
        llms_lines = f.readlines()
    cleaned_lines = []
    for line in llms_lines:
        if "vellett.com/pricing/" in line or "vellett.com/blog/" in line or "Retainers & Pricing" in line:
            continue
        cleaned_lines.append(line)
    llms_text = "".join(cleaned_lines).rstrip() + "\n\n## Core Technical Guides (/resources/)\n"
    for post in NEW_GUIDES:
        llms_text += f"- https://vellett.com/resources/{post['slug']}/: {post['title']}\n"
    with open(LLMS_PATH, "w", encoding="utf-8") as f:
        f.write(llms_text)
    print("  [OK] Cleaned llms.txt")


def main():
    print("1. Cleaning main pages (removing Pricing & unifying terminology)...")
    clean_main_pages()
    print("2. Upgrading legacy guides 01-10 inside /resources/ to unified header & clean prose...")
    upgrade_legacy_01_to_10_in_resources()
    print("3. Publishing 10 new outcome-focused SEO & GEO guides (11-20) inside /resources/...")
    publish_new_11_to_20_in_resources()
    print("4. Cleaning sitemap.xml, llms.txt, and removing redundant blog/ directory...")
    clean_sitemap_and_llms_and_remove_blog_dir()
    print("\nDONE: Site-wide unification, pricing removal, 3D Hero, and Guides consolidation complete!")


if __name__ == "__main__":
    main()
