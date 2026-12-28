# Kimini — Compact Vacuum Blood Sampler
## Visual Context Reference · All Diagrams & Schematics

> **Project ID:** Kimini-SAM-RPT · NovaBioTech Devices · March 2026  
> This file compiles every visual produced across the design session — uploaded reference images, hand-sketches, AI-generated schematics, and all SVG blueprint diagrams.

---

## Table of Contents

1. [Uploaded Reference Images](#1-uploaded-reference-images)
2. [Mechanism Research Map](#2-mechanism-research-map-svg)
3. [Negative Pressure Generation Methods](#3-negative-pressure-generation-methods-svg)
4. [Bellows Cross-Section Blueprint](#4-squeeze-bellows-cross-section-blueprint-svg)
5. [Kimini Exploded View — Blueprint Page 1](#5-kimini-exploded-view--blueprint-page-1-svg)
6. [Kimini Fabrication Blueprint — Page 2](#6-kimini-fabrication-blueprint--page-2-svg)
7. [Button-Pen Mechanism Sketch](#7-button-pen-mechanism-sketch)
8. [CAD View 1 — Exploded Cross-Section](#8-cad-view-1--exploded-cross-section-svg)
9. [CAD View 2 — Check Valve & Flow Path](#9-cad-view-2--check-valve--flow-path-svg)
10. [CAD View 3 — Button-Pen Mechanism Detail](#10-cad-view-3--button-pen-mechanism-detail-svg)
11. [Blood Draw Phase — Interactive Diagram](#11-blood-draw-phase--interactive-diagram-svg)
12. [Quick Reference: Key Dimensions](#12-quick-reference-key-dimensions)
13. [Key Research References](#13-key-research-references)

---

## 1. Uploaded Reference Images

### 1a. Hand Sketch — Squeeze-Bellows Mechanism

*Original design sketch by John Ray. Identifies the core three-component layout: bellows body (black outline), vacutube/blood reservoir (purple), and microneedle array (cyan). Red arrow labels active vacuum suction increasing blood intake.*

![Mechanism sketch](../../sketches/blood_sampler.png)

---

### 1b. Active Vacuum Render

*3D render confirming device geometry: two-tier cylindrical body (rigid PLA top cap + soft TPU bellows middle tier), lateral vacutube port, and microneedle array at base. Caption: "Active vacuum creates suction — increases blood uptake." Upward arrows at base indicate blood draw direction.*

![Active vacuum render](../../sketches/active_vacuum_render.png)

---

### 1c. Gemini-Generated Schema — Page 1 (System Overview)

*AI-generated engineering schema (Page 1). Labels: rigid PLA top cap, TPU bellows (soft), PLA manifold body, TPU flap check valve (soft), SLA microneedle array. Lower panels show Phase 1 (Vacuum Pre-load) and Phase 2 (Automated Sampling) cross-sections. Includes problem framing, key references, and project timeline.*

![Kimini schema page 1](../../sketches/Gemini_Generated_Image_1iue3b1iue3b1iue%281%29.png)

---

### 1d. Gemini-Generated Schema — Page 2 (Fabrication Blueprint)

*AI-generated engineering schema (Page 2). Includes material callouts (TPU 95A/Elastic 50A, PLA/PETG, SLA resin), critical check valve detail (open/closed states, cracking pressure table), skin interface overskirt detail, and fabrication constraints. Project ID: Kimini-SAM-RPT.*

![Kimini schema page 2](../../sketches/Gemini_Generated_Image_1iue3b1iue3b1iue.png)

---

### 1e. Button-Pen Mechanism Sketch

*Hand-drawn mechanism for microneedle actuation. Components: push button (orange, sawtooth bottom edge), forced rotation cam (grey), guard rails (cyan, perpendicular actuation constraint), spring bounce-back after press. NOT a retractable needle design — the entire plunger assembly retracts via spring.*

![Button pen mechanism](../../sketches/button_pen_mechanism.png)

---

## 2. Mechanism Research Map (SVG)

*Maps four research topic clusters: (1) active vacuum → blood uptake, (2) LSOVA actuator design, (3) microneedle + stored vacuum integration, (4) inlet/outlet flow logic. Each node links to a key paper. Click targets reference Blicharz 2018, Tawk 2019, Cunningham 2000, Vante 2016.*

```
Research cluster topology:

  Vacuum source (–20 to –90 kPa)
       ├── LSOVA actuator (bellows contraction / needle guidance)
       │       └── Tawk et al. (2019) — 27 N · 21,500 cycles · 6.49 Hz
       └── Skin suction cup (↓ external P · ↑ capillary flow)
               └── Cunningham et al. (2000) — –50 kPa · r=0.96 · n=215
                       │
               Microneedle + stored vacuum
               Blicharz et al. (2018) — Nature Biomed Eng
               100 µL · single button · FDA-cleared
                       │
          ┌────────────┴────────────┐
    Inlet check valve          Outlet reservoir
    One-way blood ingress      Sealed collection
    Cracking P ~5–8 kPa       Anticoagulant zone
          │                         │
    Vante et al. (2016)       Lastra et al. (2022)
    Lab Chip POC valve        PMC microfluidic ctrl
```

<details>
<summary>▶ Full SVG source</summary>

```svg
<svg width="100%" viewBox="0 0 680 720" xmlns="http://www.w3.org/2000/svg">
  <!-- Vacuum source node -->
  <rect x="200" y="60" width="280" height="52" rx="8" fill="#E1F5EE" stroke="#0F6E56" stroke-width="1.5"/>
  <text x="340" y="84" font-family="Arial" font-size="14" font-weight="500" fill="#04342C" text-anchor="middle">Vacuum source</text>
  <text x="340" y="100" font-family="Arial" font-size="12" fill="#085041" text-anchor="middle">–20 to –90 kPa gauge</text>
  <!-- Split lines -->
  <line x1="340" y1="112" x2="340" y2="140" stroke="#888" stroke-width="1"/>
  <line x1="160" y1="140" x2="520" y2="140" stroke="#888" stroke-width="1"/>
  <!-- LSOVA node -->
  <rect x="40" y="140" width="240" height="64" rx="8" fill="#EEEDFE" stroke="#534AB7" stroke-width="1.5"/>
  <text x="160" y="164" font-family="Arial" font-size="14" font-weight="500" fill="#26215C" text-anchor="middle">LSOVA actuator</text>
  <text x="160" y="180" font-family="Arial" font-size="12" fill="#3C3489" text-anchor="middle">Bellows contraction · needle guidance</text>
  <line x1="160" y1="204" x2="160" y2="228" stroke="#534AB7" stroke-width="1"/>
  <rect x="40" y="228" width="240" height="56" rx="8" fill="#F1EFE8" stroke="#888780" stroke-width="1"/>
  <text x="160" y="250" font-family="Arial" font-size="13" font-weight="500" fill="#2C2C2A" text-anchor="middle">Tawk et al. (2019)</text>
  <text x="160" y="265" font-family="Arial" font-size="11" fill="#444441" text-anchor="middle">IEEE/ASME · 27 N · 21,500 cycles · 6.49 Hz</text>
  <!-- Skin suction node -->
  <rect x="400" y="140" width="240" height="64" rx="8" fill="#FAECE7" stroke="#993C1D" stroke-width="1.5"/>
  <text x="520" y="164" font-family="Arial" font-size="14" font-weight="500" fill="#4A1B0C" text-anchor="middle">Skin suction cup</text>
  <text x="520" y="180" font-family="Arial" font-size="12" fill="#712B13" text-anchor="middle">↓ external P · ↑ capillary flow rate</text>
  <line x1="520" y1="204" x2="520" y2="228" stroke="#993C1D" stroke-width="1"/>
  <rect x="400" y="228" width="240" height="56" rx="8" fill="#F1EFE8" stroke="#888780" stroke-width="1"/>
  <text x="520" y="250" font-family="Arial" font-size="13" font-weight="500" fill="#2C2C2A" text-anchor="middle">Cunningham et al. (2000)</text>
  <text x="520" y="265" font-family="Arial" font-size="11" fill="#444441" text-anchor="middle">Diabetes Technol Ther · –50 kPa · r=0.96</text>
  <!-- Converge to integration layer -->
  <line x1="160" y1="284" x2="280" y2="340" stroke="#888" stroke-width="1"/>
  <line x1="520" y1="284" x2="400" y2="340" stroke="#888" stroke-width="1"/>
  <rect x="180" y="340" width="320" height="64" rx="8" fill="#E6F1FB" stroke="#185FA5" stroke-width="2"/>
  <text x="340" y="364" font-family="Arial" font-size="14" font-weight="500" fill="#042C53" text-anchor="middle">Microneedle + stored vacuum</text>
  <text x="340" y="380" font-family="Arial" font-size="12" fill="#0C447C" text-anchor="middle">Blicharz et al. (2018) · Nature Biomed Eng · FDA-cleared</text>
  <!-- Split to valve/reservoir -->
  <line x1="340" y1="404" x2="340" y2="430" stroke="#888" stroke-width="1"/>
  <line x1="160" y1="430" x2="520" y2="430" stroke="#888" stroke-width="1"/>
  <!-- Inlet valve node -->
  <rect x="40" y="430" width="240" height="64" rx="8" fill="#FAEEDA" stroke="#BA7517" stroke-width="1.5"/>
  <text x="160" y="454" font-family="Arial" font-size="14" font-weight="500" fill="#412402" text-anchor="middle">Inlet check valve</text>
  <text x="160" y="470" font-family="Arial" font-size="12" fill="#633806" text-anchor="middle">One-way · cracking P 5–8 kPa</text>
  <!-- Outlet reservoir node -->
  <rect x="400" y="430" width="240" height="64" rx="8" fill="#EAF3DE" stroke="#3B6D11" stroke-width="1.5"/>
  <text x="520" y="454" font-family="Arial" font-size="14" font-weight="500" fill="#173404" text-anchor="middle">Outlet reservoir</text>
  <text x="520" y="470" font-family="Arial" font-size="12" fill="#27500A" text-anchor="middle">Sealed · anticoagulant zone</text>
  <!-- Supporting papers -->
  <line x1="160" y1="494" x2="160" y2="516" stroke="#BA7517" stroke-width="1"/>
  <rect x="40" y="516" width="240" height="56" rx="8" fill="#F1EFE8" stroke="#888780" stroke-width="1"/>
  <text x="160" y="538" font-family="Arial" font-size="13" font-weight="500" fill="#2C2C2A" text-anchor="middle">Vante et al. (2016)</text>
  <text x="160" y="553" font-family="Arial" font-size="11" fill="#444441" text-anchor="middle">Lab Chip · POC check valve design</text>
  <line x1="520" y1="494" x2="520" y2="516" stroke="#3B6D11" stroke-width="1"/>
  <rect x="400" y="516" width="240" height="56" rx="8" fill="#F1EFE8" stroke="#888780" stroke-width="1"/>
  <text x="520" y="538" font-family="Arial" font-size="13" font-weight="500" fill="#2C2C2A" text-anchor="middle">Lastra et al. (2022)</text>
  <text x="520" y="553" font-family="Arial" font-size="11" fill="#444441" text-anchor="middle">PMC · microfluidic control · –1 psig</text>
  <!-- Legend -->
  <rect x="40" y="600" width="12" height="12" rx="2" fill="#0F6E56"/>
  <text x="58" y="610" font-family="Arial" font-size="11" fill="#444">Actuation (LSOVA)</text>
  <rect x="160" y="600" width="12" height="12" rx="2" fill="#993C1D"/>
  <text x="178" y="610" font-family="Arial" font-size="11" fill="#444">Blood uptake</text>
  <rect x="270" y="600" width="12" height="12" rx="2" fill="#185FA5"/>
  <text x="288" y="610" font-family="Arial" font-size="11" fill="#444">Integration layer</text>
  <rect x="410" y="600" width="12" height="12" rx="2" fill="#BA7517"/>
  <text x="428" y="610" font-family="Arial" font-size="11" fill="#444">Inlet/outlet logic</text>
  <rect x="540" y="600" width="12" height="12" rx="2" fill="#888780"/>
  <text x="558" y="610" font-family="Arial" font-size="11" fill="#444">Key papers</text>
</svg>
```
</details>

---

## 3. Negative Pressure Generation Methods (SVG)

*Five mechanisms for generating negative pressure using 3D printed parts, with cross-section illustrations and comparison table.*

```svg
<!-- Quick comparison summary — full SVG in CAD report -->
<!--
Mechanism       Max vacuum    Moving parts    Print material
1. Piston       –80 kPa       1 (piston)      PLA + TPU lip
2. Bellows      –96 kPa       0 (squeeze)     TPU 95A / Elastic 50A
3. Venturi      –60 kPa       0 (no moving)   PETG / ABS
4. Diaphragm    –30 kPa       2 (cam + mem)   PLA + flat TPU sheet
5. Reservoir    –90 kPa       0 (one-shot)    SLA resin / PETG + coat
-->
```

| # | Mechanism | Max Vacuum | Moving Parts | Material | Best For |
|---|---|---|---|---|---|
| 1 | Piston-cylinder | –80 kPa | 1 (piston) | PLA + TPU lip seal | Syringe-style, one-shot |
| 2 | **Bellows (LSOVA)** ← *Kimini* | **–96 kPa** | **0** | **TPU 95A** | **Needle drive + simultaneous draw** |
| 3 | Venturi | –60 kPa | 0 | PETG/ABS | Lab bench test rig |
| 4 | Diaphragm pump | –30 kPa | 2 (cam + membrane) | PLA + flat TPU | Continuous vacuum |
| 5 | Pre-evacuated reservoir | –90 kPa | 0 (one-shot) | SLA / PETG + coat | Single-use disposable (TAP device logic) |

**Kimini uses Mechanism 2 + 5 combined:** bellows for actuation, pre-evacuated vacutube for secondary sealed storage.

---

## 4. Squeeze-Bellows Cross-Section Blueprint (SVG)

*Original blueprint diagram mapping the hand-sketch to engineering geometry. Shows three-stage action, check valve position, needle array base, and vacutube lateral port.*

```svg
<svg width="100%" viewBox="0 0 680 780" xmlns="http://www.w3.org/2000/svg">
<defs>
  <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M2 1L8 5L2 9" fill="none" stroke="context-stroke" stroke-width="1.5"/>
  </marker>
</defs>
<!-- Rigid top cap -->
<rect x="180" y="44" width="200" height="30" rx="6" fill="#e8edf2" stroke="#1B3A6B" stroke-width="1.5"/>
<text x="280" y="63" font-family="Arial" font-size="13" font-weight="500" fill="#1B3A6B" text-anchor="middle">rigid PLA top cap</text>
<!-- Bellows left folds -->
<polyline points="180,74 164,74 156,90 164,106 156,122 164,138 156,154 164,170 156,186 164,202 156,218 180,218"
  fill="none" stroke="#0D7377" stroke-width="2" stroke-linejoin="round"/>
<!-- Bellows right folds -->
<polyline points="380,74 396,74 404,90 396,106 404,122 396,138 404,154 396,170 404,186 396,202 404,218 380,218"
  fill="none" stroke="#0D7377" stroke-width="2" stroke-linejoin="round"/>
<!-- Bellows interior -->
<rect x="180" y="74" width="200" height="144" fill="#E1F5EE" opacity="0.4"/>
<text x="280" y="142" font-family="Arial" font-size="14" font-weight="500" fill="#0D7377" text-anchor="middle">TPU 95A bellows</text>
<text x="280" y="158" font-family="Arial" font-size="12" fill="#0D7377" text-anchor="middle">vacuum chamber · 6 folds · α=45°</text>
<!-- Squeeze arrows -->
<line x1="120" y1="148" x2="152" y2="148" stroke="#BA7517" stroke-width="2.5" marker-end="url(#arrow)"/>
<line x1="440" y1="148" x2="408" y2="148" stroke="#BA7517" stroke-width="2.5" marker-end="url(#arrow)"/>
<text x="90" y="145" font-family="Arial" font-size="11" fill="#BA7517">user squeeze</text>
<!-- Manifold -->
<rect x="180" y="218" width="200" height="44" rx="0" fill="#e8edf2" stroke="#1B3A6B" stroke-width="2"/>
<text x="280" y="244" font-family="Arial" font-size="13" font-weight="500" fill="#1B3A6B" text-anchor="middle">PLA manifold body</text>
<!-- Check valve -->
<rect x="246" y="262" width="68" height="22" rx="4" fill="#FAC775" stroke="#BA7517" stroke-width="1.5"/>
<text x="280" y="277" font-family="Arial" font-size="11" fill="#412402" text-anchor="middle">TPU flap check valve · 5–8 kPa</text>
<!-- Microneedle array -->
<rect x="230" y="298" width="100" height="24" rx="4" fill="#B5D4F4" stroke="#185FA5" stroke-width="1.5"/>
<text x="280" y="314" font-family="Arial" font-size="11" fill="#042C53" text-anchor="middle">microneedle array · 25× · pitch 3mm</text>
<!-- Needles -->
<line x1="252" y1="322" x2="252" y2="344" stroke="#185FA5" stroke-width="1.5"/>
<line x1="264" y1="322" x2="264" y2="348" stroke="#185FA5" stroke-width="1.5"/>
<line x1="276" y1="322" x2="276" y2="350" stroke="#185FA5" stroke-width="1.5"/>
<line x1="288" y1="322" x2="288" y2="348" stroke="#185FA5" stroke-width="1.5"/>
<line x1="300" y1="322" x2="300" y2="344" stroke="#185FA5" stroke-width="1.5"/>
<polygon points="276,350 273,358 279,358" fill="#185FA5"/>
<!-- Skin surface -->
<rect x="140" y="370" width="280" height="18" rx="3" fill="#EAF3DE" stroke="#639922" stroke-width="1"/>
<text x="280" y="383" font-family="Arial" font-size="11" fill="#27500A" text-anchor="middle">skin surface — capillary layer</text>
<!-- Blood rising -->
<line x1="252" y1="368" x2="252" y2="354" stroke="#A32D2D" stroke-width="1.5" marker-end="url(#arrow)"/>
<line x1="276" y1="368" x2="276" y2="352" stroke="#A32D2D" stroke-width="2" marker-end="url(#arrow)"/>
<line x1="288" y1="368" x2="288" y2="354" stroke="#A32D2D" stroke-width="1.5" marker-end="url(#arrow)"/>
<!-- Vacutube -->
<rect x="380" y="226" width="60" height="14" rx="3" fill="#e8edf2" stroke="#1B3A6B" stroke-width="1"/>
<rect x="440" y="210" width="150" height="46" rx="10" fill="#EEEDFE" stroke="#534AB7" stroke-width="2"/>
<text x="515" y="233" font-family="Arial" font-size="13" font-weight="500" fill="#3C3489" text-anchor="middle">vacutube</text>
<text x="515" y="248" font-family="Arial" font-size="11" fill="#534AB7" text-anchor="middle">pre-evacuated –85 kPa</text>
<!-- Stage boxes -->
<rect x="40" y="444" width="180" height="56" rx="8" fill="#FAEEDA" stroke="#BA7517" stroke-width="1"/>
<text x="130" y="464" font-family="Arial" font-size="13" font-weight="500" fill="#412402" text-anchor="middle">Stage 1 — squeeze</text>
<text x="130" y="480" font-family="Arial" font-size="11" fill="#633806" text-anchor="middle">Compress bellows body</text>
<text x="130" y="494" font-family="Arial" font-size="11" fill="#633806" text-anchor="middle">builds –80 to –96 kPa</text>
<rect x="250" y="444" width="180" height="56" rx="8" fill="#FAECE7" stroke="#993C1D" stroke-width="1"/>
<text x="340" y="464" font-family="Arial" font-size="13" font-weight="500" fill="#4A1B0C" text-anchor="middle">Stage 2 — apply to skin</text>
<text x="340" y="480" font-family="Arial" font-size="11" fill="#712B13" text-anchor="middle">Release → bellows expands</text>
<text x="340" y="494" font-family="Arial" font-size="11" fill="#712B13" text-anchor="middle">suction at needle tips</text>
<rect x="460" y="444" width="180" height="56" rx="8" fill="#FCEBEB" stroke="#A32D2D" stroke-width="1"/>
<text x="550" y="464" font-family="Arial" font-size="13" font-weight="500" fill="#501313" text-anchor="middle">Stage 3 — blood drawn</text>
<text x="550" y="480" font-family="Arial" font-size="11" fill="#A32D2D" text-anchor="middle">Blood up needles →</text>
<text x="550" y="494" font-family="Arial" font-size="11" fill="#A32D2D" text-anchor="middle">check valve → vacutube</text>
</svg>
```

---

## 5. Kimini Exploded View — Blueprint Page 1 (SVG)

*Full-device CAD View 1: exploded cross-section with all 8 sub-assemblies labelled, material callouts, overall dimensions (Ø48mm × H75mm), and three-phase operating sequence legend.*

> **Sub-assembly stacking order (top → bottom):**
> 1. PLA+ button cap · Ø22 × H12mm
> 2. Actuation spring · Ø12 × L28 free · k=2.0 N/mm
> 3. Plunger shaft · Ø8 × L42mm (with sawtooth cam)
> 4. TPU 95A bellows · OD Ø42 · ID Ø30 · 6 folds · α=45°
> 5. Retraction spring · Ø8 × L10 · k=0.8 N/mm
> 6. PLA manifold · Ø48 × H16mm
> 7. TPU 85A check valve disc · Ø26 × t0.4mm
> 8. SLA microneedle array · Ø22 · 5×5 · pitch 3mm · H 1.8mm
>
> + TPU overskirt lip · Shore 60–70A · OD Ø36 · t=1.5mm  
> + Pre-evacuated vacutube · Ø12 × L52mm · –85 kPa

*(Full annotated SVG embedded in the CAD report DOCX · Section 3)*

---

## 6. Kimini Fabrication Blueprint — Page 2 (SVG)

*CAD View 2: Check valve open/closed cross-sections, complete blood flow path (skin → needles → manifold → check valve → vacutube), cracking pressure reference values, and equal-path manifold rule.*

**Cracking pressure reference table (from schema Page 2):**

| t_flap (mm) | P_crack (kPa) | Status |
|---|---|---|
| 0.35 | ~3 kPa | Too soft — backflow risk |
| **0.40** | **5–8 kPa** | **TARGET** |
| 0.50 | 10–12 kPa | Too stiff — resists blood |

**Valve state logic:**
- **CLOSED:** High internal pressure (Phase 1 squeeze) holds flap flat against 5× Ø0.8mm ports
- **OPEN:** Sub-atmospheric bellows expansion (Phase 3) + capillary blood pressure lifts flap · ΔP > 5–8 kPa
- **CLOSED again:** When device lifts off skin · atmospheric backpressure reseals valve · sample stays in vacutube

**Equal-path manifold rule:** All 25 needle channels must reach manifold plenum at equal path length L = 10.5mm ±0.3mm. Prevents asymmetric suction across array.

---

## 7. Button-Pen Mechanism Sketch

*(Image shown in Section 1e above)*

**Mechanism breakdown from sketch annotations:**

| Component | Colour in sketch | Function |
|---|---|---|
| Push button cap | Orange | User interface · sawtooth bottom rim · 12 teeth |
| Sawtooth teeth | Orange wavy edge | 45° ramp face (press) / 90° lock face (hold) |
| Forced rotation cam | Grey | Stationary · induces 15° rotation per press |
| Guard rails | Cyan | Constrain axial-only motion · prevent off-axis penetration |
| Actuation spring | Implied (grey) | k=2.0 N/mm · F=36N @ 18mm · v_tip ≈ 11.4 m/s |
| Retraction spring | Implied (grey) | k=0.8 N/mm · bounce-back ~15ms after penetration |

**Key constraint:** This is NOT a retractable microneedle design. The needles are fixed on the plunger. The entire plunger assembly retracts via the retraction spring after the latch releases.

---

## 8. CAD View 1 — Exploded Cross-Section (SVG)

*Fusion 360-style blueprint: all eight components with dimension callouts, material legend, overall Ø48×H75mm envelope, and phase legend.*

```svg
<svg width="100%" viewBox="0 0 680 860" xmlns="http://www.w3.org/2000/svg">
<defs>
  <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
    <path d="M2 1L8 5L2 9" fill="none" stroke="context-stroke" stroke-width="1.5"/>
  </marker>
  <marker id="dim" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
    <path d="M1 1L9 5L1 9" fill="none" stroke="context-stroke" stroke-width="1.2"/>
  </marker>
</defs>
<!-- Title -->
<rect x="0" y="0" width="680" height="32" fill="#1B3A6B"/>
<text x="340" y="21" font-family="Arial" font-size="13" font-weight="500" fill="#fff" text-anchor="middle">KIMINI — Exploded cross-section · Fusion 360 blueprint style · Kimini-SAM-RPT</text>
<!-- Button cap -->
<rect x="240" y="52" width="200" height="28" rx="4" fill="#B5D4F4" stroke="#185FA5" stroke-width="1"/>
<text x="340" y="70" font-family="Arial" font-size="12" font-weight="500" fill="#042C53" text-anchor="middle">PLA+ button cap · Ø22 × H12</text>
<!-- Sawtooth teeth -->
<polyline points="250,80 255,90 260,80 265,90 270,80 275,90 280,80 285,90 290,80 295,90 300,80 305,90 310,80 315,90 320,80 325,90 330,80" fill="none" stroke="#185FA5" stroke-width="1.2"/>
<!-- Actuation spring -->
<rect x="295" y="98" width="90" height="12" rx="2" fill="none" stroke="#BA7517" stroke-width="1"/>
<text x="200" y="108" font-family="Arial" font-size="10" fill="#633806" text-anchor="end">Actuation spring Ø12×L28 k=2.0N/mm</text>
<!-- Plunger -->
<rect x="323" y="110" width="34" height="46" rx="2" fill="#e8edf2" stroke="#1B3A6B" stroke-width="1.2"/>
<text x="200" y="140" font-family="Arial" font-size="10" fill="#1B3A6B" text-anchor="end">Plunger Ø8×L42</text>
<!-- Guard rails -->
<rect x="228" y="110" width="8" height="46" rx="1" fill="none" stroke="#0D7377" stroke-width="1" stroke-dasharray="3 2"/>
<rect x="444" y="110" width="8" height="46" rx="1" fill="none" stroke="#0D7377" stroke-width="1" stroke-dasharray="3 2"/>
<!-- Bellows left folds -->
<polyline points="230,168 215,168 207,182 215,196 207,210 215,224 207,238 215,252 207,266 215,280 230,280" fill="none" stroke="#0D7377" stroke-width="2" stroke-linejoin="round"/>
<!-- Bellows right folds -->
<polyline points="450,168 465,168 473,182 465,196 473,210 465,224 473,238 465,252 473,266 465,280 450,280" fill="none" stroke="#0D7377" stroke-width="2" stroke-linejoin="round"/>
<rect x="230" y="168" width="220" height="112" fill="#E1F5EE" opacity="0.35"/>
<text x="340" y="212" font-family="Arial" font-size="14" font-weight="500" fill="#085041" text-anchor="middle">TPU 95A bellows</text>
<text x="340" y="228" font-family="Arial" font-size="11" fill="#0D7377" text-anchor="middle">OD Ø42 · ID Ø30 · 6 folds · p=5.5mm · α=45° · t=1.3mm</text>
<!-- Top/bottom flanges -->
<rect x="228" y="158" width="224" height="12" rx="3" fill="#e8edf2" stroke="#0D7377" stroke-width="1.2"/>
<rect x="228" y="278" width="224" height="12" rx="3" fill="#e8edf2" stroke="#0D7377" stroke-width="1.2"/>
<!-- Retraction spring -->
<rect x="323" y="290" width="34" height="14" rx="2" fill="none" stroke="#BA7517" stroke-width="1"/>
<text x="200" y="300" font-family="Arial" font-size="10" fill="#633806" text-anchor="end">Retraction spring Ø8×L10 k=0.8N/mm</text>
<!-- Manifold -->
<rect x="222" y="312" width="236" height="44" rx="4" fill="#e8edf2" stroke="#1B3A6B" stroke-width="2"/>
<text x="340" y="332" font-family="Arial" font-size="13" font-weight="500" fill="#1B3A6B" text-anchor="middle">PLA manifold · Ø48×H16</text>
<text x="340" y="347" font-family="Arial" font-size="11" fill="#2E5FA3" text-anchor="middle">equal-path channels 10.5mm · plenum Ø8</text>
<!-- Vacutube -->
<rect x="490" y="308" width="150" height="36" rx="8" fill="#EEEDFE" stroke="#534AB7" stroke-width="1.5"/>
<text x="565" y="325" font-family="Arial" font-size="12" font-weight="500" fill="#3C3489" text-anchor="middle">vacutube Ø12×L52</text>
<text x="565" y="340" font-family="Arial" font-size="10" fill="#534AB7" text-anchor="middle">pre-evac –85 kPa · 3.3mL</text>
<line x1="460" y1="326" x2="488" y2="326" stroke="#A32D2D" stroke-width="1.5" marker-end="url(#arr)"/>
<!-- Check valve -->
<ellipse cx="340" cy="382" rx="70" ry="8" fill="#FAC775" stroke="#BA7517" stroke-width="1.5"/>
<text x="340" y="385" font-family="Arial" font-size="12" font-weight="500" fill="#412402" text-anchor="middle">TPU 85A check valve · Ø26×t0.4mm · 5–8 kPa</text>
<!-- Needle array -->
<ellipse cx="340" cy="424" rx="60" ry="10" fill="#B5D4F4" stroke="#185FA5" stroke-width="1.5"/>
<text x="340" y="427" font-family="Arial" font-size="11" fill="#042C53" text-anchor="middle">SLA microneedle array · Ø22 · 5×5 · pitch 3mm</text>
<!-- Needle tips -->
<line x1="308" y1="432" x2="305" y2="453" stroke="#185FA5" stroke-width="1.5"/>
<line x1="320" y1="432" x2="317" y2="456" stroke="#185FA5" stroke-width="1.5"/>
<line x1="332" y1="432" x2="329" y2="458" stroke="#185FA5" stroke-width="1.5"/>
<line x1="344" y1="432" x2="341" y2="458" stroke="#185FA5" stroke-width="1.5"/>
<line x1="356" y1="432" x2="353" y2="456" stroke="#185FA5" stroke-width="1.5"/>
<line x1="368" y1="432" x2="365" y2="453" stroke="#185FA5" stroke-width="1.5"/>
<polygon points="329,458 326,466 332,466" fill="#185FA5"/>
<!-- Skin -->
<rect x="140" y="472" width="280" height="14" rx="3" fill="#EAF3DE" stroke="#639922" stroke-width="1"/>
<text x="280" y="483" font-family="Arial" font-size="11" fill="#27500A" text-anchor="middle">skin surface — capillary layer</text>
<!-- Blood arrows -->
<line x1="317" y1="470" x2="317" y2="460" stroke="#A32D2D" stroke-width="1.5" marker-end="url(#arr)"/>
<line x1="332" y1="470" x2="332" y2="458" stroke="#A32D2D" stroke-width="2" marker-end="url(#arr)"/>
<line x1="347" y1="470" x2="347" y2="460" stroke="#A32D2D" stroke-width="1.5" marker-end="url(#arr)"/>
<!-- Dimension brackets -->
<line x1="176" y1="52" x2="176" y2="486" stroke="#1B3A6B" stroke-width="0.8" marker-start="url(#dim)" marker-end="url(#dim)"/>
<text x="168" y="270" font-family="Arial" font-size="11" font-weight="500" fill="#1B3A6B" text-anchor="end">H_tot 75mm</text>
<line x1="222" y1="502" x2="458" y2="502" stroke="#1B3A6B" stroke-width="0.8" marker-start="url(#dim)" marker-end="url(#dim)"/>
<text x="340" y="516" font-family="Arial" font-size="11" font-weight="500" fill="#1B3A6B" text-anchor="middle">Ø 48mm</text>
<!-- Material legend -->
<rect x="40" y="540" width="12" height="12" rx="2" fill="#185FA5"/>
<text x="58" y="550" font-family="Arial" font-size="11" fill="#444">PLA / PLA+ (rigid)</text>
<rect x="40" y="558" width="12" height="12" rx="2" fill="#1D9E75"/>
<text x="58" y="568" font-family="Arial" font-size="11" fill="#444">TPU 95A (bellows)</text>
<rect x="40" y="576" width="12" height="12" rx="2" fill="#BA7517"/>
<text x="58" y="586" font-family="Arial" font-size="11" fill="#444">TPU 85A (valve, overskirt)</text>
<rect x="280" y="540" width="12" height="12" rx="2" fill="#A32D2D"/>
<text x="298" y="550" font-family="Arial" font-size="11" fill="#444">Blood flow path</text>
<rect x="280" y="558" width="12" height="12" rx="2" fill="#534AB7"/>
<text x="298" y="568" font-family="Arial" font-size="11" fill="#444">SLA rigid resin (needles, vacutube)</text>
<rect x="280" y="576" width="12" height="12" rx="2" fill="#639922"/>
<text x="298" y="586" font-family="Arial" font-size="11" fill="#444">Skin / tissue interface</text>
</svg>
```

---

## 9. CAD View 2 — Check Valve & Flow Path (SVG)

*Check valve CLOSED (Phase 1) vs. OPEN (Phase 3) cross-sections. Full one-way blood flow chain. Cracking pressure tuning table.*

```svg
<svg width="100%" viewBox="0 0 680 540" xmlns="http://www.w3.org/2000/svg">
<defs>
  <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
    <path d="M2 1L8 5L2 9" fill="none" stroke="context-stroke" stroke-width="1.5"/>
  </marker>
</defs>
<rect x="0" y="0" width="680" height="26" fill="#0D7377"/>
<text x="340" y="17" font-family="Arial" font-size="12" font-weight="500" fill="#fff" text-anchor="middle">KIMINI — Check valve and flow logic cross-section · View 2 of 3</text>
<!-- CLOSED state (left panel) -->
<text x="160" y="50" font-family="Arial" font-size="13" font-weight="500" fill="#1B3A6B" text-anchor="middle">Phase 1 — valve CLOSED</text>
<rect x="60" y="76" width="200" height="60" rx="4" fill="#e8edf2" stroke="#1B3A6B" stroke-width="1.5"/>
<circle cx="148" cy="106" r="4" fill="none" stroke="#1B3A6B" stroke-width="1"/>
<circle cx="130" cy="106" r="4" fill="none" stroke="#1B3A6B" stroke-width="1"/>
<circle cx="166" cy="106" r="4" fill="none" stroke="#1B3A6B" stroke-width="1"/>
<circle cx="140" cy="120" r="4" fill="none" stroke="#1B3A6B" stroke-width="1"/>
<circle cx="156" cy="120" r="4" fill="none" stroke="#1B3A6B" stroke-width="1"/>
<text x="160" y="96" font-family="Arial" font-size="10" fill="#1B3A6B" text-anchor="middle">5× Ø0.8mm ports</text>
<rect x="80" y="136" width="160" height="8" rx="2" fill="#FAC775" stroke="#BA7517" stroke-width="1.5"/>
<text x="160" y="158" font-family="Arial" font-size="11" font-weight="500" fill="#BA7517" text-anchor="middle">flap CLOSED — pressed by P_internal</text>
<line x1="130" y1="76" x2="130" y2="58" stroke="#BA7517" stroke-width="1.5" marker-start="url(#arr)"/>
<line x1="160" y1="76" x2="160" y2="58" stroke="#BA7517" stroke-width="1.5" marker-start="url(#arr)"/>
<line x1="190" y1="76" x2="190" y2="58" stroke="#BA7517" stroke-width="1.5" marker-start="url(#arr)"/>
<text x="160" y="46" font-family="Arial" font-size="10" fill="#BA7517" text-anchor="middle">High P (air compressed)</text>
<!-- OPEN state (right panel) -->
<text x="500" y="50" font-family="Arial" font-size="13" font-weight="500" fill="#1B3A6B" text-anchor="middle">Phase 3 — valve OPEN</text>
<rect x="400" y="76" width="200" height="60" rx="4" fill="#e8edf2" stroke="#1B3A6B" stroke-width="1.5"/>
<circle cx="488" cy="106" r="4" fill="none" stroke="#1B3A6B" stroke-width="1"/>
<circle cx="470" cy="106" r="4" fill="none" stroke="#1B3A6B" stroke-width="1"/>
<circle cx="506" cy="106" r="4" fill="none" stroke="#1B3A6B" stroke-width="1"/>
<circle cx="480" cy="120" r="4" fill="none" stroke="#1B3A6B" stroke-width="1"/>
<circle cx="496" cy="120" r="4" fill="none" stroke="#1B3A6B" stroke-width="1"/>
<path d="M420 136 Q500 122 580 136" fill="none" stroke="#BA7517" stroke-width="2"/>
<text x="500" y="154" font-family="Arial" font-size="11" font-weight="500" fill="#BA7517" text-anchor="middle">flap OPEN — lifted · ΔP &gt; 5–8 kPa</text>
<line x1="470" y1="76" x2="470" y2="56" stroke="#185FA5" stroke-width="1.5" marker-end="url(#arr)"/>
<line x1="500" y1="76" x2="500" y2="56" stroke="#185FA5" stroke-width="1.5" marker-end="url(#arr)"/>
<line x1="530" y1="76" x2="530" y2="56" stroke="#185FA5" stroke-width="1.5" marker-end="url(#arr)"/>
<text x="500" y="50" font-family="Arial" font-size="10" fill="#185FA5" text-anchor="middle">Sub-atm (bellows expands)</text>
<line x1="470" y1="210" x2="470" y2="138" stroke="#A32D2D" stroke-width="2" marker-end="url(#arr)"/>
<line x1="488" y1="214" x2="488" y2="136" stroke="#A32D2D" stroke-width="2.5" marker-end="url(#arr)"/>
<line x1="506" y1="210" x2="506" y2="138" stroke="#A32D2D" stroke-width="2" marker-end="url(#arr)"/>
<!-- Flow chain (bottom) -->
<text x="340" y="272" font-family="Arial" font-size="13" font-weight="500" fill="#1B3A6B" text-anchor="middle">Complete blood flow path — Phase 3</text>
<rect x="50" y="290" width="140" height="14" rx="3" fill="#EAF3DE" stroke="#639922" stroke-width="1"/>
<text x="120" y="301" font-family="Arial" font-size="10" fill="#27500A" text-anchor="middle">skin capillaries</text>
<line x1="190" y1="297" x2="224" y2="297" stroke="#A32D2D" stroke-width="1.5" marker-end="url(#arr)"/>
<rect x="226" y="286" width="80" height="24" rx="3" fill="#B5D4F4" stroke="#185FA5" stroke-width="1.5"/>
<text x="266" y="302" font-family="Arial" font-size="10" fill="#042C53" text-anchor="middle">microneedles</text>
<line x1="306" y1="297" x2="334" y2="297" stroke="#A32D2D" stroke-width="1.5" marker-end="url(#arr)"/>
<rect x="336" y="282" width="80" height="30" rx="3" fill="#e8edf2" stroke="#1B3A6B" stroke-width="1.5"/>
<text x="376" y="301" font-family="Arial" font-size="10" fill="#1B3A6B" text-anchor="middle">manifold</text>
<line x1="376" y1="312" x2="376" y2="338" stroke="#A32D2D" stroke-width="1.5" marker-end="url(#arr)"/>
<rect x="336" y="340" width="80" height="22" rx="3" fill="#FAC775" stroke="#BA7517" stroke-width="1.5"/>
<text x="376" y="355" font-family="Arial" font-size="10" fill="#412402" text-anchor="middle">flap valve ↑ 5–8kPa</text>
<line x1="416" y1="351" x2="456" y2="351" stroke="#A32D2D" stroke-width="1.5" marker-end="url(#arr)"/>
<rect x="458" y="335" width="150" height="36" rx="8" fill="#EEEDFE" stroke="#534AB7" stroke-width="1.5"/>
<text x="533" y="352" font-family="Arial" font-size="12" font-weight="500" fill="#3C3489" text-anchor="middle">vacutube</text>
<text x="533" y="365" font-family="Arial" font-size="10" fill="#534AB7" text-anchor="middle">pre-evac –85kPa · 3.3mL</text>
<rect x="462" y="352" width="55" height="15" rx="4" fill="#E24B4A" opacity="0.5"/>
<!-- Cracking P table -->
<rect x="40" y="420" width="250" height="90" rx="6" fill="#FAEEDA" stroke="#BA7517" stroke-width="1"/>
<text x="165" y="438" font-family="Arial" font-size="11" font-weight="500" fill="#412402" text-anchor="middle">Cracking P tuning</text>
<text x="56" y="454" font-family="Arial" font-size="10" fill="#633806">t=0.35mm → ~3 kPa  (too soft — backflow risk)</text>
<text x="56" y="468" font-family="Arial" font-size="11" font-weight="500" fill="#412402">t=0.40mm → 5–8 kPa  ← TARGET</text>
<text x="56" y="482" font-family="Arial" font-size="10" fill="#633806">t=0.50mm → 10–12 kPa  (too stiff — resists blood)</text>
<text x="56" y="496" font-family="Arial" font-size="10" fill="#633806">Ref: Vante et al. 2016 · TPU 85A · Ø26mm</text>
<!-- Backflow note -->
<rect x="400" y="420" width="240" height="90" rx="6" fill="#E6F1FB" stroke="#185FA5" stroke-width="1"/>
<text x="520" y="438" font-family="Arial" font-size="11" font-weight="500" fill="#042C53" text-anchor="middle">Backflow prevention</text>
<text x="416" y="454" font-family="Arial" font-size="10" fill="#185FA5">When device lifts off skin:</text>
<text x="416" y="468" font-family="Arial" font-size="10" fill="#185FA5">atm P &gt; flap stiffness → valve CLOSES</text>
<text x="416" y="482" font-family="Arial" font-size="10" fill="#185FA5">Blood stays sealed in vacutube</text>
<text x="416" y="496" font-family="Arial" font-size="10" fill="#185FA5">No re-entry of air into sample path</text>
</svg>
```

---

## 10. CAD View 3 — Button-Pen Mechanism Detail (SVG)

*Sawtooth tooth geometry, actuation/retraction spring stack, guard rail detail, three-state latch sequence, and needle tip velocity estimate.*

**Needle tip velocity calculation:**

| Parameter | Value |
|---|---|
| Spring rate k | 2.0 N/mm |
| Compression x | 18 mm |
| Energy stored E = ½kx² | 324 mJ |
| Plunger mass m | ~4 g |
| Tip velocity v = √(2×0.8E/m) | **≈ 11.4 m/s** |
| Penetration depth | 1.8 mm |
| Tissue contact time | **≈ 0.16 ms** |
| Retraction velocity | ≈ 3.2 m/s |
| Total tissue contact | **≈ 0.72 ms** |

*Ref: Blicharz et al. 2018 — high-velocity insertion mechanism validated in FDA-cleared TAP device. Cunningham et al. 2000 — 95% of 215 participants rated less painful than fingerstick.*

```
Latch state sequence:

State A (rest) → press button → State B (latched) → skin contact releases → State C (fire + retract)

A: Button up · teeth disengaged · springs at free length
B: Button down · cam rotated 15° · 90° lock face engaged · spring compressed 18mm
C: Latch releases · actuation spring fires 36N · needles penetrate 1.8mm · retraction spring bounces back ~15ms
```

---

## 11. Blood Draw Phase — Interactive Diagram (SVG)

*Phase-by-phase animated walkthrough of the blood draw sequence. Four states: pre-load squeeze, needle fire, blood draw (with animated blood-flow paths), and valve logic detail with one-way flow chain.*

**Phase 3 — Blood Draw (key state):**

```svg
<svg width="100%" viewBox="0 0 680 480" xmlns="http://www.w3.org/2000/svg">
<defs>
  <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
    <path d="M2 1L8 5L2 9" fill="none" stroke="context-stroke" stroke-width="1.5"/>
  </marker>
</defs>
<!-- Housing -->
<rect x="180" y="30" width="240" height="20" rx="5" fill="#D3D1C7" stroke="#5F5E5A" stroke-width="1"/>
<text x="300" y="44" font-family="Arial" font-size="11" font-weight="500" fill="#2C2C2A" text-anchor="middle">PLA rigid top cap</text>
<rect x="172" y="50" width="12" height="290" rx="3" fill="#D3D1C7" stroke="#5F5E5A" stroke-width="0.8"/>
<rect x="416" y="50" width="12" height="290" rx="3" fill="#D3D1C7" stroke="#5F5E5A" stroke-width="0.8"/>
<!-- Bellows EXPANDING (Phase 3) -->
<polyline points="184,54 170,54 162,72 170,90 162,108 170,126 162,144 170,162 184,162" fill="none" stroke="#3B6D11" stroke-width="2" stroke-linejoin="round"/>
<polyline points="416,54 430,54 438,72 430,90 438,108 430,126 438,144 430,162 416,162" fill="none" stroke="#3B6D11" stroke-width="2" stroke-linejoin="round"/>
<rect x="184" y="54" width="232" height="108" fill="#EAF3DE" opacity="0.3"/>
<text x="300" y="90" font-family="Arial" font-size="12" font-weight="500" fill="#173404" text-anchor="middle">Bellows EXPANDING</text>
<text x="300" y="106" font-family="Arial" font-size="11" fill="#173404" text-anchor="middle">Internal P: SUB-ATM (−50 to −96 kPa)</text>
<!-- Expand arrows -->
<line x1="182" y1="108" x2="148" y2="108" stroke="#0D7377" stroke-width="2" marker-end="url(#arr)"/>
<line x1="418" y1="108" x2="452" y2="108" stroke="#0D7377" stroke-width="2" marker-end="url(#arr)"/>
<!-- Check valve OPEN -->
<path d="M230 178 Q300 160 370 178" fill="none" stroke="#BA7517" stroke-width="2.5"/>
<text x="300" y="152" font-family="Arial" font-size="11" font-weight="500" fill="#BA7517" text-anchor="middle">check valve OPEN · ΔP &gt; 5–8 kPa</text>
<!-- Manifold -->
<rect x="184" y="310" width="232" height="36" rx="4" fill="#D3D1C7" stroke="#5F5E5A" stroke-width="1.5"/>
<text x="300" y="332" font-family="Arial" font-size="11" font-weight="500" fill="#2C2C2A" text-anchor="middle">PLA manifold body</text>
<!-- Vacutube -->
<rect x="428" y="314" width="120" height="28" rx="8" fill="#EEEDFE" stroke="#534AB7" stroke-width="1.5"/>
<text x="488" y="326" font-family="Arial" font-size="11" font-weight="500" fill="#3C3489" text-anchor="middle">vacutube</text>
<text x="488" y="338" font-family="Arial" font-size="10" fill="#534AB7" text-anchor="middle">pre-evac −85 kPa</text>
<rect x="430" y="320" width="50" height="18" rx="4" fill="#E24B4A" opacity="0.6"/>
<text x="455" y="332" font-family="Arial" font-size="10" fill="#fff" text-anchor="middle">sample</text>
<!-- Skin -->
<rect x="150" y="432" width="310" height="14" rx="3" fill="#EAF3DE" stroke="#639922" stroke-width="1"/>
<text x="305" y="443" font-family="Arial" font-size="11" fill="#27500A" text-anchor="middle">skin surface — capillary layer</text>
<!-- Blood flow arrows (static representation) -->
<line x1="285" y1="430" x2="285" y2="370" stroke="#E24B4A" stroke-width="2" marker-end="url(#arr)"/>
<line x1="300" y1="430" x2="300" y2="360" stroke="#E24B4A" stroke-width="2.5" marker-end="url(#arr)"/>
<line x1="315" y1="430" x2="315" y2="370" stroke="#E24B4A" stroke-width="2" marker-end="url(#arr)"/>
<line x1="300" y1="310" x2="300" y2="185" stroke="#E24B4A" stroke-width="2.5" marker-end="url(#arr)"/>
<line x1="300" y1="172" x2="350" y2="172" stroke="#E24B4A" stroke-width="2" marker-end="url(#arr)"/>
<line x1="350" y1="172" x2="428" y2="328" stroke="#E24B4A" stroke-width="2" marker-end="url(#arr)"/>
<!-- Labels -->
<text x="112" y="90" font-family="Arial" font-size="11" fill="#534AB7" text-anchor="middle">–50 to –96 kPa</text>
<text x="112" y="104" font-family="Arial" font-size="11" fill="#534AB7" text-anchor="middle">vacuum gradient</text>
<text x="112" y="200" font-family="Arial" font-size="10" fill="#A32D2D" text-anchor="middle">blood drawn</text>
<text x="112" y="212" font-family="Arial" font-size="10" fill="#A32D2D" text-anchor="middle">up needles</text>
</svg>
```

**One-way flow chain:**

```
skin capillaries → microneedles (25×Ø0.1mm) → equal-path channels (10.5mm) 
    → manifold plenum (Ø8mm) → check valve (flap opens) 
    → lateral blood channel → vacutube (sealed, 3.3mL)

✗ Reverse flow blocked: atmospheric backpressure reseals valve when device is lifted
```

---

## 12. Quick Reference: Key Dimensions

| Component | Parameter | Value | Tolerance |
|---|---|---|---|
| Housing | Outer diameter | Ø48.0 mm | +0.0/–0.3 |
| Housing | Total height assembled | 75.0 mm | ±0.5 |
| TPU Bellows | Outer diameter | Ø42.0 mm | +0.2/–0.0 |
| TPU Bellows | Inner bore | Ø30.0 mm | +0.0/–0.2 |
| TPU Bellows | Number of folds | 6 | — |
| TPU Bellows | Fold wall angle α | 45° | ±2° |
| TPU Bellows | Wall thickness at fold root | 1.3 mm | +0.1/–0.0 |
| TPU Bellows | Fold root fillet radius | 1.0 mm | +0.2/–0.0 |
| Button | Cap diameter | Ø22.0 mm | +0.0/–0.1 |
| Button | Travel stroke | 18.0 mm | ±0.5 |
| Actuation spring | Rate | 2.0 N/mm | — |
| Actuation spring | Free length | 28.0 mm | ±1.0 |
| Retraction spring | Rate | 0.8 N/mm | — |
| Microneedle array | Array diameter | Ø22.0 mm | ±0.1 |
| Microneedle array | Number of needles | 25 (5×5) | — |
| Microneedle array | Needle pitch | 3.0 mm | ±0.05 |
| Microneedle array | Needle height | 1.8 mm | +0.1/–0.0 |
| Microneedle array | Tip diameter | < 0.10 mm | — |
| Check valve | Disc diameter | Ø26.0 mm | ±0.2 |
| Check valve | Flap thickness | 0.40 mm | +0.05/–0.0 |
| Check valve | Cracking pressure | 5–8 kPa | ±1 kPa |
| Check valve | Number of ports | 5 | — |
| Check valve | Port diameter | Ø0.80 mm | +0.05/–0.0 |
| Manifold | Outer diameter | Ø48.0 mm | ±0.2 |
| Manifold | Height | 16.0 mm | ±0.2 |
| Manifold | Blood channel diameter | Ø1.5 mm | +0.1/–0.0 |
| Manifold | Equal-path length | 10.5 mm | ±0.3 |
| Vacutube | Outer diameter | Ø12.0 mm | ±0.2 |
| Vacutube | Length | 52.0 mm | ±0.5 |
| Vacutube | Pre-evacuation pressure | –85 kPa | ±5 kPa |
| Vacutube | Internal volume | 3.3 mL | — |
| TPU overskirt | Outer diameter | Ø36.0 mm | ±0.3 |
| TPU overskirt | Wall thickness | 1.5 mm | +0.1/–0.0 |
| TPU overskirt | Shore hardness | 60–70A | — |

---

## 13. Key Research References

| # | Authors | Year | Publication | DOI | Relevance to Kimini |
|---|---|---|---|---|---|
| 1 | Blicharz et al. | 2018 | *Nature Biomedical Engineering* | `10.1038/s41551-018-0194-1` | Inlet/outlet flow logic; stored vacuum + microneedle integration; FDA-cleared TAP device |
| 2 | Tawk et al. | 2019 | *IEEE/ASME Mechatronics* | `10.1109/TMECH.2019.2929160` | LSOVA bellows geometry, TPU 95A, FDM parameters, 27N force, 21,500 cycles |
| 3 | Cunningham et al. | 2000 | *Diabetes Technology & Therapeutics* | `10.1089/15209150050501952` | Vacuum-assisted lancing at –50 kPa; r=0.96 vs fingerstick; n=215 |
| 4 | Vante et al. | 2016 | *Lab on a Chip* | PMC5089928 | Passive check valve cracking pressure characterisation for POC devices |
| 5 | MDPI Micromachines | 2024 | *Micromachines* | `10.3390/mi15030359` | 3D-printed blood plasma separation; capillary blood handling |
| 6 | Drury et al. | 2022 | *RSC Soft Matter* | `10.1039/D2SM00050D` | Multi-mode LSOVA; vacuum + gauge pressure; multi-material FDM |
| 7 | Lastra et al. | 2022 | *PMC* | PMC open | Microfluidic control system; –1 psig plasma separation |

---

*End of visual context reference · Kimini-SAM-RPT · NovaBioTech Devices · March 2026*