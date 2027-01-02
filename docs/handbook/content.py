# 血液腫瘤重點筆記 內容檔
# 每一條 = ("英文內容", "PMID PMID")；多句條目可用 | 依句分組來源（組數須等於句數），整條只有一組來源時每句共用。
# 純數字為 PubMed PMID（書目在 refs.json）。執行 python3 docs/handbook/build.py 重新產生 index.html 與 HANDBOOK.md。
CH = []
def chap(id, name, note, secs): CH.append(dict(id=id, name=name, note=note, secs=secs))
def T(head, rows, refs, cap=""): return dict(t="table", head=head, rows=rows, refs=refs.split(), cap=cap)

chap("upd", "近兩年指引更新 Guideline & consensus update", "2025–2026 · guidelines, consensus statements and classification proposals", [
 ("Read first: what changed", [
  T(["Topic", "Update", "Key change"], [
    ["AML", "ELN 2027 (Blood 2026)", "Revised genetic risk for intensive and less-intensive therapy; refined response criteria; MRD integrated into practice"],
    ["Classification", "Classification Advancement Meeting (Blood 2026)", "Harmonizes WHO-HAEM5 and ICC; framework for the upcoming 6th edition WHO classification"],
    ["High-risk myeloma", "IMS/IMWG consensus (JCO 2025)", "Consensus Genomic Staging: del(17p) >20% and/or TP53 mutation, IgH translocation plus 1q+/del(1p32), del(1p32) combinations, or β2M ≥5.5 mg/L with normal creatinine"],
    ["Myeloma therapy", "ASCO–Ontario Health living guideline (JCO 2026)", "Anti-CD38 quadruplet with VRd for transplant-eligible and suitable transplant-ineligible patients"],
    ["CML", "ELN 2025 (Leukemia 2025)", "CML reclassified as biphasic; less automatic TKI switching after missed milestones; dose reduction for toxicity"],
    ["ALL MRD", "Cross-age consensus (Blood 2026)", "Bone marrow is the reference MRD specimen; MRD outranks morphology when discordant"],
    ["Iron deficiency", "ASH diagnosis guideline (Blood Adv 2026)", "Population-specific ferritin thresholds; diagnose iron deficiency irrespective of anemia; guidance in inflammation"],
    ["PNH", "IPIG Delphi consensus (Am J Hematol 2026)", "Diagnosis needs a GPI-AP-deficient population plus disease activity; clone ≥1% by conventional flow cytometry"],
    ["Gastroesophageal", "ASCO update (JCO 2026)", "Immunotherapy with chemotherapy for PD-L1 ≥1; zolbetuximab for CLDN18.2-positive, PD-L1 <1 adenocarcinoma"],
    ["mCRPC", "ASCO update (JCO 2025)", "ARPI plus PARP inhibitor for BRCA1/2 without prior ARPI; 177Lu-PSMA-617 or cabazitaxel after ARPI and docetaxel"],
    ["Early breast cancer", "St Gallen 2025 (Ann Oncol 2025)", "Platinum chemotherapy in TNBC; avoid sentinel node surgery in many low-risk ER-positive cancers"],
  ], "43170817 43170798 40489728 41494138 40646132 43008231 42747316 43158024 41747202 40315400 41072918", "Details in each chapter"),
 ]),
 ("Hematologic malignancies", [
  ("The 2027 ELN edition updates classification, molecular diagnostics, genetic risk, response assessment and treatment, and adds guidance on managing adverse events of newer targeted agents.", "43170817"),
  ("ELN-DAVID (2026) is a companion technical note: FLT3-ITD MRD testing by NGS for patients in remission is now recommended by the updated standard-of-care guidelines.", "42237660"),
  ("CAM myeloid proposal: a broader category of myeloid neoplasms with biallelic TP53 inactivation, new entities with UBTF tandem duplications and DDX41 mutations, and expanded genetically defined AML, B-ALL and T-ALL subtypes.", "43170798"),
  ("CAM lymphoid proposal: reorganized follicular lymphoma, molecularly defined subsets of DLBCL NOS, the concept of dark zone B-cell lymphoma, and biologically defined subtypes of mature T-cell lymphoma.", "43170797"),
  ("CAM germline proposal: a unified framework for genetic tumor syndromes predisposing to hematologic neoplasms, organized by presenting phenotype, with recommendations on which patients warrant germline assessment.", "43170793"),
 ]),
 ("Non-malignant hematology", [
  ("ASH 2026 iron deficiency guideline: 5 recommendations, developed with GRADE, covering ferritin thresholds for specific populations and diagnosis in persons with inflammation.", "42747316"),
  ("IPIG 2026 classifies PNH as classical hemolytic/thrombotic cPNH, cPNH with clinically significant cytopenias, or a GPI-AP-deficient population without cPNH.", "43158024"),
 ]),
])

chap("aml", "急性骨髓性白血病 Acute myeloid leukemia", "", [
 ("Epidemiology and classification", [
  ("AML is diagnosed mainly at older age (median 68 years); estimated 5-year overall survival is 32%, up to 50% in young patients and less than 10% in patients older than 60.", "39936576"),
  ("APL, usually with PML::RARA, accounts for 5%–10% of AML and has an excellent prognosis. It is generally treated with ATRA plus arsenic trioxide, with additional chemotherapy when WBC is >10 × 10^9/L.", "39936576"),
  ("WHO-HAEM5 sets no minimum blast count for AML with defining genetic abnormalities, except AML with BCR::ABL1 and AML with CEBPA bZIP mutation (≥20%); the ICC requires ≥10% blasts for AML with recurrent genetic abnormalities.", "39936576"),
  ("The ICC added MDS/AML for 10%–19% blasts, recognizing biology and prognosis similar to cases with ≥20% blasts.", "39936576"),
  ("BCR::ABL1 AML requires ≥20% blasts (rather than ≥10%) to separate it from CML in accelerated phase.", "39936576"),
  ("Germline DDX41 AML: male predominance, presentation in the seventh decade, low WBC and blast counts, and a more favorable prognosis than DDX41 wild-type disease.", "39936576"),
 ]),
 ("Genetic risk (ELN 2022) and newer models", [
  ("ELN 2022 revised the genetic risk classification and response criteria and added treatment recommendations after the arrival of FLT3, IDH1, IDH2 and BCL2 inhibitors.", "35797463"),
  ("In ELN 2022 the FLT3-ITD allelic ratio is no longer used: FLT3-ITD AML is intermediate risk regardless of allelic ratio or NPM1 status, reflecting FLT3 inhibitors and MRD-guided decisions.", "39936576"),
  ("AML with myelodysplasia-related gene mutations (ASXL1, BCOR, EZH2, RUNX1, SF3B1, SRSF2, STAG2, U2AF1 or ZRSR2) is adverse risk, except when a favorable-risk defining aberration is present.", "39936576"),
  ("ELN 2022 risk was derived from intensively treated patients and has limited prognostic value with less-intensive, mainly venetoclax-based, therapy.", "39936576"),
  ("For HMA plus venetoclax, a 4-gene signature separates TP53-mutated (lower benefit), FLT3-ITD/NRAS/KRAS-mutated (intermediate) and none of these (favorable).", "39936576"),
  ("In a UK real-world venetoclax cohort, the ELN 2024 less-intensive classification discriminated slightly better than ELN 2022 (C-index 0.568 versus 0.542).", "39936576"),
 ]),
 ("MRD", [
  ("Multiparameter flow cytometry and RT-qPCR, the two most used MRD methods, each detect one malignant cell in 10^4; the first post-treatment MRD is measured in marrow after two cycles.", "39936576"),
  ("The prognostic value of MRD is established after both intensive and less-intensive therapy.", "39936576"),
  ("NPM1-mutated AML with NPM1 MRD positivity by PCR after induction: alloSCT in first remission improved 3-year OS (61% versus 24%), with no benefit in MRD-negative patients.", "39936576"),
  ("ELN 2027 integrates MRD assessment into clinical practice.", "43170817"),
 ]),
 ("Treatment", [
  ("Fitness should describe eligibility for a specific treatment, not a binary yes/no for intensive chemotherapy, and should include quality of life, patient preferences, social support and early palliative care.", "39913928"),
  ("RATIFY: adding midostaurin to 7 + 3 improved survival in newly diagnosed FLT3-mutated AML (ages 18–59); the FDA approval covers all FLT3-mutated patients eligible for intensive chemotherapy.", "39936576"),
  ("Quizartinib was approved in July 2023 for newly diagnosed FLT3-mutated AML together with 7 + 3 and high-dose cytarabine consolidation.", "39936576"),
  ("MORPHO: post-transplant gilteritinib maintenance improved relapse-free survival in FLT3-ITD AML only when FLT3-ITD MRD was detectable before or after alloSCT.", "39936576"),
  ("Ivosidenib and enasidenib are approved for relapsed/refractory IDH1- and IDH2-mutated AML; ivosidenib is also approved for newly diagnosed AML, with azacitidine or as monotherapy.", "39936576"),
  ("Revumenib, a menin inhibitor, is approved for relapsed/refractory KMT2A-rearranged AML based on AUGMENT-101.", "39936576"),
  ("Adverse-risk patients have the best chance of long-term survival with alloSCT in first remission; a UK MRC analysis suggests transplanting intermediate-risk patients only in second remission.", "39936576"),
 ]),
])

chap("mds", "骨髓化生不良症候群 Myelodysplastic syndromes", "", [
 ("Diagnosis and classification", [
  ("MDS are myeloid disorders with peripheral cytopenias and a risk of transformation to AML, more frequent in older men and after cytotoxic therapy.", "42400116"),
  ("Diagnosis rests on dysplasia in the bone marrow aspirate and biopsy; karyotype, flow cytometry and molecular genetics are complementary.", "42400116"),
  ("The 2022 WHO classification renamed MDS myelodysplastic neoplasms.", "42400116"),
 ]),
 ("Risk stratification: IPSS-M", [
  ("IPSS-M was built from 2957 patients profiled for mutations in 152 genes and validated in 754 Japanese patients.", "38319256"),
  ("At least one oncogenic alteration was found in 94% of patients; TP53 multihit, FLT3 mutations and MLL-PTD were the top adverse genetic predictors, whereas SF3B1 mutations were favorable depending on co-mutations.", "38319256"),
  ("IPSS-M combines blood counts, cytogenetics and mutations in 31 genes into six risk categories, and restratified 46% of patients compared with IPSS-R.", "38319256"),
  ("IPSS-M applies to primary and secondary/therapy-related MDS, and a web calculator handles missing values.", "38319256"),
  ("IPSS-R and IPSS-M are the most commonly used scoring systems.", "42400116"),
 ]),
 ("Treatment goals", [
  ("Lower-risk MDS: reduce transfusion needs and progression to higher-risk disease or AML, and improve survival; higher-risk MDS: prolong survival.", "42400116"),
  ("Luspatercept and oral decitabine/cedazuridine were approved in 2020, and imetelstat in 2024 for transfusion-dependent lower-risk MDS.", "42400116"),
  ("Other options include growth factors, lenalidomide, hypomethylating agents, intensive chemotherapy and allogeneic transplantation.", "42400116"),
  ("No combination has beaten single-agent azacitidine, there is no approved therapy after HMA failure, and alloSCT remains the only curative approach.", "42400116"),
 ]),
 ("CMML and MDS/MPN overlap", [
  ("CMML is a clonal stem cell disorder with overlapping MDS and MPN features, prominent monocytosis and a leukemic transformation risk of about 15%–20% over 3–5 years.", "38450850"),
  ("Diagnosis: sustained (>3 months) blood monocytosis ≥0.5 × 10^9/L with monocytes ≥10% of leukocytes, consistent marrow morphology, <20% blasts (including promonocytes) and cytogenetic or molecular evidence of clonality.", "38450850"),
  ("More than 95% carry somatic mutations, mainly TET2 (~60%), SRSF2 (~50%), ASXL1 (~40%) and RAS pathway (~30%); ASXL1 and DNMT3A mutations and absence of TET2 mutation worsen survival.", "38450850"),
  ("A leukocyte count ≥13 × 10^9/L defines myeloproliferative CMML, otherwise myelodysplastic CMML.", "38450850"),
  ("Mayo Molecular Model: truncating ASXL1 mutation, absolute monocyte count >10 × 10^9/L, hemoglobin <10 g/dL, platelets <100 × 10^9/L and circulating immature myeloid cells; low (0), intermediate-1 (1), intermediate-2 (2) and high risk (≥3) had median survival of 97, 59, 31 and 16 months.", "38450850"),
  ("AlloSCT is the only curative option and is appropriate for Mayo high or intermediate-2 risk; hydroxyurea and hypomethylating agents are not disease-modifying.", "38450850"),
  ("DACOTA phase 3 in high-risk myeloproliferative CMML: decitabine gave more responses than hydroxyurea (56% vs 31%) but similar overall survival (18.4 vs 23.1 months).", "38450850"),
  ("CMML is associated with systemic inflammatory autoimmune diseases, leukemia cutis and lysozyme-induced nephropathy; the last calls for close renal monitoring during leukocytosis and may justify cytoreduction.", "38450850"),
  ("Atypical CML (MDS/MPN with neutrophilia in WHO-HAEM5) shows dysplastic neutrophilia with immature myeloid cells ≥10% of leukocytes and prominent dysgranulopoiesis, without monocytosis or eosinophilia and with <20% blasts.", "36601682"),
  ("Atypical CML commonly carries ASXL1, SETBP1, ETNK1 and EZH2 mutations; the Mayo model (age >67, hemoglobin <10 g/dL, TET2 mutation) separates low and high risk with median survival of 18 and 7 months, and alloSCT is the only cure.", "36601682"),
 ]),
])

chap("cml", "慢性骨髓性白血病 Chronic myeloid leukemia", "", [
 ("Diagnosis and goals", [
  ("CML has an annual incidence of about 2 per 100,000 and accounts for about 15% of new adult leukemias.", "39093014"),
  ("It is defined by t(9;22)(q34;q11.2), the Philadelphia chromosome, which creates the BCR::ABL1 fusion oncogene.", "39093014"),
  ("Most patients in chronic phase now have a normal life expectancy; a further goal is stable deep molecular response and treatment-free remission.", "32127639"),
  ("ELN 2025 (5th version) follows the WHO reclassification of CML as a biphasic disease.", "40646132"),
 ]),
 ("First-line TKI and monitoring", [
  ("Imatinib, dasatinib, nilotinib and bosutinib are FDA-approved first line for chronic-phase CML.", "39093014"),
  ("Second- and third-generation TKIs give faster, deeper responses but no survival gain; all four are equivalent when the goal is survival, and second-generation TKIs may be favored in younger high-risk patients aiming for treatment-free remission.", "39093014"),
  ("Generic imatinib is the cost-effective initial treatment in chronic phase; assess risk at diagnosis with the ELTS score.", "32127639"),
  ("Monitor response by quantitative PCR; BCR-ABL1 >10% at 3 months, when confirmed, indicates treatment failure (ELN 2020).", "32127639"),
  ("ELN 2025 softens automatic TKI switching after missed molecular milestones to account for individual circumstances, and favors dose reduction over switching to manage toxicity.", "40646132"),
 ]),
 ("Resistance, discontinuation and pregnancy", [
  ("The T315I gatekeeper mutation confers resistance to all TKIs except ponatinib, asciminib and olverembatinib.", "39093014"),
  ("AlloSCT is an option for chronic-phase CML failing at least two TKIs because of resistance, and for all advanced-phase disease.", "39093014"),
  ("Treatment discontinuation may be considered with durable deep molecular response; withhold TKIs during pregnancy.", "32127639"),
  ("ELN 2025 adds matured data on treatment discontinuation and on parenting for both men and women.", "40646132"),
 ]),
])

chap("mpn", "骨髓增生性腫瘤 Myeloproliferative neoplasms", "PV · ET · myelofibrosis", [
 ("Polycythemia vera", [
  ("Working diagnosis: a JAK2 mutation with hemoglobin/hematocrit >16.5 g/dL/49% in men or >16 g/dL/48% in women; bone marrow confirmation is advised but not mandated.", "37357958"),
  ("Median survival is about 15 years (over 35 years if diagnosed at ≤40); 20-year risks of thrombosis, post-PV myelofibrosis and AML are about 26%, 16% and 4%.", "37357958"),
  ("Thrombosis risk is high with age >60 years or prior thrombosis, otherwise low.", "37357958"),
  ("All patients: phlebotomy to hematocrit <45% plus low-dose aspirin; cytoreduction for high risk with hydroxyurea or pegylated interferon-α first line, busulfan or ruxolitinib second line.", "37357958"),
 ]),
 ("Essential thrombocythemia", [
  ("Diagnosis needs platelets ≥450 × 10^9/L and exclusion of prefibrotic myelofibrosis, PV, CML and MDS with ring sideroblasts and thrombocytosis.", "38269572"),
  ("About 80% carry a driver mutation in JAK2, CALR or MPL, mutually exclusive.", "38269572"),
  ("Thrombosis risk: very low (age ≤60, no thrombosis, JAK2 wild-type), low (same with JAK2 mutation), intermediate (age >60, no thrombosis, JAK2 wild-type) and high (thrombosis history, or age >60 with JAK2 mutation).", "38269572"),
  ("Aspirin for all patients (twice daily in low risk); cytoreduction for high risk and optional for intermediate risk, with hydroxyurea or pegylated interferon-α first line.", "38269572"),
 ]),
 ("Myelofibrosis", [
  ("WHO and ICC 2022 separate prefibrotic primary myelofibrosis, which often presents with isolated thrombocytosis, from overt fibrotic PMF, where anemia and splenomegaly are more common at diagnosis.", "42324204"),
  ("SRSF2, ASXL1 and U2AF1-Q157 mutations predict inferior survival; type 1/like CALR mutation predicts better survival.", "36680511"),
  ("Risk scores include GIPSS (mutations and karyotype) and MIPSS70+ v2.0 (adds clinical factors).", "36680511"),
  ("AlloSCT is the only potentially curative treatment and is indicated for transplant-eligible high- or very-high-risk patients by MIPSS70+ v2.0.", "42324204"),
  ("Ruxolitinib is the standard JAK inhibitor; momelotinib is particularly effective in symptomatic moderate-to-severe anemia.", "42324204"),
  ("Pacritinib is FDA-approved for platelets <50 × 10^9/L.", "36680511"),
 ]),
 ("Systemic mastocytosis", [
  ("Major criterion: multifocal mast-cell clusters in bone marrow and/or extracutaneous organs; minor criteria: elevated serum tryptase, mast-cell CD25/CD2/CD30 expression and an activating KIT mutation.", "42310859"),
  ("Subtype first: indolent or smoldering SM versus advanced SM (aggressive SM, SM with an associated myeloid neoplasm, mast cell leukemia); ASXL1, RUNX1, SRSF2 and NRAS mutations add poor risk.", "42310859"),
  ("Mast cell leukemia needs at least 20% mostly immature mast cells on the marrow aspirate and has an acute form with organ damage (C-findings) and a chronic form without them.", "36980550"),
  ("Indolent SM: management targets anaphylaxis prevention, symptom control and osteoporosis.", "42310859"),
  ("In moderate-to-severe indolent SM, avapritinib 25 mg daily reduced the total symptom score more than placebo at week 24 (−15.6 vs −9.2 points), and 54% versus 0% had ≥50% tryptase reduction.", "38320129"),
  ("Advanced SM often needs cytoreduction for organ dysfunction: KIT inhibitors midostaurin and avapritinib, cladribine for debulking, a diminishing role for interferon-α, therapy directed at the associated myeloid neoplasm in SM-AMN with a role for alloSCT, and imatinib only for imatinib-sensitive KIT mutations.", "42310859"),
  ("PATHFINDER 4-year update (107 patients, 66% SM-AHN): avapritinib 200 mg daily gave ORR 73%, median duration of response 58 months, PFS 51 months and OS 62 months; progression was mostly in SM-AHN and driven by the AHN.", "41604606"),
  ("Avapritinib adverse events include thrombocytopenia, periorbital edema, anemia and cognitive effects (34%); intracranial bleeding occurred in 13% in the phase 1 trial but in only 1% of patients without platelets <50 × 10^9/L.", "41604606 34873347"),
 ]),
])

chap("all", "急性淋巴性白血病 Acute lymphoblastic leukemia (adult)", "", [
 ("Overview", [
  ("Multiagent chemotherapy over 2–3 years gives long-term survival of 80%–90% in children but 40%–50% in adults.", "40377367"),
 ]),
 ("By subtype", [
  ("Ph-positive B-ALL: a BCR::ABL1 TKI with chemotherapy or, more recently, blinatumomab gives 5-year survival above 80%; complete molecular remission, especially by NGS, may identify patients who can avoid alloSCT.", "40377367"),
  ("Ph-negative B-ALL: adding inotuzumab ozogamicin and blinatumomab to chemotherapy backbones (pediatric-inspired or hyper-CVAD) improves MRD negativity, with 4-year survival of 80%–85% in patients able to receive them.", "40377367"),
  ("Patients ≥60 years: inotuzumab and blinatumomab in place of intensive chemotherapy improve safety and efficacy.", "40377367"),
  ("T-ALL: regimens with pegylated asparaginase and nelarabine are standard; early T-cell precursor ALL is high risk and alloSCT should be considered.", "40377367"),
  ("Relapse: the best outcomes come from chemo-immunotherapy combinations followed by CAR T-cell consolidation and alloSCT.", "40377367"),
 ]),
 ("MRD and CAR T-cell therapy", [
  ("The 2026 cross-age consensus endorses bone marrow as the reference MRD specimen and prioritizes MRD over morphology when they disagree.", "43008231"),
  ("It also adopts standardized MRD assay nomenclature and defines MRD-based remission and relapse; no consensus was reached on isolated BCR::ABL1 reconversion.", "43008231"),
  ("Three CD19 CAR T-cell products are commercially available for adult B-ALL; a 2026 Delphi study produced 33 consensus statements on selection, bridging, lymphodepletion, toxicity, monitoring and post-CAR T consolidation.", "42154904"),
 ]),
])

chap("cll", "慢性淋巴球性白血病 Chronic lymphocytic leukemia", "", [
 ("Diagnosis and work-up", [
  ("CLL is the most common adult leukemia in Western countries (median age at diagnosis 72 years).", "39799061"),
  ("CLL requires ≥5 × 10^9/L clonal B lymphocytes with the typical phenotype (CD19, CD5, CD20, CD23, light-chain restriction) by flow cytometry, persisting for at least 3 months.", "39799061"),
  ("Cytopenia caused by a typical marrow infiltrate establishes the diagnosis regardless of the lymphocyte count; CLL and SLL are one disease and are treated the same way.", "39799061"),
  ("Before first treatment: 4-probe FISH, IGHV mutational status and TP53 mutation testing; repeat TP53 testing before each relapse treatment.", "39799061"),
  ("iwCLL 2018 updated response criteria, the use of MRD, and assessment and prophylaxis of viral infections.", "29540348"),
 ]),
 ("Treatment", [
  ("Treat only symptomatic patients who meet iwCLL criteria for active disease; targeted therapy is preferred over chemoimmunotherapy.", "39799061"),
  ("del(17p) and/or TP53 mutation: a continuous second-generation covalent BTK inhibitor is the best first-line option.", "39799061"),
  ("Without TP53 aberration and with mutated IGHV, time-limited BCL2 inhibitor-based therapy is the first choice; with unmutated IGHV, continuous BTK inhibitor or finite BCL2 inhibitor therapy are both valid.", "39799061"),
 ]),
])

chap("lym", "淋巴瘤 Lymphoma", "Lugano staging · DLBCL · PTCL · PCNSL", [
 ("Staging and response: Lugano classification", [
  ("FDG PET-CT is part of standard staging for FDG-avid lymphomas.", "25113753"),
  ("Modified Ann Arbor terminology describes disease extent; A/B symptom suffixes are kept only for Hodgkin lymphoma.", "25113753"),
  ("Bone marrow biopsy is no longer needed for routine staging of Hodgkin lymphoma and most DLBCL.", "25113753"),
  ("Treatment groups: limited (stage I–II nonbulky) versus advanced (stage III–IV); stage II bulky is assigned by histology and prognostic factors.", "25113753"),
  ("Response in FDG-avid histologies is assessed by PET-CT with the 5-point scale; routine surveillance scans are discouraged.", "25113753"),
 ]),
 ("DLBCL: first line", [
  ("Fit patients: pola-R-CHP or R-CHOP; elderly or frail patients: R-mini-CHOP or palliation.", "41654318"),
  ("Diagnosis should rest on an excisional or incisional lymph node biopsy reviewed by an experienced hematopathologist.", "41129029"),
  ("Interim PET- or ctDNA-guided escalation or de-escalation and cell-of-origin-targeted approaches remain investigational.", "41654318"),
 ]),
 ("DLBCL: relapse", [
  ("Time to progression is the strongest predictor of outcome in relapsed DLBCL.", "40384597"),
  ("Progression within 12 months of first-line chemoimmunotherapy: second-line CAR T-cell therapy; late relapse: platinum-based salvage then high-dose chemotherapy with autologous stem cell rescue.", "40384597"),
  ("Second relapse: CAR T-cell therapy or a CD3×CD20 bispecific antibody in eligible patients.", "40384597"),
 ]),
 ("Peripheral T-cell lymphoma", [
  ("PTCL-NOS (Latin American consensus 2026): PET-CT staging plus bone marrow biopsy and the PIT score for risk.", "42727046"),
  ("First line: CHOEP for fit patients ≤60 with planned ASCT, otherwise CHOP-21; brentuximab vedotin-CHP for CD30-positive (≥10%) disease, then ASCT in first complete remission.", "42727046"),
  ("Allogeneic transplant is potentially curative through graft-versus-lymphoma effect and is recommended for eligible relapsed or refractory PTCL (EBMT 2025).", "40610175"),
 ]),
 ("Primary CNS lymphoma", [
  ("PCNSL is a rare, aggressive extranodal lymphoma of the brain, spinal cord, CSF and eyes; surgery is limited to biopsy or decompression, and chemotherapy is the mainstay.", "39262078"),
  ("Relapse remains common with short remissions; BTK inhibitors, immunomodulatory drugs, checkpoint inhibitors, CAR T cells and bispecifics give responses that are mostly not durable, so combinations are under study.", "41758412"),
 ]),
])

chap("hl", "何杰金氏淋巴瘤 Hodgkin lymphoma", "", [
 ("Classification", [
  ("Hodgkin lymphoma is about 10% of lymphomas in the US and comprises classical HL and nodular lymphocyte-predominant HL (also called nodular lymphocyte-predominant B-cell lymphoma).", "39239794"),
  ("Classical HL subtypes: nodular sclerosis, mixed cellularity, lymphocyte depletion and lymphocyte-rich.", "39239794"),
  ("NLPHL is about 5% of HL; its LP cells lack CD30 but express CD20, it usually presents early-stage with an indolent course, and suspected transformation needs an excisional biopsy.", "40517549"),
 ]),
 ("Treatment", [
  ("Therapy depends on histology, stage and poor prognostic features, with PET response used to adapt treatment.", "39239794"),
  ("Early stage: abbreviated chemotherapy followed by involved-field radiotherapy; advanced stage: longer chemotherapy, often without radiotherapy.", "39239794"),
  ("Brentuximab vedotin and anti-PD-1 antibodies are now standardly incorporated into frontline therapy.", "39239794"),
  ("Relapse: high-dose chemotherapy with ASCT is standard; after ASCT failure, brentuximab vedotin, PD-1 blockade, non-myeloablative alloSCT or a trial.", "39239794"),
 ]),
])

chap("ind", "濾泡性與被套細胞淋巴瘤 Follicular & mantle cell lymphoma", "", [
 ("Follicular lymphoma", [
  ("Follicular lymphoma is the most common indolent lymphoma; durable responders have near-normal survival, whereas early or repeated relapse or transformation carries serious risk.", "42983026"),
  ("Progression of disease within 24 months (POD24) is a key factor in treatment sequencing.", "41337699"),
  ("At relapse, rebiopsy to exclude transformation; lenalidomide-rituximab-based triplets are preferred in most second-line settings, with bispecific antibodies and CAR T-cell therapy from third line.", "42645356"),
  ("Recent data suggest a portion of patients may be cured with chemoimmunotherapy; MRD is highly predictive of progression but not yet standard.", "42983026"),
 ]),
 ("Mantle cell lymphoma", [
  ("MCL accounts for about 5% of non-Hodgkin lymphoma; blastoid morphology, TP53 aberrancy and Ki-67 >30% predict less durable responses to conventional therapy.", "39578957"),
  ("Indolent disease may be observed and stage I/II treated with involved-site radiotherapy.", "42722392"),
  ("Young, fit patients typically receive cytarabine-based induction then ASCT; elderly or unfit patients receive less intensive chemoimmunotherapy; rituximab maintenance (with or without a covalent BTK inhibitor) follows first-line therapy.", "42722392"),
  ("Relapse: covalent BTK inhibitors, then non-covalent BTK inhibitors or CAR T-cell therapy where available; alloSCT for high-risk or relapsed transplant-eligible patients.", "42722392"),
  ("EBMT 2025 issued recommendations on indication and sequencing of autoHCT, alloHCT and CAR T-cell therapy in MCL.", "42420469"),
 ]),
])

chap("rlym", "少見淋巴腫瘤 Rare lymphoid neoplasms", "Hairy cell leukemia · marginal zone lymphoma · Burkitt lymphoma", [
 ("Hairy cell leukemia", [
  ("WHO-HAEM5 groups splenic B-cell lymphomas/leukemias as HCL, SMZL, splenic diffuse red pulp lymphoma and splenic lymphoma with prominent nucleolus, the last replacing HCL variant and CD5-negative B-PLL.", "38095234"),
  ("Diagnosis: hairy cells on morphology, flow cytometry expression of CD11c, CD103, CD123 and CD25, trephine biopsy to grade marrow infiltration with annexin A1 immunohistochemistry, and the BRAF V600E mutation.", "42740575"),
  ("BRAF V600E causes HCL in >95% of patients; HCL usually responds very well to purine analogues and is also amenable to BRAF inhibitor-based therapy; HCL variant lacks BRAF V600E, needs a purine analogue plus rituximab and has less durable responses.", "41980020"),
  ("Markers of progression and poor prognosis: large splenomegaly, leukocytosis, many circulating hairy cells, unmutated IGHV, VH4-34 usage, TP53 mutation and HCL variant.", "42740575"),
  ("Treat only symptomatic HCL; first line is a purine analogue, increasingly cladribine combined with rituximab.", "42740575"),
  ("Phase 2 sequential cladribine then rituximab (139 patients): CR in 97% and MRD negativity in 77%, with 10-year EFS 86.7% and OS 91.1%; relapse occurred in 3.6% of newly diagnosed HCL versus 40% of HCL variant, and MRD status did not significantly change EFS or OS.", "38749022"),
  ("Relapsed or refractory HCL: BRAF inhibitor plus rituximab, MEK inhibitors, BTK inhibitors or BCL-2 inhibitors; the best sequence is not defined.", "42740575"),
 ]),
 ("Marginal zone lymphoma", [
  ("MZL is 7-8% of non-Hodgkin lymphomas and the third most common B-cell lymphoma, classically extranodal (MALT), splenic and nodal; the FIL-NF10 investigators added a fourth subtype, disseminated MZL.", "41784035 41867085"),
  ("Histologic transformation occurs in about 5-10% of MZL (about 1% per year); in a meta-analysis the 10-year cumulative incidence was 5% in EMZL versus 13% in both SMZL and NMZL.", "41784035"),
  ("POD24 is a robust marker of inferior OS across subtypes; in a FIL study 3-year OS was 53% with POD24 versus 88% without.", "41784035"),
  ("MZL-IPI (all subtypes) scores 1 point each for elevated LDH, hemoglobin <12 g/dL, platelets <100 × 10^9/L, absolute lymphocyte count <1 × 10^9/L and MZL subtype; low (0), intermediate (1–2) and high risk (≥3) had 5-year PFS of 85%, 66% and 37%.", "41784035"),
  ("Simplified HPLL score for SMZL uses cut-offs of 9.5 g/dL for hemoglobin and 80 × 10^9/L for platelets plus LDH and extrahilar lymphadenopathy; groups A (no adverse factor), B (1–2) and C (≥3) had 5-year lymphoma-specific survival of 95%, 87% and 68%.", "41784035"),
  ("Gastric MALT lymphoma: H. pylori eradication is the treatment of choice and achieves complete remission in most patients; radiotherapy is used for localized stage I/II E disease when eradication fails, immunochemotherapy for stage III/IV E, and surgery no longer has a role.", "38833003"),
  ("In gastric MALT lymphoma, t(11;18)(q21;q21) BIRC3-MALT1 is associated with resistance to H. pylori eradication and a higher risk of relapse.", "41784035"),
  ("Frontline: localized MZL favors local therapy such as radiotherapy, antimicrobials in certain subtypes, and selective rituximab monotherapy; advanced disease needs systemic immunotherapy with or without chemotherapy, with emerging chemotherapy-free and covalent BTK inhibitor-based regimens.", "41867085"),
  ("SMZL needing therapy is treated with splenectomy or, more often, rituximab monotherapy or immunochemotherapy depending on age, comorbidities and tumor burden; nodal MZL is often managed like follicular lymphoma.", "40157832"),
  ("Relapsed or refractory MZL: covalent BTK inhibitors and immunomodulators are established, while data for antibody-drug conjugates, T-cell engagers and CAR T cells are maturing.", "41867085"),
 ]),
 ("Burkitt lymphoma", [
  ("Burkitt lymphoma is <5% of adult lymphomas; CNS involvement is frequent and tumor lysis syndrome is common with high tumor burden.", "39909657"),
  ("Genomic studies separate EBV-positive and EBV-negative molecular subtypes that cut across the endemic, sporadic and immunodeficiency-associated categories; about 95% of African pediatric BL is EBV-positive versus 10%–20% in Europe and the US.", "42448305"),
  ("IG::MYC translocation is the defining event, t(8;14)(q24;q32) in about 80%; Ki-67 is >95%, and FISH for MYC rearrangement is the diagnostic standard with MYC immunohistochemistry a common surrogate.", "42448305"),
  ("HIV raises BL risk about 60-fold in Europe and North America and accounts for 40% to 70% of young adult BL.", "42448305"),
  ("With short, intensive multiagent chemotherapy, BL is cured in about 90% of children and 75% of adults in high-income countries.", "42448305"),
  ("The adult BL-IPI uses age, ECOG performance status, LDH and CNS involvement; low-risk patients (age <40, ECOG <2, LDH <3× ULN, no CNS disease) have PFS >90% and OS >95%.", "42448305"),
  T(["Setting", "Regimen", "Notes"], [
    ["Adults, low or high risk", "DA-EPOCH-R", "Low risk: abbreviated treatment without CNS prophylaxis; high risk: full therapy with CNS prophylaxis, or CNS treatment if CNS disease; poorly tolerated over age 60"],
    ["Adults, high risk", "R-CODOX-M/IVAC", "Needs a central line and inpatient care; CNS prophylaxis varies"],
    ["Elderly or frail", "R-CHOP", "Used when intensive regimens are not feasible"],
    ["HIV-associated", "DA-EPOCH-R or R-CODOX-M/IVAC", "Give concurrently with ART"],
  ], "42448305", "Adult treatment in high-income settings"),
  ("Relapsed or refractory BL does poorly: in 633 US adults about 14% were primary refractory, and CD19 CAR T cells in 31 adults gave a 1-month CR rate of 41.9% that fell to 19.4% at 6 months, with median PFS 2.3 months and OS 6.0 months.", "42448305 39938007"),
 ]),
])

chap("mm", "多發性骨髓瘤 Multiple myeloma", "", [
 ("Diagnosis", [
  ("Myeloma requires ≥10% clonal marrow plasma cells or a biopsy-proven plasmacytoma plus at least one myeloma-defining event.", "42613778"),
  ("Myeloma-defining events: CRAB (hypercalcemia, renal failure, anemia, lytic lesions), clonal plasmacytosis ≥60%, involved/uninvolved FLC ratio ≥100 (with involved FLC ≥100 mg/L and urine M-protein ≥200 mg/24 h), or more than one focal lesion on MRI.", "42613778"),
 ]),
 ("High-risk disease", [
  ("IMS/IMWG Consensus Genomic Staging defines high risk by at least one of: del(17p) >20% clonal fraction and/or TP53 mutation; t(4;14), t(14;16) or t(14;20) with 1q+ and/or del(1p32); monoallelic del(1p32) with 1q+ or biallelic del(1p32); or β2-microglobulin ≥5.5 mg/L with creatinine <1.2 mg/dL.", "40489728"),
  ("Traditional prognostic factors derived from older therapies no longer capture risk well in the era of triplet and quadruplet regimens.", "40489728"),
  ("EMN functional high risk: progression within 18 months of starting first-line therapy without high-risk cytogenetics, seen in about 20% of newly diagnosed patients.", "40926508"),
 ]),
 ("Treatment", [
  ("Transplant-eligible: quadruplet daratumumab or isatuximab with bortezomib, lenalidomide and dexamethasone, then ASCT and at least lenalidomide maintenance; selected standard-risk patients can delay transplant until first relapse.", "41494138 42613778"),
  ("Suitable transplant-ineligible patients should also be offered an anti-CD38 quadruplet. Frail transplant-ineligible patients receive a triplet: anti-CD38 antibody with lenalidomide-dexamethasone, or VRd.", "41494138 | 42613778"),
  ("Standard maintenance is lenalidomide with daratumumab or isatuximab; lenalidomide stops after 2 years in standard-risk patients, and bortezomib-lenalidomide is an option for high risk.", "42613778"),
  ("Relapsed or refractory disease should be offered triplet therapy or T-cell redirecting therapy. Major options are CAR T-cell therapy, bispecific antibodies, triplet regimens and belantamab mafadotin.", "41494138 | 42613778"),
  ("High-risk smoldering myeloma: daratumumab (3 years) may be offered.", "41494138 42613778"),
 ]),
 ("Precursor states: MGUS and smoldering myeloma", [
  ("Nearly 5% of adults have MGUS, with progression risk of 0.5%–1% per year (most patients have indolent disease).", "39960681"),
  ("MGUS must be distinguished from myeloma, AL amyloidosis and monoclonal gammopathy of clinical significance; test for M protein only when malignancy or MGCS is suspected.", "39960681"),
  ("Risk depends on immunoglobulin subtype, M-protein level and free light chain ratio; low-risk MGUS can defer marrow biopsy and imaging, whereas intermediate- and high-risk MGUS warrant marrow biopsy and bone imaging.", "39960681"),
  ("High-risk smoldering myeloma carries ≥50% risk of progression within 2 years; AQUILA made daratumumab the first approved therapy (PFS HR 0.49).", "42535861"),
  ("Management of smoldering myeloma should be risk-adapted: observation remains appropriate for some, early treatment for carefully selected high- and ultrahigh-risk patients.", "42535861"),
 ]),
])

chap("plc", "類澱粉沉積症與華氏巨球蛋白血症 AL amyloidosis & Waldenström", "", [
 ("AL amyloidosis", [
  ("AL amyloidosis is a clonal plasma cell disorder depositing immunoglobulin light-chain fragments; presentations include HFpEF, nephrotic syndrome, hepatic dysfunction and peripheral or autonomic neuropathy.", "41723627"),
  ("Diagnosis needs Congo red-positive tissue with apple-green birefringence plus proof that the amyloid is light chain; organ biopsy is unnecessary in 85% of patients.", "41723627"),
  ("Staging uses NT-proBNP, troponin and the difference between involved and uninvolved free light chains; 5-year survival across four stages is 82%, 62%, 34% and 20%.", "41723627"),
  ("First line: daratumumab, bortezomib, cyclophosphamide and dexamethasone, aiming for at least VGPR; consolidation options include pomalidomide, stem cell transplant and venetoclax.", "41723627"),
 ]),
 ("Waldenström macroglobulinemia", [
  ("Diagnosis: IgM monoclonal protein with ≥10% clonal lymphoplasmacytic cells in marrow; MYD88 L265P is present in >90% but not required.", "40095219"),
  ("Asymptomatic patients can be observed; rituximab monotherapy is inferior to combinations, and first line is chemoimmunotherapy (e.g. bendamustine-rituximab) or a covalent BTK inhibitor (e.g. zanubrutinib).", "40095219"),
  ("High-risk active WM features: older age, low albumin, high LDH, high β2-microglobulin and TP53 alterations; screen genetics at diagnosis and before therapy.", "40441983"),
 ]),
])

chap("vte", "血栓與抗凝 Thrombosis & anticoagulation", "Cancer-associated VTE · HIT · reversal", [
 ("Treatment", [
  ("Initial and maintenance treatment of cancer-associated VTE: LMWH, or a DOAC when gastrointestinal or genitourinary bleeding risk is not high and there are no strong drug interactions or absorption problems.", "35772465"),
  ("Treat for at least 6 months with LMWH or a DOAC.", "35772465"),
  ("ASCO 2023 added apixaban as a treatment option with a strong recommendation based on high-quality evidence.", "37075273"),
  ("ASH 2021 strongly recommends LMWH for initial treatment and conditionally recommends a DOAC for short-term treatment and LMWH or a DOAC for long-term treatment.", "33570602"),
 ]),
 ("Prophylaxis", [
  ("Do not give thromboprophylaxis to ambulatory patients on chemotherapy at low VTE risk (strong recommendation); LMWH or a DOAC can be used when VTE risk is high.", "33570602"),
  ("Hospitalized medical patients with cancer: thromboprophylaxis is conditionally recommended.", "33570602"),
  ("After major abdominopelvic cancer surgery: extended prophylaxis for 4 weeks with LMWH if bleeding risk is not high.", "35772465"),
  ("ASCO 2023 added apixaban or rivaroxaban as options for extended thromboprophylaxis after cancer surgery (weak recommendation).", "37075273"),
  ("Locally advanced or metastatic pancreatic cancer on anticancer therapy with low bleeding risk: primary prophylaxis with LMWH, rivaroxaban or apixaban.", "35772465"),
 ]),
 ("Heparin-induced thrombocytopenia", [
  ("HIT is caused by antibodies against heparin-modified PF4 and causes thrombocytopenia with high venous or arterial thrombosis risk.", "34535328"),
  ("Diagnose by clinical probability (4Ts score) plus anti-PF4/heparin antibodies, confirmed by a functional test if positive.", "34535328"),
  ("If suspected: stop heparin urgently, perform lower-limb Doppler, and start a non-heparin anticoagulant at therapeutic dose.", "34535328"),
  ("HIT history needing cardiac surgery: bivalirudin has the strongest data; limited intraoperative heparin re-exposure is low risk when functional assays are negative.", "42248416"),
 ]),
 ("Anticoagulant reversal", [
  ("Specific DOAC reversal agents are andexanet alfa for oral factor Xa inhibitors and idarucizumab for dabigatran.", "39029742"),
  ("Urgent warfarin reversal: four-factor PCC plus vitamin K, which removes the need for fresh frozen plasma.", "39586827"),
 ]),
])

chap("bh", "良性血液 Non-malignant hematology", "Iron deficiency · PNH · ITP · TTP · hemophilia · transfusion · HLH · aplastic anemia · thalassemia · AIHA · VWD · DIC", [
 ("Iron deficiency", [
  ("Iron deficiency is the most common micronutrient deficiency and progresses to anemia when untreated.", "42747316"),
  ("ASH 2026 prioritizes diagnosing iron deficiency irrespective of anemia, using population-specific serum ferritin thresholds, with separate guidance for persons with inflammation.", "42747316"),
 ]),
 ("Paroxysmal nocturnal hemoglobinuria", [
  ("PNH presents with intravascular hemolysis, bone marrow failure and thrombosis.", "43158024"),
  ("Classical PNH requires a GPI-AP-deficient population plus disease activity (complement-mediated intravascular hemolysis or thrombosis); a clone ≥1% by conventional flow cytometry is appropriate when interpreted in context.", "43158024"),
  ("Test by flow cytometry when two or more suggestive features are present or in associated conditions: DAT-negative hemolysis, unexplained venous thrombosis (especially atypical sites), aplastic anemia or MDS.", "42675626"),
  ("Prefer high-sensitivity flow cytometry on neutrophils and erythrocytes (lower limit of quantification 0.01%), and retest the clone annually.", "42675626"),
 ]),
 ("Immune thrombocytopenia", [
  ("ITP is still a diagnosis of exclusion based on clinical assessment, blood count and smear; platelet antibody and thrombopoiesis tests are supportive, not definitive.", "42660536"),
  ("Critical ITP bleeding (e.g. intracranial or hemodynamically unstable): combine high-dose corticosteroids, high-dose IVIG, platelet transfusion, tranexamic acid and a TPO receptor agonist (strong recommendations).", "41637560"),
  ("Urgent splenectomy is conditionally recommended when other treatments fail; recombinant factor VIIa is conditionally not recommended because of thrombosis risk.", "41637560"),
 ]),
 ("Thrombotic thrombocytopenic purpura", [
  ("TTP is a life-threatening thrombotic microangiopathy; ADAMTS13 activity is the diagnostic gold standard.", "42808878"),
  ("Suspected acute immune TTP: start plasma exchange, corticosteroids and caplacizumab immediately; with rituximab, this standard care was associated with 2.2% mortality versus 12.2% historically.", "42808878"),
  ("ISTH 2025: no change to immune TTP recommendations; congenital TTP in remission should receive ADAMTS13 replacement, preferably recombinant ADAMTS13 over fresh frozen plasma.", "40533296"),
 ]),
 ("Hemophilia", [
  ("ISTH 2024 strongly recommends prophylactic over episodic treatment for severe and moderately severe hemophilia A and B.", "39043543"),
  ("Acquired hemophilia A: isolated prolonged aPTT, low FVIII activity and a FVIII inhibitor (Bethesda or Nijmegen assay).", "42657325"),
  ("Treat bleeding with bypassing agents or recombinant porcine FVIII, consider emicizumab prophylaxis, eradicate the inhibitor with corticosteroids alone or with cyclophosphamide or rituximab, and follow for at least 2 years after remission.", "42657325"),
 ]),
 ("Transfusion thresholds", [
  ("RBC (AABB 2023): restrictive threshold of hemoglobin <7 g/dL for hemodynamically stable hospitalized adults, including those with hematologic or oncologic disorders; 8 g/dL may be used with cardiovascular disease or orthopedic surgery.", "37824153"),
  ("Platelets (AABB/ICTMG 2025): transfuse prophylactically below 10 × 10^9/L in non-bleeding patients receiving chemotherapy or allogeneic transplant, and below 20 × 10^9/L for lumbar puncture.", "40440268"),
  ("Prophylactic platelet transfusion is not recommended for non-bleeding adults undergoing autologous transplant or with aplastic anemia; interventional radiology thresholds are <20 × 10^9/L (low risk) and <50 × 10^9/L (high risk).", "40440268"),
 ]),
 ("Hemophagocytic lymphohistiocytosis", [
  ("Test for HLH in ICU patients with unexplained or disproportionate inflammation, especially with rapid deterioration; ≥5 of 8 HLH-2004 criteria supports the diagnosis.", "34605776"),
  ("Search thoroughly for triggers (infection, malignancy, autoimmune disease) and do not delay corticosteroids, particularly with organ dysfunction.", "34605776"),
  ("Etoposide-based protocols were the historical standard; refractory options include transplant, emapalumab, alemtuzumab, anakinra, ruxolitinib and tocilizumab.", "36349896"),
 ]),
 ("Severe aplastic anemia", [
  ("Rule out inherited marrow failure syndromes before choosing first-line therapy (2024 Delphi consensus).", "38669341"),
  ("ASTCT 2024: bone marrow graft and rabbit ATG preferred; the historical age-40 cut-off for upfront transplant is no longer endorsed.", "39307421"),
  ("Without a matched related donor, matched unrelated or haploidentical transplant is prioritized over immunosuppressive therapy in children and adults.", "39307421"),
 ]),
 ("Thalassemia and sickle cell disease", [
  ("Transfusion-dependent thalassemia (Indian pediatric guideline 2026): keep pre-transfusion hemoglobin 9.5–10.5 g/dL with leukodepleted red cells.", "42490030"),
  ("Start iron chelation after 10–20 transfusions or ferritin >1000 ng/mL, with deferasirox preferred first line; combine chelators if ferritin stays >2500 ng/mL or T2* MRI shows significant organ iron.", "42490030"),
  ("Sickle cell emergencies guideline (2025) gives 45 GRADE recommendations covering vaso-occlusive crisis, acute chest syndrome, transfusion and priapism.", "40439782"),
 ]),
 ("Autoimmune hemolytic anemia", [
  ("Warm AIHA (IgG autoantibodies reacting at body temperature) is the most frequent form at 60%-70% of cases; cold agglutinin disease (IgM autoantibodies usually reacting below 20°C, with strong complement activation) accounts for 20%-25%, and mixed AIHA and paroxysmal cold hemoglobinuria for 5%-10%.", "41347987"),
  ("In a patient with hemolytic anemia, the direct antiglobulin test is the cornerstone of AIHA diagnosis.", "39487134"),
  ("About 50% of warm AIHA is secondary: infections, lymphoproliferative disorders, systemic or organ-specific autoimmune diseases, congenital immunodeficiencies, hematopoietic stem-cell transplantation and drugs including immune checkpoint inhibitors.", "41347987"),
  ("Warm AIHA first line: corticosteroids with or without IVIG, transfusion for clinically significant anemia, prophylactic anticoagulation for severe hemolysis, and erythropoietin when marrow compensation (reticulocyte response) is inadequate; high-dose steroids and plasma exchange may be considered in severe cases.", "41347987"),
  ("Rituximab is now the preferred second-line option for relapsed or refractory warm AIHA, comparing favorably with splenectomy, which is increasingly reserved for later lines together with classic immunosuppressants.", "41347987"),
  ("Agents in development for refractory warm AIHA target B cells (e.g. parsaclisib, BTK inhibitors, ianalumab), plasma cells (bortezomib, daratumumab), spleen tyrosine kinase (fostamatinib) and the neonatal Fc receptor (nipocalimab).", "41347987"),
  ("Cold agglutinin disease is a clonal B-cell disorder of the bone marrow and a monoclonal gammopathy of clinical significance, to be distinguished from cold agglutinin syndrome secondary to other diseases; the cold agglutinin is usually IgM kappa encoded by IGHV4-34.", "41348049"),
  ("Hemolysis in CAD depends entirely on classical complement activation, whereas acrocyanosis and other cold-induced circulatory symptoms depend on the monoclonal agglutinin.", "41348049 42144314"),
  ("Established CAD therapies target either the pathogenic B-cell clone or the classical complement pathway, tailored to the clinical phenotype; patients needing therapy should be considered for clinical trials.", "41348049"),
  ("CADENZA (42 patients with hemoglobin ≤10 g/dL and no transfusion in the prior 6 months): the anti-C1s antibody sutimlimab met the composite endpoint (hemoglobin rise ≥1.5 g/dL without transfusion or prohibited CAD therapy) in 73% versus 15% with placebo, and normalized mean bilirubin by week 1.", "35687757"),
  ("A 2026 meta-analysis (239 patients) found a pooled mean hemoglobin rise of 2.53 g/dL and 81.1% transfusion avoidance with sutimlimab, but hemolysis recurred after stopping in every cohort with data, even after 2 to 4 years of treatment.", "43036899"),
 ]),
 ("Von Willebrand disease", [
  ("Type 1 (partial decrease) and type 3 (complete absence of VWF) are quantitative deficiencies; type 2 (2A, 2B, 2M, 2N) comprises qualitative defects.", "39054329"),
  ("Diagnose VWD when VWF levels are <30 IU/dL, or 30–50 IU/dL with a positive bleeding history; VWF activity >100 IU/dL has a high negative predictive value.", "39644046"),
  ("Test at baseline health where possible, because acute bleeding, anemia, pregnancy and medications change VWF levels; genetic testing helps define subtype and reproductive counseling but is not required for diagnosis.", "39644046"),
  ("Desmopressin 0.3 μg/kg IV or subcutaneously (maximum 20 μg) is usually effective in type 1 VWD and in some responsive type 2A/2M; it is contraindicated in type 3, in type 2B (worsening thrombocytopenia) and in children younger than 2 years, and needs free-water restriction with serial sodium checks.", "41201390"),
  ("Desmopressin responsiveness (2021 panel definition): VWF activity rises to more than 2 times baseline, with VWF and FVIII levels sustained above 0.50 IU/mL for at least 4 hours.", "41201390"),
  ("Major bleeding: dose VWF concentrate to peak FVIII and VWF activity of at least 0.80–1.00 IU/mL and keep troughs ≥0.50 IU/mL until hemostasis; antifibrinolytics are useful for minor mucosal bleeding such as epistaxis or heavy menstrual bleeding.", "41201390"),
  ("Recombinant VWF contains no FVIII, so co-administer recombinant FVIII for on-demand treatment when baseline FVIII is <0.4 IU/mL or unknown.", "41201390"),
  ("Major surgery (2021 guideline): keep both FVIII and VWF activity ≥0.50 IU/mL for at least 3 days postoperatively; minor surgery: raise VWF to ≥0.50 IU/mL and add tranexamic acid.", "41201390"),
  ("VWF concentrate prophylaxis is suggested for severe or frequent bleeding; in a phase 3 study, recombinant VWF prophylaxis cut the spontaneous annualized bleeding rate by 91% compared with on-demand therapy.", "41201390"),
  ("Neuraxial anesthesia: target VWF levels of ≥0.50–1.50 IU/mL (conditional recommendation, very low certainty); continue antifibrinolytic therapy for ≥10 to 14 days post partum.", "41201390"),
  ("A 2025 monitoring review of the ASH/ISTH/NHF/WFH 2021 guidelines (11 diagnostic and 12 management recommendations) found no new study that would change the direction or strength of any recommendation.", "40273329"),
 ]),
 ("Disseminated intravascular coagulation", [
  ("ISTH 2025 defines DIC as an acquired, life-threatening intravascular disorder in which systemic coagulation activation, dysregulated fibrinolysis and endothelial injury cause microthrombosis, progressing from an often asymptomatic early phase to hemorrhage and/or organ dysfunction.", "40216223"),
  ("The 2025 framework stages DIC as pre-DIC, early-phase DIC (laboratory abnormalities before symptoms) and overt DIC, with early-phase criteria tailored to the underlying disease, e.g. the sepsis-induced coagulopathy score in sepsis.", "40829630"),
  ("The revised overt DIC score keeps platelet count, PT-INR and fibrinogen, and scores D-dimer >3× the upper limit of normal as 2 points and >7× as 3 points; DIC is also classed as thrombotic (microthrombosis, organ dysfunction) or hemorrhagic (factor consumption, bleeding).", "40829630"),
  ("Classic ISTH overt DIC score, used only with a recognized underlying disease: platelets <50 × 10^9/L 2 points (50 to <100, 1 point), PT prolonged ≥6 s 2 points (3 to <6 s, 1 point), raised fibrin-related markers 2–3 points and low fibrinogen 1 point; ≥5 means overt DIC (rescore daily), <5 suggests non-overt DIC (repeat in 1–2 days).", "40474215"),
  ("Management rests on aggressive treatment of the underlying disorder plus substitution therapy for consumptive bleeding; no single drug has shown benefit in a randomized trial.", "40474215"),
  ("Tranexamic acid may be acceptable in early DIC with a fibrinolytic phenotype after trauma or childbirth; antithrombin and recombinant thrombomodulin, available only in some regions, are supported by Japanese guidelines for sepsis-induced DIC.", "40474215"),
  ("An ISTH survey (153 clinicians, 27 countries) found that only 28% used a formal DIC score, and first-line management relied mainly on fresh-frozen plasma (65%), platelets (38%) and cryoprecipitate (32%).", "41655787"),
 ]),
])

chap("cd", "Castleman 病與蘭格罕細胞組織球增生症 Castleman disease & Langerhans cell histiocytosis", "Unicentric and idiopathic multicentric Castleman disease · adult LCH", [
 ("Castleman disease", [
  ("Unicentric CD involves one enlarged lymph node region; multicentric CD involves several and may be POEMS-associated, HHV-8-associated or, in more than half of cases, idiopathic (iMCD), all driven by cytokines such as IL-6.", "40457814"),
  ("iMCD subtypes: TAFRO (thrombocytopenia, anasarca, fever, renal dysfunction/reticulin fibrosis, organomegaly; rapid cytokine storm resembling HLH or sepsis), idiopathic plasmacytic lymphadenopathy (polyclonal hypergammaglobulinemia, often with raised IgG4) and NOS.", "40457814"),
  ("Castleman-like nodal changes also occur in autoimmune disease, lymphoma and infection, so histology must be combined with clinical and laboratory findings to diagnose iMCD.", "40457814"),
  ("Meta-analysis (559 UCD, 1023 iMCD, 416 HHV-8+ MCD): HHV-8+ MCD had more constitutional symptoms (98.6% vs 46.6%) and splenomegaly (89.2% vs 48.2%) than iMCD; UCD had fewer abnormalities, though they were present in 20% of patients.", "38985311"),
  ("Unicentric CD: complete surgical resection is often curative and preferred; asymptomatic unresectable disease may be observed, siltuximab is considered when there is an inflammatory syndrome, and compressive disease may be made resectable with rituximab, steroids, radiotherapy or embolization.", "33284946"),
  ("Siltuximab (anti-IL-6) is first line for all iMCD subtypes, with tocilizumab when siltuximab is unavailable; manage refractory disease with guidelines and an expert center.", "40457814 37656441"),
  ("Phase 2 randomized trial (79 patients): siltuximab prolonged PFS versus placebo (median 14.5 months with placebo, not reached with siltuximab); in responders symptoms and CRP improved early, whereas lymph nodes, fibrinogen and IgG took months to normalize.", "35793409"),
  ("ACCELERATE registry (102 iMCD): siltuximab with or without steroids gave a 52% response versus 3% with corticosteroid monotherapy; cytotoxic chemotherapy (52% response) was used mostly in TAFRO and severe refractory disease.", "37656441"),
 ]),
 ("Langerhans cell histiocytosis in adults", [
  ("Adult LCH is a clonal hematopoietic neoplasm with MAPK-ERK pathway mutations, BRAF V600E in about 50%; incidence is estimated at 1 to 1.5 cases per million per year.", "35271698"),
  ("Characteristic features: upper-lobe nodular and cystic lung lesions in a smoker, central diabetes insipidus, and punched-out lytic lesions of flat bones; lesional histiocytes are CD1a- and langerin (CD207)-positive.", "35271698"),
  ("Stage with baseline vertex-to-toes FDG-PET/CT, brain MRI with sella views when pituitary involvement is suspected, and repeat FDG-PET 2–3 months into therapy; routine bone marrow biopsy is not needed unless cytopenias are unexplained, given frequent associated myeloid neoplasms.", "35271698"),
  ("Unifocal LCH: observation or local therapy (excision, intralesional steroids, radiation); single-system pulmonary LCH: stopping smoking, vaping and marijuana is first line and often the only intervention needed.", "35271698"),
  ("Multisystem or extensive multifocal LCH: cladribine, cytarabine, or vinblastine plus prednisone; brain parenchymal LCH: cladribine or cytarabine; refractory disease or end-organ dysfunction: BRAF or MEK inhibitors, with near-universal responses that persist while treatment continues.", "35271698"),
 ]),
])

chap("lung", "肺癌 Lung cancer", "NSCLC biomarkers, staging, driver-positive stage IV · SCLC", [
 ("Biomarker testing", [
  ("Molecular testing may use cytology samples; immunohistochemistry should not be used for EGFR testing.", "29355391"),
  ("Test ROS1 in all adenocarcinomas; NGS panels should also cover ERBB2, MET, BRAF, KRAS and RET.", "29355391"),
  ("ALK and ROS1 immunohistochemistry is an alternative to FISH; cell-free DNA can rule in targetable mutations when tissue is limited.", "29355391"),
  ("ASCO living guidelines (2026.3.0) give separate stage IV recommendations for NSCLC with and without driver alterations, updated by continuous systematic review.", "41632926 41632927"),
 ]),
 ("Staging (TNM 9th edition data)", [
  ("Spread through air spaces (STAS) was found in 22.9% of 4061 resected stage I NSCLC and predicted worse recurrence-free and overall survival independently of visceral pleural invasion.", "38508515"),
  ("IASLC recommends recording STAS as a histologic descriptor in the 9th edition TNM.", "38508515"),
  ("In the 9th edition database, EGFR-mutated tumors had better overall survival at every stage, ALK-positive tumors only at stage IV, and stage I KRAS-mutated tumors worse survival.", "40920144"),
 ]),
 ("Stage IV with driver alterations", [
  ("Common EGFR mutations: osimertinib monotherapy was the first-line standard; FLAURA2 (osimertinib plus chemotherapy) and MARIPOSA (amivantamab plus lazertinib) prolonged overall survival versus osimertinib alone.", "41174254"),
  ("Intensification benefits most in brain or liver metastases, L858R, TP53 co-mutation, high tumor burden or detectable ctDNA, at the cost of more grade ≥3 adverse events and discontinuations.", "41174254 40446181"),
  ("Asian experts advise steroid premedication, prophylactic anticoagulation and dose modification with amivantamab-lazertinib, and repeat NGS at progression on a combination regimen.", "40515576"),
  ("ALK-positive: CROWN at 7 years showed 7-year PFS of 55% with first-line lorlatinib versus 3% with crizotinib, and no new intracranial progression after the first 30 months on lorlatinib.", "42217582"),
 ]),
 ("Other driver alterations", [
  ("Clinically relevant NSCLC drivers with targeted therapies include EGFR, ALK, ROS1, BRAF V600E, MET exon 14 skipping, RET and NTRK fusions, HER2 alterations and KRAS G12C; NGS and liquid biopsy guide selection.", "41396253"),
  ("ROS1 fusions occur in about 2% of NSCLC, often in young never-smokers with frequent brain metastases; entrectinib, lorlatinib, repotrectinib, taletrectinib and zidesamtinib improve on crizotinib's intracranial activity and cover ROS1 G2032R.", "41294688"),
  ("KRAS G12C is the most common KRAS subvariant; sotorasib and adagrasib are approved, so far only as second-line therapy for metastatic disease.", "40799453"),
  ("MET alterations include exon 14 skipping, amplification, kinase-domain point mutations and protein overexpression, each requiring appropriate testing and patient selection.", "40200811"),
 ]),
 ("Small cell lung cancer", [
  ("Limited stage: concurrent platinum-etoposide chemoradiotherapy, then consolidation durvalumab for patients without progression.", "42618851"),
  ("Extensive stage: platinum-etoposide plus a PD-L1 inhibitor first line; maintenance lurbinectedin plus atezolizumab and second-line tarlatamab are options for selected patients.", "42618851"),
  ("Brain management emphasizes baseline MRI and surveillance, selective prophylactic cranial irradiation, stereotactic radiosurgery when appropriate, and neuroprotection during whole-brain radiotherapy.", "42618851"),
 ]),])

chap("br", "乳癌 Breast cancer", "Early breast cancer", [
 ("Axillary surgery", [
  ("Omit routine sentinel lymph node biopsy in women ≥50 years, postmenopausal, with a negative axillary ultrasound and a grade 1–2, ≤2 cm, HR-positive/HER2-negative cancer treated with breast-conserving therapy.", "40209128"),
  ("No axillary dissection for node-negative disease, or for one or two positive sentinel nodes with breast-conserving surgery and whole-breast radiotherapy.", "40209128"),
  ("After mastectomy for cN0 tumors ≤5 cm with one or two positive sentinel nodes, postmastectomy radiotherapy with regional nodal irradiation may replace axillary dissection.", "40209128"),
 ]),
 ("St Gallen 2025", [
  ("Key changes: wider use of hypofractionated and ultra-hypofractionated radiotherapy, platinum chemotherapy in triple-negative disease, biological risk markers to decide on anthracyclines, and immunotherapy in triple-negative and some ER-low tumors.", "41072918"),
  ("St Gallen 2025 also addresses genetic testing, oligometastatic disease, local-regional recurrence, neuropathy and sexual health in survivorship.", "41072918"),
 ]),
 ("Follow-up", [
  ("Follow-up consists of regular history, physical examination and mammography, in person or virtually; patients at high risk, such as locally advanced disease or residual disease after neoadjuvant chemotherapy, need closer surveillance.", "42462191"),
 ]),
])

chap("crc", "大腸直腸癌 Colorectal cancer", "", [
 ("Metastatic disease: first line by biomarker", [
  ("Untreated, initially unresectable disease: doublet chemotherapy should be offered, or triplet chemotherapy may be offered.", "36252154"),
  ("MSI-high/dMMR: pembrolizumab first line.", "36252154"),
  ("MSS/pMMR, RAS wild-type: chemotherapy plus anti-EGFR for left-sided tumors, chemotherapy plus anti-VEGF for right-sided tumors.", "36252154"),
  ("BRAF V600E after at least one prior line: encorafenib plus cetuximab.", "36252154"),
 ]),
 ("Metastatic disease: local therapy", [
  ("Selected peritoneal metastases: cytoreductive surgery with systemic chemotherapy; HIPEC is not recommended.", "36252154"),
  ("Resectable liver metastases: perioperative chemotherapy or surgery alone; SBRT may follow systemic therapy for liver oligometastases not suitable for resection, and SIRT is not routine.", "36252154"),
 ]),
 ("Stage II colon cancer: adjuvant therapy", [
  ("Adjuvant chemotherapy is not routine for stage II without high-risk features; T4 tumors should be offered it.", "34936379"),
  ("Other high-risk features (fewer than 12 nodes examined, perineural or lymphovascular invasion, poor differentiation, obstruction, perforation, BD3 tumor budding) may justify adjuvant chemotherapy.", "34936379"),
  ("dMMR/MSI tumors should not routinely receive adjuvant chemotherapy; if given because of high-risk features, use an oxaliplatin-containing regimen.", "34936379"),
 ]),
])

chap("ge", "胃食道癌 Gastroesophageal cancer", "Advanced disease", [
 ("First line by biomarker (ASCO 2026)", [
  ("Biomarker results (HER2, MMR/MSI, PD-L1, CLDN18.2) should be available as early as possible in unresectable or metastatic gastroesophageal cancer.", "41747202"),
  ("pMMR/MSS HER2-negative adenocarcinoma or squamous cell carcinoma with PD-L1 ≥1: immunotherapy with doublet chemotherapy; higher PD-L1 predicts more benefit.", "41747202"),
  ("Adenocarcinoma with PD-L1 <1 and CLDN18.2 positivity: zolbetuximab; dual PD-L1/CLDN18.2 positivity calls for shared decision-making.", "41747202"),
  ("pMMR/MSS HER2-positive gastric/GEJ adenocarcinoma: trastuzumab with doublet chemotherapy, adding pembrolizumab when PD-L1 ≥1.", "41747202"),
  ("dMMR/MSI-high: immunotherapy alone or with doublet chemotherapy; doublet chemotherapy alone without actionable biomarkers.", "41747202"),
 ]),
 ("Second line", [
  ("Options are ramucirumab plus paclitaxel, trastuzumab deruxtecan for HER2-positive gastric/GEJ adenocarcinoma, and immunotherapy for PD-L1 ≥1 esophageal squamous cell carcinoma after first-line chemotherapy without immunotherapy.", "41747202"),
 ]),
])

chap("hcc", "肝細胞癌 Hepatocellular carcinoma", "", [
 ("BCLC 2022 staging", [
  T(["BCLC stage", "Definition", "Treatment"], [
    ["0 Very early", "Solitary ≤2 cm, preserved liver function, PS 0", "Resection if transplant-eligible profile; otherwise ablation"],
    ["A Early", "Solitary any size, or ≤3 nodules each ≤3 cm; PS 0", "Resection, ablation or transplantation"],
    ["B Intermediate", "Multifocal beyond A; preserved liver function; PS 0", "Extended transplant criteria, TACE, or systemic therapy if diffuse/infiltrative"],
    ["C Advanced", "Vascular invasion or extrahepatic spread; PS ≤2", "Systemic therapy"],
    ["D End-stage", "PS >2 and/or impaired liver function without transplant option", "Best supportive care"],
  ], "34801630", "BCLC 2022 update"),
  ("Expected median survival is more than 5 years for BCLC 0/A, 2.5 years for B, 2 years for C and 3 months for D.", "34801630"),
  ("Liver decompensation (jaundice, ascites, encephalopathy) reflects non-preserved liver function regardless of Child-Pugh or MELD score.", "34801630"),
  ("Radiofrequency or microwave ablation is the preferred ablation technique; ablation of HCC ≤3 cm may be competitive with resection.", "34801630"),
 ]),
 ("Systemic therapy (ASCO 2024)", [
  ("First line for Child-Pugh A and ECOG 0–1: atezolizumab plus bevacizumab or durvalumab plus tremelimumab; sorafenib, lenvatinib or durvalumab if these are contraindicated.", "38502889"),
  ("After atezolizumab-bevacizumab: a TKI, ramucirumab (AFP ≥400 ng/mL), durvalumab-tremelimumab or nivolumab-ipilimumab; after durvalumab-tremelimumab: a TKI.", "38502889"),
  ("After sorafenib or lenvatinib: cabozantinib, regorafenib (if sorafenib tolerated), ramucirumab (AFP ≥400 ng/mL), nivolumab-ipilimumab or durvalumab, among others.", "38502889"),
  ("Use systemic therapy cautiously in Child-Pugh B disease.", "38502889"),
 ]),
])

chap("panc", "胰臟癌 Pancreatic cancer", "", [
 ("Stage-based approach", [
  ("80%–90% of patients present with locally advanced unresectable or metastatic disease.", "38769794"),
  ("Resectable disease: surgery then adjuvant chemotherapy, modified FOLFIRINOX if fit or gemcitabine-capecitabine or gemcitabine alone if not.", "38769794"),
  ("Fit patients with unresectable or metastatic disease: combination chemotherapy such as FOLFIRINOX or gemcitabine plus nab-paclitaxel.", "38769794"),
  ("ESMO 2025 updated first- and second-line recommendations after approval of first-line NALIRIFOX (nanoliposomal irinotecan).", "40287191"),
 ]),
 ("Biomarker testing and targeted therapy", [
  ("Test all treatment-eligible patients, germline and somatic, for MSI-high/dMMR, BRCA mutations and TRK alterations to select pembrolizumab, olaparib, larotrectinib or entrectinib.", "32755482"),
  ("RASolute-302: the pan-RAS(ON) inhibitor daraxonrasib roughly doubled median OS versus chemotherapy in second-line metastatic disease (13.2 versus 6.6 months).", "42571010"),
 ]),
])

chap("pros", "攝護腺癌 Prostate cancer", "Advanced disease", [
 ("Genomic testing", [
  ("All patients with metastatic prostate cancer should have both germline and somatic panel DNA sequencing, which guides PARP inhibitor use and family cascade testing.", "39787437"),
  ("Consider retesting if earlier results were negative or uninformative, using a metastatic biopsy or ctDNA when clinical status changes significantly.", "39787437"),
 ]),
 ("Hormone-sensitive disease", [
  ("A 2025 Korean Delphi consensus recommends ADT intensification regardless of volume, preferably with an androgen receptor pathway inhibitor, and not docetaxel alone with ADT when an ARPI is available.", "40897660"),
 ]),
 ("Castration-resistant disease (ASCO 2025)", [
  ("Continue ADT indefinitely; start somatic genetic testing and palliative care early, and give a bone-protective agent for bone metastases.", "40315400"),
  ("BRCA1/2 alterations without prior ARPI: ARPI plus PARP inhibitor; after prior ARPI: PARP inhibitor monotherapy.", "40315400"),
  ("After prior ARPI: docetaxel; after ARPI and docetaxel: 177Lu-PSMA-617 or cabazitaxel; radium-223 for symptomatic bone-only disease.", "40315400"),
  ("177Lu-PSMA-617 is endorsed by all major societies except ESMO for PSMA-positive mCRPC after ARPI and taxane, at 7.4 GBq every 6 weeks for up to six cycles with ADT.", "41979224"),
 ]),
])

chap("blad", "膀胱癌 Bladder cancer", "Urothelial carcinoma", [
 ("Muscle-invasive disease", [
  ("MIBC is about 25% of bladder cancer diagnoses and carries a mortality risk that has not changed much in decades.", "38661067"),
  ("IBCG 2026: radical cystectomy and trimodal therapy appear to have similar oncologic efficacy in contemporary retrospective comparisons.", "41724648"),
  ("Pure squamous cell carcinoma or adenocarcinoma: upfront cystectomy; other histologic subtypes: cisplatin-based neoadjuvant therapy before cystectomy, then risk-stratified adjuvant therapy.", "41724648"),
 ]),
 ("Non-muscle-invasive disease", [
  ("Recurrence and progression to MIBC drive long-term outcome in NMIBC, so AUA/SUO management is risk-stratified.", "42689553"),
  ("The 2026 AUA/SUO update revised NMIBC risk stratification and statements on intravesical therapy and BCG maintenance.", "42689553"),
 ]),
 ("Advanced disease", [
  ("EV-302 at 2.5 years: enfortumab vedotin plus pembrolizumab versus chemotherapy gave median OS 33.8 versus 15.9 months and PFS 12.5 versus 6.3 months, confirming it as first-line standard.", "40460988"),
 ]),
])

chap("rcc", "腎細胞癌 Renal cell carcinoma", "Metastatic clear cell", [
 ("Management (ASCO 2022)", [
  ("Confirm metastatic clear cell RCC by biopsy of the primary or a metastasis, and use IMDC risk criteria to guide treatment.", "35728020"),
  ("Cytoreductive nephrectomy may be offered to selected favorable- or intermediate-risk patients; asymptomatic low-burden disease after nephrectomy may be observed initially.", "35728020"),
  ("Favorable risk: an immune checkpoint inhibitor plus VEGFR TKI may be offered; intermediate or poor risk: a doublet (ICI-ICI or ICI plus VEGFR TKI).", "35728020"),
 ]),
])

chap("ov", "卵巢癌 Ovarian cancer", "Epithelial ovarian, tubal and peritoneal cancer", [
 ("Newly diagnosed advanced disease", [
  ("Suspected stage III–IV disease: evaluation by a gynecologic oncologist with CA-125, CT of abdomen and pelvis, and chest imaging; offer germline and somatic testing at diagnosis.", "39841949"),
  ("Primary cytoreductive surgery if fit and complete cytoreduction is likely; neoadjuvant platinum-taxane chemotherapy if complete cytoreduction is unlikely or perioperative risk is high, after histologic confirmation.", "39841949"),
  ("Interval cytoreduction after ≤4 cycles of neoadjuvant chemotherapy, then complete six cycles (optional bevacizumab); HIPEC may be offered at interval surgery for stage III with good PS and renal function.", "39841949"),
 ]),
 ("PARP inhibitors (ASCO living 2026)", [
  ("All newly diagnosed advanced patients need genetic testing, plus HRD tumor testing if BRCA-negative.", "42945508"),
  ("Frontline PARP inhibitor maintenance after platinum response for BRCA1/2-mutated or HRD-positive disease; olaparib plus bevacizumab if bevacizumab was given with first-line chemotherapy.", "42945508"),
  ("No PARP inhibitor maintenance for non-BRCA HRD-negative or early-stage disease; in recurrence, restrict it mainly to PARP-naïve BRCA-mutated patients responding to platinum, and avoid PARP inhibitor treatment monotherapy outside trials.", "42945508"),
  ("Monitor for MDS, AML and pulmonary complications.", "42945508"),
 ]),
 ("Recurrence (ASCO living 2026)", [
  ("Platinum-sensitive: platinum doublet (with PLD, paclitaxel or gemcitabine), optionally with bevacizumab followed by bevacizumab maintenance.", "42441925"),
  ("Platinum-resistant high-grade disease with validated FRα expression: mirvetuximab soravtansine (strong recommendation); other options include PLD, weekly or 3-weekly paclitaxel, bevacizumab with chemotherapy, or relacorilant with nab-paclitaxel.", "42441925"),
  ("Evidence is insufficient to recommend secondary cytoreduction or HIPEC routinely; secondary cytoreduction may be discussed in platinum-sensitive recurrence when complete gross resection is highly achievable.", "42441925"),
 ]),
])

chap("endo", "子宮內膜癌 Endometrial cancer", "", [
 ("Staging and molecular classification", [
  ("FIGO 2023 staging adds tumor biology (histologic subtype, lymphovascular space invasion and molecular classification) to refined anatomical factors.", "40744042"),
  ("TCGA showed molecular classification outperforms histology for prognosis; all patients should now have a tumor molecular profile and a lymph node assessment.", "41234151"),
  ("ESGO-ESTRO-ESP 2025 divides endometrial cancer into 4 risk categories with specific adjuvant treatment; standard therapy for stage I–III is surgery followed by radiotherapy as indicated.", "41234151"),
 ]),
])

chap("cx", "子宮頸癌 Cervical cancer", "", [
 ("Locally advanced disease", [
  ("Definitive concurrent chemoradiotherapy is standard; KEYNOTE-A18 supports pembrolizumab with chemoradiotherapy then maintenance for high-risk disease, while CALLA was negative.", "43230006"),
  ("OUTBACK showed no overall survival benefit from routine carboplatin-paclitaxel consolidation after chemoradiotherapy; INTERLACE supports induction chemotherapy before chemoradiotherapy in selected patients.", "43230006"),
 ]),
 ("Metastatic disease", [
  ("Survival has improved with checkpoint inhibitors (KEYNOTE-826, BEATcc, EMPOWER-Cervical 1), anti-angiogenic therapy and antibody-drug conjugates such as tisotumab vedotin.", "41590369"),
 ]),
])

chap("npc", "頭頸癌 Head and neck cancer", "HNSCC · nasopharyngeal carcinoma", [
 ("Head and neck squamous cell carcinoma", [
  ("KEYNOTE-689: perioperative pembrolizumab added to surgery and risk-adapted adjuvant therapy improved event-free survival in resectable locally advanced HNSCC without compromising surgery; the June 2025 FDA approval is limited to PD-L1 CPS ≥1.", "42992346"),
  ("Phase III trials adding PD-1/PD-L1 blockade to definitive chemoradiotherapy showed no meaningful survival benefit.", "42992346"),
 ]),
 ("Nasopharyngeal carcinoma, stage IB–III (CSCO–ASCO 2026)", [
  ("Definitive treatment uses image-guided IMRT with MRI-based target delineation and cisplatin-based concurrent chemoradiotherapy, with chemotherapy sequencing adapted to stage and biologic risk.", "43008242"),
  ("Preferred induction regimens are gemcitabine-cisplatin or docetaxel-cisplatin-fluorouracil; metronomic capecitabine is an adjuvant option for higher residual risk after chemoradiotherapy.", "43008242"),
  ("No recommendation for or against routinely adding a PD-1 inhibitor to induction-concurrent chemoradiotherapy, because overall survival data are immature.", "43008242"),
 ]),
 ("Nasopharyngeal carcinoma, recurrent or metastatic", [
  ("First line: platinum chemotherapy plus a PD-1 inhibitor, then PD-1 maintenance for up to 2 years.", "43008245"),
  ("Selected responders may receive oral maintenance chemotherapy or locoregional consolidation IMRT; isolated locoregional recurrence may be treated with salvage surgery or re-irradiation.", "43008245"),
 ]),
])

chap("mel", "黑色素瘤 Melanoma", "Cutaneous melanoma", [
 ("Surgery", [
  ("Excise with 1–2 cm margins; offer sentinel lymph node biopsy for thickness ≥1.0 mm, or ≥0.8 mm with additional histologic risk factors, for staging.", "39709737"),
 ]),
 ("Perioperative therapy", [
  ("ASCO 2023 recommends neoadjuvant pembrolizumab for resectable stage IIIB–IV disease. The 2024 European guideline also offers neoadjuvant ipilimumab plus nivolumab for macroscopic resectable disease.", "37579248 | 39709737"),
  ("Adjuvant nivolumab or pembrolizumab for resected stage IIB–C; for stage III anti-PD-1 or, if BRAF V600-mutated, dabrafenib plus trametinib.", "37579248 39709737"),
 ]),
 ("Advanced disease", [
  ("First line is anti-PD-1 alone or combined with anti-CTLA-4 or anti-LAG-3. ASCO prefers nivolumab plus ipilimumab followed by nivolumab over BRAF/MEK inhibitors.", "39709737 | 37579248"),
  ("BRAF V600-mutated disease with primary resistance to immunotherapy: BRAF/MEK inhibitors second line; tumor-infiltrating lymphocyte therapy is another second-line option.", "39709737"),
 ]),
])

chap("gct", "睪丸生殖細胞瘤 Testicular germ cell tumors", "", [
 ("Overview and treatment", [
  ("Germ cell tumors are the most common solid tumor in adolescent and young adult men; cure rates for advanced disease have risen from 25% in the 1970s to nearly 80%.", "37947355"),
  ("Inguinal orchiectomy is the main diagnostic procedure and cures most localized tumors; adjuvant treatment is for unfavorable risk factors or patients unable to follow surveillance.", "38958901"),
  ("Stage advanced disease or persistent markers after orchiectomy by IGCCCG prognostic group; BEP is the most recommended chemotherapy, with EP or VIP to avoid bleomycin in some patients.", "38958901"),
  ("Avoid delays and dose reductions; insufficient marker decline after each cycle predicts poor prognosis, and salvage uses TIP and/or high-dose chemotherapy in experienced centers.", "38958901"),
 ]),
])

chap("thy", "甲狀腺癌 Thyroid cancer", "Differentiated thyroid cancer (ATA 2025)", [
 ("ATA 2025 key changes", [
  ("Care follows the DATA framework: Diagnosis, risk/benefit Assessment, Treatment decisions and response Assessment.", "41173539"),
  ("New emphases: wider molecular diagnostics, refined risk stratification, more active surveillance and lobectomy, ablative procedures, and selective external beam radiation or chemoradiotherapy.", "41173539"),
  ("Surveillance is de-escalated for low-risk patients, and the concept of complete remission is introduced.", "41173539"),
 ]),
])

chap("net", "神經內分泌腫瘤與肉瘤 Neuroendocrine neoplasms & sarcoma", "NEN · soft tissue sarcoma · GIST", [
 ("Neuroendocrine neoplasms", [
  ("NENs account for about 2% of US malignancies and are divided into well-differentiated neuroendocrine tumors and poorly differentiated neuroendocrine carcinomas.", "37568540"),
  ("Diagnosis combines clinical suspicion or incidental imaging with hormonal or non-hormonal markers (serotonin, urine 5-HIAA, gastrin, VIP) and histology.", "37568540"),
  ("Treatment beyond resection includes mTOR and VEGF-targeted agents and peptide receptor radionuclide therapy.", "37568540"),
 ]),
 ("Soft tissue sarcoma and GIST", [
  ("Localized extremity or trunk sarcoma: preoperative conventionally fractionated conformal radiotherapy followed by surgery is preferred, with evaluation at expert sarcoma centers (ESTRO 2026).", "41999923"),
  ("Chemotherapy is ineffective in GIST; tyrosine kinase inhibitors, starting with imatinib in 2001, are used in neoadjuvant, adjuvant and long-term settings.", "35283299"),
 ]),
])

chap("rst", "少見實體腫瘤 Rare solid tumors", "Biliary tract cancer · anal cancer · pleural mesothelioma · thymic epithelial tumors", [
 ("Biliary tract cancer", [
  ("Classify cholangiocarcinoma as intrahepatic, perihilar or distal at the multidisciplinary meeting, and plan biopsies so that tissue remains for molecular profiling.", "37770126"),
  ("Staging: multiphasic contrast CT of chest, abdomen and pelvis for every cholangiocarcinoma; add contrast MRI with MRCP for perihilar and intrahepatic tumors; FDG-PET/CT is recommended to look for nodal and distant metastases.", "37770126"),
  ("Suspected operable distal cholangiocarcinoma: combine EUS and ERCP to obtain tissue, starting with standalone EUS when the patient is not jaundiced; palliate distal obstruction with a fully covered self-expanding metal stent, not a plastic stent.", "37770126"),
  ("Perihilar cholangiocarcinoma should not have endotherapy before review at an HPB center; liver transplantation gives long-term disease-free survival in selected perihilar tumors under 3 cm with chronic liver disease (usually PSC) and no extrahepatic spread.", "37770126"),
  ("R0 resection is the only cure; routine neoadjuvant chemotherapy for resectable disease is not recommended, resected patients should be considered for 24 weeks of adjuvant capecitabine, and adjuvant chemoradiotherapy may be discussed after R1 resection of extrahepatic cholangiocarcinoma or gallbladder cancer.", "37770126"),
  ("BILCAP (447 resected patients): capecitabine 1250 mg/m² twice daily on days 1–14 of 21-day cycles for eight cycles gave median OS 51.1 versus 36.4 months with observation; the intention-to-treat comparison missed significance (HR 0.81, p=0.097) whereas the per-protocol analysis reached it (HR 0.75).", "30922733"),
  ("Test tissue with broad DNA and RNA next-generation sequencing for targetable alterations at diagnosis, at any stage; plasma liquid biopsy is generally reserved for when tissue is unavailable.", "42874012"),
  ("HER2 alterations are found in roughly 5%–10% of biliary tract cancers, more often in extrahepatic cholangiocarcinoma and gallbladder cancer; HER2 immunohistochemistry appears best scored with gastric cancer criteria.", "39864891"),
  ("First line for pMMR/MSS advanced disease: gemcitabine–cisplatin plus an immune checkpoint inhibitor (durvalumab or pembrolizumab), with no clinical, molecular, efficacy or toxicity reason to prefer either agent.", "42874012 39864891"),
  ("TOPAZ-1 (685 patients): durvalumab with gemcitabine 1000 mg/m² and cisplatin 25 mg/m² on days 1 and 8 every 3 weeks for up to eight cycles, then durvalumab maintenance, gave median OS 12.9 versus 11.3 months (HR 0.76) and 24-month OS 23.6% versus 11.5%.", "38823398"),
  ("KEYNOTE-966 (1069 patients): adding pembrolizumab to cisplatin–gemcitabine lengthened median OS from 10.9 to 12.7 months (HR 0.83).", "39864891"),
  ("Triplet chemotherapy (mFOLFIRINOX, cisplatin–gemcitabine–nab-paclitaxel) was not better than cisplatin–gemcitabine and added toxicity; cisplatin–gemcitabine–S1 improved response and OS in the Japanese phase III MITSUBA trial.", "39864891"),
  ("Pembrolizumab monotherapy is an option for dMMR/MSI-H advanced disease; after first-line progression with no biomarker, FOLFOX with active symptom control, or active symptom control alone, is recommended.", "42874012"),
  ("Biomarker-directed later-line therapy is recommended for dMMR/MSI-H, IDH1 mutation, FGFR2 fusion or rearrangement, BRAF V600E, HER2 overexpression, and RET, NTRK1/2/3 or NRG1 fusions.", "42874012"),
  T(["Target", "Agent (trial)", "ORR", "Median PFS"], [
    ["FGFR2 fusion", "Pemigatinib (FIGHT-202)", "37.0%", "7.0 months"],
    ["FGFR2 fusion", "Futibatinib (FOENIX)", "42%", "9.0 months"],
    ["HER2-positive", "Zanidatamab (HERIZON-BTC-01)", "41.3%", "5.5 months"],
    ["HER2 IHC 3+", "Trastuzumab deruxtecan (DESTINY-PanTumor02)", "56.3%", "4.6 months"],
    ["HER2-positive", "Tucatinib–trastuzumab (SGNTUC-019)", "46.7%", "5.5 months"],
    ["HER2-mutated", "Neratinib (SUMMIT)", "16%", "2.8 months"],
  ], "39864891", "Phase II data in previously treated advanced biliary tract cancer (ESMO 2025 interim update)"),
  ("ESMO recommends futibatinib or pemigatinib for FGFR2 fusions or rearrangements after at least one prior line, zanidatamab or trastuzumab deruxtecan for pretreated HER2-positive disease, entrectinib, larotrectinib or repotrectinib for NTRK fusions, and selpercatinib for RET fusions.", "39864891"),
 ]),
 ("Anal cancer", [
  ("Anal squamous cell carcinoma is HPV-related in about 80%–85% of cases (mostly HPV16) and accounts for 2% of gastrointestinal cancers; risk is higher with HIV, HPV-related gynecological cancer or precancer, solid organ transplant, autoimmune disease, older age, female sex and smoking.", "41653360"),
  ("Stage with pelvic MRI for local extent and chest–abdominal CT for distant spread; FDG-PET/CT may help radiotherapy planning but does not replace CT, and HIV testing is part of the workup.", "41653360"),
  ("Stage I–III: definitive chemoradiation with mitomycin plus a fluoropyrimidine (5-FU or capecitabine) is recommended; cisplatin–5-FU is an alternative and is preferred with immunosuppression because of mitomycin myelosuppression.", "39680825 40023252"),
  ("Avoid cisplatin with renal dysfunction, significant neuropathy or hearing loss and do not substitute carboplatin; routine induction chemotherapy before, or extra chemotherapy after, chemoradiation is not recommended.", "39680825"),
  ("SEOM schedule: 5-FU 1000 mg/m²/day on days 1–4 and 29–32 with mitomycin 12 mg/m² on day 1 (or 10 mg/m² on days 1 and 29) and 50.4 Gy, rising to 55–59 Gy in locally advanced disease; capecitabine 825 mg/m² twice daily on radiotherapy days can replace 5-FU.", "41653360"),
  ("ASTRO: IMRT-based treatment covering the primary, anal canal, rectum and mesorectal, presacral, iliac, obturator and inguinal nodes, with 4500–5940 cGy in 25–33 fractions to the primary, 5040–5400 cGy in 28–30 fractions to involved nodes and 3600–4500 cGy in 20–30 fractions electively; keep treatment breaks to a minimum.", "40023252"),
  ("Select early-stage patients may be treated with local excision alone; for T1 anal margin tumors, excision aims for a histological margin greater than 1 mm without harming the sphincter.", "40023252 41653360"),
  ("Tumors regress slowly, so assess response at 3 and 6 months from the start of chemoradiation; in ACT II, 72% of patients without complete response at 11 weeks reached it by 26 weeks, so persistent non-progressing disease at 3 months can be observed.", "41653360"),
  ("Confirm residual or recurrent tumor histologically before abdominoperineal resection, which is reserved for salvage and yields 5-year OS of 30–60%.", "41653360"),
  ("Metastatic first line: carboplatin AUC 5 on day 1 with paclitaxel 80 mg/m² on days 1, 8 and 15 every 28 days; in InterAACT it matched cisplatin–5-FU for response but gave longer OS (20 versus 12.3 months) with fewer serious adverse events.", "41653360"),
  ("POD1UM-303/InterAACT-2: retifanlimab added to carboplatin–paclitaxel improved median PFS (9.3 versus 7.4 months, HR 0.63) and response (55.8% versus 44.2%), with an OS trend (29.2 versus 23.0 months) on immature data.", "41653360"),
  ("People with HIV have up to 100-fold higher anal cancer risk; the German-Austrian guideline screens MSM and transgender women with HIV from age 35 and all people with HIV from age 45 with inspection, digital anorectal exam and anal cytology, referring ASC-US or worse for high-resolution anoscopy.", "40320909"),
  ("ANCHOR showed lower anal cancer risk when high-grade squamous intraepithelial lesions are treated rather than watched, and every society that addressed HSIL treatment recommends it.", "41653360 40019005"),
 ]),
 ("Pleural mesothelioma", [
  ("Pleural mesothelioma is the most common type, about 85% of mesotheliomas.", "42607715"),
  ("IMIG 2023 pathology guidance: separate epithelioid, biphasic and sarcomatoid types, grade epithelioid tumors, and use BAP1 and MTAP immunostains and FISH for CDKN2A homozygous deletion to tell mesothelioma from benign mesothelial proliferations.", "38586983"),
  ("The 9th edition TNM puts quantitative pleural and fissural thickness into the T descriptors and drops qualitative features that CT cannot reliably show, such as endothoracic fascia invasion.", "40956163"),
  ("CheckMate 743 (605 patients): first-line nivolumab 3 mg/kg every 2 weeks plus ipilimumab 1 mg/kg every 6 weeks for up to 2 years improved median OS over platinum–pemetrexed (18.1 versus 14.1 months, HR 0.74), with similar grade 3–4 treatment-related adverse events (30% versus 32%).", "33485464"),
  ("At 3-year follow-up, OS was 23% versus 15% with benefit across histologies; response rates were similar (40% versus 44%), but 28% versus 0% of responders were still responding.", "35124183"),
  ("Phase 3 trial in Canada, Italy and France (440 patients): pembrolizumab 200 mg every 3 weeks added to platinum–pemetrexed improved median OS (17.3 versus 16.1 months, HR 0.79) and 3-year OS (25% versus 17%), with more grade 3–4 treatment-related adverse events (27% versus 15%).", "37931632"),
  ("MARS 2 (335 patients with resectable disease): extended pleurectomy decortication plus chemotherapy gave shorter survival than chemotherapy alone (median 19.3 versus 24.8 months) and more serious adverse events (incidence rate ratio 3.6).", "38740044"),
  ("Surgery is still considered only for carefully selected patients within multimodality care, weighing histology, stage, performance status and institutional expertise.", "42607714"),
 ]),
 ("Thymic epithelial tumors", [
  ("Thymic epithelial tumors are the commonest anterior mediastinal tumors: thymoma about 50%, thymic carcinoma 14%–22% and thymic neuroendocrine tumors 2%–5%; 5-year survival is about 78% for thymoma versus 30% for thymic carcinoma.", "38881809"),
  ("Thymomas are WHO types A, AB, B1, B2 and B3 and seldom spread to lymph nodes or outside the chest, whereas thymic carcinomas can metastasize to nodes and distant organs.", "38881809"),
  ("30% to 50% of patients have at least one autoimmune condition, most often myasthenia gravis, then pure red cell aplasia and Good's syndrome; these may persist or even first appear after thymectomy.", "40983285"),
  ("About 20%–30% of thymoma patients develop myasthenia gravis, nearly all AChR antibody-positive; thymoma-associated myasthenia is mostly generalized and more refractory, and worsening symptoms may herald recurrence.", "42322024"),
  ("Contrast chest CT is the imaging of choice; resection should be considered for every thymoma regardless of myasthenia status, and minimally invasive surgery appears as effective as sternotomy in early-stage disease.", "42322024"),
  ("A suspected resectable thymoma needs no surgical or transpleural biopsy because of the seeding risk; complete resection of tumor, residual thymus and perithymic fat is the key prognostic factor.", "38881809"),
  T(["Setting", "Postoperative radiotherapy"], [
    ["Stage I, R0, no capsular invasion", "Not recommended"],
    ["Stage III thymoma (macroscopic invasion of neighboring organs) or incompletely resected thymoma", "Recommended"],
    ["Resected thymic carcinoma (higher recurrence risk)", "Recommended for local control, except stage I R0"],
    ["Dose: clear or close margins", "45–50 Gy"],
    ["Dose: microscopically positive margins", "54 Gy"],
    ["Dose: gross residual disease", "60–70 Gy (1.8–2 Gy per fraction)"],
  ], "38881809", "Adjuvant chemotherapy has not shown benefit in resected thymoma"),
  ("Follow resected thymoma with chest CT every 6 months for 2 years, then yearly for a total of 10 years.", "38881809"),
  ("Locally advanced thymoma not completely resectable: induction chemotherapy, surgery and postoperative radiotherapy; unresectable stage IIIB disease should receive concurrent cisplatin–etoposide chemoradiation when feasible, with radiotherapy doses of 60 Gy.", "38881809"),
  ("Advanced disease: carboplatin–paclitaxel is the preferred regimen, used especially in thymic carcinoma, while CAP (cyclophosphamide, doxorubicin, cisplatin) is preferred in thymoma; in pooled thymoma data, anthracycline plus platinum gave higher response than platinum without anthracycline (69.4% versus 37.8%).", "38881809"),
  ("No standard second line exists; options include sunitinib (response 26% in thymic carcinoma), everolimus and pemetrexed, plus pembrolizumab for thymic carcinoma.", "38881809"),
  ("PD-1/PD-L1 inhibitors produce 20%–30% responses in thymic carcinoma but carry a more than 50% risk of severe immune-related adverse events.", "41969435"),
  ("MARBLE phase 2 (48 untreated patients with advanced thymic carcinoma in Japan): atezolizumab with carboplatin AUC 6 and paclitaxel 200 mg/m² every 3 weeks gave a 56% response rate, with grade ≥3 neutropenia in 56% and febrile neutropenia in 23%.", "40049197"),
 ]),
])

chap("rst2", "少見實體腫瘤 II Rare solid tumors II", "Cutaneous squamous cell carcinoma · Merkel cell carcinoma · uveal melanoma · gestational trophoblastic disease", [
 ("Cutaneous squamous cell carcinoma", [
  ("Invasive cutaneous SCC accounts for 20% of skin cancers in white populations; the 2026 European guideline sorts it into easy-to-treat (the vast majority) and difficult-to-treat tumors, and grades common primary tumors as low or higher risk of recurrence or metastasis.", "42248744"),
  ("Five difficult-to-treat groups are proposed: groups 1 and 2 are common tumors made complex by tumor or patient factors or multiplicity, group 3 is locally advanced disease, and groups 4 and 5 have locoregional or distant metastases.", "42248744"),
  ("Diagnosis rests on clinical and dermatoscopic features and is always confirmed histologically; staging then uses examination and imaging when indicated, with AJCC8 or the Brigham and Women's Hospital system, and prevention relies on oral nicotinamide and sun protection.", "42248744"),
  ("Common primary tumors: excision with postoperative margin assessment or micrographically controlled surgery, aiming for clear histological margins; radiotherapy is considered when the patient or tumor is not suited to surgery.", "42263355"),
  ("Locally advanced or metastatic disease not amenable to curative surgery or radiotherapy: anti-PD-1 therapy is first line (cemiplimab is the EMA-approved agent); second-line options are trials, cetuximab combined with anti-PD-1, chemotherapy or radiotherapy.", "42263355"),
  ("EMPOWER-CSCC-1: cemiplimab (3 mg/kg every 2 weeks or 350 mg every 3 weeks) gave a 47.2% response rate in 193 patients at 42.5 months, with estimated 12-month duration of response 88.3%, median PFS 26.0 months and serious grade ≥3 adverse events in 31.1%.", "39245360"),
  ("Neoadjuvant phase 2 trial (79 patients, resectable stage II–IV M0): up to four doses of cemiplimab 350 mg every 3 weeks before surgery produced pathological complete response in 51% and major response in 13% on central review, with grade ≥3 adverse events in 18%.", "36094839"),
  ("At a median follow-up of 18.7 months, estimated 12-month event-free survival was 89%, and none of the 40 patients with pathological complete response had recurred.", "37875144"),
  ("C-POST (415 patients after surgery and postoperative radiotherapy): adjuvant cemiplimab 350 mg every 3 weeks for 12 weeks, then 700 mg every 6 weeks, for up to 48 weeks cut recurrence or death versus placebo (HR 0.32; 24-month DFS 87.1% versus 64.1%), with grade ≥3 adverse events in 23.9% versus 14.2%. The 2026 European guideline asks for tumor board discussion before adjuvant cemiplimab.", "40454639 | 42263355"),
  ("C-POST high-risk features: extracapsular extension with the largest node ≥20 mm, three or more involved nodes, in-transit metastases, T4 tumor with bone invasion, perineural invasion, or local recurrence with at least one more risk feature.", "40454639"),
  ("Kidney transplant recipients (phase I, twelve patients): after switching to an mTOR inhibitor with pulsed prednisone, cemiplimab 350 mg every 3 weeks caused no kidney rejection and produced responses in 5 of 11 evaluable patients (46%); one death from angioedema and anaphylaxis was attributed to the mTOR inhibitor switch.", "38252908"),
 ]),
 ("Merkel cell carcinoma", [
  ("Merkel cell carcinoma is a rare neuroendocrine skin cancer (under 1% of skin malignancies); risk factors are older age, UV exposure, male sex, immunosuppression (HIV, hematologic cancers, organ transplant) and Merkel cell polyomavirus, and virus-positive tumors carry a better prognosis than UV-induced ones.", "35732101"),
  ("At diagnosis 26% have nodal involvement and 8% distant metastases; 5-year OS ranges from 48% to 63%.", "35732101"),
  ("Pathology: small-cell neuroendocrine morphology with CK20 positivity (membranous or paranuclear dot-like) and TTF-1 negativity; fewer than 10% are CK20-negative, usually with high mutational burden and no polyomavirus, and rare TTF-1- or CK7-positive cases need cautious interpretation.", "35732101 38796285"),
  ("Staging: ultrasound of regional nodes for clinical stage I–II and CT of chest, abdomen and pelvis (plus head and neck for head and neck primaries); whole-body FDG-PET/CT is preferred over contrast CT when available.", "38796285"),
  ("SLNB is recommended for all patients without clinically detectable nodes or distant metastases, done with surgery of the primary; it is less reliable with immunosuppression, head, neck or midline trunk primaries and aberrant lymphatic drainage.", "35732101 38796285"),
  ("Primary tumor: wide local excision with 1–2 cm margins (0.5–1.0 cm acceptable with adjuvant RT); adjuvant RT of 50–60 Gy to the tumor bed for tumors ≥1 cm or stage ≥IB, observation only for stage IA at referral centers, and definitive RT when excision is not feasible.", "38796285"),
  ("ESTRO guideline: definitive RT 60 Gy in 30 fractions; postoperative RT at least 50 Gy in 25 fractions with a margin of at least 3 cm around the surgical bed, starting within 8 weeks of surgery; postoperative RT may be omitted for stage I tumors excised with margins over 1 cm and negative histological margins.", "43170117"),
  ("Nodes: after a positive SLNB, adjuvant RT alone or with completion dissection after MDT review (ESTRO favors nodal RT over dissection); clinically positive, multiple or extranodal-extension nodes need dissection plus postoperative RT, or definitive RT if inoperable.", "38796285 43170117"),
  ("Concurrent systemic therapy with RT is not recommended; palliative RT with 24 Gy in 3 fractions over one week controls oligometastatic disease well, and a single 8 Gy fraction gave a 94% response rate in one series.", "43170117"),
  ("Advanced disease: anti-PD-(L)1 antibodies (avelumab, pembrolizumab, retifanlimab, nivolumab) are first line, being more effective and safer than chemotherapy; palliative RT or chemotherapy is for contraindications or immunotherapy failure.", "38796285"),
  ("JAVELIN Merkel 200: avelumab gave a 33.0% response rate after chemotherapy (median duration 40.5 months) and 39.7% first line (median OS 20.3 months); in the expanded access program (494 patients) the response rate was 46.7%.", "38796285"),
  ("Follow-up every 3–6 months for 3 years, every 6 months to year 5, then a yearly skin check for life; relapse risk peaks in the first 2–3 years, and routine cross-sectional imaging may be offered to higher-risk patients.", "38796285"),
 ]),
 ("Uveal melanoma", [
  ("Uveal melanoma is the commonest primary intraocular cancer in adults, with US incidence of about five to six per million per year and median age 60 at diagnosis.", "41514630"),
  ("Plaque brachytherapy, proton therapy or enucleation controls the primary in more than 90%, yet 40% or more eventually develop distant metastases, most often in the liver.", "36600005"),
  ("Class 2 gene expression profile lowered 5-year metastasis-free survival (52.1% versus 92.3% for class 1); adding PRAME status separates high risk (class 2, PRAME-positive: 44.8%) from low risk (class 1, PRAME-negative: 95.6%).", "41514630"),
  T(["Risk", "Imaging interval", "Modality"], [
    ["Intermediate", "Every 3–6 months for 5 years, then yearly to at least 10 years from diagnosis", "Contrast MRI abdomen preferred over CT or liver ultrasound; add chest CT, possibly less often"],
    ["High", "Every 3–6 months in years 1–5, every 6–12 months in years 6–10; imaging beyond 10 years may be considered", "Contrast MRI abdomen preferred over CT; CT or MRI preferred over ultrasound; add chest CT"],
    ["All risk groups", "—", "No routine PET/CT or surveillance labs; CT or MRI instead of ultrasound with hepatic steatosis or large body habitus"],
  ], "41514630", "North American Delphi consensus 2025; no consensus was reached for low-risk patients"),
  ("Once metastases are found, median OS is about 1 year and 2-year survival only 8%.", "40794619"),
  ("Tebentafusp, a gp100-targeting T-cell receptor fused to an anti-CD3 effector, improved 1-year OS over investigator's choice in 378 untreated HLA-A*02:01-positive patients (73% versus 59%, HR 0.51), with 6-month PFS 31% versus 19%.", "34551229"),
  ("Final 5-year analysis: median OS 21.6 versus 16.9 months (HR 0.67) and 5-year OS 16% versus 8%, with benefit even for tumors ≥10 cm or best response of progression; undetectable baseline ctDNA or a ≥50% ctDNA fall by week 9 went with longer survival.", "42162665"),
  ("Pooled safety (410 patients): cytokine release syndrome in 88% (grade 3–4 in 2%) and acute skin reactions in 92%, usually within 1–2 days of infusion and fading with repeated dosing; 2% stopped for toxicity.", "40938927"),
  ("A propensity-weighted comparison favored tebentafusp over first-line nivolumab plus ipilimumab (HR 0.52; 1-year OS 73% versus 50%).", "38048850"),
  ("French consensus 2025: workup includes liver biopsy and imaging, ctDNA and high-definition HLA typing; limited liver disease suits local therapy (surgery, isolated hepatic perfusion, chemoembolization); tebentafusp is standard for HLA-A*02:01-positive patients, while HLA-A*02:01-negative extensive disease goes to trials, percutaneous hepatic perfusion or checkpoint inhibitors.", "40628555"),
  ("FOCUS (melphalan/hepatic delivery system 3.0 mg/kg ideal body weight every 6–8 weeks for up to six cycles; 91 treated): response 36.3%, median PFS 9 months and median OS 20.5 months, with serious thrombocytopenia in 15.8% and neutropenia in 10.5%.", "38704501"),
  ("CHOPIN (76 patients with liver-only or liver-dominant disease): adding four doses of ipilimumab 1 mg/kg plus nivolumab 3 mg/kg to two percutaneous hepatic perfusions raised 1-year PFS from 15.8% to 54.7% (HR 0.34), with grade 3–4 treatment-related adverse events in 82% versus 41%.", "41785896"),
 ]),
 ("Gestational trophoblastic disease", [
  ("GTD spans premalignant partial and complete mole through malignant invasive mole, choriocarcinoma, PSTT and ETT; GTN follows 13%–20% of complete and 0.5%–5% of partial moles and is detected by a plateauing or rising hCG.", "40631439"),
  ("Mole risk doubles in teenagers and women over 35 and rises 5–7-fold after 40; p57 immunostaining separates complete mole (no maternal genome expression) from partial mole, and STR genotyping gives a precise diagnosis.", "40631439"),
  ("Evacuation: suction curettage (7–12 cannula), ideally ultrasound-guided, with oxytocin infusion and Rh immune globulin for Rh-negative women; no routine second curettage; hysterectomy is an alternative when childbearing is complete, whereas medical induction and hysterotomy are not recommended.", "40631439"),
  ("Prophylactic chemotherapy lowers post-molar GTN by 3%–8% but is reserved for much higher than usual risk or when hCG follow-up is not possible.", "40631439"),
  ("Check hCG every 1–2 weeks after evacuation; after normalization, a single confirmatory test at 1 month suffices for partial mole, while complete mole needs monthly testing for 6 months; hormonal contraception is safe during follow-up.", "40631439"),
  ("FIGO post-molar GTN: hCG plateau over four values across 3 weeks or more (days 1, 7, 14, 21), hCG rise over three consecutive weekly values across at least 2 weeks (days 1, 7, 14), or choriocarcinoma histology.", "40631439"),
  ("Count lung metastases on chest radiograph for scoring (on CT only lesions ≥1 cm count); lung metastases ≥1 cm prompt brain MRI and pelvic and abdominal imaging, which are also needed for choriocarcinoma, PSTT or ETT.", "40631439"),
  ("The FIGO/WHO prognostic score defines low risk as ≤6 and high risk as above 6; a score of 13 or more, usually with liver, brain or extensive metastases, is ultra-high risk.", "40631439"),
  ("Low risk: single-agent methotrexate (e.g. 50 mg IM on days 1, 3, 5 and 7 with folinic acid 15 mg, every 2 weeks) or actinomycin-D (1.25 mg/m² pulse every 2 weeks); actinomycin-D had higher complete remission in meta-analysis (80.2% versus 65.1%) but more side effects.", "40631439"),
  ("About 30% of low-risk patients become resistant; switching from methotrexate to actinomycin-D gives 76%–87% response, avelumab (53% complete response) is not standard salvage, and 2–3 consolidation cycles after hCG normalization reduce relapse.", "40631439"),
  ("Score 5–6 with metastases, choriocarcinoma or pretreatment hCG ≥411 000 IU/L (≥149 000 IU/L with metastases or choriocarcinoma) predicts single-agent failure, so start multi-agent chemotherapy.", "40631439"),
  ("High risk: multi-agent chemotherapy, most often EMA-CO; about 20% fail EMA-CO but most are salvaged, and OS now exceeds 96%.", "40631439"),
  ("Ultra-high risk: gentle induction with etoposide 100 mg/m² and cisplatin 20 mg/m² on days 1–2 weekly for 1–3 weeks avoids early death from tumor collapse; EP/EMA or another more intensive regimen may work better than EMA-CO with liver metastases, and four consolidation cycles should be considered.", "40631439"),
  ("Brain metastases: raise the methotrexate infusion to 1 g/m², with intrathecal methotrexate 12.5 mg in some centers; whole-brain RT is not recommended. After failure of EP/EMA or TE/TP, PD-1 inhibitors give complete responses above 70% and are recommended before high-dose chemotherapy.", "40631439"),
  ("PSTT and ETT are less chemosensitive: hysterectomy is primary treatment, EP-EMA or TE/TP are used in advanced stages, and an interval over 48 months from the antecedent pregnancy or stage IV disease are the strongest adverse factors.", "40631439"),
  ("After GTN treatment, monitor hCG monthly for at least 12 months with reliable contraception.", "40631439"),
 ]),
])

chap("cns", "腦瘤 CNS tumors", "Glioblastoma", [
 ("Glioblastoma", [
  ("WHO 2021 restricts glioblastoma to IDH-wildtype tumors; it is the most common malignant primary brain tumor.", "40827022"),
  ("After maximal safe resection: radiotherapy with concurrent and adjuvant temozolomide; tumor-treating (alternating electric) fields are conditionally recommended (ASTRO 2025).", "40578479"),
  ("Elderly: hypofractionated radiotherapy with temozolomide; frail: supportive and palliative care after shared discussion; re-irradiation may be considered at confirmed recurrence.", "40578479"),
 ]),
])

chap("surv", "存活者與特殊族群 Survivorship & special populations", "Fertility · older adults · fatigue · cardio-oncology", [
 ("Fertility preservation (ASCO 2025)", [
  ("Discuss reproductive risk and fertility preservation at diagnosis, before cancer-directed therapy, and refer interested or uncertain patients to reproductive specialists.", "40106739"),
  ("Males: sperm cryopreservation before treatment (testicular sperm extraction if needed); females: embryo, oocyte or ovarian tissue cryopreservation, ovarian transposition or conservative surgery.", "40106739"),
  ("GnRH agonists should not replace established methods but may be an adjunct in breast cancer or used for menstrual suppression in oncologic emergencies.", "40106739"),
 ]),
 ("Older adults (ASCO 2023)", [
  ("Use geriatric assessment for all patients ≥65 with cancer, covering physical and cognitive function, emotional health, comorbidity, polypharmacy, nutrition and social support.", "37459573"),
  ("Those receiving systemic therapy with GA-identified deficits should have GA-guided management in their care plan.", "37459573"),
 ]),
 ("Cancer-related fatigue (ASCO-SIO 2024)", [
  ("Recommend exercise, cognitive behavioral therapy, mindfulness programs and tai chi or qigong during treatment; exercise, CBT and mindfulness after treatment.", "38754041"),
  ("Do not recommend L-carnitine, antidepressants, wakefulness agents or routine psychostimulants for fatigue; at end of life CBT and corticosteroids may be offered.", "38754041"),
 ]),
 ("Cardio-oncology", [
  ("Cancer and coronary atherosclerosis share risk factors (smoking, age, obesity, hypertension, diabetes) and clonal hematopoiesis; anthracyclines, 5-FU, TKIs, androgen deprivation, checkpoint inhibitors and radiotherapy accelerate atherosclerosis (AHA 2026).", "41657216"),
  ("Because bleeding and thrombotic risks are both high, post-PCI antithrombotic therapy should be individualized, with abbreviated dual antiplatelet therapy emphasized.", "41657216"),
 ]),
])

chap("emg", "腫瘤急症與感染 Oncologic emergencies & infection", "Febrile neutropenia · G-CSF · TLS · hypercalcemia · spinal cord compression", [
 ("Febrile neutropenia", [
  ("Give the first dose of empirical antibiotics within 1 hour of triage.", "29461916"),
  ("Select outpatient candidates by clinical judgment or a validated tool such as the MASCC index, and observe for ≥4 hours before discharge.", "29461916"),
  ("Outpatient regimen: oral fluoroquinolone plus amoxicillin-clavulanate (clindamycin if penicillin-allergic), unless fluoroquinolone prophylaxis was used; re-evaluate for admission if no defervescence after 2–3 days.", "29461916"),
 ]),
 ("Myeloid growth factors (ASCO 2026)", [
  ("Primary CSF prophylaxis is warranted when febrile neutropenia risk is about 20% or higher and no equally effective regimen without CSF exists.", "41740078"),
  ("Below 20% risk, CSF prophylaxis may be warranted for patients at high risk from age, medical history or disease characteristics.", "41740078"),
 ]),
 ("Tumor lysis syndrome", [
  ("TLS releases potassium, phosphorus and nucleic acids into the blood and can be fatal; hydration is central to prophylaxis and management.", "37579533"),
  ("Uric acid is well controlled with current agents, so monitoring and treating hyperkalemia and hyperphosphatemia remain critical.", "37579533"),
 ]),
 ("Hypercalcemia of malignancy", [
  ("Treat with denosumab or an IV bisphosphonate (strong recommendation); denosumab is suggested over a bisphosphonate.", "36545746"),
  ("Severe hypercalcemia: calcitonin plus an IV bisphosphonate or denosumab initially; refractory or recurrent on bisphosphonate: denosumab.", "36545746"),
  ("Treating the underlying malignancy is key to control and preventing recurrence.", "36545746"),
 ]),
 ("Metastatic spinal cord compression", [
  ("Diagnose early with history, neurologic examination and urgent imaging; urgency depends on how fast motor deficits develop.", "41033840"),
  ("Start dexamethasone immediately in most patients, then taper; stratify to surgery (decompression with or without stabilization), radiotherapy or outpatient care with spine surgeons and radiation oncologists.", "41033840"),
 ]),
 ("CAR T-cell neurotoxicity beyond ICANS", [
  ("EBMT 2025 addresses non-ICANS neurologic complications after CD19 and BCMA CAR T cells, including movement and neurocognitive toxicity, cranial nerve palsies, peripheral neuropathy and Guillain-Barré syndrome.", "40179916"),
 ]),])

chap("tx", "移植與細胞治療 Transplant & cellular therapy", "GVHD · CRS/ICANS · indications · infection prophylaxis", [
 ("Graft-versus-host disease (EBMT 2024)", [
  ("Ruxolitinib is the new standard for steroid-refractory acute and chronic GVHD.", "38184001"),
  ("Rabbit ATG or post-transplant cyclophosphamide is standard GVHD prophylaxis for peripheral blood stem cell transplants from unrelated donors.", "38184001"),
  ("Belumosudil was added as an option for steroid-refractory chronic GVHD.", "38184001"),
 ]),
 ("CRS and ICANS", [
  ("The 2019 ASTCT consensus created uniform definitions and grading for CRS and immune effector cell-associated neurotoxicity syndrome (ICANS).", "30592986"),
  ("ASTCT 2026 updated CRS, ICANS and IEC-associated HLH-like syndrome grading and added criteria for hematotoxicity, non-ICANS neurotoxicity, enterocolitis and on-target off-tumor toxicity.", "42711241"),
  ("CRS management: premedication, frequent severity assessment, step-up dosing for several bispecifics, corticosteroids and tocilizumab; consider other anti-IL-6 agents, high-dose steroids or anakinra if refractory.", "37269857"),
  ("ICANS often accompanies CRS; escalate corticosteroids, add anakinra if response is inadequate, and give anticonvulsants for seizures.", "37269857"),
  ("CD3×CD20 bispecific toxicities differ in timing, quality and severity from CAR T-cell toxicities, so a 2024 consensus gives bispecific-specific guidance.", "38252906"),
 ]),
 ("Transplant indications and infection prophylaxis", [
  ("ASTCT 2020 classifies indications for transplant and immune effector cell therapy as standard of care, standard with clinical evidence, standard for rare indication, developmental, or not generally recommended.", "32165328"),
  ("Give antibacterial and antifungal prophylaxis to patients expected to have profound, protracted neutropenia (<100/µL for >7 days).", "30179565"),
  ("HSV-seropositive patients undergoing allogeneic transplant or leukemia induction should receive acyclovir-type prophylaxis.", "30179565"),
  ("Give Pneumocystis prophylaxis when risk exceeds 3.5% (e.g. prednisone ≥20 mg daily for ≥1 month, purine analogs) and entecavir or tenofovir when hepatitis B reactivation risk is high.", "30179565"),
 ]),
])

chap("irae", "免疫治療副作用 Immune-related adverse events", "Immune checkpoint inhibitors", [
 ("Grade-based management", [
  ("Grade 1: continue the checkpoint inhibitor with close monitoring, except for some neurologic, hematologic and cardiac toxicities.", "34724392"),
  ("Grade 2: hold for most toxicities and consider resuming when symptoms return to grade ≤1; corticosteroids may be given.", "34724392"),
  ("Grade 3: generally hold and start high-dose corticosteroids, tapered over at least 4–6 weeks; refractory cases may need other immunosuppressants.", "34724392"),
  ("Grade 4: usually discontinue permanently, except endocrinopathies controlled with hormone replacement.", "34724392"),
 ]),
])

chap("sup", "支持性照護與安寧 Supportive & palliative care", "Antiemetics · palliative care · pain · dyspnea · bone health", [
 ("Antiemetics (ASCO 2020)", [
  ("Keep dexamethasone in guideline-based antiemetic prophylaxis when checkpoint inhibitors are given with chemotherapy.", "32658626"),
  ("Checkpoint inhibitors alone or in combination with another checkpoint inhibitor do not need routine antiemetic prophylaxis.", "32658626"),
  ("Olanzapine may be added in hematopoietic stem cell transplantation, and a 5-mg olanzapine dose is an option in adults.", "32658626"),
 ]),
 ("Palliative care", [
  ("Refer patients with advanced solid tumors and hematologic malignancies to interdisciplinary specialist palliative care early, alongside active treatment.", "38748941"),
  ("Caregivers may also be referred to palliative care teams for support.", "38748941"),
 ]),
 ("Pain and dyspnea", [
  ("Offer opioids for moderate-to-severe cancer pain unless contraindicated, starting as needed at the lowest effective dose with early assessment and frequent titration.", "36469839"),
  ("Dyspnea: assess, treat reversible causes and refer to palliative care; offer a fan to the face, oxygen if hypoxemic, and systemic opioids if non-drug measures are inadequate.", "33617290"),
 ]),
 ("Bone health", [
  ("Discuss adjuvant bisphosphonates (oral clodronate, oral ibandronate or IV zoledronic acid) with all postmenopausal patients with early breast cancer who are candidates for adjuvant therapy; adjuvant denosumab is not recommended to prevent recurrence.", "35041467"),
  ("MRONJ: exposed jaw bone for >8 weeks after bone-modifying or anti-angiogenic therapy without jaw irradiation or metastasis; prevent with dental assessment and avoiding elective dentoalveolar surgery during therapy.", "31329513"),
 ]),
])
