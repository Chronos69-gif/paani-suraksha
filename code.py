"""
Paani Suraksha - Water Safety Web Application
Streamlit Version for Web Deployment
"""

import streamlit as st
from datetime import datetime
import json
import os
from PIL import Image
import io

# Page configuration
st.set_page_config(
    page_title="पानी सुरक्षा - Paani Suraksha",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #E8F4F8;
    }
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        height: 3em;
        border-radius: 5px;
        font-size: 16px;
    }
    .stButton>button:hover {
        background-color: #45a049;
    }
    h1 {
        color: #01579B;
        text-align: center;
    }
    h2, h3 {
        color: #0277BD;
    }
    .success-box {
        padding: 20px;
        background-color: #E8F5E9;
        border-radius: 5px;
        border-left: 5px solid #4CAF50;
    }
    .warning-box {
        padding: 20px;
        background-color: #FFF3E0;
        border-radius: 5px;
        border-left: 5px solid #FF9800;
    }
    .info-box {
        padding: 20px;
        background-color: #E3F2FD;
        border-radius: 5px;
        border-left: 5px solid #2196F3;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'language' not in st.session_state:
    st.session_state.language = 'english'
if 'data' not in st.session_state:
    st.session_state.data = {
        "reports": [],
        "checklist_results": [],
        "uploaded_images": []
    }

# Translations
TRANSLATIONS = {
    "english": {
        "title": "Paani Suraksha - Water Safety App",
        "subtitle": "Ensuring Clean Water for All",
        "menu_home": "🏠 Home",
        "menu_contamination": "💧 Contamination Solutions",
        "menu_safety": "🛡️ Safety Tips",
        "menu_checklist": "✓ Quality Checklist",
        "menu_report": "📢 Report Contamination",
        "menu_alerts": "🔔 Seasonal Alerts",
        "menu_hygiene": "🧼 Hygiene Reminders",
        "menu_scan": "📷 Scan Water Body",
        "language": "Language",
        "submit": "Submit",
        "upload": "Upload Image",
        "success": "Success!",
        "error": "Error",
    },
    "hindi": {
        "title": "पानी सुरक्षा - जल सुरक्षा ऐप",
        "subtitle": "सभी के लिए स्वच्छ पानी सुनिश्चित करना",
        "menu_home": "🏠 होम",
        "menu_contamination": "💧 प्रदूषण समाधान",
        "menu_safety": "🛡️ सुरक्षा सुझाव",
        "menu_checklist": "✓ गुणवत्ता जांच सूची",
        "menu_report": "📢 प्रदूषण की रिपोर्ट करें",
        "menu_alerts": "🔔 मौसमी सतर्कता",
        "menu_hygiene": "🧼 स्वच्छता अनुस्मारक",
        "menu_scan": "📷 जल स्रोत स्कैन करें",
        "language": "भाषा",
        "submit": "जमा करें",
        "upload": "फोटो अपलोड करें",
        "success": "सफल!",
        "error": "त्रुटि",
    }
}

def t(key):
    """Get translation for current language"""
    return TRANSLATIONS[st.session_state.language].get(key, key)

def get_contamination_solutions():
    """Get contamination solutions based on language"""
    if st.session_state.language == "hindi":
        return {
            "🦠 जैविक प्रदूषण (बैक्टीरिया, वायरस)": [
                "पानी को 10-15 मिनट तक उबालें",
                "क्लोरीन टैबलेट का उपयोग करें (1 लीटर पानी में 1 टैबलेट)",
                "जल शुद्धिकरण फिल्टर का उपयोग करें",
                "सूर्य के प्रकाश में पानी को 6 घंटे रखें (SODIS विधि)"
            ],
            "🏭 रासायनिक प्रदूषण (कीटनाशक, धातु)": [
                "सक्रिय कार्बन फिल्टर का उपयोग करें",
                "रिवर्स ऑस्मोसिस (RO) सिस्टम स्थापित करें",
                "पानी के स्रोत को प्रदूषण स्रोत से दूर रखें",
                "सरकारी जल परीक्षण सुविधाओं से संपर्क करें"
            ],
            "🌿 शैवाल और पौधे": [
                "पानी को फिल्टर करें और उबालें",
                "कपड़े से छानें फिर उबालें",
                "जल स्रोत को साफ रखें",
                "स्थिर पानी का उपयोग न करें"
            ],
            "⛏️ भारी धातु प्रदूषण (आर्सेनिक, सीसा)": [
                "विशेष आर्सेनिक रिमूवल फिल्टर का उपयोग करें",
                "वर्षा जल संचयन को प्राथमिकता दें",
                "गहरे ट्यूबवेल से बचें",
                "स्थानीय स्वास्थ्य विभाग को सूचित करें"
            ],
            "💩 मल प्रदूषण": [
                "शौचालय को जल स्रोत से कम से कम 30 मीटर दूर रखें",
                "पानी को अच्छी तरह उबालें",
                "हाथ साबुन से धोएं",
                "स्वच्छता जागरूकता बढ़ाएं"
            ]
        }
    else:
        return {
            "🦠 Biological Contamination (Bacteria, Viruses)": [
                "Boil water for 10-15 minutes",
                "Use chlorine tablets (1 tablet per liter)",
                "Use water purification filters",
                "Solar disinfection (SODIS): Keep water in sunlight for 6 hours"
            ],
            "🏭 Chemical Contamination (Pesticides, Metals)": [
                "Use activated carbon filters",
                "Install Reverse Osmosis (RO) systems",
                "Keep water sources away from pollution sources",
                "Contact government water testing facilities"
            ],
            "🌿 Algae and Plant Growth": [
                "Filter and boil the water",
                "Strain through cloth then boil",
                "Keep water sources clean",
                "Avoid using stagnant water"
            ],
            "⛏️ Heavy Metal Pollution (Arsenic, Lead)": [
                "Use specialized arsenic removal filters",
                "Prioritize rainwater harvesting",
                "Avoid deep tube wells",
                "Report to local health department"
            ],
            "💩 Fecal Contamination": [
                "Keep toilets at least 30 meters from water source",
                "Boil water thoroughly",
                "Wash hands with soap",
                "Increase sanitation awareness"
            ]
        }

def get_safety_tips():
    """Get safety tips based on language"""
    if st.session_state.language == "hindi":
        return [
            "हमेशा पीने से पहले पानी को उबालें या फ़िल्टर करें",
            "पानी को साफ, ढके हुए बर्तनों में रखें",
            "पानी भरने के लिए साफ बर्तनों का उपयोग करें",
            "जल स्रोत को जानवरों से दूर रखें",
            "पानी के भंडारण टैंक को हर 15 दिन में साफ करें",
            "बरसात के मौसम में अतिरिक्त सावधानी बरतें",
            "बाढ़ के पानी का उपयोग न करें",
            "यदि पानी का रंग, गंध या स्वाद असामान्य हो तो उपयोग न करें",
            "पानी परीक्षण किट का उपयोग करें (हर 3 महीने में)",
            "बच्चों और बुजुर्गों के लिए विशेष ध्यान रखें"
        ]
    else:
        return [
            "Always boil or filter water before drinking",
            "Store water in clean, covered containers",
            "Use clean vessels for collecting water",
            "Keep water sources away from animals",
            "Clean water storage tanks every 15 days",
            "Take extra precautions during monsoon season",
            "Never use flood water for drinking",
            "Don't use water if color, smell, or taste is unusual",
            "Use water testing kits (every 3 months)",
            "Special care for children and elderly people"
        ]

def get_checklist_questions():
    """Get checklist questions based on language"""
    if st.session_state.language == "hindi":
        return [
            "क्या पानी साफ और स्पष्ट दिखता है?",
            "क्या पानी में कोई असामान्य गंध नहीं है?",
            "क्या पानी का स्वाद सामान्य है?",
            "क्या जल स्रोत शौचालय से 30 मीटर दूर है?",
            "क्या जल स्रोत के आसपास कोई कचरा नहीं है?",
            "क्या पानी का भंडारण बर्तन साफ और ढका हुआ है?",
            "क्या जल स्रोत जानवरों की पहुंच से दूर है?",
            "क्या आप नियमित रूप से पानी उबालते या फ़िल्टर करते हैं?",
            "क्या परिवार के सदस्य स्वस्थ हैं (कोई जल जनित बीमारी नहीं)?",
            "क्या आप नियमित रूप से जल भंडारण टैंक की सफाई करते हैं?"
        ]
    else:
        return [
            "Does water appear clear and transparent?",
            "Is there no unusual smell in the water?",
            "Does the water taste normal?",
            "Is the water source at least 30 meters from toilets?",
            "Is there no garbage around the water source?",
            "Is the water storage container clean and covered?",
            "Is the water source away from animal access?",
            "Do you regularly boil or filter water?",
            "Are family members healthy (no waterborne diseases)?",
            "Do you regularly clean water storage tanks?"
        ]

def get_seasonal_alerts():
    """Get seasonal alerts based on language"""
    if st.session_state.language == "hindi":
        return {
            "🌧️ मानसून (जून-सितंबर)": [
                "बरसात के पानी को सीधे न पिएं",
                "कुओं और तालाबों में बाढ़ का पानी मिल सकता है",
                "पानी को 15-20 मिनट तक उबालें",
                "जल जनित बीमारियों (डायरिया, हैजा) से सावधान रहें",
                "जल भंडारण टैंकों को साप्ताहिक रूप से साफ करें"
            ],
            "🌞 गर्मी (मार्च-मई)": [
                "पानी की कमी के कारण सावधानी बरतें",
                "पानी का भंडारण सुरक्षित रखें",
                "स्थिर पानी में मच्छर पनप सकते हैं",
                "जल संरक्षण का अभ्यास करें",
                "गर्मी में पानी अधिक पिएं लेकिन साफ पानी पिएं"
            ],
            "❄️ सर्दी (दिसंबर-फरवरी)": [
                "ठंडे पानी को भी उबालें",
                "जल स्रोतों को जमने से बचाएं",
                "बच्चों और बुजुर्गों के लिए गुनगुना पानी रखें",
                "सर्दी में भी पर्याप्त पानी पिएं"
            ],
            "🍂 शरद ऋतु (अक्टूबर-नवंबर)": [
                "बारिश के बाद जल स्रोतों की जांच करें",
                "पानी में पत्तियों और मलबे को साफ करें",
                "फसल कटाई के बाद कीटनाशक प्रदूषण से सावधान रहें"
            ]
        }
    else:
        return {
            "🌧️ Monsoon (June-September)": [
                "Don't drink rainwater directly",
                "Wells and ponds may be contaminated with flood water",
                "Boil water for 15-20 minutes",
                "Be alert for waterborne diseases (diarrhea, cholera)",
                "Clean water storage tanks weekly"
            ],
            "🌞 Summer (March-May)": [
                "Be cautious due to water scarcity",
                "Store water safely",
                "Stagnant water can breed mosquitoes",
                "Practice water conservation",
                "Drink more water in heat but ensure it's clean"
            ],
            "❄️ Winter (December-February)": [
                "Boil even cold water",
                "Protect water sources from freezing",
                "Keep lukewarm water for children and elderly",
                "Maintain adequate water intake even in cold"
            ],
            "🍂 Autumn (October-November)": [
                "Check water sources after monsoon",
                "Clean leaves and debris from water",
                "Be aware of pesticide contamination after harvest season"
            ]
        }

def get_hygiene_reminders():
    """Get hygiene reminders based on language"""
    if st.session_state.language == "hindi":
        return {
            "🧼 हाथ धोना": [
                "खाना खाने से पहले साबुन से हाथ धोएं",
                "शौचालय जाने के बाद हाथ धोएं",
                "पानी भरने से पहले हाथ धोएं",
                "कम से कम 20 सेकंड तक हाथ धोएं"
            ],
            "💧 पानी का भंडारण": [
                "पानी के बर्तनों को रोज धोएं",
                "ढक्कन वाले बर्तनों में पानी रखें",
                "पानी भरने के लिए साफ डिपर का उपयोग करें",
                "टैंक को हर 15 दिन में साफ करें"
            ],
            "🏠 घर की स्वच्छता": [
                "रसोई को साफ रखें",
                "कचरा दूर फेंकें",
                "बर्तन धोने के लिए साफ पानी का उपयोग करें",
                "पानी के स्रोत के पास कचरा न फेंकें"
            ],
            "👶 बच्चों की देखभाल": [
                "बच्चों को नियमित हाथ धोना सिखाएं",
                "बच्चों के लिए उबला पानी दें",
                "बच्चों को गंदे पानी से दूर रखें",
                "बच्चों के खिलौनों को साफ रखें"
            ]
        }
    else:
        return {
            "🧼 Hand Washing": [
                "Wash hands with soap before eating",
                "Wash hands after using toilet",
                "Wash hands before collecting water",
                "Scrub hands for at least 20 seconds"
            ],
            "💧 Water Storage": [
                "Clean water containers daily",
                "Keep water in covered containers",
                "Use clean dipper for taking water",
                "Clean tanks every 15 days"
            ],
            "🏠 Home Hygiene": [
                "Keep kitchen clean",
                "Dispose garbage away from home",
                "Use clean water for washing dishes",
                "Don't throw waste near water source"
            ],
            "👶 Child Care": [
                "Teach children regular hand washing",
                "Give boiled water to children",
                "Keep children away from dirty water",
                "Keep children's toys clean"
            ]
        }

# Sidebar
with st.sidebar:
    st.title("🌊 पानी सुरक्षा")
    st.title("Paani Suraksha")
    
    # Language selector
    lang_option = st.selectbox(
        t("language"),
        ["English", "हिन्दी (Hindi)"],
        index=0 if st.session_state.language == "english" else 1
    )
    
    if "Hindi" in lang_option:
        st.session_state.language = "hindi"
    else:
        st.session_state.language = "english"
    
    st.markdown("---")
    
    # Menu
    menu = st.radio(
        "Menu",
        [
            t("menu_home"),
            t("menu_contamination"),
            t("menu_safety"),
            t("menu_checklist"),
            t("menu_report"),
            t("menu_alerts"),
            t("menu_hygiene"),
            t("menu_scan")
        ]
    )

# Main content
st.title(t("title"))
st.markdown(f"### {t('subtitle')}")
st.markdown("---")

# Home page
if t("menu_home") in menu:
    st.markdown("### Welcome to Paani Suraksha! 🌊" if st.session_state.language == "english" else "### पानी सुरक्षा में आपका स्वागत है! 🌊")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("💧 **Learn about water contamination solutions**")
    with col2:
        st.info("✓ **Check your water quality**")
    with col3:
        st.info("📢 **Report water issues**")
    
    st.markdown("---")
    
    if st.session_state.language == "english":
        st.markdown("""
        ### About This App
        
        Paani Suraksha is designed to help rural communities ensure safe drinking water. 
        
        **Features:**
        - Learn about different types of water contamination and their solutions
        - Get seasonal safety alerts
        - Interactive water quality checklist
        - Report contamination issues
        - Hygiene reminders for families
        - Visual water body inspection
        
        **Use the menu on the left to navigate through different features.**
        """)
    else:
        st.markdown("""
        ### इस ऐप के बारे में
        
        पानी सुरक्षा ग्रामीण समुदायों को सुरक्षित पेयजल सुनिश्चित करने में मदद के लिए डिज़ाइन किया गया है।
        
        **सुविधाएँ:**
        - विभिन्न प्रकार के जल प्रदूषण और उनके समाधान के बारे में जानें
        - मौसमी सुरक्षा अलर्ट प्राप्त करें
        - इंटरैक्टिव जल गुणवत्ता चेकलिस्ट
        - प्रदूषण के मुद्दों की रिपोर्ट करें
        - परिवारों के लिए स्वच्छता अनुस्मारक
        - दृश्य जल निकाय निरीक्षण
        
        **विभिन्न सुविधाओं के माध्यम से नेविगेट करने के लिए बाईं ओर मेनू का उपयोग करें।**
        """)

# Contamination Solutions
elif t("menu_contamination") in menu:
    st.markdown("## 💧 " + ("Water Contamination Solutions" if st.session_state.language == "english" else "जल प्रदूषण समाधान"))
    
    solutions = get_contamination_solutions()
    
    for problem, solution_list in solutions.items():
        with st.expander(problem):
            for solution in solution_list:
                st.markdown(f"• {solution}")

# Safety Tips
elif t("menu_safety") in menu:
    st.markdown("## 🛡️ " + ("Water Safety Tips" if st.session_state.language == "english" else "जल सुरक्षा सुझाव"))
    
    tips = get_safety_tips()
    
    for tip in tips:
        st.success(f"✓ {tip}")

# Quality Checklist
elif t("menu_checklist") in menu:
    st.markdown("## ✓ " + ("Water Quality Checklist" if st.session_state.language == "english" else "जल गुणवत्ता जांच सूची"))
    
    questions = get_checklist_questions()
    
    st.markdown("### " + ("Check all that apply:" if st.session_state.language == "english" else "लागू होने वाले सभी को चेक करें:"))
    
    answers = []
    for i, question in enumerate(questions):
        answer = st.checkbox(question, key=f"q_{i}")
        answers.append(answer)
    
    if st.button(t("submit"), key="checklist_submit"):
        score = sum(answers)
        total = len(answers)
        percentage = (score / total) * 100
        
        # Save result
        result = {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "score": f"{score}/{total}",
            "percentage": round(percentage, 1)
        }
        st.session_state.data["checklist_results"].append(result)
        
        # Display result
        st.markdown("---")
        st.markdown("### " + ("Results:" if st.session_state.language == "english" else "परिणाम:"))
        st.metric("Score", f"{score}/{total}", f"{percentage:.1f}%")
        
        if percentage >= 80:
            st.success("✓ " + ("Good water quality!" if st.session_state.language == "english" else "अच्छी जल गुणवत्ता!"))
        elif percentage >= 50:
            st.warning("⚠ " + ("Some improvements needed" if st.session_state.language == "english" else "कुछ सुधार की आवश्यकता है"))
        else:
            st.error("✗ " + ("Urgent action required!" if st.session_state.language == "english" else "तत्काल कार्रवाई आवश्यक!"))

# Report Form
elif t("menu_report") in menu:
    st.markdown("## 📢 " + ("Report Water Contamination" if st.session_state.language == "english" else "जल प्रदूषण की रिपोर्ट करें"))
    
    with st.form("report_form"):
        location = st.text_input("Location/Village:" if st.session_state.language == "english" else "स्थान/गांव:")
        
        sources = ["Well/कुआँ", "Hand Pump/हैंड पंप", "Tube Well/ट्यूबवेल", "Pond/तालाब", "River/नदी", "Other/अन्य"]
        source = st.selectbox("Water Source:" if st.session_state.language == "english" else "जल स्रोत:", sources)
        
        problem = st.text_area("Problem Description:" if st.session_state.language == "english" else "समस्या विवरण:", height=150)
        
        contact = st.text_input("Contact Number:" if st.session_state.language == "english" else "संपर्क नंबर:")
        
        submitted = st.form_submit_button(t("submit"))
        
        if submitted:
            if location and problem:
                report = {
                    "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "location": location,
                    "source": source,
                    "problem": problem,
                    "contact": contact
                }
                st.session_state.data["reports"].append(report)
                st.success(t("success") + " " + ("Report submitted successfully!" if st.session_state.language == "english" else "रिपोर्ट सफलतापूर्वक जमा की गई!"))
            else:
                st.error(t("error") + " " + ("Please fill all required fields" if st.session_state.language == "english" else "कृपया सभी आवश्यक फ़ील्ड भरें"))

# Seasonal Alerts
elif t("menu_alerts") in menu:
    st.markdown("## 🔔 " + ("Seasonal Safety Alerts" if st.session_state.language == "english" else "मौसमी सुरक्षा सतर्कता"))
    
    alerts = get_seasonal_alerts()
    
    for season, alert_list in alerts.items():
        with st.expander(season):
            for alert in alert_list:
                st.markdown(f"• {alert}")

# Hygiene Reminders
elif t("menu_hygiene") in menu:
    st.markdown("## 🧼 " + ("Hygiene Reminders" if st.session_state.language == "english" else "स्वच्छता अनुस्मारक"))
    
    reminders = get_hygiene_reminders()
    
    for category, items in reminders.items():
        with st.expander(category):
            for item in items:
                st.markdown(f"✓ {item}")

# Image Scanner
elif t("menu_scan") in menu:
    st.markdown("## 📷 " + ("Scan Water Body" if st.session_state.language == "english" else "जल स्रोत स्कैन करें"))
    
    st.info("📸 " + ("Upload an image of the water body for visual inspection" if st.session_state.language == "english" else "दृश्य निरीक्षण के लिए जल स्रोत की तस्वीर अपलोड करें"))
    
    uploaded_file = st.file_uploader(
        t("upload"),
        type=["png", "jpg", "jpeg", "gif", "bmp"]
    )
    
    if uploaded_file is not None:
        # Display image
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_container_width=True)
        
        # Basic analysis
        width, height = image.size
        
        st.markdown("---")
        st.markdown("### 📊 " + ("Image Analysis:" if st.session_state.language == "english" else "छवि विश्लेषण:"))
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Width", f"{width} px")
        with col2:
            st.metric("Height", f"{height} px")
        
        st.markdown("---")
        
        if st.session_state.language == "english":
            st.markdown("""
            ### 🔍 Visual Inspection Checklist:
            
            Please check for the following:
            - **Water color**: Should be clear, not cloudy, yellow, or green
            - **Floating debris**: Check for garbage, leaves, or waste
            - **Algae growth**: Look for green patches or film
            - **Oil or chemical film**: Check for rainbow-colored surface layer
            - **Animal presence**: Ensure no animals near the water source
            
            ⚠️ **Note**: This is visual analysis only. Laboratory testing is recommended for accurate results.
            """)
        else:
            st.markdown("""
            ### 🔍 दृश्य निरीक्षण चेकलिस्ट:
            
            कृपया निम्नलिखित की जाँच करें:
            - **पानी का रंग**: साफ होना चाहिए, धुंधला, पीला या हरा नहीं
            - **तैरते मलबे**: कचरा, पत्तियां या अपशिष्ट की जाँच करें
            - **शैवाल वृद्धि**: हरे धब्बे या परत देखें
            - **तेल या रासायनिक परत**: इंद्रधनुषी रंग की सतह परत की जाँच करें
            - **पशु उपस्थिति**: सुनिश्चित करें कि जल स्रोत के पास कोई जानवर न हो
            
            ⚠️ **नोट**: यह केवल दृश्य विश्लेषण है। सटीक परिणामों के लिए प्रयोगशाला परीक्षण की सिफारिश की जाती है।
            """)
        
        # Save upload record
        upload_record = {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "filename": uploaded_file.name
        }
        st.session_state.data["uploaded_images"].append(upload_record)

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666;'>"
    "पानी सुरक्षा - Paani Suraksha | Ensuring Clean Water for Rural Communities"
    "</div>",
    unsafe_allow_html=True
)
