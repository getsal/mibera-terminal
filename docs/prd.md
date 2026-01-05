# Product Requirements Document (PRD)
## Mibera Lore Terminal - Hidden Narrative Analysis Platform

**Document Version**: 1.0  
**Created**: 2026-01-03  
**Status**: Draft  
**Project Code**: mibera_terminal  

---

## Executive Summary

**Mibera Lore Terminal** is a specialized research and analysis platform designed to uncover hidden narratives, patterns, and cultural depth within the Mibera NFT collection (10,000+ generative NFTs on Berachain). Unlike traditional rarity tools that focus solely on visual scarcity, this platform enables deep, multidimensional analysis to reveal:

- **Hidden 1/1 rarities** with cultural significance (e.g., Cypherpunk ancestor tributes)
- **Narrative groups** that tell stories through multiple NFTs (e.g., "Plain Earth" series, "Simple shirt" patterns)
- **Temporal narratives** embedded in the 8-stage reveal process (MiParcel → Milady on Berachain → Final Mibera)
- **Cryptographic cultural references** (Silk Road, FBI seizure aesthetics, Terre Haute prison experiments)

The project follows a three-phase development roadmap:
1. **Phase 1**: Python analysis scripts for personal research (full-featured AI analysis)
2. **Phase 2**: Simple web application (React + local database)
3. **Phase 3**: Public-facing Next.js platform with cloud database and SEO optimization

**Budget Constraint**: Near-zero cost using free-tier tools (Gemini API, Supabase, Cloudflare Pages)

---

## Problem Statement

### Current State

The Mibera NFT collection contains deliberately hidden narratives and cultural depth that remain largely undiscovered by the market:

1. **Market Undervaluation**: Floor price (37 BERA) does not reflect the artistic and cultural depth
2. **Surface-Level Analysis**: Existing tools (MiDestats) provide good visual rarity data, but deeper narrative patterns remain difficult to access and understand
3. **Hidden 1/1 Rarities**: Culturally significant traits (e.g., Cypherpunk floppy disks with unique names like "Hal Finney", "Adam Back") were historically undervalued, though some collectors have now caught on. Most holders still lack awareness of the full cultural significance
4. **Narrative Opacity**: Multi-NFT story arcs (e.g., time-series character evolution) go unnoticed
5. **Reveal History Forgotten**: 8-stage reveal process (Parcel → Milady → gradual awakening) is being forgotten rather than documented

### Recent Discoveries (Catalyst for Project)

#### 1. Cypherpunk 1/1 Floppy Disks
- **Pattern**: Each floppy disk bears a unique Cypherpunk name (Hal Finney, Wei Dai, Adam Back, etc.)
- **Significance**: Homage to Bitcoin's pre-history ("Satoshi didn't appear out of nowhere")
- **Market Gap**: While some savvy collectors have caught on, most holders remain unaware of the deeper cultural significance. Historically, many were sold at floor prices, though listings are now scarce as awareness slowly grows

#### 2. "Simple Shirt" Series
- **Pattern**: All NFTs with `shirt = "simple [color]"` have `swag_rank = "F"` (Panda)
- **Anomaly**: F-rank is lowest tier, but icon is Panda (not matching tier logic)
- **Hypothesis**: Intentional grouping with hidden meaning ("Simple" as metaphor?)

#### 3. "Plain Earth" Time-Series Narrative
- **Pattern**: Series of NFTs with `shirt = "plain earth"` appear to show same character evolving over time
- **Context**: Combined with `background = "jail"` and Terre Haute prison address (experimental psychiatric facility for death row inmates)
- **Hypothesis**: Single character's story told across multiple NFTs

#### 4. Silk Road & FBI Seizure Aesthetics
- **Official Site**: Honeyroad (https://mibera.0xhoneyjar.xyz/) mimics original Silk Road darknet marketplace
- **Discord Seizure**: Post-mint Discord suddenly replaced with FBI domain seizure parody image
- **Narrative Depth**: Strong thematic ties to darknet history, cryptoanarchy, and law enforcement

### User Pain Points

**As a Mibera researcher**, I want to:
- Discover hidden narrative groups that traditional rarity tools miss
- Cross-reference multiple traits to find unique 1/1 combinations
- Trace character evolution through the 8-stage reveal process
- Understand the cultural references embedded in traits (ancestors, time periods, birthdays)
- Share discoveries with the community to increase awareness and value

**As a collector**, I want to:
- Identify undervalued NFTs with narrative significance
- Build thematic collections (e.g., "Cypherpunk ancestors", "Prison narrative arc")
- Understand *why* certain NFTs are special beyond visual rarity

**As a community member**, I want to:
- Contribute to collective lore-building
- Access a "Mibera world" experience that respects the artistic intent
- See Mibera's true value recognized by broader NFT/crypto communities

---

## Goals & Success Metrics

### Primary Goals

1. **Personal Research Excellence**
   - Discover as many hidden 1/1 patterns and narrative groups as possible (acknowledging that 100% discovery may be impossible, and not all interpretations will be definitive)
   - Build a proprietary knowledge base of Mibera lore
   - Encourage community hypothesis-building and collective storytelling
   - Identify undervalued NFTs for strategic collecting

2. **Community Enlightenment**
   - Provide new analytical perspectives to Mibera community
   - Increase awareness of hidden depth (beyond visual rarity)
   - Drive appreciation and market value correction

3. **Cultural Documentation**
   - Preserve and document the 8-stage reveal process
   - Archive pre-mint narratives and official lore (RAG knowledge base)
   - Establish Mibera as a case study in NFT narrative design

4. **Ecosystem Growth**
   - Attract external interest to Mibera (beyond Berachain natives)
   - Position the platform as a showcase of analytical capability
   - Potentially drive Berachain awareness through Mibera

### Success Metrics

| Metric | Target | Timeframe |
|--------|--------|-----------|
| **Hidden patterns discovered** | 20+ unique narrative groups | Phase 1 (3 months) |
| **1/1 trait combinations identified** | 100% coverage | Phase 1 |
| **Community engagement** | 500+ monthly active users | Phase 3 (6 months post-launch) |
| **Mibera floor price awareness** | 10% increase attributable to platform | Phase 3 (12 months) |
| **External traffic** | 30% from non-Berachain communities | Phase 3 (6 months) |
| **Lore contributions** | 50+ user-submitted discoveries | Phase 3 (6 months) |

---

## User Personas & Use Cases

### Persona 1: The Lore Hunter (Primary User = You)

**Background**: Deep Mibera enthusiast with strong pattern recognition skills and cultural knowledge  
**Goals**:
- Discover all hidden narratives before others
- Build a collection of culturally significant NFTs
- Validate hypotheses about multi-NFT story arcs

**Use Cases**:
1. **Cypherpunk Hunt**: "Find all NFTs with `ancestor = 'Cypherpunk'` and cross-reference their other traits"
2. **Time-Series Analysis**: "Show me all 'Plain Earth' NFTs sorted by birthday to visualize character evolution"
3. **Swag Rank Anomaly**: "Why are all F-rank NFTs Pandas? Analyze their trait distributions vs other ranks"
4. **Prison Narrative**: "Find all NFTs with `background = 'jail'` and map their Terre Haute parcel addresses"

### Persona 2: The Strategic Collector

**Background**: NFT investor looking for undervalued gems based on narrative, not just visual rarity  
**Goals**:
- Identify 1/1 traits with cultural significance
- Acquire complete narrative sets (e.g., all Cypherpunk ancestors)
- Buy before market catches on

**Use Cases**:
1. "Show me all unique floppy disk names and their current floor listings"
2. "Alert me when a 'Simple shirt + F rank' NFT gets listed below 50 BERA"
3. "Build a portfolio view of my 'Prison narrative' collection"

### Persona 3: The Community Scholar

**Background**: Active Mibera community member who loves lore discussions  
**Goals**:
- Share discoveries and interpretations
- Collaborate on narrative theories
- Contribute to collective knowledge

**Use Cases**:
1. "Submit my theory: 'Simple shirt' NFTs represent simplicity/minimalism in crypto ethos"
2. "Browse community-submitted lore tags and connections"
3. "Query the RAG system: 'What did the official pre-mint articles say about prisons?'"

---

## Functional Requirements

### Phase 1: Data Foundation & Python Analysis (MVP)

#### FR1: Data Acquisition & Validation
- **FR1.1**: Fetch complete metadata JSON for all 10,000+ Mibera NFTs from IPFS
- **FR1.2**: Validate data completeness (no missing traits)
- **FR1.3**: Integrate Google Docs reveal-stage image URLs (8 stages: Parcel, Milady, Reveal 1-6)
- **FR1.4**: Store in SQLite database on home server
- **FR1.5**: Handle 1/1 special NFTs (if any exist outside main collection)

#### FR2: Trait Analysis & Statistics
- **FR2.1**: Generate trait frequency table (e.g., `shirt = "simple white"` appears 47 times)
- **FR2.2**: Calculate trait rarity percentages
- **FR2.3**: Identify 1/1 trait values (unique combinations)
- **FR2.4**: Export trait enumeration (all possible values per trait category)

#### FR3: Basic Search & Filtering
- **FR3.1**: Single-trait exact match (`shirt = "simple white"`)
- **FR3.2**: Multi-trait AND filtering (`shirt = "simple white" AND swag_rank = "F"`)
- **FR3.3**: Regex search (`shirt CONTAINS "simple"`)
- **FR3.4**: Range queries (e.g., `birthday BETWEEN "1970-01-01" AND "1980-12-31"`)
- **FR3.5**: Negation (NOT queries)
- **FR3.6**: Result export (CSV, JSON)

#### FR4: Pattern Discovery (Statistical)
- **FR4.1**: **Trait Co-occurrence Analysis**
  - Calculate conditional probabilities: P(TraitB | TraitA)
  - Example: "80% of NFTs with `shirt = 'simple white'` have `swag_rank = 'F'`"
- **FR4.2**: **1/1 Pattern Detection**
  - Identify all trait combinations that appear exactly once
  - Flag culturally significant 1/1s (e.g., unique Cypherpunk names)
- **FR4.3**: **Group Clustering**
  - K-means clustering on trait vectors
  - Visualize trait similarity (e.g., "Simple shirt" cluster, "Plain Earth" cluster)
- **FR4.4**: **Anomaly Detection**
  - Flag NFTs with highly unusual trait combinations
  - Detect outliers in trait distributions

#### FR5: Pattern Discovery (AI-Assisted - Internal Use)
- **FR5.1**: **GPT-4 Deep Analysis**
  - Send trait patterns to GPT-4 with prompt: "Analyze this pattern for hidden meaning"
  - Example: "All F-rank NFTs are Pandas. What cultural or thematic significance could this have?"
- **FR5.2**: **Bulk Pattern Interpretation**
  - Run LLM analysis on all detected clusters
  - Generate hypothesis report (e.g., "Simple = crypto minimalism philosophy")

### Phase 2: Simple Web Application

#### FR6: Web UI - Search & Browse
- **FR6.1**: Homepage with featured discoveries (curated by you)
- **FR6.2**: Advanced search form (multi-trait filters)
- **FR6.3**: NFT gallery view (grid/list toggle)
- **FR6.4**: Individual NFT detail page:
  - All traits displayed
  - Reveal-stage image carousel (Parcel → Milady → Final)
  - Rarity scores (statistical + narrative)
  - Related NFTs (pattern suggestions)
- **FR6.5**: Export search results (CSV)

#### FR7: Narrative Group Visualization
- **FR7.1**: Pre-defined narrative group pages:
  - "Cypherpunk Ancestors" (all unique floppy disk names)
  - "Simple Shirt F-Rank" (the Panda anomaly)
  - "Plain Earth Time-Series" (character evolution)
  - "Prison Narrative" (Jail background + Terre Haute)
- **FR7.2**: Group detail view:
  - Gallery of all NFTs in group
  - Shared trait analysis
  - Lore description (written by you)
- **FR7.3**: Interactive trait network graph:
  - Nodes = NFTs, Edges = shared traits
  - Filter by group

#### FR8: Timeline & Reveal History
- **FR8.1**: 8-stage reveal timeline visualization
  - Side-by-side comparison (Parcel vs Final for any NFT)
  - Reveal stage filtering ("Show me what this NFT looked like at stage 3")
- **FR8.2**: Birthday timeline:
  - Sort NFTs by `birthday` trait
  - Visualize temporal distribution
- **FR8.3**: Time period analysis:
  - Filter by `time_period` trait (e.g., "1970s", "Modern")
  - Cross-reference with other patterns

### Phase 3: Public Platform

#### FR9: Community Features (Lightweight)
- **FR9.1**: User-submitted lore tags:
  - Allow users to tag NFTs with custom labels (e.g., "Cypherpunk", "Prison arc")
  - Moderation queue (you approve tags)
- **FR9.2**: Discovery sharing:
  - Generate shareable "discovery cards" (image + caption)
  - Example: "I found a hidden 1/1: Mibera #4567 has the only 'Wei Dai' floppy disk!"
- **FR9.3**: Simple commenting system (optional):
  - Users can comment on NFT pages
  - Basic spam prevention

#### FR10: RAG Knowledge Base (Public-Facing, Lightweight)
- **FR10.1**: Pre-indexed lore database:
  - 8 official pre-mint articles
  - Key Discord quotes (curated by you)
  - Cultural references (Silk Road, FBI, Terre Haute)
- **FR10.2**: Lightweight LLM chat (Gemini Flash):
  - Query format: "Tell me about the Terre Haute prison connection"
  - Response pulls from RAG knowledge base + trait data
  - Goal: "Immerse users in Mibera world" (not deep analysis)
- **FR10.3**: Lore sidebar:
  - Contextual lore snippets on NFT pages
  - Example: On a Cypherpunk ancestor NFT, show bio of that person

---

## Technical Requirements

### Architecture

**Phase 1: Python Research Environment**
```
┌─────────────────┐
│  Python Scripts │
│   (Analysis)    │
└────────┬────────┘
         │
    ┌────▼────┐
    │ SQLite  │ (Home Server)
    │   DB    │
    └────┬────┘
         │
    ┌────▼────────┐
    │  Gemini API │ (Deep Analysis)
    │   (GPT-4)   │
    └─────────────┘
```

**Phase 2/3: Web Application**
```
┌──────────────┐          ┌──────────────┐
│   React UI   │◄────────►│  Supabase DB │
│  (Frontend)  │          │  (Cloud)     │
└──────┬───────┘          └──────────────┘
       │
       │ API Calls
       ▼
┌──────────────┐          ┌──────────────┐
│ Gemini Flash │          │  Lolipop     │
│ (Lightweight │          │  (300GB)     │
│    LLM)      │          │  Image CDN   │
└──────────────┘          └──────────────┘
```

### Technology Stack

| Component | Phase 1 | Phase 2 | Phase 3 | Cost |
|-----------|---------|---------|---------|------|
| **Backend Language** | Python 3.11+ | Python/Node.js | Next.js (Node) | Free |
| **Database** | SQLite (home server) | SQLite | Supabase (PostgreSQL) | Free tier |
| **Frontend** | CLI scripts | React + Vite | Next.js 14+ | Free |
| **Hosting** | Local | Local | Cloudflare Pages/Vercel | Free tier |
| **LLM (Internal)** | Gemini 1.5 Pro | - | - | ~$10/month |
| **LLM (Public)** | - | - | Gemini 1.5 Flash | ~$5/month |
| **Image Storage** | Local + IPFS refs | Lolipop 300GB | Lolipop + IPFS | Existing resource |
| **Analytics** | - | - | Plausible (free tier) | Free |

### Data Schema (SQLite/PostgreSQL)

#### Table: `mibera_nfts`
```sql
CREATE TABLE mibera_nfts (
  id INTEGER PRIMARY KEY,  -- NFT ID (1-10000)
  name TEXT,
  description TEXT,
  
  -- Trait columns (dynamically generated from metadata)
  background TEXT,
  body TEXT,
  shirt TEXT,
  face_accessory TEXT,
  eyes TEXT,
  hair TEXT,
  mouth TEXT,
  eyebrows TEXT,
  tattoo TEXT,
  earrings TEXT,
  glasses TEXT,
  hat TEXT,
  mask TEXT,
  item TEXT,
  drug TEXT,
  swag_rank TEXT,
  swag_score INTEGER,
  archetype TEXT,
  ancestor TEXT,
  time_period TEXT,
  birthday TEXT,  -- ISO date
  birth_coordinates TEXT,
  sun_sign TEXT,
  moon_sign TEXT,
  ascending_sign TEXT,
  element TEXT,
  
  -- Image URLs
  image_final TEXT,  -- Final reveal
  image_parcel TEXT,  -- Stage 1: MiParcel
  image_milady TEXT,  -- Stage 2: Milady on Berachain
  image_reveal_1 TEXT,
  image_reveal_2 TEXT,
  image_reveal_3 TEXT,
  image_reveal_4 TEXT,
  image_reveal_5 TEXT,
  image_reveal_6 TEXT,
  
  -- Metadata
  ipfs_metadata_uri TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for fast filtering
CREATE INDEX idx_shirt ON mibera_nfts(shirt);
CREATE INDEX idx_swag_rank ON mibera_nfts(swag_rank);
CREATE INDEX idx_ancestor ON mibera_nfts(ancestor);
CREATE INDEX idx_background ON mibera_nfts(background);
CREATE INDEX idx_birthday ON mibera_nfts(birthday);
```

#### Table: `trait_statistics`
```sql
CREATE TABLE trait_statistics (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  trait_category TEXT,  -- e.g., "shirt"
  trait_value TEXT,     -- e.g., "simple white"
  count INTEGER,
  percentage REAL,
  rarity_tier TEXT,     -- "Common", "Uncommon", "Rare", "1/1"
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### Table: `narrative_groups` (Phase 2+)
```sql
CREATE TABLE narrative_groups (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT UNIQUE,  -- e.g., "Cypherpunk Ancestors"
  description TEXT,
  lore_text TEXT,  -- Markdown
  filter_query TEXT,  -- SQL WHERE clause
  created_by TEXT,  -- User ID (for Phase 3)
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### Table: `lore_documents` (RAG Knowledge Base)
```sql
CREATE TABLE lore_documents (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT,
  source_url TEXT,
  content TEXT,  -- Full text
  embedding BLOB,  -- Vector embedding for RAG (Phase 3)
  document_type TEXT,  -- "article", "discord", "tweet"
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### API Endpoints (Phase 2/3)

#### Search & Filter
- `GET /api/nfts?shirt=simple+white&swag_rank=F`
- `GET /api/nfts/:id`
- `POST /api/search` (complex queries)

#### Statistics
- `GET /api/stats/traits`
- `GET /api/stats/groups`

#### Narrative Groups
- `GET /api/groups`
- `GET /api/groups/:slug`

#### RAG/LLM
- `POST /api/chat` (Gemini Flash, public)
- `POST /api/analyze` (Gemini Pro, internal auth)

### Performance Requirements

- **Search response time**: < 2 seconds for any multi-trait query (10,000 records)
- **Page load time**: < 3 seconds (first contentful paint)
- **Image loading**: Lazy load, < 1 second per image
- **Database queries**: Indexed queries to support 100+ concurrent users (Phase 3)

### Security & Privacy

- **No wallet connection required** (read-only platform)
- **No user data collection** (Phase 1-2)
- **Phase 3 optional auth**: Email-less (or email-only, no passwords)
- **Rate limiting**: 100 req/min per IP (prevent scraping)
- **API keys**: Gemini API key in environment variables only

---

## Scope & Prioritization

### In Scope - Phase 1 (MVP)

**Priority 1 (Must Have - Week 1-2)**:
- ✅ FR1: Data acquisition (IPFS metadata + Google Docs URLs)
- ✅ FR2: Trait statistics generation
- ✅ FR3: Basic Python CLI search (single/multi-trait)
- ✅ FR4.1-4.2: Co-occurrence analysis + 1/1 detection

**Priority 2 (Should Have - Week 3-4)**:
- ✅ FR4.3-4.4: Clustering + anomaly detection
- ✅ FR5: GPT-4 pattern interpretation (internal)

**Priority 3 (Nice to Have - Month 2)**:
- ✅ Export all discovered patterns to JSON/CSV
- ✅ Visualization scripts (matplotlib/seaborn)

### In Scope - Phase 2 (Simple Web)

**Priority 1 (Month 3-4)**:
- ✅ FR6: Basic web UI (search + browse)
- ✅ FR7.1: Pre-defined narrative group pages
- ✅ FR8.1: Reveal timeline (side-by-side comparison)

**Priority 2 (Month 5)**:
- ✅ FR7.2: Group detail views
- ✅ FR8.2-8.3: Birthday/time period analysis

### In Scope - Phase 3 (Public Platform)

**Priority 1 (Month 6)**:
- ✅ FR6: Migrate to Next.js + Supabase
- ✅ FR10.1-10.2: RAG knowledge base + Gemini Flash chat
- ✅ SEO optimization (meta tags, sitemap)

**Priority 2 (Month 7-8)**:
- ✅ FR9.1-9.2: User lore tagging + discovery sharing
- ✅ FR10.3: Contextual lore snippets

**Priority 3 (Post-Launch)**:
- ✅ FR7.3: Interactive trait network graph
- ✅ FR9.3: Commenting system

### Out of Scope

- ❌ **Wallet integration** (no Web3 auth, no on-chain writes)
- ❌ **Trading functionality** (external to OpenSea/Magic Eden)
- ❌ **Price tracking** (out of scope; focus is narrative, not market data)
- ❌ **Mobile app** (web-responsive only)
- ❌ **Multi-chain support** (Berachain only)
- ❌ **User-generated NFT collections** (Mibera-only focus)

---

## Risks & Mitigation

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| **IPFS metadata unavailable** | High | Low | Cache all metadata locally after first fetch; use multiple IPFS gateways |
| **Google Docs data errors** | Medium | Medium | Validate against IPFS metadata; manual QA of reveal URLs |
| **Gemini API costs exceed budget** | Medium | Medium | Implement strict rate limiting; use caching; fallback to free tier |
| **Pattern discoveries prove trivial** | High | Low | Focus on cultural context + GPT analysis; user co-discovery |
| **Community disinterest** | Medium | Medium | Soft launch to core Mibera holders; iterate based on feedback |
| **Lolipop server downtime** | Low | Low | Use IPFS as primary image source; Lolipop as fallback CDN |
| **Home server SQLite data loss** | High | Low | Daily backups to cloud (Google Drive); version control for schema |
| **Narrative hypotheses proven wrong** | Low | Medium | Frame as "community theories" not facts; encourage discussion |

---

## Dependencies

### External Dependencies
- **IPFS Gateway**: cloudflare-ipfs.com (primary), ipfs.io (fallback)
- **Gemini API**: Google AI Studio (free tier 60 req/min)
- **Google Docs API**: Read-only access to reveal image spreadsheet
- **Lolipop Server**: 300GB storage for image CDN

### Internal Dependencies
- **Phase 2 depends on Phase 1**: Web UI requires cleaned data from Python scripts
- **Phase 3 depends on Phase 2**: Public launch requires validated features from internal use

### Optional Dependencies
- **Community feedback**: Collected during Phase 2 to inform Phase 3 features
- **Market validation**: Mibera floor price response to platform launch (success metric)

---

## Timeline

**Note**: Flexible timeline based on progress and discoveries.

### Phase 1: Python Research (Target: 1-2 months)
- **Week 1-2**: Data acquisition + SQLite setup
- **Week 3-4**: Trait analysis + basic search
- **Week 5-8**: Pattern discovery + GPT analysis
- **Deliverable**: Comprehensive pattern report (markdown)

### Phase 2: Simple Web (Target: 2-3 months)
- **Month 1**: React UI + search/browse
- **Month 2**: Narrative group pages + reveal timeline
- **Deliverable**: Functional web app (localhost)

### Phase 3: Public Launch (Target: 1-2 months)
- **Month 1**: Next.js migration + Supabase + RAG
- **Month 2**: SEO + community features + soft launch
- **Deliverable**: Public website (mibera-lore.xyz or similar)

**Total Estimated Timeline**: 5-7 months from start to public launch

---

## Appendix A: Discovered Patterns (To Date)

### 1. Cypherpunk Ancestors (Hidden 1/1 Floppy Disks)

**Trait**: `item = "floppy disk: [Name]"`  
**Hypothesis**: Homage to Bitcoin's pre-history; each name appears exactly once.

**Known Names**:
- Hal Finney
- Wei Dai
- Adam Back
- Nick Szabo
- (Others TBD - requires full data scan)

**Cultural Context**:
- These individuals laid cryptographic/economic groundwork for Bitcoin
- "Satoshi didn't appear out of nowhere" - this narrative thread reinforces crypto's intellectual lineage

**Market Status**: Largely unnoticed; many sold at floor price.

---

### 2. Simple Shirt + F Rank (Panda Anomaly)

**Pattern**: `shirt LIKE "simple %" AND swag_rank = "F"`  
**Observation**: 100% correlation (all Simple shirts are F-rank)  
**Anomaly**: F-rank icon is Panda (cute), not matching "lowest tier" branding  

**Hypothesis**:
- "Simple" may represent crypto minimalism philosophy (vs flashy consumerism)
- Panda as positive (endangered, gentle) vs negative (common, low-value)
- Intentional subversion of rarity logic

**Action**: Requires GPT-4 cultural analysis + community discussion.

---

### 3. Plain Earth Time-Series Narrative

**Pattern**: `shirt = "plain earth"` (multiple NFTs)  
**Observation**: Visual similarity suggests same character at different life stages  
**Context**: Combined with `background = "jail"` and Terre Haute prison parcel addresses

**Known Facts**:
- Terre Haute = federal death row facility
- Also site of experimental psychiatric programs (1970s-80s)
- Silk Road's founder (Ross Ulbricht) imprisoned there

**Hypothesis**:
- Multi-NFT story arc: Character's journey through incarceration/awakening?
- Possible timeline: Multiple NFTs sorted by `birthday` trait show progression?

**Action**: Requires all "plain earth" NFTs sorted by birthday + visual timeline.

---

### 4. Silk Road & FBI Seizure Aesthetics

**Evidence**:
- Official site Honeyroad (https://mibera.0xhoneyjar.xyz/) mimics Silk Road UI
- Pre-mint Discord replaced with FBI seizure notice parody
- Drugs as purchasable NFTs (recent quest campaign)
- Parcel addresses include Terre Haute (Ulbricht connection)

**Hypothesis**:
- Mibera explores themes of darknet markets, cryptoanarchy, and state power
- Narrative may position NFT holders as participants in decentralized resistance
- "Reveal" process = awakening from state surveillance/control?

**Action**: RAG analysis of all official articles for explicit confirmations.

---

## Appendix B: Data Sources

### Primary Data Sources

1. **IPFS Metadata** (Complete NFT data)
   - Contract: `0x6666397dfe9a8c469bf65dc744cb1c733416c420` (Berachain)
   - IPFS CID: `bafybeib3qubk5sxdskvzfiamq4dbmqchooqvhpjox7tx3bgfqvg7aalmdm` (example)
   - Format: JSON per NFT (traits, image URLs, etc.)

2. **Google Docs Spreadsheet** (Reveal stage URLs)
   - Structure: ID | Parcel URL | Parcel Img | Milady URL | Milady Img | Reveal 1-6 URLs
   - Status: Partially complete; may have gaps in later reveal stages
   - Action: Validate against IPFS; fill gaps if possible

3. **Mibera Vending Machine** (Trait part images)
   - Source: "Mibera Shadow" / "Mibera Maker" tool
   - Assets: 10,000 individual trait images (backgrounds, shirts, eyes, etc.)
   - Status: Downloaded locally
   - Usage: For visual trait library + UI design

4. **Official Lore Articles**
   - Count: 8 articles (estimated)
   - Location: TBD (official site, Medium, Twitter threads?)
   - Action: Scrape + store in `lore_documents` table

### Secondary Data Sources

5. **Honeyroad Official Site**
   - URL: https://mibera.0xhoneyjar.xyz/
   - Features: Marketplace, forums, backing system, SBT minting (old reveal stages)
   - Action: Manual exploration + screenshot key lore sections

6. **Discord Archives** (Pre-seizure)
   - Status: Likely lost (replaced with FBI parody)
   - Mitigation: Community members may have screenshots/archives

7. **Magic Eden API** (Optional - market data OUT OF SCOPE)
   - Could fetch floor price for context, but not primary focus

---

## Appendix C: Glossary

| Term | Definition |
|------|------------|
| **Mibera** | 10,000 generative NFT collection on Berachain; inspired by Milady Maker |
| **MiParcel** | Stage 1 reveal: NFTs appeared as shipping parcels with addresses |
| **Milady on Berachain** | Stage 2 reveal: Temporary Milady-inspired aesthetic |
| **Reveal #1-6** | Gradual awakening stages over ~2 months |
| **Swag Rank** | Rarity tier (SSS, SS, A, B, C, D, F); F = Panda icon (anomalous) |
| **Swag Score** | Numeric rarity score (out of 100?) |
| **Cypherpunk** | Ancestor trait; references cryptography pioneers |
| **Honeyroad** | Official Mibera site; parodies Silk Road darknet marketplace |
| **Terre Haute** | Federal prison; parcel address for some NFTs; Silk Road founder imprisoned there |
| **RAG** | Retrieval-Augmented Generation; LLM + knowledge base for lore queries |
| **1/1** | Unique trait or combination appearing exactly once in collection |

---

## Appendix D: Open Questions (To Be Resolved in Phase 1)

1. **Complete Trait List**: Do we have 100% trait category enumeration?
2. **Reveal Stage Completeness**: Are all 8 stages documented in Google Docs?
3. **Cypherpunk Full List**: How many unique floppy disk names exist?
4. **Simple Shirt Count**: Exact number of "simple [color]" variants?
5. **Plain Earth NFT IDs**: Full list of IDs in this potential narrative arc?
6. **Official Article URLs**: Where are the 8 pre-mint articles hosted?
7. **Parcel Address Mapping**: Do all NFTs have parcel addresses, or only some?
8. **Birthday Distribution**: What's the date range? Any clustering around specific dates?

---

**Document End**

*This PRD will be updated as discoveries are made during Phase 1 research.*
