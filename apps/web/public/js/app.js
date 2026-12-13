"use strict";
/* DHAROHAR AI — vanilla SPA. Same-origin API at /api/v1. */
const $ = (s, r=document) => r.querySelector(s);
const $$ = (s, r=document) => [...r.querySelectorAll(s)];
const esc = v => String(v ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const pick = (o, keys, dflt=null) => { if(!o || typeof o!=="object") return dflt;
  for(const k of keys){ if(o[k]!==undefined && o[k]!==null && o[k]!=="") return o[k]; } return dflt; };
const asList = d => Array.isArray(d) ? d : (d && (d.items||d.results||d.incidents||d.sites||d.observations||d.images||d.data)) || [];
const num = v => { const n = Number(v); return Number.isFinite(n) ? n : null; };
const fmtDate = v => { if(!v) return "—"; const d=new Date(v); return isNaN(d)?String(v):d.toLocaleDateString(undefined,{day:"numeric",month:"short",year:"numeric"}); };
const titleCase = s => String(s||"unknown").replace(/[_-]+/g," ").replace(/\b\w/g,c=>c.toUpperCase());

const I18N = {
en:{skip:"Skip to main content",tagline:"Every Smartphone Becomes a Conservation Sensor",
 nav_report:"Report",nav_map:"Map",nav_heritage:"Heritage Memory",nav_satellite:"Satellite",nav_dashboard:"Dashboard",
 hero_kicker:"Space-to-Street Conservation Intelligence",hero_h:"See it. Photograph it. Protect it.",hero_l1:"See it.",hero_l2:"Photograph it.",hero_l3:"Protect it.",hero_cta:"Start a field report",hero_place:"Lake Pichola, Udaipur",hero_scroll:"Scroll to report",
 hero_p:"Report lake pollution and heritage damage in about a minute — photo, voice, location. No app install, no account needed.",
 layer1_t:"Street",layer1:"citizen photo + voice + GPS",layer2_t:"History",layer2:"repeat photography vs. baseline",
 layer3_t:"Space",layer3:"Sentinel-2 lake observations",field_note:"FIELD NOTE — HOW TO REPORT WELL",
 tip1:"Fill the frame with the issue; include a ghat step or wall edge for scale.",
 tip2:"Avoid faces and vehicle number plates where possible.",
 tip3:"AI reads visible evidence only. It cannot certify water safety or structural safety.",
 step_photo:"Photograph",photo_cta:"Take photo / upload",photo_hint:"Camera opens on phones. JPG or PNG, max ~10 MB.",
 step_voice:"Speak",optional:"(optional)",optional2:"(optional)",
 voice_hint:"Say what you see, in Hindi or English. Typing is not required.",record:"Record",stop:"Stop",
 remove_voice:"Remove voice note",step_loc:"Location",site_label:"Heritage / lake site (if known)",
 site_none:"— Not a listed site —",use_gps:"Use my GPS",lat:"Latitude",lng:"Longitude",
 pick_map:"Pick on mini-map instead",pick_map_hint:"Tap the map to set coordinates. If the map cannot load, type coordinates or pick a site above.",
 step_desc:"Describe",desc_label:"What did you see? When did it start?",
 desc_ph:"e.g. Plastic and bottles floating near the ghat steps since morning…",
 draft_note:"Draft text and site are saved on this device only.",
 guest_note:"Guest reporting — no login.",
 guest_p:"Your name is not published. Seeded demo records elsewhere in this app are labelled as demo data.",
 analyze:"Analyze & submit report",analyzing:"Uploading evidence and running analysis…",
 qr_h:"Site QR codes — repeat-photography stations",
 qr_p:"Print and place at a ghat or monument. Scanning opens this report form with the site pre-selected.",
 qr_site:"Site",qr_gen:"Show QR code",
 map_h:"Conservation map — Udaipur",
 map_p:"Marker shape + label show priority, not colour alone. Circles mark repeat-report hotspots. Demo records are labelled.",
 f_search:"Search",f_search_ph:"Title, site, category…",f_category:"Category",f_status:"Status",f_priority:"Priority",
 all:"All",all2:"All",all3:"All",all4:"All",pri_high:"High",pri_med:"Medium",pri_low:"Low",
 pri_high2:"High priority",pri_med2:"Medium",pri_low2:"Low",f_hot:"Hotspots",refresh:"Refresh",refresh2:"Refresh",
 legend_site:"Heritage / lake site",
 her_h:"Heritage Memory — then vs. now",
 her_p:"ORB feature matching + RANSAC homography aligns the pair; SSIM measures structural similarity. Poor alignment returns “inconclusive” — pixel differences are never auto-labelled as damage.",
 her_site:"Baseline from site history",her_site_none:"— Upload both images instead —",
 her_baseline:"…or upload baseline (old) photo",her_current:"Current photo (same viewpoint)",
 her_tip:"Stand where the baseline was taken. Same framing gives a trustworthy comparison.",
 her_run:"Run comparison",her_demo:"Use seeded demo pair",her_running:"Aligning photographs (ORB + RANSAC)…",
 sat_h:"Satellite intelligence — lake surface extent",
 sat_p:"Sentinel-2 NDWI (green vs. near-infrared) estimates visible surface-water area. It does not measure depth, volume, or chemical contamination, and cannot see individual plastic items.",
 sat_lakes:"Show approximate lake boundaries (Pichola, Fateh Sagar)",ndwi_h:"How NDWI works",
 ndwi_p:"Water reflects green light and absorbs near-infrared, so NDWI > 0 flags likely water pixels (10 m Sentinel-2 pixels). Cloud masking and the exact threshold change the estimate — treat areas as approximate, with dates attached.",
 dash_h:"Conservation dashboard",dash_p:"Human review queue first. AI recommends; people decide closure.",
 demo_banner:"Demonstration build: seeded records are labelled “demo” and are not verified conservation observations.",
 dash_cat:"Incidents by category",dash_queue:"Verification queue — needs human review",dash_table:"All incidents",
 admin_token:"Admin token",token_note:"Token is kept in sessionStorage only (this tab) and sent as X-Admin-Token for status updates.",
 f_search2:"Search",f_status2:"Status",th_incident:"Incident",th_cat:"Category",th_pri:"Priority",
 th_reports:"Reports",th_status:"Status",th_update:"Update status",
 footer1:"Space-to-Street Conservation Intelligence for Udaipur.",
 footer2:"File with Rajasthan Sampark your way: WhatsApp (fastest, from your number), call 181 (talk now), or automated email (no effort, slower — their team enters it). No instant complaint number is promised. AI output is an observation aid, not a safety certificate.",
 // dynamic
 need_photo:"Please add a photograph first — it is the evidence.",photo_big:"Photo is larger than 10 MB. Please choose a smaller image.",
 need_loc:"Add a location: pick a site, use GPS, or enter coordinates.",
 gps_ok:"GPS location set",gps_denied:"Location permission denied — pick a site or type coordinates instead.",
 gps_fail:"Could not get GPS. Pick a site or type coordinates.",gps_wait:"Locating…",
 rec_denied:"Microphone permission denied — voice is optional; you can type instead.",
 rec_unsupported:"Voice recording is not supported in this browser — you can type instead.",
 recording:"Recording… tap Stop when done.",voice_ready:"Voice note attached.",
 api_fail:"Could not reach the server.",retry:"Retry",loading:"Loading…",
 result_h:"Analysis result",category:"Category",severity:"Visible severity",observations:"Visible observations",
 limitations:"Evidence limitations",priority:"Priority score",priority_why:"Why this priority",
 duplicate:"Duplicate check",dept:"Recommended department",action:"Suggested action",
 human_review:"Human review required",no_review:"No mandatory human review flagged",
 mode_gemini:"Analyzed with Gemini",mode_offline:"Offline heuristic mode — Gemini not configured; treat as provisional",
 demo_record:"Demo record",report_id:"Report ID",incident_id:"Incident ID",
 gen_grievance:"Prepare my complaint",view_map:"View on map",
 grievance_h:"Your complaint is ready — choose how to file it",
 grievance_note:"Three ways to reach Rajasthan Sampark. Pick speed or zero effort — each label below says honestly how fast it is.",
 choose_channel:"Filing options — fastest first",
 ch_wa_t:"WhatsApp — Fastest",ch_wa_p:"Sampark chatbot, from your own number, right now. Photo and complaint go together; you tap send.",
 ch_call_t:"Call 181 — Talk now",ch_call_p:"Speak to the Sampark helpline directly. The complaint text below is your script.",
 ch_email_t:"Automated email — Automatic but slower",ch_email_p:"We email the complaint with photo and PDF to rajsampark@rajasthan.gov.in for you. Their team enters it manually, so it is slower and there is no instant complaint number.",
 send_sampark:"Send to Rajasthan Sampark",
 your_name:"Your name",your_mobile:"Mobile number (10 digits)",
 your_email_opt:"Email (optional — copy of the complaint)",
 consent_label:"I agree that DHAROHAR may email this complaint to Rajasthan Sampark on my behalf, with my name and mobile number.",
 send_now:"Send complaint now",sending:"Sending complaint…",
 sent_h:"Complaint sent to Rajasthan Sampark ✓",
 sent_p:"Sent by email at {time}. The Sampark team will register it from the email — this takes longer than WhatsApp. For status, call 181.",
 queued_h:"Complaint is ready, email setup is pending",
 queued_p:"Email sending is not set up on the server yet, so this has NOT been sent. Your complaint is saved. Use the mail link below, WhatsApp (fastest), or call 181.",
 mailto_btn:"Open in my mail app",
 already_h:"Already sent ✓",
 already_p:"This complaint was already emailed to Rajasthan Sampark from this mobile number. For status, call 181.",
 failed_h:"Email could not be sent",
 failed_p:"Your complaint is saved but the email did not go. Use the mail link below, WhatsApp (fastest), or call 181.",
 fill_fields:"Please fill name, a valid 10-digit mobile, and tick the consent box.",
 share_photo:"Send with photo on WhatsApp",share_text:"Share complaint",
 share_note:"Your phone's share sheet opens with the photo and complaint attached. Choose WhatsApp, then the Rajasthan Sampark chat (94610 67924), and tap send. No PDF upload, no re-typing.",
 share_note_nophoto:"Your phone's share sheet opens with the complaint text. Choose WhatsApp, then the Rajasthan Sampark chat (94610 67924), and tap send.",
 wa_send:"Send on WhatsApp (Sampark)",wa_note:"Opens WhatsApp to Rajasthan Sampark (94610 67924) with the complaint text ready. Attach your photo in WhatsApp before sending — the link cannot attach it for you.",
 call_181:"Call 181 (Sampark helpline)",call_script_h:"Read this out on the call:",
 copy_complaint:"Copy complaint text",copied:"Copied ✓",
 complaint_ready:"Ready complaint text (edit before sending if you like)",
 hindi_draft:"Hindi draft (हिंदी)",english_draft:"English draft",download_pdf:"PDF for your record",
 sampark:"Open Rajasthan Sampark portal",copy:"Copy",
 no_incidents:"No incidents match these filters.",reports_word:"reports",status_word:"Status",
 resolution_h:"Resolution evidence",resolution_p:"Upload a new photo from the same viewpoint. AI compares; a human approves closure.",
 resolution_btn:"Submit resolution photo",recommendation:"Recommendation",
 tiles_blocked:"Map background tiles could not load (network or tile server). Markers, lake outlines and the incident list still work.",
 map_blocked:"Map library could not load (CDN blocked or offline). The incident list beside still works; coordinates are shown on each card.",
 compare_need:"Choose a baseline (site history or upload) and a current photo.",
 alignment:"Alignment quality",ssim:"SSIM similarity",verdict:"Verdict",summary:"Change summary",
 before:"BEFORE",after:"AFTER",change_region:"change",
 sat_demo:"Seeded demonstration data — not live Earth Engine measurements. Figures illustrate the workflow only.",
 sat_live:"Satellite observations as returned by the server, with dates and source below.",
 area:"Surface-water area",cloud:"Cloud cover",source:"Source",change:"Change",
 metrics_total:"Reports",metrics_incidents:"Unique incidents",metrics_high:"High priority",
 metrics_review:"Needs human review",metrics_resolved:"Closed / resolved",
 queue_empty:"Queue is clear — nothing awaiting human review.",update:"Update",updated:"Status updated.",
 token_wrong:"Update rejected — check the admin token.",draft_saved:"Draft saved on this device.",
 qr_url:"Report link for this site:",qr_fail:"QR could not be generated by the server. You can still share the link below.",
 sites_fail:"Site list could not be loaded — you can still report with GPS or coordinates.",
 history_none:"No baseline photographs for this site yet.",baseline_pick:"Baseline selected from site history.",
 demo_pair_note:"Seeded demo pair (controlled test images, not a real heritage observation).",
 selected:"Selected",evidence_quality:"Evidence quality",recurring:"Recurring location"},
hi:{skip:"मुख्य सामग्री पर जाएँ",tagline:"हर स्मार्टफ़ोन बने संरक्षण का प्रहरी",
 nav_report:"रिपोर्ट",nav_map:"मानचित्र",nav_heritage:"विरासत स्मृति",nav_satellite:"उपग्रह",nav_dashboard:"डैशबोर्ड",
 hero_kicker:"अंतरिक्ष से सड़क तक संरक्षण बुद्धिमत्ता",hero_h:"देखो। फ़ोटो लो। बचाओ।",hero_l1:"देखो।",hero_l2:"फ़ोटो लो।",hero_l3:"बचाओ।",hero_cta:"फ़ील्ड रिपोर्ट शुरू करें",hero_place:"झील पिछोला, उदयपुर",hero_scroll:"रिपोर्ट के लिए नीचे जाएँ",
 hero_p:"झील प्रदूषण और विरासत क्षति की रिपोर्ट लगभग एक मिनट में करें — फ़ोटो, आवाज़, स्थान। ऐप इंस्टॉल या खाता ज़रूरी नहीं।",
 layer1_t:"सड़क",layer1:"नागरिक फ़ोटो + आवाज़ + GPS",layer2_t:"इतिहास",layer2:"आधार फ़ोटो से तुलना",
 layer3_t:"अंतरिक्ष",layer3:"Sentinel-2 झील अवलोकन",field_note:"क्षेत्र नोट — अच्छी रिपोर्ट कैसे करें",
 tip1:"समस्या को फ़्रेम में भरें; पैमाने के लिए घाट की सीढ़ी या दीवार का किनारा शामिल करें।",
 tip2:"जहाँ संभव हो, चेहरों और वाहन नंबर प्लेट से बचें।",
 tip3:"AI केवल दिखने वाले प्रमाण पढ़ता है। यह पानी या संरचना की सुरक्षा प्रमाणित नहीं कर सकता।",
 step_photo:"फ़ोटो लें",photo_cta:"फ़ोटो लें / अपलोड करें",photo_hint:"फ़ोन पर कैमरा खुलेगा। JPG या PNG, अधिकतम ~10 MB।",
 step_voice:"बोलें",optional:"(वैकल्पिक)",optional2:"(वैकल्पिक)",
 voice_hint:"जो दिख रहा है वह हिंदी या अंग्रेज़ी में कहें। टाइप करना ज़रूरी नहीं।",record:"रिकॉर्ड करें",stop:"रोकें",
 remove_voice:"आवाज़ नोट हटाएँ",step_loc:"स्थान",site_label:"विरासत / झील स्थल (यदि ज्ञात हो)",
 site_none:"— सूचीबद्ध स्थल नहीं —",use_gps:"मेरा GPS उपयोग करें",lat:"अक्षांश",lng:"देशांतर",
 pick_map:"इसके बजाय मिनी-मानचित्र पर चुनें",pick_map_hint:"निर्देशांक सेट करने के लिए मानचित्र पर टैप करें। मानचित्र न खुले तो निर्देशांक लिखें या ऊपर स्थल चुनें।",
 step_desc:"विवरण",desc_label:"आपने क्या देखा? यह कब शुरू हुआ?",
 desc_ph:"जैसे: सुबह से घाट की सीढ़ियों के पास प्लास्टिक और बोतलें तैर रही हैं…",
 draft_note:"ड्राफ़्ट पाठ और स्थल केवल इसी डिवाइस पर सहेजा जाता है।",
 guest_note:"अतिथि रिपोर्टिंग — लॉगिन नहीं।",
 guest_p:"आपका नाम प्रकाशित नहीं होता। इस ऐप में डेमो रिकॉर्ड स्पष्ट रूप से चिह्नित हैं।",
 analyze:"विश्लेषण करें और रिपोर्ट भेजें",analyzing:"प्रमाण अपलोड हो रहा है और विश्लेषण चल रहा है…",
 qr_h:"स्थल QR कोड — पुनः-फ़ोटोग्राफ़ी स्टेशन",
 qr_p:"छापकर घाट या स्मारक पर लगाएँ। स्कैन करने से यह रिपोर्ट फ़ॉर्म स्थल के साथ खुलता है।",
 qr_site:"स्थल",qr_gen:"QR कोड दिखाएँ",
 map_h:"संरक्षण मानचित्र — उदयपुर",
 map_p:"मार्कर का आकार और लेबल प्राथमिकता दिखाते हैं, केवल रंग नहीं। वृत्त बार-बार रिपोर्ट वाले हॉटस्पॉट हैं। डेमो रिकॉर्ड चिह्नित हैं।",
 f_search:"खोजें",f_search_ph:"शीर्षक, स्थल, श्रेणी…",f_category:"श्रेणी",f_status:"स्थिति",f_priority:"प्राथमिकता",
 all:"सभी",all2:"सभी",all3:"सभी",all4:"सभी",pri_high:"उच्च",pri_med:"मध्यम",pri_low:"निम्न",
 pri_high2:"उच्च प्राथमिकता",pri_med2:"मध्यम",pri_low2:"निम्न",f_hot:"हॉटस्पॉट",refresh:"ताज़ा करें",refresh2:"ताज़ा करें",
 legend_site:"विरासत / झील स्थल",
 her_h:"विरासत स्मृति — तब और अब",
 her_p:"ORB फ़ीचर मिलान + RANSAC होमोग्राफ़ी जोड़ी को संरेखित करता है; SSIM संरचनात्मक समानता मापता है। खराब संरेखण पर परिणाम “अनिर्णायक” होता है — पिक्सेल अंतर को कभी स्वतः क्षति नहीं कहा जाता।",
 her_site:"स्थल इतिहास से आधार फ़ोटो",her_site_none:"— इसके बजाय दोनों फ़ोटो अपलोड करें —",
 her_baseline:"…या आधार (पुरानी) फ़ोटो अपलोड करें",her_current:"वर्तमान फ़ोटो (वही दृष्टिकोण)",
 her_tip:"वहीं खड़े हों जहाँ से आधार फ़ोटो ली गई थी। समान फ़्रेमिंग से तुलना विश्वसनीय होती है।",
 her_run:"तुलना चलाएँ",her_demo:"सीडेड डेमो जोड़ी उपयोग करें",her_running:"फ़ोटो संरेखित हो रही हैं (ORB + RANSAC)…",
 sat_h:"उपग्रह बुद्धिमत्ता — झील सतह विस्तार",
 sat_p:"Sentinel-2 NDWI (हरा बनाम निकट-अवरक्त) दिखने वाले सतही जल क्षेत्र का अनुमान लगाता है। यह गहराई, आयतन या रासायनिक प्रदूषण नहीं मापता, और प्लास्टिक की अलग वस्तुएँ नहीं देख सकता।",
 sat_lakes:"अनुमानित झील सीमाएँ दिखाएँ (पिछोला, फ़तेह सागर)",ndwi_h:"NDWI कैसे काम करता है",
 ndwi_p:"पानी हरी रोशनी परावर्तित करता है और निकट-अवरक्त अवशोषित करता है, इसलिए NDWI > 0 संभावित जल पिक्सेल (10 मी) दर्शाता है। बादल मास्किंग और सीमा अनुमान बदलते हैं — क्षेत्र को तिथि सहित अनुमानित मानें।",
 dash_h:"संरक्षण डैशबोर्ड",dash_p:"पहले मानव समीक्षा कतार। AI सुझाव देता है; बंद करने का निर्णय मनुष्य लेता है।",
 demo_banner:"प्रदर्शन संस्करण: सीडेड रिकॉर्ड “डेमो” चिह्नित हैं और सत्यापित संरक्षण अवलोकन नहीं हैं।",
 dash_cat:"श्रेणी अनुसार घटनाएँ",dash_queue:"सत्यापन कतार — मानव समीक्षा आवश्यक",dash_table:"सभी घटनाएँ",
 admin_token:"एडमिन टोकन",token_note:"टोकन केवल sessionStorage (इस टैब) में रहता है और स्थिति अपडेट हेतु X-Admin-Token के रूप में भेजा जाता है।",
 f_search2:"खोजें",f_status2:"स्थिति",th_incident:"घटना",th_cat:"श्रेणी",th_pri:"प्राथमिकता",
 th_reports:"रिपोर्ट",th_status:"स्थिति",th_update:"स्थिति अपडेट करें",
 footer1:"उदयपुर के लिए अंतरिक्ष-से-सड़क संरक्षण बुद्धिमत्ता।",
 footer2:"राजस्थान संपर्क में शिकायत अपने तरीके से दर्ज करें: WhatsApp (सबसे तेज़, आपके नंबर से), 181 पर कॉल (तुरंत बात), या स्वतः ईमेल (बिना मेहनत, लेकिन धीमा — उनकी टीम दर्ज करती है)। तुरंत शिकायत संख्या का वादा नहीं। AI आउटपुट अवलोकन सहायता है, सुरक्षा प्रमाणपत्र नहीं।",
 need_photo:"कृपया पहले फ़ोटो जोड़ें — यही प्रमाण है।",photo_big:"फ़ोटो 10 MB से बड़ी है। कृपया छोटी छवि चुनें।",
 need_loc:"स्थान जोड़ें: स्थल चुनें, GPS उपयोग करें, या निर्देशांक लिखें।",
 gps_ok:"GPS स्थान सेट हुआ",gps_denied:"स्थान अनुमति अस्वीकृत — स्थल चुनें या निर्देशांक लिखें।",
 gps_fail:"GPS नहीं मिला। स्थल चुनें या निर्देशांक लिखें।",gps_wait:"स्थान खोजा जा रहा है…",
 rec_denied:"माइक्रोफ़ोन अनुमति अस्वीकृत — आवाज़ वैकल्पिक है; आप लिख सकते हैं।",
 rec_unsupported:"इस ब्राउज़र में आवाज़ रिकॉर्डिंग समर्थित नहीं — आप लिख सकते हैं।",
 recording:"रिकॉर्डिंग… पूरा होने पर रोकें दबाएँ।",voice_ready:"आवाज़ नोट संलग्न है।",
 api_fail:"सर्वर से संपर्क नहीं हो सका।",retry:"पुनः प्रयास",loading:"लोड हो रहा है…",
 result_h:"विश्लेषण परिणाम",category:"श्रेणी",severity:"दिखने वाली गंभीरता",observations:"दिखने वाले अवलोकन",
 limitations:"प्रमाण की सीमाएँ",priority:"प्राथमिकता स्कोर",priority_why:"यह प्राथमिकता क्यों",
 duplicate:"डुप्लिकेट जाँच",dept:"अनुशंसित विभाग",action:"सुझाई गई कार्रवाई",
 human_review:"मानव समीक्षा आवश्यक",no_review:"अनिवार्य मानव समीक्षा चिह्नित नहीं",
 mode_gemini:"Gemini से विश्लेषण",mode_offline:"ऑफ़लाइन ह्यूरिस्टिक मोड — Gemini कॉन्फ़िगर नहीं; अस्थायी मानें",
 demo_record:"डेमो रिकॉर्ड",report_id:"रिपोर्ट ID",incident_id:"घटना ID",
 gen_grievance:"मेरी शिकायत तैयार करें",view_map:"मानचित्र पर देखें",
 grievance_h:"आपकी शिकायत तैयार है — दर्ज करने का तरीका चुनें",
 grievance_note:"राजस्थान संपर्क तक पहुँचने के तीन तरीके। गति चुनें या बिना मेहनत — हर विकल्प के साथ ईमानदारी से लिखा है कि वह कितना तेज़ है।",
 choose_channel:"शिकायत दर्ज करने के विकल्प — सबसे तेज़ पहले",
 ch_wa_t:"WhatsApp — सबसे तेज़",ch_wa_p:"संपर्क चैटबॉट, आपके अपने नंबर से, अभी। फ़ोटो और शिकायत साथ जाती है; भेजना आप दबाते हैं।",
 ch_call_t:"181 पर कॉल — तुरंत बात",ch_call_p:"संपर्क हेल्पलाइन से सीधे बात करें। नीचे का शिकायत पाठ ही आपकी स्क्रिप्ट है।",
 ch_email_t:"स्वतः ईमेल — Automatic, लेकिन धीमा",ch_email_p:"हम शिकायत फ़ोटो और PDF सहित rajsampark@rajasthan.gov.in पर ईमेल कर देते हैं। उनकी टीम उसे हाथ से दर्ज करती है, इसलिए यह धीमा है और तुरंत शिकायत संख्या नहीं मिलती।",
 send_sampark:"राजस्थान संपर्क को भेजें",
 your_name:"आपका नाम",your_mobile:"मोबाइल नंबर (10 अंक)",
 your_email_opt:"ईमेल (वैकल्पिक — शिकायत की प्रति के लिए)",
 consent_label:"मैं सहमत हूँ कि धरोहर मेरी ओर से यह शिकायत मेरे नाम और मोबाइल नंबर सहित राजस्थान संपर्क को ईमेल करे।",
 send_now:"शिकायत अभी भेजें",sending:"शिकायत भेजी जा रही है…",
 sent_h:"शिकायत राजस्थान संपर्क को भेज दी गई ✓",
 sent_p:"ईमेल {time} पर भेजा गया। संपर्क टीम ईमेल से शिकायत दर्ज करेगी — इसमें WhatsApp से ज़्यादा समय लगता है। स्थिति जानने के लिए 181 पर कॉल करें।",
 queued_h:"शिकायत तैयार है, ईमेल सेटअप बाकी है",
 queued_p:"सर्वर पर ईमेल भेजना अभी सेट नहीं है, इसलिए यह शिकायत भेजी नहीं गई है। आपकी शिकायत सहेज ली गई है। नीचे का मेल लिंक, WhatsApp (सबसे तेज़) या 181 कॉल उपयोग करें।",
 mailto_btn:"मेरे मेल ऐप में खोलें",
 already_h:"पहले ही भेजी जा चुकी है ✓",
 already_p:"यह शिकायत इस मोबाइल नंबर से राजस्थान संपर्क को पहले ही ईमेल की जा चुकी है। स्थिति जानने के लिए 181 पर कॉल करें।",
 failed_h:"ईमेल नहीं भेजा जा सका",
 failed_p:"आपकी शिकायत सहेजी गई है, लेकिन ईमेल नहीं गया। नीचे का मेल लिंक, WhatsApp (सबसे तेज़) या 181 कॉल उपयोग करें।",
 fill_fields:"कृपया नाम, सही 10-अंक मोबाइल भरें और सहमति बॉक्स पर टिक करें।",
 share_photo:"फ़ोटो के साथ WhatsApp पर भेजें",share_text:"शिकायत साझा करें",
 share_note:"फ़ोन की शेयर शीट फ़ोटो और शिकायत के साथ खुलेगी। WhatsApp चुनें, फिर राजस्थान संपर्क चैट (94610 67924), और भेजें दबाएँ। PDF अपलोड नहीं, दोबारा लिखना नहीं।",
 share_note_nophoto:"फ़ोन की शेयर शीट शिकायत पाठ के साथ खुलेगी। WhatsApp चुनें, फिर राजस्थान संपर्क चैट (94610 67924), और भेजें दबाएँ।",
 wa_send:"WhatsApp पर भेजें (संपर्क)",wa_note:"राजस्थान संपर्क (94610 67924) का WhatsApp शिकायत पाठ के साथ खुलेगा। भेजने से पहले अपनी फ़ोटो WhatsApp में अलग से लगाएँ — लिंक फ़ोटो नहीं लगा सकता।",
 call_181:"181 पर कॉल करें (संपर्क हेल्पलाइन)",call_script_h:"कॉल पर यह पढ़कर सुनाएँ:",
 copy_complaint:"शिकायत पाठ कॉपी करें",copied:"कॉपी हुआ ✓",
 complaint_ready:"तैयार शिकायत पाठ (चाहें तो भेजने से पहले बदलें)",
 hindi_draft:"हिंदी ड्राफ़्ट",english_draft:"अंग्रेज़ी ड्राफ़्ट",download_pdf:"रिकॉर्ड के लिए PDF",
 sampark:"राजस्थान संपर्क पोर्टल खोलें",copy:"कॉपी करें",
 no_incidents:"इन फ़िल्टर से कोई घटना मेल नहीं खाती।",reports_word:"रिपोर्ट",status_word:"स्थिति",
 resolution_h:"समाधान प्रमाण",resolution_p:"उसी दृष्टिकोण से नई फ़ोटो अपलोड करें। AI तुलना करता है; बंद करने की स्वीकृति मनुष्य देता है।",
 resolution_btn:"समाधान फ़ोटो भेजें",recommendation:"सिफ़ारिश",
 tiles_blocked:"मानचित्र की पृष्ठभूमि टाइलें लोड नहीं हो सकीं (नेटवर्क या टाइल सर्वर)। मार्कर, झील की रूपरेखा और घटना सूची फिर भी काम करती है।",
 map_blocked:"मानचित्र लाइब्रेरी लोड नहीं हो सकी (CDN अवरुद्ध या ऑफ़लाइन)। बगल की घटना सूची फिर भी काम करती है; निर्देशांक हर कार्ड पर हैं।",
 compare_need:"आधार (स्थल इतिहास या अपलोड) और वर्तमान फ़ोटो चुनें।",
 alignment:"संरेखण गुणवत्ता",ssim:"SSIM समानता",verdict:"निर्णय",summary:"परिवर्तन सारांश",
 before:"पहले",after:"अब",change_region:"परिवर्तन",
 sat_demo:"सीडेड प्रदर्शन डेटा — लाइव Earth Engine माप नहीं। आँकड़े केवल कार्यप्रवाह दर्शाते हैं।",
 sat_live:"सर्वर द्वारा लौटाए गए उपग्रह अवलोकन, तिथि और स्रोत सहित।",
 area:"सतही जल क्षेत्र",cloud:"बादल आवरण",source:"स्रोत",change:"परिवर्तन",
 metrics_total:"रिपोर्ट",metrics_incidents:"अद्वितीय घटनाएँ",metrics_high:"उच्च प्राथमिकता",
 metrics_review:"मानव समीक्षा आवश्यक",metrics_resolved:"बंद / हल",
 queue_empty:"कतार साफ़ है — मानव समीक्षा हेतु कुछ नहीं।",update:"अपडेट",updated:"स्थिति अपडेट हुई।",
 token_wrong:"अपडेट अस्वीकृत — एडमिन टोकन जाँचें।",draft_saved:"ड्राफ़्ट इस डिवाइस पर सहेजा गया।",
 qr_url:"इस स्थल हेतु रिपोर्ट लिंक:",qr_fail:"सर्वर QR नहीं बना सका। आप नीचे का लिंक फिर भी साझा कर सकते हैं।",
 sites_fail:"स्थल सूची लोड नहीं हो सकी — आप GPS या निर्देशांक से फिर भी रिपोर्ट कर सकते हैं।",
 history_none:"इस स्थल हेतु अभी आधार फ़ोटो नहीं हैं।",baseline_pick:"स्थल इतिहास से आधार चुना गया।",
 demo_pair_note:"सीडेड डेमो जोड़ी (नियंत्रित परीक्षण छवियाँ, वास्तविक विरासत अवलोकन नहीं)।",
 selected:"चयनित",evidence_quality:"प्रमाण गुणवत्ता",recurring:"बार-बार होने वाला स्थान"}
};
let lang = localStorage.getItem("dharohar-lang") || "en";
const t = k => (I18N[lang] && I18N[lang][k]) || I18N.en[k] || k;

function applyLang(){
  document.documentElement.lang = lang === "hi" ? "hi" : "en";
  $$("[data-i18n]").forEach(el => { el.textContent = t(el.dataset.i18n); });
  $$("[data-i18n-ph]").forEach(el => { el.placeholder = t(el.dataset.i18nPh); });
  $("#lang-en").setAttribute("aria-pressed", String(lang==="en"));
  $("#lang-hi").setAttribute("aria-pressed", String(lang==="hi"));
  localStorage.setItem("dharohar-lang", lang);
}
$("#lang-en").addEventListener("click", () => { lang="en"; applyLang(); rerenderDynamic(); });
$("#lang-hi").addEventListener("click", () => { lang="hi"; applyLang(); rerenderDynamic(); });

/* ---------- navigation ---------- */
const state = { sites:[], incidents:[], selectedIncident:null, lastReport:null, audioBlob:null, lastPhotoFile:null,
  baselineId:null, baselineUrl:null, currentUrl:null, maps:{}, loaded:{} };
function addTiles(map, fallbackSel){
  const layer = L.tileLayer("https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}{r}.png",
    {attribution:"© OpenStreetMap contributors © CARTO", subdomains:"abcd", maxZoom:20});
  let errors = 0;
  layer.on("tileerror", () => {
    if(++errors === 4 && fallbackSel){
      const f = $(fallbackSel);
      if(f){ f.textContent = t("tiles_blocked"); f.classList.remove("hidden"); }
    }
  });
  layer.addTo(map);
  return layer;
}
function showView(name){
  $$(".view").forEach(v => v.classList.toggle("active", v.id === "view-"+name));
  $$(".nav-links [data-nav], .tabs [data-nav]").forEach(b => b.classList.toggle("active", b.dataset.nav===name));
  if(name==="map"){ loadIncidents(); initMap(); }
  if(name==="satellite"){ loadSatellite(); initSatMap(); }
  if(name==="dashboard"){ loadDashboard(); }
  if(name==="governance"){ loadGovernance(); }
  window.scrollTo({top:0});
  setTimeout(()=>{ Object.values(state.maps).forEach(m=>{ try{m.invalidateSize();}catch(e){} }); }, 120);
}
$$("[data-nav]").forEach(b => b.addEventListener("click", () => { history.replaceState(null,"","#/"+b.dataset.nav); showView(b.dataset.nav); }));
window.addEventListener("hashchange", () => {
  const h = (location.hash||"").replace(/^#\/?/,"");
  if(["report","map","heritage","satellite","dashboard","governance"].includes(h)) showView(h);
});
(function(){ const h = (location.hash||"").replace(/^#\/?/,"");
  if(["report","map","heritage","satellite","dashboard","governance"].includes(h) && h!=="report")
    setTimeout(()=>showView(h), 60); })();
function rerenderDynamic(){ renderIncidentList(); if(state.selectedIncident) renderDetail(state.selectedIncident);
  if(state.loaded.satellite) loadSatellite(true); if(state.loaded.dashboard) loadDashboard(true);
  if(state.loaded.governance) loadGovernance(true);
  renderSamples(); updateFlow(); }

/* ---------- API ---------- */
async function api(path, opts={}){
  const res = await fetch(path, opts);
  let data = null; const text = await res.text();
  try{ data = text ? JSON.parse(text) : null; }catch(e){ data = {detail:text}; }
  if(!res.ok){ const msg = pick(data,["detail","message","error"]) || (res.status+" "+res.statusText);
    throw new Error(typeof msg==="string" ? msg : JSON.stringify(msg)); }
  return data;
}
function showError(el, err, retryFn){
  el.innerHTML = `<div class="alert error" role="alert"><b>${esc(t("api_fail"))}</b> ${esc(err.message||err)}
    ${retryFn?`<button class="btn secondary" style="margin-left:10px">${esc(t("retry"))}</button>`:""}</div>`;
  if(retryFn) el.querySelector("button").addEventListener("click", retryFn);
}
const siteName = s => (lang==="hi" && s.name_hi) ? s.name_hi : pick(s,["name","title","site_name"],"Site");
const siteLat = s => num(pick(s,["latitude","lat"])) ?? num(pick(s.location||{},["latitude","lat"]));
const siteLng = s => num(pick(s,["longitude","lng","lon"])) ?? num(pick(s.location||{},["longitude","lng","lon"]));

async function loadSites(){
  try{
    const data = await api("/api/v1/sites");
    state.sites = asList(data);
  }catch(e){ state.sites = []; $("#gps-status").textContent = t("sites_fail"); }
  const opts = state.sites.map(s=>`<option value="${esc(s.id)}">${esc(siteName(s))}</option>`).join("");
  $("#site-select").innerHTML = `<option value="">${esc(t("site_none"))}</option>` + opts;
  $("#qr-site").innerHTML = opts || `<option value="">—</option>`;
  $("#her-site").innerHTML = `<option value="">${esc(t("her_site_none"))}</option>` + opts;
  const wanted = new URLSearchParams(location.search).get("site");
  const draft = JSON.parse(localStorage.getItem("dharohar-draft")||"{}");
  const preselect = wanted || draft.site_id;
  if(preselect && state.sites.some(s=>String(s.id)===String(preselect))){
    $("#site-select").value = preselect; onSiteChange();
  }
  if(draft.description) $("#desc").value = draft.description;
  if(wanted) $("#site-select").scrollIntoView({block:"center"});
}
function onSiteChange(){
  const s = state.sites.find(x=>String(x.id)===$("#site-select").value);
  if(s && siteLat(s)!==null){ $("#lat").value = siteLat(s).toFixed(6); $("#lng").value = siteLng(s).toFixed(6);
    $("#gps-status").textContent = siteName(s); }
  saveDraft();
}
$("#site-select").addEventListener("change", onSiteChange);
function saveDraft(){
  localStorage.setItem("dharohar-draft", JSON.stringify({description:$("#desc").value, site_id:$("#site-select").value}));
  $("#draft-saved").textContent = t("draft_saved");
}
$("#desc").addEventListener("input", saveDraft);

/* ---------- report: photo / voice / gps ---------- */
$("#photo").addEventListener("change", e => {
  const f = e.target.files[0]; $("#photo-msg").textContent = "";
  if(!f) return;
  if(!f.type.startsWith("image/")){ $("#photo-msg").textContent = t("need_photo"); e.target.value=""; return; }
  if(f.size > 10*1024*1024){ $("#photo-msg").textContent = t("photo_big"); e.target.value=""; return; }
  state.lastPhotoFile = f;
  const img = $("#photo-preview"); img.src = URL.createObjectURL(f); img.alt = f.name;
  img.classList.remove("hidden"); $("#photo-empty").classList.add("hidden");
});
let recorder=null, chunks=[];
$("#rec-btn").addEventListener("click", async () => {
  const btn=$("#rec-btn"), status=$("#rec-status");
  if(recorder && recorder.state==="recording"){ recorder.stop(); return; }
  if(!navigator.mediaDevices || !window.MediaRecorder){ status.textContent=t("rec_unsupported"); return; }
  try{
    const stream = await navigator.mediaDevices.getUserMedia({audio:true});
    recorder = new MediaRecorder(stream); chunks=[];
    recorder.ondataavailable = e => chunks.push(e.data);
    recorder.onstop = () => {
      stream.getTracks().forEach(tr=>tr.stop());
      state.audioBlob = new Blob(chunks,{type:recorder.mimeType||"audio/webm"});
      const a=$("#audio-playback"); a.src=URL.createObjectURL(state.audioBlob); a.classList.remove("hidden");
      $("#audio-clear").classList.remove("hidden");
      btn.classList.remove("recording"); btn.querySelector("span").textContent=t("record");
      status.textContent=t("voice_ready");
    };
    recorder.start(); btn.classList.add("recording");
    btn.querySelector("span").textContent=t("stop"); status.textContent=t("recording");
  }catch(e){ status.textContent=t("rec_denied"); }
});
$("#audio-clear").addEventListener("click", () => {
  state.audioBlob=null; $("#audio-playback").classList.add("hidden");
  $("#audio-clear").classList.add("hidden"); $("#rec-status").textContent="";
});
$("#gps-btn").addEventListener("click", () => {
  const st=$("#gps-status");
  if(!navigator.geolocation){ st.textContent=t("gps_fail"); return; }
  st.textContent=t("gps_wait");
  navigator.geolocation.getCurrentPosition(p=>{
    $("#lat").value=p.coords.latitude.toFixed(6); $("#lng").value=p.coords.longitude.toFixed(6);
    st.textContent=`${t("gps_ok")} (±${Math.round(p.coords.accuracy)} m)`;
  }, e=>{ st.textContent = e.code===1 ? t("gps_denied") : t("gps_fail"); },
  {enableHighAccuracy:true, timeout:12000});
});
let miniInit=false;
$("details").addEventListener("toggle", e => {
  if(!e.target.open || miniInit) return; miniInit=true;
  if(!window.L){ $("#mini-map").innerHTML=`<p class="hint" style="padding:12px">${esc(t("map_blocked"))}</p>`; return; }
  const m=L.map("mini-map").setView([24.585,73.68],13);
  addTiles(m, null);
  let marker=null;
  m.on("click", ev=>{ $("#lat").value=ev.latlng.lat.toFixed(6); $("#lng").value=ev.latlng.lng.toFixed(6);
    if(marker) marker.setLatLng(ev.latlng); else marker=L.marker(ev.latlng).addTo(m); });
  state.maps.mini=m; setTimeout(()=>m.invalidateSize(),100);
});

/* ---------- report submit + result ---------- */
function normalizeReport(data){
  const r = data.report||{}, i = data.incident||{}, a = data.analysis||data.ai_analysis||r.analysis||{};
  return {...a, ...r, ...i, ...data, analysis:a, report:r, incident:i};
}
function priorityOf(o){
  const p = pick(o,["priority_score","priority","score"]);
  if(p && typeof p==="object") return num(pick(p,["score","value","total"]));
  return num(p);
}
function priorityBand(o){
  const b = String(pick(o,["priority_band","priority_level","priority_label"],"")||"").toLowerCase();
  if(["high","medium","low"].includes(b)) return b;
  const s = priorityOf(o); if(s===null) return "medium";
  return s>=70 ? "high" : s>=40 ? "medium" : "low";
}
function factorsOf(o){
  let f = pick(o,["priority_factors","factors","score_factors","priority_breakdown","factor_breakdown"]);
  if(!f && o.priority && typeof o.priority==="object") f = pick(o.priority,["factors","breakdown"]);
  if(Array.isArray(f)) return f.map(x=>({name:pick(x,["name","factor","label"],"factor"),
    value:num(pick(x,["value","score","points","contribution"])), max:num(pick(x,["max","weight","max_points"]))||100,
    note:pick(x,["explanation","note","reason"],"")}));
  if(f && typeof f==="object") return Object.entries(f).map(([k,v])=>
    (v && typeof v==="object")
      ? {name:k, value:num(pick(v,["value","score","points","contribution"])), max:num(pick(v,["max","weight"]))||100, note:pick(v,["explanation","note"],"")}
      : {name:k, value:num(v), max:100, note:""});
  return [];
}
function factorBars(o){
  const fs = factorsOf(o);
  if(!fs.length) return "";
  const total = priorityOf(o);
  return `<h3>${esc(t("priority_why"))}</h3><div class="breakdown">` + fs.map(f=>{
    const pct = f.value===null ? 0 : Math.max(0,Math.min(100, f.max>0 ? f.value/f.max*100 : f.value));
    return `<div class="factor"><div class="factor-head"><span>${esc(factorLabel(f.name))}</span>
      <span class="mono factor-val">${f.value===null?"—":f.value}${f.max&&f.max!==100?" / "+f.max:""}</span></div>
      <div class="track"><div class="fill" style="width:${pct}%"></div></div>
      ${f.note?`<small class="hint">${esc(f.note)}</small>`:""}</div>`;
  }).join("") + (total!==null ? `<div class="breakdown-total">
      <span><span class="status-dot ${priorityBand(o)}" aria-hidden="true"></span>${esc(t("priority"))}</span>
      <b class="mono">${Math.round(total)} / 100</b></div>
      <div class="track total-track"><div class="fill" style="width:${Math.max(0,Math.min(100,total))}%"></div></div>` : "")
    + `</div>`;
}
/* v6 confidence meter: renders only a real value from the payload (0-1 or 0-100) */
function confidenceHtml(o){
  const a = o.analysis||{};
  let c = num(pick(a,["confidence","ai_confidence","confidence_score"]) ?? pick(o,["confidence","ai_confidence","confidence_score"]));
  if(c===null) return "";
  if(c<=1) c = c*100;
  c = Math.max(0,Math.min(100,Math.round(c)));
  return `<div class="conf-demo conf-real">
    <div class="conf-head"><span class="mono">${esc(t("conf_h"))}</span><b class="mono">${c}%</b></div>
    <div class="conf-meter" role="img" aria-label="${esc(t("conf_h"))} ${c}%"><span class="conf-knob" style="--p:${c}%"></span></div></div>`;
}
function listHtml(v){
  const arr = Array.isArray(v) ? v : (v ? [v] : []);
  return arr.length ? `<ul class="obs">${arr.map(x=>`<li>${esc(typeof x==="object"?JSON.stringify(x):x)}</li>`).join("")}</ul>` : "<p>—</p>";
}
function modeBadge(o){
  const mode = String(pick(o,["analysis_mode","mode","ai_mode","provider"],"")||"").toLowerCase();
  if(mode.includes("gemini")) return `<span class="badge mode-gemini">${esc(t("mode_gemini"))}</span>`;
  if(mode) return `<span class="badge mode-offline">${esc(t("mode_offline"))} (${esc(mode)})</span>`;
  return "";
}
function isDemo(o){ return o.is_demo===true || String(pick(o,["source_type","data_source","source"],"")).includes("demo") || String(pick(o,["source_type"],"")).includes("seeded"); }

$("#report-form").addEventListener("submit", async e => {
  e.preventDefault();
  const photo = $("#photo").files[0];
  if(photo) state.lastPhotoFile = photo;
  if(!photo){ const pm=$("#photo-msg"); pm.textContent=t("need_photo"); pm.scrollIntoView({behavior:"smooth",block:"center"}); return; }
  const lat=num($("#lat").value), lng=num($("#lng").value), siteId=$("#site-select").value;
  if(!siteId && (lat===null||lng===null)){ const gs=$("#gps-status"); gs.textContent=t("need_loc"); gs.scrollIntoView({behavior:"smooth",block:"center"}); return; }
  const fd = new FormData();
  fd.append("photo", photo); fd.append("image", photo); fd.append("file", photo);
  if(state.audioBlob){ fd.append("audio", state.audioBlob, "voice.webm"); fd.append("voice", state.audioBlob, "voice.webm"); }
  if(lat!==null){ fd.append("lat", lat); fd.append("latitude", lat); }
  if(lng!==null){ fd.append("lng", lng); fd.append("longitude", lng); }
  if(siteId) fd.append("site_id", siteId);
  fd.append("description", $("#desc").value||"");
  fd.append("language", lang);
  const btn=$("#submit-btn"); btn.disabled=true; $("#submit-progress").classList.remove("hidden");
  startAnalyzeProgress();
  const out=$("#report-result"); out.classList.remove("hidden"); out.innerHTML=`<p>${esc(t("analyzing"))}</p>`;
  try{
    const data = await api("/api/v1/reports",{method:"POST",body:fd});
    state.lastReport = normalizeReport(data);
    renderReportResult(state.lastReport);
    localStorage.removeItem("dharohar-draft");
  }catch(err){ showError(out, err, ()=>$("#report-form").requestSubmit()); }
  finally{ btn.disabled=false; stopAnalyzeProgress(); $("#submit-progress").classList.add("hidden"); }
});

function renderReportResult(o){
  const a=o.analysis||{};
  const cat = pick(o,["category"]) || pick(a,["category"],"unknown");
  const sevRaw = pick(a,["severity","visible_severity","estimated_severity"]) ?? pick(o,["severity"]);
  const sevNum = num(sevRaw);
  const sevLabel = sevNum!==null ? sevNum+" / 10" : titleCase(sevRaw||"unknown");
  const sevPct = sevNum!==null ? sevNum*10 : ({low:25,medium:55,high:85,critical:100}[String(sevRaw).toLowerCase()]||40);
  const sevClass = sevPct>=70?"sev-high":sevPct>=40?"sev-medium":"sev-low";
  const score = priorityOf(o), band = priorityBand(o);
  const dup = pick(o,["duplicate_status","duplicate","consolidation","duplicate_check"]);
  const dupText = !dup ? "—" : typeof dup==="object"
    ? esc(pick(dup,["status","message","result"], JSON.stringify(dup)))
    : esc(dupLabel(dup));
  const review = pick(a,["human_review_required","needs_human_review","human_review"]) ?? pick(o,["human_review_required","needs_human_review"]);
  const descEn = pick(a,["description_en","english_description","description_english"]) || pick(o,["description_en"]);
  const descHi = pick(a,["description_hi","hindi_description","description_hindi"]) || pick(o,["description_hi"]);
  const explanation = pick(o,["priority_explanation","explanation"]) || pick(o.priority||{},["explanation"]);
  const incidentId = pick(o.incident||{},["id"]) || pick(o,["incident_id"]);
  const reportId = pick(o.report||{},["id"]) || pick(o,["report_id","id"]);
  $("#report-result").innerHTML = `
   <h2>${esc(t("result_h"))}</h2>
   <p>${modeBadge({...a,...o})} ${isDemo(o)?`<span class="badge demo">${esc(t("demo_record"))}</span>`:""}
      ${review?`<span class="badge review">${esc(t("human_review"))}</span>`:`<span class="badge mode-gemini">${esc(t("no_review"))}</span>`}
      ${dup?`<span class="badge duplicate">${esc(t("duplicate"))}: ${dupText}</span>`:""}</p>
   <div class="result-grid"><div>
     <dl class="kv">
       <dt>${esc(t("category"))}</dt><dd><b>${esc(catLabel(cat))}</b></dd>
       <dt>${esc(t("report_id"))}</dt><dd>${esc(reportId??"—")}</dd>
       <dt>${esc(t("incident_id"))}</dt><dd>${esc(incidentId??"—")}</dd>
       <dt>${esc(t("dept"))}</dt><dd>${esc(pick(a,["recommended_department","department"])||pick(o,["recommended_department","department"],"—"))}</dd>
       <dt>${esc(t("status_word"))}</dt><dd>${esc(statusLabel(pick(o,["status"],"reported")))}</dd>
       ${pick(o,["evidence_quality"])!==null?`<dt>${esc(t("evidence_quality"))}</dt><dd>${esc(o.evidence_quality)}</dd>`:""}
     </dl>
     <h3>${esc(t("severity"))}: ${esc(sevLabel)}</h3>
     <div class="meter" role="img" aria-label="${esc(t("severity"))} ${esc(sevLabel)}"><i class="${sevClass}" style="width:${sevPct}%"></i></div>
     ${confidenceHtml(o)}
     <h3>${esc(t("observations"))}</h3>${listHtml(pick(a,["observations","visible_observations"])||pick(o,["observations"]))}
     <h3>${esc(t("limitations"))}</h3>${listHtml(pick(a,["limitations","evidence_limitations","uncertainty"])||pick(o,["limitations"]))}
     <h3>${esc(t("action"))}</h3><p>${esc(pick(a,["recommended_action","suggested_action","action"])||pick(o,["recommended_action"],"—"))}</p>
     ${descEn?`<h3>${esc(t("english_word"))}</h3><p>${esc(descEn)}</p>`:""}
     ${descHi?`<h3>${esc(t("hindi_word"))}</h3><p lang="hi">${esc(descHi)}</p>`:""}
   </div><div>
     <span class="hint" style="font-weight:800;letter-spacing:.06em">${esc(t("priority").toUpperCase())}</span>
     <div class="big-score">${score===null?"—":Math.round(score)}<small style="font-size:1rem"> / 100 · ${esc(t(band==="high"?"pri_high":band==="medium"?"pri_med":"pri_low"))}</small></div>
     ${factorBars(o)}
     ${explanation?listHtml(explanation):""}
     <div class="row wrap">
       <button class="btn primary" id="grievance-btn" ${incidentId?"":"disabled"}>${esc(t("gen_grievance"))}</button>
       <button class="btn secondary" id="result-map-btn">${esc(t("view_map"))}</button>
     </div>
     <div id="grievance-out" aria-live="polite"></div>
   </div></div>`;
  $("#result-map-btn").addEventListener("click", ()=>showView("map"));
  const gb=$("#grievance-btn");
  if(gb) gb.addEventListener("click", ()=>generateGrievance(incidentId, $("#grievance-out")));
  $("#report-result").scrollIntoView({behavior:"smooth",block:"start"});
}

async function generateGrievance(incidentId, out){
  out.innerHTML=`<p>${esc(t("loading"))}</p>`;
  try{
    const g = await api("/api/v1/grievances/generate",{method:"POST",
      headers:{"Content-Type":"application/json"},
      body:JSON.stringify({incident_id:incidentId, language:lang})});
    renderGrievance(g, out, incidentId);
  }catch(err){ showError(out, err, ()=>generateGrievance(incidentId,out)); }
}
function renderGrievance(g, out, incidentId){
  const hi = pick(g,["hindi_draft","draft_hi","hindi","description_hi"],"");
  const en = pick(g,["english_draft","draft_en","english","description_en"],"");
  const gid = pick(g,["id","grievance_id"]);
  const pdf = pick(g,["pdf_url","pdf"]) || (gid ? `/api/v1/grievances/${gid}/pdf` : null);
  const sampark = pick(g,["sampark_url","portal_url"]) || "https://sampark.rajasthan.gov.in/";
  const complaint = (lang==="hi" ? g.complaint_text_hi : g.complaint_text_en) || "";
  const wa = (lang==="hi" ? g.whatsapp_url_hi : g.whatsapp_url_en)
    || (complaint ? "https://wa.me/919461067924?text="+encodeURIComponent(complaint) : null);
  const uid = "gr-" + Math.random().toString(36).slice(2,8);
  const photoFile = state.lastPhotoFile || null;
  const canShareFiles = !!(photoFile && navigator.share && navigator.canShare
    && navigator.canShare({files:[photoFile]}));
  const canShare = !!navigator.share;
  const incId = incidentId || g.incident_id || null;
  out.innerHTML = `<h3>${esc(t("grievance_h"))}</h3>
   <p class="hint">${esc(t("grievance_note"))}</p>
   ${pick(g,["recommended_department","department"])?`<p><b>${esc(t("dept"))}:</b> ${esc(pick(g,["recommended_department","department"]))}</p>`:""}
   <h4>${esc(t("choose_channel"))}</h4>
   <div class="channel-grid">
     <div class="channel-card fastest">
       <b>${esc(t("ch_wa_t"))}</b><p class="hint">${esc(t("ch_wa_p"))}</p>
       <div class="row wrap">
         ${canShare?`<button class="btn primary" id="${uid}-share">${esc(t(canShareFiles?"share_photo":"share_text"))}</button>`:""}
         ${wa?`<a class="btn ${canShare?"secondary":"primary"}" id="${uid}-wa" href="${esc(wa)}" target="_blank" rel="noopener">${esc(t("wa_send"))}</a>`:""}
       </div>
       ${canShare?`<p class="hint">${esc(t(canShareFiles?"share_note":"share_note_nophoto"))}</p>`:`<p class="hint">${esc(t("wa_note"))}</p>`}
     </div>
     <div class="channel-card">
       <b>${esc(t("ch_call_t"))}</b><p class="hint">${esc(t("ch_call_p"))}</p>
       <div class="row wrap"><a class="btn secondary" href="tel:181">${esc(t("call_181"))}</a></div>
     </div>
     <div class="channel-card">
       <b>${esc(t("ch_email_t"))}</b><p class="hint">${esc(t("ch_email_p"))}</p>
       <div class="row wrap">
         <button class="btn secondary" id="${uid}-email-open" ${incId?"":"disabled"}>${esc(t("send_sampark"))}</button>
       </div>
       <form id="${uid}-email-form" class="sampark-form" hidden>
         <label>${esc(t("your_name"))}<input id="${uid}-name" type="text" autocomplete="name" maxlength="80"></label>
         <label>${esc(t("your_mobile"))}<input id="${uid}-mobile" type="tel" inputmode="numeric" autocomplete="tel" maxlength="13"></label>
         <label>${esc(t("your_email_opt"))}<input id="${uid}-email" type="email" autocomplete="email"></label>
         <label class="consent"><input id="${uid}-consent" type="checkbox"> ${esc(t("consent_label"))}</label>
         <p class="hint" id="${uid}-form-msg" role="alert"></p>
         <button class="btn primary" type="submit" id="${uid}-email-send">${esc(t("send_now"))}</button>
       </form>
       <div id="${uid}-email-out" aria-live="polite"></div>
     </div>
   </div>
   <label for="${uid}-text">${esc(t("complaint_ready"))}</label>
   <textarea id="${uid}-text" ${lang==="hi"?'lang="hi"':""} rows="6">${esc(complaint)}</textarea>
   <div class="row wrap">
     <button class="btn secondary" data-copy="${uid}-text">${esc(t("copy_complaint"))}</button>
   </div>
   <details><summary>${esc(t("call_script_h"))}</summary><p ${lang==="hi"?'lang="hi"':""}>${esc(complaint)}</p></details>
   <div class="grievance-grid">
     <div><label for="${uid}-hi">${esc(t("hindi_draft"))}</label>
       <textarea id="${uid}-hi" lang="hi">${esc(hi)}</textarea>
       <button class="btn secondary" data-copy="${uid}-hi">${esc(t("copy"))}</button></div>
     <div><label for="${uid}-en">${esc(t("english_draft"))}</label>
       <textarea id="${uid}-en">${esc(en)}</textarea>
       <button class="btn secondary" data-copy="${uid}-en">${esc(t("copy"))}</button></div>
   </div>
   <div class="row wrap">
     ${pdf?`<a class="btn secondary" href="${esc(pdf)}" download target="_blank" rel="noopener">${esc(t("download_pdf"))}</a>`:""}
     <a class="btn secondary" href="${esc(sampark)}" target="_blank" rel="noopener">${esc(t("sampark"))}</a>
   </div>`;
  const ta=document.getElementById(uid+"-text"), waBtn=document.getElementById(uid+"-wa");
  const shareBtn=document.getElementById(uid+"-share");
  if(shareBtn) shareBtn.addEventListener("click", async()=>{
    const text=ta?ta.value:complaint;
    try{
      if(canShareFiles) await navigator.share({files:[photoFile], text, title:t("grievance_h")});
      else await navigator.share({text, title:t("grievance_h")});
    }catch(e){
      if(e && e.name==="AbortError") return; /* user closed share sheet */
      if(waBtn) window.open(waBtn.href,"_blank","noopener");
    }
  });
  if(ta && waBtn) ta.addEventListener("input", ()=>{
    waBtn.href="https://wa.me/919461067924?text="+encodeURIComponent(ta.value); });
  const emailOpen=document.getElementById(uid+"-email-open"),
        emailForm=document.getElementById(uid+"-email-form"),
        emailOut=document.getElementById(uid+"-email-out");
  if(emailOpen && emailForm) emailOpen.addEventListener("click", ()=>{
    emailForm.hidden=!emailForm.hidden;
    if(!emailForm.hidden) document.getElementById(uid+"-name").focus();
  });
  if(emailForm) emailForm.addEventListener("submit", async(ev)=>{
    ev.preventDefault();
    const name=document.getElementById(uid+"-name").value.trim(),
          mobile=document.getElementById(uid+"-mobile").value.trim(),
          email=document.getElementById(uid+"-email").value.trim(),
          consent=document.getElementById(uid+"-consent").checked,
          msgEl=document.getElementById(uid+"-form-msg"),
          sendBtn=document.getElementById(uid+"-email-send");
    if(name.length<2 || !/^[6-9]\d{9}$/.test(mobile.replace(/\D/g,"").replace(/^91(?=\d{10}$)/,"")) || !consent){
      msgEl.textContent=t("fill_fields"); return;
    }
    msgEl.textContent=""; sendBtn.disabled=true; sendBtn.textContent=t("sending");
    try{
      const d=await api("/api/v1/grievances/send-to-sampark",{method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({incident_id:incId,citizen_name:name,citizen_mobile:mobile,
          citizen_email:email||null,consent:true,language:lang})});
      const time=d.sent_at?new Date(d.sent_at).toLocaleString(lang==="hi"?"hi-IN":"en-IN"):"";
      const views={
        sent:[t("sent_h"),t("sent_p").replace("{time}",time)],
        already_sent:[t("already_h"),t("already_p")],
        queued_setup_pending:[t("queued_h"),t("queued_p")],
        send_failed:[t("failed_h"),t("failed_p")]};
      const v=views[d.status]||[t("failed_h"),t("failed_p")];
      emailOut.innerHTML=`<div class="alert ${d.status==="sent"||d.status==="already_sent"?"warn":"error"}" role="status" style="margin:12px 0">
        <b>${esc(v[0])}</b><p>${esc(v[1])}</p>
        ${d.mailto_url?`<a class="btn secondary" href="${esc(d.mailto_url)}">${esc(t("mailto_btn"))}</a>`:""}
        </div>`;
      if(d.status==="sent"||d.status==="already_sent") emailForm.hidden=true;
    }catch(err){
      emailOut.innerHTML=`<div class="alert error" role="alert" style="margin:12px 0"><b>${esc(t("failed_h"))}</b><p>${esc(err.message||"")}</p></div>`;
    }finally{ sendBtn.disabled=false; sendBtn.textContent=t("send_now"); }
  });
  $$("[data-copy]",out).forEach(b=>b.addEventListener("click", async()=>{
    const el=document.getElementById(b.dataset.copy);
    try{ await navigator.clipboard.writeText(el.value); const o=b.textContent; b.textContent=t("copied"); setTimeout(()=>b.textContent=o,1600); }
    catch(e){ el.select(); document.execCommand("copy"); }
  }));
}

/* ---------- QR ---------- */
$("#qr-btn").addEventListener("click", async () => {
  const id=$("#qr-site").value, out=$("#qr-out");
  if(!id) return;
  const link = `${location.origin}${location.pathname}?site=${encodeURIComponent(id)}`;
  out.innerHTML=`<p>${esc(t("loading"))}</p>`;
  try{
    const d = await api(`/api/v1/sites/${encodeURIComponent(id)}/qr`);
    const img = pick(d,["qr_image","qr_code","image_url","qr_url","data_url","qr_data_url","png_url"]);
    const url = pick(d,["url","link","report_url"]) || link;
    out.innerHTML = `${img?`<img class="qr-out-img" alt="QR" src="${esc(img)}">`:`<p class="hint">${esc(t("qr_fail"))}</p>`}
      <p><b>${esc(t("qr_url"))}</b> <a href="${esc(url)}">${esc(url)}</a></p>`;
  }catch(err){
    out.innerHTML=`<p class="hint">${esc(t("qr_fail"))} (${esc(err.message)})</p>
      <p><b>${esc(t("qr_url"))}</b> <a href="${esc(link)}">${esc(link)}</a></p>`;
  }
});

/* ---------- map ---------- */
const incLat = i => num(pick(i,["latitude","lat"])) ?? num(pick(i.location||{},["latitude","lat"]));
const incLng = i => num(pick(i,["longitude","lng","lon"])) ?? num(pick(i.location||{},["longitude","lng","lon"]));
const incTitle = i => pick(i,["title","name"]) || titleCase(pick(i,["category"],"incident"));
function fillSelect(sel, values){
  const cur=sel.value;
  sel.innerHTML=`<option value="">${esc(t("all"))}</option>`+[...new Set(values.filter(Boolean))]
    .map(v=>`<option value="${esc(v)}">${esc(valueLabel(v))}</option>`).join("");
  sel.value=cur;
}
async function loadIncidents(force){
  if(state.loaded.incidents && !force && state.incidents.length) { renderIncidentList(); drawMarkers(); return; }
  try{
    const data = await api("/api/v1/incidents");
    state.incidents = asList(data); state.loaded.incidents=true;
    fillSelect($("#map-cat"), state.incidents.map(i=>i.category));
    fillSelect($("#map-status"), state.incidents.map(i=>i.status));
    fillSelect($("#dash-status"), state.incidents.map(i=>i.status));
  }catch(err){
    $("#incident-list").innerHTML=""; showError($("#incident-list"), err, ()=>loadIncidents(true));
    return;
  }
  renderIncidentList(); drawMarkers();
}
function filteredIncidents(){
  const q=$("#map-search").value.trim().toLowerCase(), cat=$("#map-cat").value,
        st=$("#map-status").value, pri=$("#map-pri").value;
  return state.incidents.filter(i=>{
    if(cat && i.category!==cat) return false;
    if(st && i.status!==st) return false;
    if(pri && priorityBand(i)!==pri) return false;
    if(q && !JSON.stringify(i).toLowerCase().includes(q)) return false;
    return true;
  });
}
function renderIncidentList(){
  const list=$("#incident-list"); if(!list) return;
  const items=filteredIncidents();
  const mc=$("#map-count");
  if(mc) mc.textContent = t("map_showing").replace("{n}",items.length).replace("{total}",state.incidents.length);
  list.innerHTML = items.length ? items.map(i=>{
    const band=priorityBand(i), score=priorityOf(i);
    return `<button class="incident-card task-row pri-${band} ${state.selectedIncident&&String(state.selectedIncident.id)===String(i.id)?"selected":""}" data-inc="${esc(i.id)}">
      <span class="task-check ${["closed","resolved"].includes(i.status)?"done":""}" aria-hidden="true"></span>
      <span class="task-main"><b>${esc(incTitle(i))} ${isDemo(i)?`<span class="badge demo">${esc(t("demo_record"))}</span>`:""}</b>
      <small><span class="tag-chip tag-${band}">${esc(catLabel(i.category))}</span> ${esc(statusLabel(i.status||"reported"))}
      · ${esc(pick(i,["report_count","reports"],1))} ${esc(t("reports_word"))}
      ${incLat(i)!==null?`· <span class="value-chip mono">${incLat(i).toFixed(4)}, ${incLng(i).toFixed(4)}</span>`:""}</small></span>
      <span class="task-due mono">${score!==null?Math.round(score)+"/100":"—"}<small>${esc(t(band==="high"?"pri_high":band==="medium"?"pri_med":"pri_low"))}</small></span></button>`;
  }).join("") : `<div class="empty-state"><p>${esc(t("no_incidents"))}</p>
      <button type="button" class="btn primary" id="map-clear-filters">${esc(t("clear_filters"))}</button></div>`;
  const cf=$("#map-clear-filters");
  if(cf) cf.addEventListener("click",()=>{
    $("#map-search").value=""; $("#map-cat").value=""; $("#map-status").value=""; $("#map-pri").value="";
    renderIncidentList(); drawMarkers();
  });
  $$("[data-inc]",list).forEach(b=>b.addEventListener("click",()=>{
    const inc=state.incidents.find(x=>String(x.id)===b.dataset.inc);
    if(inc) selectIncident(inc, true);
  }));
}
["map-search","map-cat","map-status","map-pri"].forEach(id=>
  document.getElementById(id).addEventListener("input",()=>{ renderIncidentList(); drawMarkers(); }));
$("#map-hot").addEventListener("change", drawMarkers);
$("#map-refresh").addEventListener("click", ()=>loadIncidents(true));

function initMap(){
  if(state.maps.main) return;
  if(!window.L){ const f=$("#map-fallback"); f.textContent=t("map_blocked"); f.classList.remove("hidden"); return; }
  const m=L.map("map").setView([24.585,73.68],13);
  addTiles(m, "#map-fallback");
  state.maps.main=m; state.markerLayer=L.layerGroup().addTo(m);
  drawMarkers();
}
function shapeIcon(band){
  const shape = band==="high" ? "diamond" : band==="medium" ? "square" : "circle";
  return L.divIcon({className:"", iconSize:[18,18], iconAnchor:[9,9],
    html:`<span class="shape ${shape} ${band}" style="width:15px;height:15px;display:block"></span>`});
}
function drawMarkers(){
  const m=state.maps.main; if(!m||!state.markerLayer) return;
  state.markerLayer.clearLayers();
  const showInc = !$("#layer-incidents") || $("#layer-incidents").checked;
  const showSites = !$("#layer-sites") || $("#layer-sites").checked;
  const showLakes = !$("#layer-lakes") || $("#layer-lakes").checked;
  if(showLakes && typeof LAKES!=="undefined"){
    LAKES.forEach(l=>L.polygon(l.coords,{color:"#347D91",weight:2,fillColor:"#347D91",fillOpacity:.22})
      .bindPopup(`<b>${esc(l.name)}</b><br>${esc(t("lake_approx"))}`)
      .addTo(state.markerLayer));
  }
  if(showSites) state.sites.forEach(s=>{
    if(siteLat(s)===null) return;
    L.marker([siteLat(s),siteLng(s)],{icon:L.divIcon({className:"",iconSize:[18,18],iconAnchor:[9,9],
      html:`<span class="shape site-mark" style="width:16px;height:16px;display:block"></span>`})})
      .bindPopup(`<b>${esc(siteName(s))}</b><br>${esc(pick(s,["description"],""))}`)
      .addTo(state.markerLayer);
  });
  if(!showInc) return;
  /* jitter: incidents sharing (near-)identical coords are offset in a small
     ring so markers stay readable/tappable instead of stacking invisibly */
  const seen={};
  filteredIncidents().forEach(i=>{
    if(incLat(i)===null) return;
    const band=priorityBand(i);
    const key=incLat(i).toFixed(4)+","+incLng(i).toFixed(4);
    const n=seen[key]=(seen[key]||0)+1;
    let lat=incLat(i), lng=incLng(i);
    if(n>1){ const ang=(n-1)*2.399963, r=0.00035*Math.sqrt(n-1);
      lat+=r*Math.cos(ang); lng+=r*Math.sin(ang); }
    if($("#map-hot").checked){
      const score=priorityOf(i)||40;
      const count=num(pick(i,["report_count","reports"],1))||1;
      L.circle([lat,lng],{radius:50+score*1.6+count*25,color:"#B78129",weight:1.5,
        fillColor:"#B78129",fillOpacity:0.13}).addTo(state.markerLayer);
    }
    L.marker([lat,lng],{icon:shapeIcon(band),
      title:`${incTitle(i)} — ${band} priority`})
      .on("click",()=>selectIncident(i,false))
      .bindPopup(`<b>${esc(incTitle(i))}</b><br>${esc(catLabel(i.category))} · ${esc(t(band==="high"?"pri_high":band==="medium"?"pri_med":"pri_low"))}`)
      .addTo(state.markerLayer);
  });
}
async function selectIncident(inc, pan){
  state.selectedIncident=inc; renderIncidentList(); renderDetail(inc);
  if(pan && state.maps.main && incLat(inc)!==null)
    state.maps.main.setView([incLat(inc),incLng(inc)], Math.max(state.maps.main.getZoom(),15));
  try{ /* enrich with detail endpoint; keep list data if it fails */
    const d=await api(`/api/v1/incidents/${encodeURIComponent(inc.id)}`);
    const full={...inc, ...(d.incident||d)};
    if(String(state.selectedIncident.id)===String(inc.id)){ state.selectedIncident=full; renderDetail(full); }
  }catch(e){/* detail panel already rendered from list data */}
}
function renderDetail(i){
  const el=$("#incident-detail"); el.classList.remove("hidden");
  const band=priorityBand(i), score=priorityOf(i);
  const photo=pick(i,["photo_url","image_url","media_url","thumbnail_url"]) ||
    pick((i.reports&&i.reports[0])||{},["photo_url","image_url","media_url"]);
  el.innerHTML=`
   <h3>${esc(incTitle(i))} ${isDemo(i)?`<span class="badge demo">${esc(t("demo_record"))}</span>`:""}</h3>
   ${photo?`<img class="evidence" src="${esc(photo)}" alt="${esc(incTitle(i))}">`:""}
   <dl class="kv">
     <dt>${esc(t("category"))}</dt><dd>${esc(catLabel(i.category))}</dd>
     <dt>${esc(t("priority"))}</dt><dd><b>${score===null?"—":Math.round(score)}/100</b> · ${esc(t(band==="high"?"pri_high":band==="medium"?"pri_med":"pri_low"))}</dd>
     <dt>${esc(t("status_word"))}</dt><dd>${esc(statusLabel(i.status||"reported"))}</dd>
     <dt>${esc(t("reports_word"))}</dt><dd>${esc(pick(i,["report_count","reports"],1))}</dd>
     <dt>${esc(t("dept"))}</dt><dd>${esc(pick(i,["recommended_department","department"],"—"))}</dd>
     ${incLat(i)!==null?`<dt>${esc(t("gps_label"))}</dt><dd>${incLat(i).toFixed(5)}, ${incLng(i).toFixed(5)}</dd>`:""}
     ${pick(i,["created_at"])?`<dt>${esc(t("selected"))}</dt><dd>${esc(fmtDate(i.created_at))}</dd>`:""}
   </dl>
   ${pick(i,["description","description_en"])?`<p>${esc(pick(i,["description","description_en"]))}</p>`:""}
   ${pick(i,["description_hi"])?`<p lang="hi">${esc(i.description_hi)}</p>`:""}
   ${factorBars(i)}
   <div class="row wrap"><button class="btn secondary" id="detail-grievance">${esc(t("gen_grievance"))}</button></div>
   <div id="detail-grievance-out" aria-live="polite"></div>
   <hr>
   <h3>${esc(t("resolution_h"))}</h3><p class="hint">${esc(t("resolution_p"))}</p>
   <label for="res-file">${esc(t("resolution_btn"))}</label>
   <input type="file" id="res-file" accept="image/*" capture="environment">
   <div class="row"><button class="btn primary" id="res-btn">${esc(t("resolution_btn"))}</button></div>
   <div id="res-out" aria-live="polite"></div>`;
  $("#detail-grievance").addEventListener("click",()=>generateGrievance(i.id,$("#detail-grievance-out")));
  $("#res-btn").addEventListener("click", async()=>{
    const f=$("#res-file").files[0], out=$("#res-out");
    if(!f){ out.innerHTML=`<p class="field-msg">${esc(t("need_photo"))}</p>`; return; }
    const fd=new FormData(); fd.append("photo",f); fd.append("image",f); fd.append("file",f);
    out.innerHTML=`<p>${esc(t("loading"))}</p>`;
    try{
      const d=await api(`/api/v1/incidents/${encodeURIComponent(i.id)}/resolution`,{method:"POST",body:fd});
      const rec=pick(d,["recommendation","verdict","result","comparison_result","summary"]);
      out.innerHTML=`<div class="alert"><b>${esc(t("recommendation"))}:</b>
        ${esc(typeof rec==="object"?JSON.stringify(rec):(rec||JSON.stringify(d)))}
        ${pick(d,["summary_hi"])?`<p lang="hi">${esc(d.summary_hi)}</p>`:""}
        <p class="hint">${esc(t("human_review"))} — ${esc(t("dash_p"))}</p></div>`;
      loadIncidents(true);
    }catch(err){ showError(out,err,null); }
  });
}

/* ---------- heritage memory ---------- */
$("#her-site").addEventListener("change", async e=>{
  const id=e.target.value, strip=$("#her-history");
  state.baselineId=null; state.baselineUrl=null; strip.innerHTML="";
  if(!id) return;
  strip.innerHTML=`<span class="hint">${esc(t("loading"))}</span>`;
  try{
    const d=await api(`/api/v1/sites/${encodeURIComponent(id)}/history`);
    const imgs=asList(d);
    if(!imgs.length){ strip.innerHTML=`<span class="hint">${esc(t("history_none"))}</span>`; return; }
    strip.innerHTML=imgs.map(im=>{
      const url=pick(im,["image_url","url","photo_url","media_url"]);
      return `<button type="button" data-base-id="${esc(im.id??"")}" data-base-url="${esc(url||"")}">
        ${url?`<img src="${esc(url)}" alt="">`:""}
        <small>${esc(fmtDate(pick(im,["capture_date","captured_at","created_at"])))}
        ${pick(im,["source"])?"· "+esc(im.source):""}${isDemo(im)?" · demo":""}</small></button>`;
    }).join("");
    $$("[data-base-id]",strip).forEach(b=>b.addEventListener("click",()=>{
      $$("button",strip).forEach(x=>x.classList.remove("selected")); b.classList.add("selected");
      state.baselineId=b.dataset.baseId||null; state.baselineUrl=b.dataset.baseUrl||null;
      $("#compare-out").innerHTML=`<p class="hint">${esc(t("baseline_pick"))}</p>`;
    }));
    const first=strip.querySelector("button"); if(first) first.click();
  }catch(err){ showError(strip,err,null); }
});
function baSlider(beforeUrl, afterUrl, boxes){
  const boxHtml=(boxes||[]).map((b,idx)=>{
    let x=num(pick(b,["x","x_min","left"])), y=num(pick(b,["y","y_min","top"])),
        w=num(pick(b,["width","w"])), h=num(pick(b,["height","h"]));
    if(w===null && num(b.x_max)!==null){ w=num(b.x_max)-x; h=num(b.y_max)-y; }
    if(x===null) return "";
    /* values >1.5 are pixels of an unknown-size image; treat >100 as % clamp, 0-1 as fraction */
    const pct=v=> v===null?0 : v<=1.5 ? v*100 : Math.min(100,v);
    return `<div class="change-box" style="left:${pct(x)}%;top:${pct(y)}%;width:${pct(w)||12}%;height:${pct(h)||12}%">
      <span>${esc(pick(b,["label"],t("change_region")+" "+(idx+1)))}</span></div>`;
  }).join("");
  return `<div class="ba-wrap" id="ba-wrap">
    <img class="ba-before-img" src="${esc(beforeUrl)}" alt="${esc(t("before"))}">
    <span class="ba-tag before">${esc(t("before"))}</span><span class="ba-tag after">${esc(t("after"))}</span>
    <div class="ba-after" id="ba-after" style="clip-path:inset(0 0 0 50%)">
      <img src="${esc(afterUrl)}" alt="${esc(t("after"))}">${boxHtml}
    </div>
    <div class="ba-handle" id="ba-handle" style="left:50%" role="slider" tabindex="0"
      aria-label="${esc(t("ba_slider"))}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50"></div>
  </div>`;
}
function wireSlider(){
  const wrap=$("#ba-wrap"); if(!wrap) return;
  const after=$("#ba-after"), handle=$("#ba-handle");
  const set=pct=>{ pct=Math.max(0,Math.min(100,pct));
    after.style.clipPath=`inset(0 0 0 ${pct}%)`; handle.style.left=pct+"%";
    handle.setAttribute("aria-valuenow",Math.round(pct)); };
  let drag=false;
  const move=e=>{ if(!drag) return; const r=wrap.getBoundingClientRect();
    const x=(e.touches?e.touches[0].clientX:e.clientX); set((x-r.left)/r.width*100); };
  wrap.addEventListener("pointerdown",e=>{drag=true;move(e);});
  window.addEventListener("pointermove",move);
  window.addEventListener("pointerup",()=>drag=false);
  handle.addEventListener("keydown",e=>{
    const cur=Number(handle.getAttribute("aria-valuenow"));
    if(e.key==="ArrowLeft"){set(cur-4);e.preventDefault();}
    if(e.key==="ArrowRight"){set(cur+4);e.preventDefault();}
  });
}
async function runComparison(extra){
  const out=$("#compare-out");
  const baseFile=$("#baseline-file").files[0], curFile=$("#current-file").files[0];
  const siteId=$("#her-site").value;
  if(!extra && !curFile){ out.innerHTML=`<p class="field-msg">${esc(t("compare_need"))}</p>`; return; }
  if(!extra && !baseFile && !state.baselineId && !state.baselineUrl){
    out.innerHTML=`<p class="field-msg">${esc(t("compare_need"))}</p>`; return; }
  const fd=new FormData();
  if(baseFile){ fd.append("baseline",baseFile); fd.append("baseline_image",baseFile); }
  if(curFile){ fd.append("current",curFile); fd.append("current_image",curFile); }
  if(state.baselineId) fd.append("baseline_image_id",state.baselineId);
  if(siteId) fd.append("site_id",siteId);
  if(extra) Object.entries(extra).forEach(([k,v])=>fd.append(k,v));
  fd.append("language",lang);
  $("#compare-progress").classList.remove("hidden"); out.innerHTML="";
  try{
    const d=await api("/api/v1/comparisons",{method:"POST",body:fd});
    renderComparison(d, baseFile, curFile);
  }catch(err){ showError(out,err,()=>runComparison(extra)); }
  finally{ $("#compare-progress").classList.add("hidden"); }
}
function renderComparison(d, baseFile, curFile){
  const c=d.comparison||d;
  const before=pick(c,["baseline_url","baseline_image_url","before_url","aligned_baseline_url"]) ||
    (baseFile?URL.createObjectURL(baseFile):state.baselineUrl);
  const after=pick(c,["current_url","current_image_url","after_url","aligned_current_url","difference_image_url"]) ||
    (curFile?URL.createObjectURL(curFile):null);
  const boxes=pick(c,["change_regions","regions","boxes","differences"],[])||[];
  const align=pick(c,["alignment_quality","alignment","alignment_score"]);
  const ssim=pick(c,["ssim","similarity_score","ssim_score","structural_similarity"]);
  const verdict=pick(c,["verdict","result","status"],"—");
  const sumEn=pick(c,["summary_en","observation_summary","summary","change_summary"]);
  const sumHi=pick(c,["summary_hi","observation_summary_hi"]);
  $("#compare-out").innerHTML=`
   ${isDemo(c)?`<p><span class="badge demo">${esc(t("demo_pair_note"))}</span></p>`:""}
   ${before&&after?baSlider(before,after,Array.isArray(boxes)?boxes:[]):""}
   <div class="stat-row">
     <div class="stat"><b>${esc(align??"—")}</b><span>${esc(t("alignment").toUpperCase())}</span></div>
     <div class="stat"><b>${ssim===null||ssim===undefined?"—":esc(typeof ssim==="number"?ssim.toFixed(3):ssim)}</b><span>${esc(t("ssim").toUpperCase())}</span></div>
     <div class="stat"><b>${esc(verdictLabel(verdict))}</b><span>${esc(t("verdict").toUpperCase())}</span></div>
     ${pick(c,["matched_keypoints","good_matches","inliers"])!==null?
       `<div class="stat"><b>${esc(pick(c,["matched_keypoints","good_matches","inliers"]))}</b><span>${esc(t("matched_keypoints"))}</span></div>`:""}
   </div>
   <h3>${esc(t("summary"))}</h3>
   ${sumEn?`<p>${esc(sumEn)}</p>`:"<p>—</p>"}${sumHi?`<p lang="hi">${esc(sumHi)}</p>`:""}
   <h3>${esc(t("limitations"))}</h3>${listHtml(pick(c,["limitations","caveats"]))}
   ${modeBadge(c)}`;
  wireSlider();
}
$("#compare-btn").addEventListener("click",()=>runComparison(null));
$("#compare-demo").addEventListener("click", async()=>{
  /* Prefer a seeded site-history pair; fall back to server demo flag. */
  const site=state.sites[0];
  if(site){
    $("#her-site").value=site.id;
    $("#her-site").dispatchEvent(new Event("change"));
    await new Promise(r=>setTimeout(r,600));
  }
  runComparison({demo:"true", use_demo_pair:"true"});
});

/* ---------- satellite ---------- */
const LAKES=[
 {name:"Lake Pichola",coords:[[24.583,73.664],[24.580,73.672],[24.574,73.676],[24.566,73.672],[24.565,73.663],[24.572,73.658],[24.580,73.659]]},
 {name:"Fateh Sagar Lake",coords:[[24.603,73.668],[24.600,73.680],[24.592,73.685],[24.585,73.680],[24.586,73.668],[24.594,73.662]]}
];
function initSatMap(){
  if(state.maps.sat) return;
  if(!window.L){ const f=$("#sat-map-fallback"); f.textContent=t("map_blocked"); f.classList.remove("hidden"); return; }
  const m=L.map("sat-map").setView([24.585,73.672],13);
  addTiles(m, "#sat-map-fallback");
  state.maps.sat=m; state.lakeLayer=L.layerGroup().addTo(m);
  drawLakes();
}
function drawLakes(){
  if(!state.lakeLayer) return;
  state.lakeLayer.clearLayers();
  if(!$("#sat-lakes").checked) return;
  LAKES.forEach(l=>L.polygon(l.coords,{color:"#347D91",weight:2,fillColor:"#347D91",fillOpacity:.28})
    .bindPopup(`<b>${esc(l.name)}</b><br>${esc(t("lake_approx"))}`)
    .addTo(state.lakeLayer));
}
$("#sat-lakes").addEventListener("change",drawLakes);

async function loadSatellite(keep){
  const out=$("#sat-out");
  if(!keep) out.innerHTML=`<p>${esc(t("loading"))}</p>`;
  try{
    const d=await api("/api/v1/satellite/observations");
    const obs=asList(d); state.loaded.satellite=true;
    const seeded = obs.some(o=>String(pick(o,["source_type","data_source"],"")).includes("seeded")||isDemo(o)) ||
      String(pick(d,["source_type"],"")).includes("seeded");
    $("#sat-banner").innerHTML=`<div class="alert ${seeded?"warn":""}"><b>${esc(seeded?t("sat_demo"):t("sat_live"))}</b></div>`;
    const byLake={};
    obs.forEach(o=>{ const k=pick(o,["water_body_name","lake","name","water_body"],"Lake");
      (byLake[k]=byLake[k]||[]).push(o); });
    out.innerHTML=Object.entries(byLake).map(([lake,rows])=>{
      rows.sort((a,b)=>String(pick(a,["observation_date","date"])).localeCompare(String(pick(b,["observation_date","date"]))));
      const areas=rows.map(r=>num(pick(r,["estimated_area","area_km2","area","surface_area_km2","estimated_area_km2"])));
      const max=Math.max(...areas.filter(a=>a!==null),0.0001);
      const first=areas.find(a=>a!==null), last=[...areas].reverse().find(a=>a!==null);
      const delta=(first!==undefined&&last!==undefined&&rows.length>1)?last-first:null;
      const pct=delta!==null&&first?delta/first*100:null;
      return `<article class="lake-card"><h3>${esc(lake)}
        ${rows.some(isDemo)?`<span class="badge demo">${esc(t("demo_record"))}</span>`:""}</h3>
       <div class="area-bars">${rows.map((r,idx)=>{
         const a=areas[idx];
         return `<div class="area-row"><span>${esc(fmtDate(pick(r,["observation_date","date"])))}</span>
           <div class="area-track"><div class="area-fill ${idx===0?"old":""}" style="width:${a===null?0:a/max*100}%"></div></div>
           <span>${a===null?"—":a.toFixed(2)+" km²"}</span></div>
           <p class="hint" style="margin:0 0 8px">${esc(t("cloud"))}: ${esc(pick(r,["cloud_coverage","cloud_cover"],"—"))}${pick(r,["cloud_coverage"])!==null?"%":""}
           · ${esc(t("source"))}: ${esc(pick(r,["imagery_source","source","source_type"],"Sentinel-2"))}
           ${pick(r,["water_mask_url","mask_url"])?`· <a href="${esc(pick(r,["water_mask_url","mask_url"]))}" target="_blank" rel="noopener">water mask</a>`:""}</p>`;
       }).join("")}</div>
       ${delta!==null?`<p>${esc(t("change"))}: <span class="delta ${delta<0?"down":"up"}">
         ${delta>0?"+":""}${delta.toFixed(2)} km² (${pct>0?"+":""}${pct.toFixed(1)}%)</span>
         <span class="hint">— ${esc(t("area").toLowerCase())}, ${esc(fmtDate(pick(rows[0],["observation_date","date"])))} → ${esc(fmtDate(pick(rows[rows.length-1],["observation_date","date"])))}</span></p>`:""}
       ${rows.map(r=>pick(r,["summary","observation_summary","note"])).filter(Boolean).map(s=>`<p>${esc(s)}</p>`).join("")}
      </article>`;
    }).join("") || `<p class="hint">${esc(t("no_incidents"))}</p>`;
  }catch(err){ showError(out,err,()=>loadSatellite()); }
}

/* ---------- dashboard ---------- */
const STATUSES=["reported","under_review","verified","action_recommended","resolution_reported","resolution_reviewed","closed","rejected","reopened","needs_review"];
async function loadDashboard(keep){
  try{
    const [summary]=await Promise.all([api("/api/v1/dashboard/summary"), loadIncidents(true)]);
    state.loaded.dashboard=true;
    renderDashboard(summary);
  }catch(err){ showError($("#dash-metrics"),err,()=>loadDashboard()); }
}
function renderDashboard(s){
  const get=(keys,fb)=>pick(s,keys,fb);
  const byCat=get(["by_category","categories","category_counts"],null) ||
    state.incidents.reduce((m,i)=>{m[i.category||"unknown"]=(m[i.category||"unknown"]||0)+1;return m;},{});
  const reviewCount = get(["needs_review","human_review_count","pending_review"],
    state.incidents.filter(i=>i.human_review_required||i.needs_human_review||i.status==="needs_review"||i.status==="under_review").length);
  $("#dash-metrics").innerHTML=[
    [t("metrics_total"), get(["total_reports","reports","report_count"], state.incidents.reduce((n,i)=>n+(num(pick(i,["report_count","reports"],1))||1),0)),""],
    [t("metrics_incidents"), get(["total_incidents","unique_incidents","incidents"], state.incidents.length),""],
    [t("metrics_high"), get(["high_priority","high_priority_count"], state.incidents.filter(i=>priorityBand(i)==="high").length),"alert-num"],
    [t("metrics_review"), reviewCount,"alert-num"],
    [t("metrics_resolved"), get(["closed","resolved","closed_count"], state.incidents.filter(i=>["closed","resolved"].includes(i.status)).length),""]
  ].map(([label,val,cls])=>`<div class="metric ${cls}"><b>${esc(val??"—")}</b><span>${esc(label)}</span></div>`).join("");
  const entries=Array.isArray(byCat)?byCat.map(x=>[pick(x,["category","name"]),pick(x,["count","value"],0)]):Object.entries(byCat);
  const max=Math.max(...entries.map(e=>num(e[1])||0),1);
  $("#dash-chart").innerHTML=entries.length?entries.map(([k,v])=>
    `<div class="chart-row"><span>${esc(catLabel(k))}</span>
     <div class="chart-track"><div class="chart-fill" style="width:${(num(v)||0)/max*100}%"></div></div>
     <b class="mono chart-val">${esc(v)}</b></div>`).join(""):`<p class="hint">—</p>`;
  const queue=state.incidents.filter(i=>i.human_review_required||i.needs_human_review||
    ["needs_review","under_review","reported"].includes(i.status));
  $("#dash-queue").innerHTML=queue.length?queue.slice(0,12).map((i,qi)=>
    `<div class="queue-item task-row anim-list-item" style="animation-delay:${Math.min(qi*0.09,0.9)}s">
     <span class="task-check" aria-hidden="true"></span>
     <span class="task-main"><b>${esc(incTitle(i))}</b> ${isDemo(i)?`<span class="badge demo">${esc(t("demo_record"))}</span>`:""}
     <small><span class="tag-chip tag-${priorityBand(i)}">${esc(catLabel(i.category))}</span> ${esc(statusLabel(i.status||"reported"))}</small></span>
     <span class="task-due mono">${priorityOf(i)===null?"—":Math.round(priorityOf(i))+"/100"}<small>${esc(t("priority"))}</small></span></div>`).join("")
    :`<p class="hint">${esc(t("queue_empty"))}</p>`;
  renderDashStrip();
  renderDashTable();
}
function renderDashTable(){
  const q=$("#dash-search").value.trim().toLowerCase(), st=$("#dash-status").value;
  const rows=state.incidents.filter(i=>(!st||i.status===st)&&(!q||JSON.stringify(i).toLowerCase().includes(q)));
  $("#dash-tbody").innerHTML=rows.map(i=>{
    const band=priorityBand(i), needs=i.human_review_required||i.needs_human_review||i.status==="needs_review";
    return `<tr class="${needs?"needs-review":""}">
     <td><b>${esc(incTitle(i))}</b>${isDemo(i)?` <span class="badge demo">${esc(t("demo_record"))}</span>`:""}
       ${needs?` <span class="badge review">${esc(t("human_review"))}</span>`:""}
       <br><small class="hint">#${esc(i.id)}${incLat(i)!==null?` · ${incLat(i).toFixed(4)}, ${incLng(i).toFixed(4)}`:""}</small></td>
     <td>${esc(catLabel(i.category))}</td>
     <td><span class="shape ${band==="high"?"diamond":band==="medium"?"square":"circle"}"></span>${priorityOf(i)===null?"—":Math.round(priorityOf(i))} · ${esc(t(band==="high"?"pri_high":band==="medium"?"pri_med":"pri_low"))}</td>
     <td>${esc(pick(i,["report_count","reports"],1))}</td>
     <td><span class="status-chip"><span class="status-dot ${band}" aria-hidden="true"></span>${esc(statusLabel(i.status||"reported"))}</span></td>
     <td><label class="hidden" for="st-${esc(i.id)}">${esc(t("th_update"))}</label>
       <select id="st-${esc(i.id)}">${STATUSES.map(s=>
         `<option value="${s}" ${s===i.status?"selected":""}>${esc(titleCase(s))}</option>`).join("")}</select>
       <button class="btn secondary" data-update="${esc(i.id)}">${esc(t("update"))}</button></td></tr>`;
  }).join("")||`<tr><td colspan="6">${esc(t("no_incidents"))}</td></tr>`;
  $$("[data-update]").forEach(b=>b.addEventListener("click",()=>updateStatus(b.dataset.update)));
}
async function updateStatus(id){
  const status=document.getElementById("st-"+id).value;
  const token=$("#admin-token").value.trim()||"demo-admin";
  sessionStorage.setItem("dharohar-admin-token",token);
  const msg=$("#dash-msg"); msg.innerHTML=`<p>${esc(t("loading"))}</p>`;
  try{
    await api(`/api/v1/incidents/${encodeURIComponent(id)}/status`,{method:"PATCH",
      headers:{"Content-Type":"application/json","X-Admin-Token":token,"Authorization":"Bearer "+token},
      body:JSON.stringify({status})});
    msg.innerHTML=`<div class="alert">${esc(t("updated"))} #${esc(id)} → ${esc(statusLabel(status))}</div>`;
    const inc=state.incidents.find(i=>String(i.id)===String(id)); if(inc) inc.status=status;
    loadDashboard(true);
  }catch(err){
    msg.innerHTML=`<div class="alert error" role="alert">${esc(t("token_wrong"))} (${esc(err.message)})</div>`;
  }
}
$("#dash-search").addEventListener("input",renderDashTable);
$("#dash-status").addEventListener("change",renderDashTable);
$("#dash-refresh").addEventListener("click",()=>loadDashboard());
$("#admin-token").addEventListener("change",e=>sessionStorage.setItem("dharohar-admin-token",e.target.value.trim()));

/* ---------- init ---------- */
applyLang();
const savedToken=sessionStorage.getItem("dharohar-admin-token");
$("#admin-token").value=savedToken||"demo-admin";
loadSites();
if("serviceWorker" in navigator){
  window.addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}));
}



/* ============================================================
   v3 — Kole Jain "7 Modern UI Layouts" (youtu.be/VPeTgU7la34)
   1 marquee · 2 centered hero · 3 clickable multi-section
   4 tasteful animation · 5 bento · 6 straight-line grid · 7 images in nav
   ============================================================ */
Object.assign(I18N.en,{
  hero_a:"Every phone is a",hero_b:"conservation sensor",hero_c:" for Udaipur.",
  hero_map:"Open the live map",ov_top:"TOP PRIORITY · SEEDED DEMO",ov_live:"LIVE FEED",
  mq_label:"Watching five sites, with open data",
  multi_h:"Three layers. One incident record.",
  m_street:"Citizen photo + voice + GPS. Gemini reads visible evidence and drafts the bilingual grievance.",
  m_history:"Repeat photography aligned by ORB + RANSAC; SSIM flags visible change, never auto-labelled damage.",
  m_space:"Sentinel-2 NDWI tracks lake surface extent between dated observations.",
  ms1:"Photograph the issue",ms2:"Speak, Hindi or English",ms3:"Confirm location, submit",
  bento_k:"THE ENGINE ROOM",bento_h:"Built like a product, honest like a field journal.",
  b1_t:"Same problem, one incident.",
  b1:"50 m radius, 24 h window, same category, perceptual-hash match. Uncertain pairs go to human review, never auto-merged.",
  b2:"Severity 35 · environment 25 · heritage 20 · exposure 10 · recurrence 10. Every score explains itself.",
  b3_t:"Then vs. now, aligned.",b3:"ORB + RANSAC homography, SSIM, change regions. Poor alignment returns inconclusive.",
  b4_t:"Speed or zero effort — you choose.",b4:"Complaint ready in Hindi + English. WhatsApp is fastest, 181 is talk-now, automated email needs no effort but is slower. Honest labels, no instant-number promise.",
  b5_t:"Scan at the ghat.",b5:"Printed QR opens the report form with the site pre-selected. Repeat photography, zero friction.",
  b6_t:"The lake, measured from orbit.",
  b6:"NDWI surface-water extent across dated observations. Demo values are labelled synthetic until Earth Engine access lands.",
  lg1:"Udaipur sites watched",lg2:"duplicate merge radius",lg3:"languages, Hindi + English",
  lg4:"fake logos, fake stats, auto-claims",form_k:"THE TOOL",form_h:"File a field report",
  np_report_t:"File a field report",np_report:"Photo, voice, GPS — about a minute, no account.",
  np_map_t:"Conservation map",np_map:"Incidents, hotspots and repeat-photography stations across Udaipur.",
  np_her_t:"Then vs. now",np_her:"ORB alignment + SSIM compare today against the baseline photograph.",
  np_sat_t:"Lake extent from orbit",np_sat:"Sentinel-2 NDWI surface-water observations, dated and labelled.",
  np_dash_t:"Review queue",np_dash:"Priority-ranked incidents. AI recommends; people decide closure.",
  hero_site:"Gangaur Ghat, Udaipur",hero_explore:"explore the interface",pv_collapse:"Collapse",pv_search:"Start searching here…",pv_reviewer:"Field reviewer",pv_role:"Conservation desk",pv_incidents:"My incidents",pv_sort:"Sort by: Priority",pv_all:"All incidents",pv_score:"Priority",pv_status:"Status",pv_loc:"Location",pv_reports:"Reports",pv_urgent:"Urgent",pv_review:"In review",pv_t2:"Plastic waste near Gangaur Ghat steps",pv_t3:"Visible crack on heritage facade",pv_activity:"Activity manager",pv_team:"Team",pv_insights:"Insights",pv_today:"Today",pv_chart:"Priority & reports",pv_weekly:"Weekly",pv_open:"Open incidents",pv_high:"High priority",pv_note:"SEEDED DEMO DATA · NOT VERIFIED OBSERVATIONS"
});
Object.assign(I18N.hi,{
  hero_a:"हर फ़ोन एक",hero_b:"संरक्षण सेंसर",hero_c:" है उदयपुर के लिए।",
  hero_map:"लाइव मानचित्र खोलें",ov_top:"सर्वोच्च प्राथमिकता · सीडेड डेमो",ov_live:"लाइव फ़ीड",
  mq_label:"पाँच स्थलों पर नज़र, खुले डेटा के साथ",
  multi_h:"तीन परतें। एक घटना रिकॉर्ड।",
  m_street:"नागरिक फ़ोटो + आवाज़ + GPS। Gemini दिखने वाले प्रमाण पढ़ता है और द्विभाषी शिकायत तैयार करता है।",
  m_history:"ORB + RANSAC से संरेखित पुनः फ़ोटोग्राफ़ी; SSIM दिखने वाला बदलाव बताता है, क्षति का दावा नहीं करता।",
  m_space:"Sentinel-2 NDWI दिनांकित अवलोकनों के बीच झील की सतह का विस्तार मापता है।",
  ms1:"समस्या की फ़ोटो लें",ms2:"बोलें, हिंदी या अंग्रेज़ी",ms3:"स्थान पुष्टि करें, भेजें",
  bento_k:"इंजन रूम",bento_h:"उत्पाद जैसा बना, क्षेत्र डायरी जैसा ईमानदार।",
  b1_t:"एक ही समस्या, एक ही घटना।",
  b1:"50 मीटर दायरा, 24 घंटे, एक ही श्रेणी, परसेप्चुअल-हैश मिलान। अनिश्चित जोड़े मानव समीक्षा में जाते हैं, अपने आप नहीं जुड़ते।",
  b2:"गंभीरता 35 · पर्यावरण 25 · विरासत 20 · प्रभाव 10 · पुनरावृत्ति 10। हर स्कोर खुद को समझाता है।",
  b3_t:"तब बनाम अब, संरेखित।",b3:"ORB + RANSAC होमोग्राफ़ी, SSIM, बदलाव क्षेत्र। खराब संरेखण पर निष्कर्ष नहीं।",
  b4_t:"गति या बिना मेहनत — आपकी पसंद।",b4:"शिकायत हिंदी + अंग्रेज़ी में तैयार। WhatsApp सबसे तेज़, 181 पर तुरंत बात, स्वतः ईमेल बिना मेहनत लेकिन धीमा। ईमानदार लेबल, तुरंत संख्या का वादा नहीं।",
  b5_t:"घाट पर स्कैन करें।",b5:"छपा QR स्थल पहले से चुना हुआ रिपोर्ट फ़ॉर्म खोलता है। पुनः फ़ोटोग्राफ़ी, बिना झंझट।",
  b6_t:"झील, कक्षा से मापी गई।",
  b6:"दिनांकित अवलोकनों में NDWI सतह-जल विस्तार। Earth Engine पहुँच तक डेमो मान सिंथेटिक लेबल के साथ हैं।",
  lg1:"उदयपुर स्थल निगरानी में",lg2:"डुप्लिकेट विलय दायरा",lg3:"भाषाएँ, हिंदी + अंग्रेज़ी",
  lg4:"नकली लोगो, नकली आँकड़े, झूठे दावे",form_k:"उपकरण",form_h:"फ़ील्ड रिपोर्ट दर्ज करें",
  np_report_t:"फ़ील्ड रिपोर्ट दर्ज करें",np_report:"फ़ोटो, आवाज़, GPS — लगभग एक मिनट, खाता नहीं।",
  np_map_t:"संरक्षण मानचित्र",np_map:"उदयपुर भर में घटनाएँ, हॉटस्पॉट और पुनः-फ़ोटोग्राफ़ी स्टेशन।",
  np_her_t:"तब बनाम अब",np_her:"ORB संरेखण + SSIM आज की तुलना आधार फ़ोटो से करता है।",
  np_sat_t:"कक्षा से झील विस्तार",np_sat:"Sentinel-2 NDWI सतह-जल अवलोकन, दिनांक और लेबल सहित।",
  np_dash_t:"समीक्षा कतार",np_dash:"प्राथमिकता-क्रम घटनाएँ। AI सुझाता है; बंद करना लोग तय करते हैं।",
  hero_site:"गंगौर घाट, उदयपुर",hero_explore:"इंटरफ़ेस देखें",pv_collapse:"समेटें",pv_search:"यहाँ खोजें…",pv_reviewer:"फ़ील्ड समीक्षक",pv_role:"संरक्षण डेस्क",pv_incidents:"मेरी घटनाएँ",pv_sort:"क्रम: प्राथमिकता",pv_all:"सभी घटनाएँ",pv_score:"प्राथमिकता",pv_status:"स्थिति",pv_loc:"स्थान",pv_reports:"रिपोर्ट",pv_urgent:"तत्काल",pv_review:"समीक्षा में",pv_t2:"गंगौर घाट की सीढ़ियों के पास प्लास्टिक कचरा",pv_t3:"विरासत दीवार पर दिखने वाली दरार",pv_activity:"गतिविधि प्रबंधक",pv_team:"टीम",pv_insights:"जानकारी",pv_today:"आज",pv_chart:"प्राथमिकता और रिपोर्ट",pv_weekly:"साप्ताहिक",pv_open:"खुली घटनाएँ",pv_high:"उच्च प्राथमिकता",pv_note:"सीडेड डेमो डेटा · सत्यापित अवलोकन नहीं"
});
applyLang();

/* Layout 1: marquee — real sites + data sources as wordmarks, no fake logos */
(function(){
  var track=document.getElementById("marquee-track"); if(!track) return;
  var pin='<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-7-5.5-7-11a7 7 0 0 1 14 0c0 5.5-7 11-7 11z"/><circle cx="12" cy="10" r="2.6"/></svg>';
  var items=[["Lake Pichola","mq-serif"],["FATEH SAGAR","mq-sans"],["Gangaur Ghat","mq-light"],
    ["AMBRAI GHAT","mq-sans"],["City Palace","mq-serif"],["Sentinel-2 · ESA","mq-mono"],
    ["Gemini","mq-light"],["OpenStreetMap","mq-mono"],["Rajasthan Sampark","mq-serif"]];
  var html=items.map(function(x){return '<span class="mq-item '+x[1]+'">'+pin+x[0]+'</span>';}).join("");
  var copy='<span class="mq-copy">'+html+"</span>"; track.innerHTML=copy+copy+copy+copy; /* Magic UI marquee: repeat=4 */
})();

/* Layout 3: clickable multi-section with auto-switch + progress */
(function(){
  var wrap=document.querySelector(".multi"); if(!wrap) return;
  var tabs=Array.from(wrap.querySelectorAll("[data-multi]"));
  var reduced=window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var idx=0, timer=null, DELAY=6000;
  function select(i, focus){
    idx=(i+tabs.length)%tabs.length;
    tabs.forEach(function(tab,j){
      var on=j===idx;
      tab.setAttribute("aria-selected",String(on));
      tab.tabIndex=on?0:-1;
      var panel=document.getElementById("mpanel-"+tab.dataset.multi);
      panel.classList.toggle("active",on);
      if(on){panel.removeAttribute("hidden");}else{panel.setAttribute("hidden","");}
      /* restart progress animation */
      var bar=tab.querySelector(".mt-progress span");
      if(bar){bar.style.animation="none"; void bar.offsetWidth; bar.style.animation="";}
    });
    if(focus) tabs[idx].focus();
  }
  function play(){ if(reduced) return; stop(); timer=setInterval(function(){select(idx+1);},DELAY); }
  function stop(){ if(timer){clearInterval(timer); timer=null;} }
  tabs.forEach(function(tab,j){
    tab.addEventListener("click",function(){select(j); play();});
    tab.addEventListener("keydown",function(e){
      if(e.key==="ArrowDown"||e.key==="ArrowRight"){e.preventDefault(); select(idx+1,true); play();}
      if(e.key==="ArrowUp"||e.key==="ArrowLeft"){e.preventDefault(); select(idx-1,true); play();}
    });
  });
  wrap.addEventListener("mouseenter",function(){wrap.classList.add("paused"); stop();});
  wrap.addEventListener("mouseleave",function(){wrap.classList.remove("paused"); play();});
  wrap.addEventListener("focusin",function(){wrap.classList.add("paused"); stop();});
  wrap.addEventListener("focusout",function(){wrap.classList.remove("paused"); play();});
  select(0); play();
})();

/* Layout 2: hero overlay — live top-priority incident from API, demo-labelled */
(function(){
  fetch("/api/v1/incidents").then(function(r){return r.ok?r.json():null;}).then(function(data){
    if(!data) return;
    var list=Array.isArray(data)?data:(data.incidents||data.items||[]);
    if(!list.length) return;
    var top=list.slice().sort(function(a,b){
      return (num(pick(b,["priority_score","score"],0))||0)-(num(pick(a,["priority_score","score"],0))||0);
    })[0];
    var score=Math.round(num(pick(top,["priority_score","score"],0))||0);
    if(score) document.getElementById("ov-score").innerHTML=score+"<span>/100</span>";
    var title=pick(top,["title","name"],null);
    if(title) document.getElementById("ov-title").textContent=title;
    var lat=pick(top,["lat","latitude"],null), lng=pick(top,["lng","longitude"],null);
    var band=priorityBand(top).toUpperCase();
    if(lat!=null&&lng!=null)
      document.getElementById("ov-meta").textContent=(+lat).toFixed(4)+", "+(+lng).toFixed(4)+" · "+band;
  }).catch(function(){ /* static seeded-demo values remain, already labelled */ });
})();

/* footer/nav CTA scrolls to the tool even from other views */
$$("[data-goto-report]").forEach(function(a){
  a.addEventListener("click",function(e){
    e.preventDefault(); showView("report");
    setTimeout(function(){
      var f=document.getElementById("report-form");
      if(f) f.scrollIntoView({behavior:"smooth",block:"start"});
    },60);
  });
});

/* Layout 4: tasteful animation — scroll reveal + counters, GSAP optional */
(function(){
  var reduced=window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var els=document.querySelectorAll(".section-head,.bento-card,.linegrid>div,.step,.multi-grid,.hero-shot");
  if(reduced || !("IntersectionObserver" in window)){
    els.forEach(function(el){el.classList.add("in");}); return;
  }
  els.forEach(function(el){el.classList.add("reveal");});
  var io=new IntersectionObserver(function(entries){
    entries.forEach(function(en){
      if(en.isIntersecting){en.target.classList.add("in"); io.unobserve(en.target);}
    });
  },{threshold:.12});
  els.forEach(function(el){io.observe(el);});
  /* safety: never leave content blurred/invisible if IO misfires */
  setTimeout(function(){els.forEach(function(el){el.classList.add("in");});},2600);
})();

/* ============================================================
   v4 — Magic UI mechanisms in vanilla (MIT, Copyright Magic UI)
   ============================================================ */
(function(){
  var reduced=window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* MagicCard spotlight: pointer -> --mx/--my (gradientSize 200, reset off-card) */
  document.querySelectorAll(".bento-card").forEach(function(card){
    card.addEventListener("pointermove",function(e){
      var r=card.getBoundingClientRect();
      card.style.setProperty("--mx",(e.clientX-r.left)+"px");
      card.style.setProperty("--my",(e.clientY-r.top)+"px");
    });
    card.addEventListener("pointerleave",function(){
      card.style.setProperty("--mx","-200px"); card.style.setProperty("--my","-200px");
    });
  });

  /* BlurFade stagger: delay 0.04 + i*0.06 within each parent group */
  document.querySelectorAll(".bento,.linegrid,.steps").forEach(function(group){
    Array.from(group.children).forEach(function(el,i){
      el.style.setProperty("--bf-delay",(0.04+i*0.06)+"s");
    });
  });

  /* AnimatedBeam: quadratic paths node->node, gradient x1/x2 pulse,
     duration 5s, easeOutExpo cubic-bezier(0.16,1,0.3,1), repeat infinite */
  var flow=document.getElementById("beam-flow"), svg=document.getElementById("beam-svg");
  if(flow&&svg){
    var nodes=Array.from(flow.querySelectorAll(".beam-node"));
    var grads=[];
    function build(){
      var fr=flow.getBoundingClientRect();
      svg.setAttribute("width",fr.width); svg.setAttribute("height",fr.height);
      svg.setAttribute("viewBox","0 0 "+fr.width+" "+fr.height);
      var defs="",paths="";
      for(var i=0;i<nodes.length-1;i++){
        var a=nodes[i].querySelector("img").getBoundingClientRect();
        var b=nodes[i+1].querySelector("img").getBoundingClientRect();
        var sx=a.left-fr.left+a.width/2, sy=a.top-fr.top+a.height/2;
        var ex=b.left-fr.left+b.width/2, ey=b.top-fr.top+b.height/2;
        var d="M "+sx+","+sy+" Q "+((sx+ex)/2)+","+(sy-46)+" "+ex+","+ey;
        defs+='<linearGradient id="beam-g'+i+'" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="0" y2="0">'
          +'<stop stop-color="#E4573D" stop-opacity="0"/><stop stop-color="#E4573D"/>'
          +'<stop offset="32.5%" stop-color="#E8A33D"/>'
          +'<stop offset="100%" stop-color="#E8A33D" stop-opacity="0"/></linearGradient>';
        paths+='<path d="'+d+'" stroke="#68736D" stroke-width="2" stroke-opacity="0.25" stroke-linecap="round"/>'
          +'<path d="'+d+'" stroke="url(#beam-g'+i+')" stroke-width="2.5" stroke-linecap="round"/>';
      }
      svg.innerHTML="<defs>"+defs+"</defs>"+paths;
      grads=Array.from(svg.querySelectorAll("linearGradient")).map(function(g,i){
        var a=nodes[i].querySelector("img").getBoundingClientRect();
        var b=nodes[i+1].querySelector("img").getBoundingClientRect();
        return {g:g,x0:a.left-fr.left,x1:b.left-fr.left};
      });
    }
    build();
    if("ResizeObserver" in window) new ResizeObserver(build).observe(flow);
    window.addEventListener("resize",build);
    if(!reduced){
      var t0=performance.now();
      (function tick(now){
        var p=((now-t0)%5000)/5000;
        var e=1-Math.pow(1-p,4); /* easeOutExpo approximation of cubic-bezier(.16,1,.3,1) */
        grads.forEach(function(o){
          var w=o.x1-o.x0;
          o.g.setAttribute("x1",o.x0+w*(-0.1+1.2*e));
          o.g.setAttribute("x2",o.x0+w*(0+1.0*e));
        });
        requestAnimationFrame(tick);
      })(t0);
    }else{
      grads.forEach(function(o){o.g.setAttribute("x1",o.x0);o.g.setAttribute("x2",o.x1);});
    }
  }

  /* NumberTicker: spring damping 60 stiffness 100, once in view.
     Targets landing line-grid, bento priority, dashboard metrics. */
  function springTo(el,end,suffix){
    if(reduced){el.firstChild.textContent=end;return;}
    var x=0,v=0,last=performance.now(),done=false;
    setTimeout(function(){if(!done){done=true;el.firstChild.textContent=String(end);}},1800); /* rAF-throttle safety */
    (function step(now){
      var dt=Math.max(0,Math.min((now-last)/1000,0.05)); last=now; /* clamp: virtual-time rAF can jump */
      var n=Math.max(1,Math.ceil(dt/0.008)), h=dt/n;
      for(var i=0;i<n;i++){ var F=-100*(x-end)-60*v; v+=F*h; x+=v*h; }
      x=Math.max(0,Math.min(x,end*1.5+1)); el.firstChild.textContent=String(Math.round(x));
      if(done) return;
      if(Math.abs(x-end)>0.5||Math.abs(v)>0.5) requestAnimationFrame(step);
      else{done=true;el.firstChild.textContent=String(end);}
    })(last);
  }
  function tickerize(el){
    if(!el||el.dataset.ticker) return;
    var m=el.textContent.trim().match(/^(\d+)/); if(!m) return;
    var end=parseInt(m[1],10); if(end===0) return;
    el.dataset.ticker="1";
    /* keep suffix markup (e.g. <span>m</span>, <span>/100</span>) intact */
    if(el.firstChild&&el.firstChild.nodeType===3) el.firstChild.textContent="0";
    else el.insertBefore(document.createTextNode("0"),el.firstChild);
    if(reduced||!("IntersectionObserver" in window)){springTo(el,end);return;}
    new IntersectionObserver(function(en,io){
      if(en[0].isIntersecting){io.disconnect(); springTo(el,end);}
    },{threshold:.4}).observe(el);
  }
  document.querySelectorAll(".linegrid b,.bc-big").forEach(tickerize);
  var metrics=document.getElementById("dash-metrics");
  if(metrics&&"MutationObserver" in window){
    new MutationObserver(function(){
      metrics.querySelectorAll(".metric b").forEach(tickerize);
    }).observe(metrics,{childList:true,subtree:true});
  }
})();

/* ============================================================
   v6 — Kole collections patterns (layout ideas only)
   AI Startups step-timeline · confidence meter · breakdown rows
   task rows · segmented controls · doodle accents · dashboard strip
   ============================================================ */
Object.assign(I18N.en,{
  multi_h_a:"Three layers. One",multi_h_chip:"incident",multi_h_b:"record.",
  hb_sev:"Severity",hb_env:"Environment",hb_her:"Heritage",hb_exp:"Exposure",
  conf_demo:"AI CONFIDENCE · DEMO",conf_h:"AI CONFIDENCE",
  pipe_k:"REPORT PIPELINE · ILLUSTRATIVE",pipe_h:"How a report is processed",
  pipe_note:"What runs on the server after you submit. This card is illustrative, not a live feed of your report.",
  pipe_done:"DONE",pipe_wait:"QUEUED",pipe_active:"RUNNING",
  pipe1_t:"Photo received",pipe1:"Evidence is stored with coordinates and timestamp. Guest reporting, no account.",
  pipe2_t:"Gemini analysis",pipe2_c1:"category",pipe2_c2:"severity",
  pipe2:"Visible evidence only: category, severity, observations, limitations. Offline heuristic mode is labelled when Gemini is not configured.",
  pipe3_t:"Duplicate check",pipe3:"Same category within 50 m and 24 h, perceptual-hash match. Uncertain pairs go to human review.",
  pipe4_t:"Priority scoring",pipe4_c:"5 factors",
  pipe4:"Severity, environment, heritage, exposure, recurrence. Every score shows its breakdown.",
  pipe5_t:"Filing, your way",pipe5:"WhatsApp fastest, call 181 to talk now, or automated email with photo + PDF (slower, team enters it). You choose speed vs effort.",
  settings_h:"Console settings",settings_lang:"Language",
  settings_lang_p:"Interface language for this device.",
  strip_total:"TOTAL INCIDENTS",strip_open:"open",strip_review:"in review",strip_closed:"closed"
});
Object.assign(I18N.hi,{
  multi_h_a:"तीन परतें। एक",multi_h_chip:"घटना",multi_h_b:"रिकॉर्ड।",
  hb_sev:"गंभीरता",hb_env:"पर्यावरण",hb_her:"विरासत",hb_exp:"प्रभाव",
  conf_demo:"AI आत्मविश्वास · डेमो",conf_h:"AI आत्मविश्वास",
  pipe_k:"रिपोर्ट पाइपलाइन · उदाहरण",pipe_h:"रिपोर्ट कैसे संसाधित होती है",
  pipe_note:"जमा करने के बाद सर्वर पर क्या चलता है। यह कार्ड उदाहरण है, आपकी रिपोर्ट का लाइव फ़ीड नहीं।",
  pipe_done:"हो गया",pipe_wait:"कतार में",pipe_active:"चल रहा है",
  pipe1_t:"फ़ोटो मिला",pipe1:"प्रमाण निर्देशांक और समय के साथ संग्रहीत होता है। अतिथि रिपोर्टिंग, खाता नहीं।",
  pipe2_t:"Gemini विश्लेषण",pipe2_c1:"श्रेणी",pipe2_c2:"गंभीरता",
  pipe2:"केवल दिखने वाला प्रमाण: श्रेणी, गंभीरता, अवलोकन, सीमाएँ। Gemini कॉन्फ़िगर न हो तो ऑफ़लाइन मोड लेबल होता है।",
  pipe3_t:"डुप्लिकेट जाँच",pipe3:"50 मीटर और 24 घंटे के भीतर एक ही श्रेणी, परसेप्चुअल-हैश मिलान। अनिश्चित जोड़े मानव समीक्षा में जाते हैं।",
  pipe4_t:"प्राथमिकता स्कोर",pipe4_c:"5 कारक",
  pipe4:"गंभीरता, पर्यावरण, विरासत, प्रभाव, पुनरावृत्ति। हर स्कोर अपना विवरण दिखाता है।",
  pipe5_t:"शिकायत, आपके तरीके से",pipe5:"WhatsApp सबसे तेज़, 181 पर तुरंत बात, या फ़ोटो + PDF सहित स्वतः ईमेल (धीमा, टीम दर्ज करती है)। गति या मेहनत — आपकी पसंद।",
  settings_h:"कंसोल सेटिंग्स",settings_lang:"भाषा",
  settings_lang_p:"इस डिवाइस हेतु इंटरफ़ेस भाषा।",
  strip_total:"कुल घटनाएँ",strip_open:"खुली",strip_review:"समीक्षा में",strip_closed:"बंद"
});
applyLang();

/* Pipeline: collapsible rows + active step cycles (illustrative), reduced-motion = static */
(function(){
  var pipe=document.getElementById("pipeline"); if(!pipe) return;
  var steps=Array.from(pipe.querySelectorAll(".pipe-step"));
  var reduced=window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var active=1, timer=null;
  function paint(){
    steps.forEach(function(li,i){
      var state=i<active?"done":i===active?"active":"wait";
      li.dataset.state=state;
      var st=li.querySelector(".pipe-state");
      if(st) st.textContent=t(state==="done"?"pipe_done":state==="active"?"pipe_active":"pipe_wait");
    });
  }
  steps.forEach(function(li){
    var btn=li.querySelector(".pipe-row"), detail=li.querySelector(".pipe-detail");
    btn.addEventListener("click",function(){
      var open=btn.getAttribute("aria-expanded")==="true";
      btn.setAttribute("aria-expanded",String(!open));
      if(detail) detail.hidden=open;
    });
  });
  function play(){
    if(reduced||timer) return;
    timer=setInterval(function(){ active=(active+1)%(steps.length+1); if(active===steps.length) active=0; paint(); },2400);
  }
  function stop(){ if(timer){clearInterval(timer); timer=null;} }
  pipe.addEventListener("mouseenter",stop); pipe.addEventListener("mouseleave",play);
  pipe.addEventListener("focusin",stop); pipe.addEventListener("focusout",play);
  ["lang-en","lang-hi"].forEach(function(id){var el=document.getElementById(id); if(el) el.addEventListener("click",function(){setTimeout(paint,0);});});
  paint(); play();
})();

/* Segmented quick-switch mirrors the multi-section tabs (single source of truth: tab click) */
(function(){
  var segs=Array.from(document.querySelectorAll("[data-seg]")); if(!segs.length) return;
  function sync(){
    segs.forEach(function(b){
      var tab=document.getElementById("mtab-"+b.dataset.seg);
      b.setAttribute("aria-pressed",String(!!tab&&tab.getAttribute("aria-selected")==="true"));
    });
  }
  segs.forEach(function(b){
    b.addEventListener("click",function(){
      var tab=document.getElementById("mtab-"+b.dataset.seg);
      if(tab) tab.click();
      sync();
    });
  });
  var tabs=document.querySelectorAll("[data-multi]");
  if("MutationObserver" in window){
    var mo=new MutationObserver(sync);
    tabs.forEach(function(tab){ mo.observe(tab,{attributes:true,attributeFilter:["aria-selected"]}); });
  }
  sync();
})();

/* Settings language segmented control drives the real nav language toggle */
(function(){
  var btns=Array.from(document.querySelectorAll("[data-set-lang]")); if(!btns.length) return;
  function sync(){
    btns.forEach(function(b){ b.setAttribute("aria-pressed",String(b.dataset.setLang===lang)); });
  }
  btns.forEach(function(b){
    b.addEventListener("click",function(){
      var target=document.getElementById(b.dataset.setLang==="hi"?"lang-hi":"lang-en");
      if(target) target.click();
      sync();
    });
  });
  ["lang-en","lang-hi"].forEach(function(id){
    var el=document.getElementById(id);
    if(el) el.addEventListener("click",function(){ setTimeout(sync,0); });
  });
  sync();
})();

/* Dashboard header strip: big mono total + thin status bar (real incident counts) */
function renderDashStrip(){
  var el=document.getElementById("dash-strip"); if(!el) return;
  var total=state.incidents.length;
  var closed=state.incidents.filter(function(i){return ["closed","resolved"].includes(i.status);}).length;
  var review=state.incidents.filter(function(i){
    return i.human_review_required||i.needs_human_review||["needs_review","under_review"].includes(i.status);
  }).length;
  var open=Math.max(0,total-closed-review);
  function pct(n){ return total?Math.round(n/total*100):0; }
  el.innerHTML='<div class="strip-num"><b class="mono">'+total+'</b><span class="mono">'+esc(t("strip_total"))+'</span></div>'
    +'<div class="strip-bar" role="img" aria-label="'+esc(t("strip_open"))+" "+open+", "+esc(t("strip_review"))+" "+review+", "+esc(t("strip_closed"))+" "+closed+'">'
    +'<i class="strip-open" style="width:'+pct(open)+'%"></i>'
    +'<i class="strip-review" style="width:'+pct(review)+'%"></i>'
    +'<i class="strip-closed" style="width:'+pct(closed)+'%"></i></div>'
    +'<div class="strip-legend mono">'
    +'<span><span class="status-dot high" aria-hidden="true"></span>'+open+" "+esc(t("strip_open"))+'</span>'
    +'<span><span class="status-dot medium" aria-hidden="true"></span>'+review+" "+esc(t("strip_review"))+'</span>'
    +'<span><span class="status-dot low" aria-hidden="true"></span>'+closed+" "+esc(t("strip_closed"))+'</span></div>';
}

/* ============================================================
   v7 — AI Studio merge (governance, map layers, demo samples)
   + complete Hindi + simple UX. All data real from API/DB.
   ============================================================ */
Object.assign(I18N.en,{
  nav_governance:"Governance",
  np_gov_t:"Open register",np_gov:"Every incident, status and audit event — public and labelled.",
  samples_h:"Try a demo sample",
  samples_p:"No photo handy? Pick a sample — it fills the form, then you press Analyse. Real Gemini analysis runs on it.",
  sample_tag:"CONTROLLED DEMO SAMPLE",sample_use:"Use this sample →",
  sample1_t:"Plastic waste at Gangaur Ghat",sample1_p:"Illustrative photo of the ghat. Note says plastic near the steps.",
  sample1_note:"Plastic bottles and bags floating near the Gangaur Ghat steps since morning.",
  sample2_t:"Crack on heritage facade",sample2_p:"Illustrative City Palace photo. Note reports a visible crack.",
  sample2_note:"A visible crack has appeared on the old heritage wall near City Palace.",
  sample3_t:"Drain discharge, Pichola inflow",sample3_p:"Illustrative lake photo. Note reports dark drain water entering.",
  sample3_note:"Dark drain water is flowing into Lake Pichola near the inflow, bad smell.",
  sample_loaded:"Sample filled in. Now press “Analyse & submit report” below.",
  flow_photo:"Photo",flow_note:"Note / voice",flow_loc:"Location",flow_analyse:"Analyse",
  as_upload:"Uploading photo",as_gemini:"Gemini is looking at the evidence",
  as_score:"Checking duplicates and priority",
  more_options:"More options / Filters",geojson_btn:"Download GeoJSON",
  layers_h:"Map layers",layer_incidents:"Incidents",
  layer_sites:"Heritage sites / photo stations",layer_lakes:"Lake basins (approx.)",
  layers_note:"Lake outlines are approximate, for orientation only — not surveyed shorelines. Priority means how urgently a human should look first (0–100).",
  legend_lake:"Lake basin (approx.)",lake_approx:"Approximate boundary for orientation only — not a surveyed shoreline.",
  map_showing:"Showing {n} of {total} incidents on the map and list.",
  clear_filters:"Clear search and filters",
  gov_h:"Governance — open register",
  gov_p:"Everything the system records, in public: incidents, their status, and an audit trail of actions. Demo records are labelled. No reporter name is stored or shown.",
  gov_flow_h:"How an incident moves",
  wf1_t:"Reported",wf1:"Citizen sends photo + location. No account.",
  wf2_t:"AI analysed",wf2:"Gemini reads visible evidence; duplicates merge.",
  wf3_t:"Human review",wf3:"A person checks uncertain or high-priority cases.",
  wf4_t:"Assigned",wf4:"Department is recommended; grievance draft prepared.",
  wf5_t:"Resolved",wf5:"New photo from the same viewpoint is compared.",
  wf6_t:"Verified",wf6:"Only a human closes an incident. AI never closes.",
  gov_register_h:"Transparency register",refresh3:"Refresh",
  gov_register_p:"Latest incidents first. “Seeded demo” rows are examples, not real observations.",
  th_id:"ID",th_incident2:"Incident",th_site:"Site",th_cat2:"Category",th_pri2:"Priority",
  th_status2:"Status",th_source:"Source",th_date:"Date",loading2:"Loading…",
  gov_audit_h:"Audit trail",
  gov_audit_p:"Append-only log of actions in this system. Older seeded records have no events — nothing is backfilled.",
  gov_review_h:"Human-review safeguards",
  gov_review_1:"Uncertain duplicate matches are never auto-merged; a person decides.",
  gov_review_2:"Low-confidence or high-severity AI results are flagged for review.",
  gov_review_3:"AI cannot certify water or structural safety, and cannot close incidents.",
  gov_privacy_h:"Privacy & redaction",
  gov_privacy_1:"Guest reporting: no account. Name/mobile are asked only if you choose automated email filing, with your consent, and are never shown in this register.",
  gov_privacy_2:"Citizens are asked to avoid faces and number plates; automatic face/plate blurring is not yet built — flagged honestly.",
  gov_privacy_3:"Exact coordinates are stored for the incident; only the incident location is public, never the reporter.",
  gov_privacy_4:"Filing channels are labelled honestly: WhatsApp fastest, 181 talk-now, automated email slower (Sampark team enters it, no instant complaint number).",
  gov_roles_h:"Who can do what",
  gov_role_1:"Citizen — report, view the map and this register, download grievance drafts. No login.",
  gov_role_2:"Reviewer — same public view in this build; review flags are shown on the dashboard.",
  gov_role_3:"Admin — status changes need the X-Admin-Token header; every change is written to the audit trail above.",
  gov_total:"Total incidents",gov_live:"Live reports",gov_seeded:"Seeded demo",gov_events:"Audit events",
  src_live:"Live",src_seeded:"Seeded demo",gov_empty:"No incidents yet. File the first report from the Report tab.",
  audit_empty:"No audit events yet. Actions like new reports and status changes will appear here.",
  act_report_created:"Report created",act_duplicate_merged:"Duplicate merged",
  act_duplicate_needs_review:"Possible duplicate — human review",
  act_grievance_generated:"Grievance draft generated",act_status_changed:"Status changed",act_status_update:"Status changed",act_sampark_email_sent:"Complaint emailed to Sampark",act_sampark_email_queued:"Complaint queued (email setup pending)",act_sampark_email_failed:"Sampark email failed",
  actor_citizen:"citizen",actor_admin:"admin",actor_system:"system",
  gps_label:"GPS",matched_keypoints:"MATCHED KEYPOINTS",ba_slider:"Before and after comparison slider",
  english_word:"English",hindi_word:"हिंदी",
  dup_new:"New incident",dup_merged:"Merged with existing incident",dup_needs_review:"Possible duplicate — human review",
  verdict_change_detected:"Change detected",verdict_no_significant_change:"No significant change",
  verdict_inconclusive:"Inconclusive — alignment too poor",
  cat_floating_plastic_waste:"Floating plastic waste",cat_garbage_dumping:"Garbage dumping",
  cat_suspected_sewage_discharge:"Suspected sewage discharge",cat_graffiti:"Graffiti",
  cat_visible_surface_cracks:"Visible surface cracks",cat_potential_algae_growth:"Potential algae growth",
  cat_vegetation_on_structure:"Vegetation on structure",cat_surface_deterioration:"Surface deterioration",
  cat_unknown_insufficient_evidence:"Not enough evidence",cat_unknown:"Unknown",
  st_reported:"Reported",st_under_review:"Under review",st_verified:"Verified",
  st_action_recommended:"Action recommended",st_resolution_reported:"Resolution reported",
  st_resolution_reviewed:"Resolution reviewed",st_closed:"Closed",st_rejected:"Rejected",
  st_reopened:"Reopened",st_needs_review:"Needs review",
  fac_severity:"Severity",fac_environmental:"Environment",fac_heritage:"Heritage",
  fac_exposure:"Exposure",fac_recurrence:"Recurrence"
});
Object.assign(I18N.hi,{
  nav_governance:"शासन / पारदर्शिता",
  np_gov_t:"खुला रजिस्टर",np_gov:"हर घटना, स्थिति और ऑडिट घटना — सार्वजनिक और लेबल सहित।",
  samples_h:"डेमो नमूना आज़माएँ",
  samples_p:"फ़ोटो नहीं है? एक नमूना चुनें — फ़ॉर्म भर जाएगा, फिर आप विश्लेषण दबाएँ। इस पर असली Gemini विश्लेषण चलेगा।",
  sample_tag:"नियंत्रित डेमो नमूना",sample_use:"यह नमूना उपयोग करें →",
  sample1_t:"गंगौर घाट पर प्लास्टिक कचरा",sample1_p:"घाट की उदाहरण फ़ोटो। नोट में सीढ़ियों के पास प्लास्टिक बताया गया है।",
  sample1_note:"सुबह से गंगौर घाट की सीढ़ियों के पास प्लास्टिक की बोतलें और थैलियाँ तैर रही हैं।",
  sample2_t:"विरासत दीवार पर दरार",sample2_p:"सिटी पैलेस की उदाहरण फ़ोटो। नोट में दिखने वाली दरार बताई गई है।",
  sample2_note:"सिटी पैलेस के पास पुरानी विरासत दीवार पर एक दरार दिखने लगी है।",
  sample3_t:"नाला बहाव, पिछोला प्रवेश",sample3_p:"झील की उदाहरण फ़ोटो। नोट में काला नाला पानी आता बताया गया है।",
  sample3_note:"झील पिछोला में प्रवेश के पास काला नाला पानी आ रहा है, बदबू भी है।",
  sample_loaded:"नमूना भर गया। अब नीचे “विश्लेषण करें और रिपोर्ट भेजें” दबाएँ।",
  flow_photo:"फ़ोटो",flow_note:"नोट / आवाज़",flow_loc:"स्थान",flow_analyse:"विश्लेषण",
  as_upload:"फ़ोटो अपलोड हो रहा है",as_gemini:"Gemini प्रमाण देख रहा है",
  as_score:"डुप्लिकेट और प्राथमिकता जाँच हो रही है",
  more_options:"अधिक विकल्प / फ़िल्टर",geojson_btn:"GeoJSON डाउनलोड करें",
  layers_h:"मानचित्र परतें",layer_incidents:"घटनाएँ",
  layer_sites:"विरासत स्थल / फ़ोटो स्टेशन",layer_lakes:"झील क्षेत्र (अनुमानित)",
  layers_note:"झील की रूपरेखा अनुमानित है, केवल दिशा-समझ के लिए — सर्वेक्षित किनारा नहीं। प्राथमिकता का मतलब है कि मनुष्य को कितनी जल्दी पहले देखना चाहिए (0–100)।",
  legend_lake:"झील क्षेत्र (अनुमानित)",lake_approx:"केवल दिशा-समझ हेतु अनुमानित सीमा — सर्वेक्षित किनारा नहीं।",
  map_showing:"मानचित्र और सूची में {total} में से {n} घटनाएँ दिख रही हैं।",
  clear_filters:"खोज और फ़िल्टर साफ़ करें",
  gov_h:"शासन — खुला रजिस्टर",
  gov_p:"सिस्टम जो कुछ दर्ज करता है, वह सार्वजनिक है: घटनाएँ, उनकी स्थिति और कार्रवाइयों का ऑडिट रिकॉर्ड। डेमो रिकॉर्ड लेबल सहित हैं। रिपोर्ट करने वाले का नाम न संग्रहीत होता है, न दिखता है।",
  gov_flow_h:"घटना कैसे आगे बढ़ती है",
  wf1_t:"रिपोर्ट हुई",wf1:"नागरिक फ़ोटो + स्थान भेजता है। खाता नहीं।",
  wf2_t:"AI विश्लेषण",wf2:"Gemini दिखने वाला प्रमाण पढ़ता है; डुप्लिकेट जुड़ते हैं।",
  wf3_t:"मानव समीक्षा",wf3:"अनिश्चित या उच्च-प्राथमिकता मामले मनुष्य जाँचता है।",
  wf4_t:"विभाग तय",wf4:"विभाग सुझाया जाता है; शिकायत ड्राफ़्ट तैयार होता है।",
  wf5_t:"समाधान",wf5:"उसी दृष्टिकोण से नई फ़ोटो की तुलना होती है।",
  wf6_t:"सत्यापित",wf6:"घटना केवल मनुष्य बंद करता है। AI कभी बंद नहीं करता।",
  gov_register_h:"पारदर्शिता रजिस्टर",refresh3:"ताज़ा करें",
  gov_register_p:"नवीनतम घटनाएँ पहले। “सीडेड डेमो” पंक्तियाँ उदाहरण हैं, वास्तविक अवलोकन नहीं।",
  th_id:"ID",th_incident2:"घटना",th_site:"स्थल",th_cat2:"श्रेणी",th_pri2:"प्राथमिकता",
  th_status2:"स्थिति",th_source:"स्रोत",th_date:"तिथि",loading2:"लोड हो रहा है…",
  gov_audit_h:"ऑडिट रिकॉर्ड",
  gov_audit_p:"इस सिस्टम की कार्रवाइयों का केवल-जुड़ने वाला लॉग। पुराने सीडेड रिकॉर्ड की घटनाएँ नहीं हैं — कुछ भी बाद में नहीं जोड़ा गया।",
  gov_review_h:"मानव-समीक्षा सुरक्षा",
  gov_review_1:"अनिश्चित डुप्लिकेट मिलान कभी अपने आप नहीं जुड़ते; मनुष्य तय करता है।",
  gov_review_2:"कम-आत्मविश्वास या उच्च-गंभीरता AI परिणाम समीक्षा हेतु चिह्नित होते हैं।",
  gov_review_3:"AI पानी या संरचना की सुरक्षा प्रमाणित नहीं कर सकता, और घटनाएँ बंद नहीं कर सकता।",
  gov_privacy_h:"गोपनीयता और छिपाव",
  gov_privacy_1:"अतिथि रिपोर्टिंग: खाता नहीं। नाम/मोबाइल केवल स्वतः ईमेल शिकायत चुनने पर आपकी सहमति से लिया जाता है, और इस रजिस्टर में कभी नहीं दिखता।",
  gov_privacy_2:"नागरिकों से चेहरों और नंबर प्लेट से बचने को कहा जाता है; स्वतः चेहरा/प्लेट धुंधला करना अभी नहीं बना — ईमानदारी से बताया गया है।",
  gov_privacy_3:"घटना के सटीक निर्देशांक संग्रहीत होते हैं; केवल घटना का स्थान सार्वजनिक है, रिपोर्ट करने वाला कभी नहीं।",
  gov_privacy_4:"शिकायत के तरीके ईमानदारी से लेबल हैं: WhatsApp सबसे तेज़, 181 पर तुरंत बात, स्वतः ईमेल धीमा (संपर्क टीम दर्ज करती है, तुरंत शिकायत संख्या नहीं)।",
  gov_roles_h:"कौन क्या कर सकता है",
  gov_role_1:"नागरिक — रिपोर्ट करें, मानचित्र और यह रजिस्टर देखें, शिकायत ड्राफ़्ट डाउनलोड करें। लॉगिन नहीं।",
  gov_role_2:"समीक्षक — इस संस्करण में वही सार्वजनिक दृश्य; समीक्षा चिह्न डैशबोर्ड पर दिखते हैं।",
  gov_role_3:"एडमिन — स्थिति बदलने हेतु X-Admin-Token हेडर चाहिए; हर बदलाव ऊपर ऑडिट रिकॉर्ड में लिखा जाता है।",
  gov_total:"कुल घटनाएँ",gov_live:"लाइव रिपोर्ट",gov_seeded:"सीडेड डेमो",gov_events:"ऑडिट घटनाएँ",
  src_live:"लाइव",src_seeded:"सीडेड डेमो",gov_empty:"अभी कोई घटना नहीं। रिपोर्ट टैब से पहली रिपोर्ट दर्ज करें।",
  audit_empty:"अभी कोई ऑडिट घटना नहीं। नई रिपोर्ट और स्थिति बदलाव जैसी कार्रवाइयाँ यहाँ दिखेंगी।",
  act_report_created:"रिपोर्ट बनी",act_duplicate_merged:"डुप्लिकेट जुड़ा",
  act_duplicate_needs_review:"संभावित डुप्लिकेट — मानव समीक्षा",
  act_grievance_generated:"शिकायत ड्राफ़्ट बना",act_status_changed:"स्थिति बदली",act_status_update:"स्थिति बदली",act_sampark_email_sent:"शिकायत संपर्क को ईमेल हुई",act_sampark_email_queued:"शिकायत कतार में (ईमेल सेटअप बाकी)",act_sampark_email_failed:"संपर्क ईमेल विफल",
  actor_citizen:"नागरिक",actor_admin:"एडमिन",actor_system:"सिस्टम",
  gps_label:"GPS",matched_keypoints:"मिले हुए की-पॉइंट",ba_slider:"पहले और अब की तुलना स्लाइडर",
  english_word:"English",hindi_word:"हिंदी",
  dup_new:"नई घटना",dup_merged:"मौजूदा घटना से जुड़ी",dup_needs_review:"संभावित डुप्लिकेट — मानव समीक्षा",
  verdict_change_detected:"बदलाव मिला",verdict_no_significant_change:"कोई बड़ा बदलाव नहीं",
  verdict_inconclusive:"अनिर्णायक — संरेखण बहुत खराब",
  cat_floating_plastic_waste:"तैरता प्लास्टिक कचरा",cat_garbage_dumping:"कचरा फेंकना",
  cat_suspected_sewage_discharge:"संदिग्ध सीवेज बहाव",cat_graffiti:"दीवार पर लिखावट",
  cat_visible_surface_cracks:"दिखने वाली सतह दरारें",cat_potential_algae_growth:"संभावित शैवाल वृद्धि",
  cat_vegetation_on_structure:"संरचना पर वनस्पति",cat_surface_deterioration:"सतह क्षरण",
  cat_unknown_insufficient_evidence:"पर्याप्त प्रमाण नहीं",cat_unknown:"अज्ञात",
  st_reported:"रिपोर्ट हुई",st_under_review:"समीक्षा में",st_verified:"सत्यापित",
  st_action_recommended:"कार्रवाई सुझाई गई",st_resolution_reported:"समाधान बताया गया",
  st_resolution_reviewed:"समाधान समीक्षित",st_closed:"बंद",st_rejected:"अस्वीकृत",
  st_reopened:"फिर खुली",st_needs_review:"समीक्षा आवश्यक",
  fac_severity:"गंभीरता",fac_environmental:"पर्यावरण",fac_heritage:"विरासत",
  fac_exposure:"प्रभाव",fac_recurrence:"पुनरावृत्ति"
});
Object.assign(I18N.en,{
  multi_k:"STREET · HISTORY · SPACE",beam_street:"01 STREET",beam_history:"02 HISTORY",beam_space:"03 SPACE",
  ba_baseline:"BASELINE 2024",ba_align:"ORB ALIGN 0.95",
  ndwi_green:"GREEN B03",ndwi_water:"NDWI > 0 ≈ WATER",
  bc1_k:"DUPLICATE CONSOLIDATION",bc_rep_a:"REPORT A",bc_rep_b:"REPORT B",bc_one:"1 INCIDENT · 2 EVIDENCE",
  bc2_k:"PRIORITY ENGINE",bc3_k:"HERITAGE MEMORY",bc4_k:"GRIEVANCE",bc5_k:"QR STATIONS",
  bc6_k:"SATELLITE · SENTINEL-2",bc_dated:"km² · DATED",
  foot_sections:"SECTIONS",foot_intel:"INTELLIGENCE",foot_honesty:"HONESTY",foot_qr:"QR stations"
});
Object.assign(I18N.hi,{
  multi_k:"सड़क · इतिहास · अंतरिक्ष",beam_street:"01 सड़क",beam_history:"02 इतिहास",beam_space:"03 अंतरिक्ष",
  ba_baseline:"आधार 2024",ba_align:"ORB संरेखण 0.95",
  ndwi_green:"हरा B03",ndwi_water:"NDWI > 0 ≈ पानी",
  bc1_k:"डुप्लिकेट विलय",bc_rep_a:"रिपोर्ट A",bc_rep_b:"रिपोर्ट B",bc_one:"1 घटना · 2 प्रमाण",
  bc2_k:"प्राथमिकता इंजन",bc3_k:"विरासत स्मृति",bc4_k:"शिकायत",bc5_k:"QR स्टेशन",
  bc6_k:"उपग्रह · SENTINEL-2",bc_dated:"km² · दिनांकित",
  foot_sections:"खंड",foot_intel:"बुद्धिमत्ता",foot_honesty:"ईमानदारी",foot_qr:"QR स्टेशन"
});
applyLang();

/* localized data-value labels (categories/statuses/factors from API) */
function catLabel(c){ const k="cat_"+String(c||"unknown"); return I18N[lang][k]||I18N.en[k]||titleCase(c); }
function statusLabel(s){ const k="st_"+String(s||"reported"); return I18N[lang][k]||I18N.en[k]||titleCase(s); }
function factorLabel(f){ const k="fac_"+String(f||"").toLowerCase(); return I18N[lang][k]||I18N.en[k]||titleCase(f); }
function valueLabel(v){ return I18N[lang]["cat_"+v]||I18N[lang]["st_"+v]||titleCase(v); }
function dupLabel(d){ const k="dup_"+String(d); return I18N[lang][k]||I18N.en[k]||titleCase(d); }
function verdictLabel(v){ const k="verdict_"+String(v); return I18N[lang][k]||I18N.en[k]||titleCase(v); }

/* ---------- demo samples (controlled, illustrative photos) ---------- */
const SAMPLES=[
  {img:"img/gangaur-ghat.jpg",t:"sample1_t",p:"sample1_p",note:"sample1_note",lat:24.5793,lng:73.6837,site:3},
  {img:"img/city-palace.jpg",t:"sample2_t",p:"sample2_p",note:"sample2_note",lat:24.5764,lng:73.6835,site:5},
  {img:"img/pichola-hero.jpg",t:"sample3_t",p:"sample3_p",note:"sample3_note",lat:24.5748,lng:73.6790,site:1}
];
function renderSamples(){
  const grid=$("#sample-grid"); if(!grid) return;
  grid.innerHTML=SAMPLES.map((s,i)=>`
    <button type="button" class="sample-card" data-sample="${i}">
      <img src="${esc(s.img)}" alt="" loading="lazy">
      <span class="sample-body">
        <span class="sample-tag">${esc(t("sample_tag"))}</span>
        <b>${esc(t(s.t))}</b><p>${esc(t(s.p))}</p>
        <span class="sample-use">${esc(t("sample_use"))}</span>
      </span>
    </button>`).join("");
  $$("[data-sample]",grid).forEach(b=>b.addEventListener("click",()=>useSample(SAMPLES[Number(b.dataset.sample)])));
}
async function useSample(s){
  try{
    const res=await fetch(s.img); const blob=await res.blob();
    const file=new File([blob],"demo-sample.jpg",{type:blob.type||"image/jpeg"});
    const dt=new DataTransfer(); dt.items.add(file);
    const input=$("#photo"); input.files=dt.files;
    input.dispatchEvent(new Event("change",{bubbles:true}));
  }catch(e){ /* photo stays empty; user can still upload */ }
  $("#desc").value=t(s.note);
  $("#lat").value=s.lat.toFixed(6); $("#lng").value=s.lng.toFixed(6);
  if(state.sites.some(x=>String(x.id)===String(s.site))) $("#site-select").value=String(s.site);
  saveDraft(); updateFlow();
  $("#gps-status").textContent=t("sample_loaded");
  $("#report-form").scrollIntoView({behavior:"smooth",block:"start"});
}

/* ---------- simple flow progress (1 photo, 2 note, 3 location, 4 analyse) ---------- */
function updateFlow(){
  const bar=$("#flow-progress"); if(!bar) return;
  const hasPhoto=!!($("#photo").files&&$("#photo").files[0]);
  const hasNote=!!($("#desc").value.trim()||state.audioBlob);
  const hasLoc=!!($("#site-select").value||($("#lat").value&&$("#lng").value));
  const done={photo:hasPhoto,note:hasNote,loc:hasLoc,analyse:false};
  let currentFound=false;
  $$("li",bar).forEach(li=>{
    const k=li.dataset.flow;
    li.classList.toggle("done",!!done[k]);
    const isCurrent=!done[k]&&!currentFound;
    li.classList.toggle("current",isCurrent);
    if(isCurrent) currentFound=true;
  });
}
["photo","desc","lat","lng","site-select"].forEach(id=>{
  const el=document.getElementById(id);
  if(el){ el.addEventListener("change",updateFlow); el.addEventListener("input",updateFlow); }
});

/* ---------- analysis progress: elapsed timer + step states ---------- */
let analyzeTimer=null;
function startAnalyzeProgress(){
  const steps=$$("#analyze-steps li"); const timerEl=$("#analyze-timer");
  const t0=Date.now();
  const paint=()=>{
    const sec=Math.floor((Date.now()-t0)/1000);
    if(timerEl) timerEl.textContent=sec+"s";
    /* honest pacing: upload ~first 2s, Gemini the bulk, scoring at the end;
       exact phase is not streamed by the API, so steps advance by elapsed time */
    const active=sec<2?0:1;
    steps.forEach((li,i)=>{
      li.classList.toggle("done",i<active);
      li.classList.toggle("active",i===active);
    });
  };
  paint();
  analyzeTimer=setInterval(paint,500);
}
function stopAnalyzeProgress(){
  if(analyzeTimer){ clearInterval(analyzeTimer); analyzeTimer=null; }
  $$("#analyze-steps li").forEach(li=>{ li.classList.remove("active"); li.classList.add("done"); });
}

/* ---------- map: more-options toggle, layers, GeoJSON export ---------- */
(function(){
  const btn=$("#map-more-btn"), panel=$("#map-more");
  if(btn&&panel) btn.addEventListener("click",()=>{
    const open=panel.classList.toggle("hidden")===false;
    btn.setAttribute("aria-expanded",String(open));
  });
  ["layer-incidents","layer-sites","layer-lakes"].forEach(id=>{
    const el=document.getElementById(id);
    if(el) el.addEventListener("change",drawMarkers);
  });
  const gj=$("#map-geojson");
  if(gj) gj.addEventListener("click",()=>{
    const fc={type:"FeatureCollection",features:filteredIncidents()
      .filter(i=>incLat(i)!==null&&incLng(i)!==null)
      .map(i=>({type:"Feature",
        geometry:{type:"Point",coordinates:[incLng(i),incLat(i)]},
        properties:{id:i.id,title:incTitle(i),category:i.category,status:i.status,
          priority_score:priorityOf(i),priority_label:priorityBand(i),
          report_count:pick(i,["report_count","reports"],1),
          source_type:i.source_type||null,created_at:i.created_at||null}}))};
    const blob=new Blob([JSON.stringify(fc,null,2)],{type:"application/geo+json"});
    const a=document.createElement("a");
    a.href=URL.createObjectURL(blob); a.download="dharohar-incidents.geojson";
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(()=>URL.revokeObjectURL(a.href),2000);
  });
})();

/* ---------- governance: register + audit trail (real API data) ---------- */
async function loadGovernance(keep){
  const tbody=$("#gov-tbody"), auditEl=$("#gov-audit"), countsEl=$("#gov-counts");
  if(!tbody) return;
  if(!keep){ tbody.innerHTML=`<tr><td colspan="8">${esc(t("loading"))}</td></tr>`; }
  try{
    const d=await api("/api/v1/governance/register");
    state.loaded.governance=true;
    const c=d.counts||{};
    countsEl.innerHTML=[
      [t("gov_total"),c.total_incidents,""],[t("gov_live"),c.live,""],
      [t("gov_seeded"),c.seeded_demo,""],[t("gov_events"),c.audit_events,""]
    ].map(([label,val,cls])=>`<div class="metric ${cls}"><b>${esc(val??"—")}</b><span>${esc(label)}</span></div>`).join("");
    const rows=d.register||[];
    tbody.innerHTML=rows.length?rows.map(r=>{
      const band=priorityBand(r), seeded=r.source_label==="seeded_demo"||isDemo(r);
      return `<tr>
        <td class="mono">#${esc(r.id)}</td>
        <td><b>${esc(incTitle(r))}</b>${seeded?` <span class="badge demo">${esc(t("demo_record"))}</span>`:""}</td>
        <td>${esc((()=>{const st=state.sites.find(x=>x.name===r.site_name);return st?siteName(st):(r.site_name||"—");})())}</td>
        <td>${esc(catLabel(r.category))}</td>
        <td><span class="shape ${band==="high"?"diamond":band==="medium"?"square":"circle"}"></span>${priorityOf(r)===null?"—":Math.round(priorityOf(r))} · ${esc(t(band==="high"?"pri_high":band==="medium"?"pri_med":"pri_low"))}</td>
        <td><span class="status-chip"><span class="status-dot ${band}" aria-hidden="true"></span>${esc(statusLabel(r.status))}</span></td>
        <td>${seeded?`<span class="badge demo">${esc(t("src_seeded"))}</span>`:`<span class="src-live">${esc(t("src_live"))}</span>`}</td>
        <td>${esc(fmtDate(r.created_at))}</td></tr>`;
    }).join(""):`<tr><td colspan="8">${esc(t("gov_empty"))}</td></tr>`;
    const events=d.audit_events||[];
    auditEl.innerHTML=events.length?`<ul class="audit-list">`+events.map(e=>{
      const act=t("act_"+e.action)!==("act_"+e.action)?t("act_"+e.action):titleCase(e.action);
      const actor=t("actor_"+e.actor)!==("actor_"+e.actor)?t("actor_"+e.actor):e.actor;
      return `<li><span class="a-action">${esc(act)}</span>
        <span class="a-meta">${esc(actor)} · ${esc(e.resource_type)} #${esc(e.resource_id??"—")} · ${esc(fmtDate(e.created_at))}</span>
        ${e.detail?`<span class="a-detail">${esc(e.detail)}</span>`:""}</li>`;
    }).join("")+`</ul>`:`<div class="empty-state"><p>${esc(t("audit_empty"))}</p></div>`;
  }catch(err){
    tbody.innerHTML=`<tr><td colspan="8"></td></tr>`;
    showError(tbody.querySelector("td"),err,()=>loadGovernance());
  }
}
(function(){
  const b=$("#gov-refresh");
  if(b) b.addEventListener("click",()=>loadGovernance());
  renderSamples(); updateFlow();
})();
