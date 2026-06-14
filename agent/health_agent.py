import os
from dotenv import load_dotenv

load_dotenv()

# Multilingual health advice responses
HEALTH_RESPONSES = {
    "headache": {
        "en": "For headaches: Rest in a quiet, dark room and drink water. Apply a cold or warm compress. Take over-the-counter pain relief if needed. If severe or recurring, consult a doctor.",
        "hi": "सिरदर्द के लिए: शांत, अंधेरे कमरे में आराम करें और पानी पिएं। ठंडा या गर्म सेक लगाएं। ज़रूरत हो तो दर्द निवारक दवा लें। यदि गंभीर या बार-बार हो, तो डॉक्टर से सलाह लें।",
        "mr": "डोकेदुखीसाठी: शांत, अंधाऱ्या खोलीत आराम करा आणि पाणी प्या. थंड किंवा गरम शेक द्या. गरज असल्यास वेदनाशामक औषध घ्या. तीव्र किंवा वारंवार होत असल्यास डॉक्टरांचा सल्ला घ्या.",
    },
    "fever": {
        "en": "For fever: Drink plenty of fluids, rest, and use fever-reducing medication if discomfort persists. Monitor temperature regularly. Seek immediate care if fever exceeds 103°F or lasts beyond 3 days.",
        "hi": "बुखार के लिए: भरपूर पानी पिएं, आराम करें, और असुविधा होने पर बुखार कम करने वाली दवा लें। तापमान की नियमित जाँच करें। यदि बुखार 103°F से अधिक हो या 3 दिन से ज़्यादा रहे, तो तुरंत चिकित्सा सहायता लें।",
        "mr": "तापासाठी: भरपूर पाणी प्या, आराम करा आणि अस्वस्थता वाटल्यास ताप कमी करणारे औषध घ्या. तापमान नियमितपणे तपासा. ताप 103°F पेक्षा जास्त असल्यास किंवा 3 दिवसांपेक्षा जास्त राहिल्यास त्वरित वैद्यकीय मदत घ्या.",
    },
    "cold": {
        "en": "For cold symptoms: Get plenty of rest, stay hydrated, use saline nasal drops, and take vitamin C. Most colds improve within 7-10 days. See a doctor if symptoms worsen.",
        "hi": "सर्दी के लक्षणों के लिए: भरपूर आराम करें, पर्याप्त पानी पिएं, सेलाइन नेज़ल ड्रॉप्स का उपयोग करें और विटामिन C लें। अधिकतर सर्दी 7-10 दिनों में ठीक हो जाती है। लक्षण बढ़ने पर डॉक्टर से मिलें।",
        "mr": "सर्दीच्या लक्षणांसाठी: भरपूर विश्रांती घ्या, पुरेसे पाणी प्या, सलाईन नेझल ड्रॉप्स वापरा आणि व्हिटॅमिन C घ्या. बहुतेक सर्दी 7-10 दिवसांत बरी होते. लक्षणे वाढल्यास डॉक्टरांना भेटा.",
    },
    "cough": {
        "en": "For coughs: Stay hydrated, use honey or lozenges, and elevate your head while sleeping. If cough persists beyond 3 weeks or worsens, consult a doctor.",
        "hi": "खांसी के लिए: पर्याप्त पानी पिएं, शहद या लोज़ेंजेस का उपयोग करें, और सोते समय सिर ऊंचा रखें। यदि खांसी 3 हफ्तों से अधिक रहे या बढ़ जाए, तो डॉक्टर से सलाह लें।",
        "mr": "खोकल्यासाठी: पुरेसे पाणी प्या, मध किंवा लोझेंजेस वापरा, आणि झोपताना डोके उंचावर ठेवा. खोकला 3 आठवड्यांपेक्षा जास्त राहिल्यास किंवा वाढल्यास डॉक्टरांचा सल्ला घ्या.",
    },
    "stomach pain": {
        "en": "For stomach pain: Rest, apply a heating pad, stay hydrated, and eat bland foods. Avoid dairy, fatty, or spicy foods. Seek medical help if pain is severe or accompanied by fever.",
        "hi": "पेट दर्द के लिए: आराम करें, हीटिंग पैड का उपयोग करें, पर्याप्त पानी पिएं और हल्का भोजन करें। डेयरी, वसायुक्त या मसालेदार भोजन से बचें। दर्द गंभीर हो या बुखार के साथ हो तो डॉक्टर से मिलें।",
        "mr": "पोटदुखीसाठी: आराम करा, हीटिंग पॅड वापरा, पुरेसे पाणी प्या आणि हलका आहार घ्या. दुग्धजन्य, तेलकट किंवा मसालेदार पदार्थ टाळा. वेदना तीव्र असल्यास किंवा तापासह असल्यास डॉक्टरांना भेटा.",
    },
    "diarrhea": {
        "en": "For diarrhea: Stay hydrated with electrolyte solutions, eat bland foods (rice, bananas, toast), and rest. If it persists beyond 3 days or is severe, consult a doctor.",
        "hi": "दस्त के लिए: इलेक्ट्रोलाइट घोल से हाइड्रेटेड रहें, हल्का भोजन (चावल, केला, टोस्ट) करें और आराम करें। यदि यह 3 दिनों से अधिक रहे या गंभीर हो, तो डॉक्टर से सलाह लें।",
        "mr": "जुलाबासाठी: इलेक्ट्रोलाइट द्रावणाने हायड्रेट रहा, हलका आहार (भात, केळी, टोस्ट) घ्या आणि आराम करा. हे 3 दिवसांपेक्षा जास्त राहिल्यास किंवा तीव्र असल्यास डॉक्टरांचा सल्ला घ्या.",
    },
    "back pain": {
        "en": "For back pain: Use heat or ice therapy, maintain good posture, and do gentle stretching. Avoid heavy lifting. If severe or persistent, see a doctor.",
        "hi": "कमर दर्द के लिए: गर्म या ठंडे सेक का उपयोग करें, सही पोस्चर बनाएं रखें और हल्की स्ट्रेचिंग करें। भारी सामान उठाने से बचें। यदि गंभीर या लंबे समय तक रहे, तो डॉक्टर से मिलें।",
        "mr": "कमरदुखीसाठी: गरम किंवा थंड शेक वापरा, चांगली बसण्याची/उभे राहण्याची स्थिती ठेवा आणि हलकी स्ट्रेचिंग करा. जड वस्तू उचलणे टाळा. तीव्र किंवा सतत असल्यास डॉक्टरांना भेटा.",
    },
    "joint pain": {
        "en": "For joint pain: Rest the affected joint, apply ice for acute pain or heat for chronic pain. Consult a doctor if pain persists or worsens.",
        "hi": "जोड़ों के दर्द के लिए: प्रभावित जोड़ को आराम दें, तीव्र दर्द के लिए बर्फ या पुराने दर्द के लिए गर्म सेक लगाएं। दर्द बना रहे या बढ़े तो डॉक्टर से सलाह लें।",
        "mr": "सांधेदुखीसाठी: प्रभावित सांध्याला आराम द्या, तीव्र वेदनेसाठी बर्फ किंवा जुनाट वेदनेसाठी गरम शेक द्या. वेदना कायम राहिल्यास किंवा वाढल्यास डॉक्टरांचा सल्ला घ्या.",
    },
    "sleep": {
        "en": "For better sleep: Maintain a consistent schedule, create a dark, cool, quiet bedroom, avoid screens before bed, and limit caffeine. Try deep breathing or meditation.",
        "hi": "बेहतर नींद के लिए: नियमित समय बनाएं रखें, अंधेरा, ठंडा और शांत कमरा बनाएं, सोने से पहले स्क्रीन से बचें और कैफीन सीमित करें। गहरी सांस लेने या ध्यान का प्रयास करें।",
        "mr": "चांगल्या झोपेसाठी: नियमित वेळापत्रक ठेवा, अंधारी, थंड आणि शांत खोली ठेवा, झोपण्यापूर्वी स्क्रीन टाळा आणि कॅफिन कमी करा. दीर्घ श्वसन किंवा ध्यान करून पहा.",
    },
    "stress": {
        "en": "For stress management: Practice deep breathing, meditation, or yoga. Exercise regularly and maintain social connections. Seek professional help if overwhelmed.",
        "hi": "तनाव प्रबंधन के लिए: गहरी सांस लेने, ध्यान या योग का अभ्यास करें। नियमित व्यायाम करें और सामाजिक संबंध बनाएं रखें। अधिक तनाव हो तो पेशेवर मदद लें।",
        "mr": "तणाव व्यवस्थापनासाठी: दीर्घ श्वसन, ध्यान किंवा योगाभ्यास करा. नियमित व्यायाम करा आणि सामाजिक संबंध जपा. जास्त तणाव असल्यास व्यावसायिक मदत घ्या.",
    },
    "anxiety": {
        "en": "For anxiety: Practice breathing exercises (4-7-8 breathing), meditation, and grounding techniques. Limit caffeine. Professional counseling can be very helpful.",
        "hi": "चिंता के लिए: श्वास व्यायाम (4-7-8 ब्रीदिंग), ध्यान और ग्राउंडिंग तकनीकों का अभ्यास करें। कैफीन सीमित करें। पेशेवर काउंसलिंग बहुत सहायक हो सकती है।",
        "mr": "चिंतेसाठी: श्वासाचे व्यायाम (4-7-8 ब्रीदिंग), ध्यान आणि ग्राउंडिंग तंत्रांचा सराव करा. कॅफिन कमी करा. व्यावसायिक समुपदेशन खूप उपयुक्त ठरू शकते.",
    },
    "allergy": {
        "en": "For allergies: Identify and avoid triggers, use antihistamines, and rinse nasal passages with saline. If severe, consult an allergist.",
        "hi": "एलर्जी के लिए: ट्रिगर्स को पहचानें और उनसे बचें, एंटीहिस्टामाइन का उपयोग करें, और सेलाइन से नाक धोएं। गंभीर होने पर एलर्जिस्ट से मिलें।",
        "mr": "अॅलर्जीसाठी: कारणे ओळखा आणि टाळा, अँटीहिस्टामाइन वापरा आणि सलाईनने नाक स्वच्छ करा. तीव्र असल्यास अॅलर्जिस्टला भेटा.",
    },
    "exercise": {
        "en": "Regular exercise: Aim for 150 minutes of moderate activity per week plus strength training. Start gradually and always consult your doctor before new programs.",
        "hi": "नियमित व्यायाम: प्रति सप्ताह 150 मिनट मध्यम गतिविधि और शक्ति प्रशिक्षण का लक्ष्य रखें। धीरे-धीरे शुरुआत करें और नया कार्यक्रम शुरू करने से पहले डॉक्टर से सलाह लें।",
        "mr": "नियमित व्यायाम: आठवड्याला 150 मिनिटे मध्यम व्यायाम आणि शक्ती प्रशिक्षणाचे लक्ष्य ठेवा. हळूहळू सुरुवात करा आणि नवीन कार्यक्रम सुरू करण्यापूर्वी डॉक्टरांचा सल्ला घ्या.",
    },
    "diet": {
        "en": "For healthy diet: Eat balanced meals with fruits, vegetables, whole grains, and proteins. Limit salt, sugar, and saturated fats. Stay hydrated.",
        "hi": "स्वस्थ आहार के लिए: फल, सब्जियां, साबुत अनाज और प्रोटीन से युक्त संतुलित भोजन करें। नमक, चीनी और संतृप्त वसा सीमित करें। पर्याप्त पानी पिएं।",
        "mr": "निरोगी आहारासाठी: फळे, भाज्या, संपूर्ण धान्य आणि प्रथिने यांचा समतोल आहार घ्या. मीठ, साखर आणि सॅच्युरेटेड फॅट्स मर्यादित ठेवा. पुरेसे पाणी प्या.",
    },
    "medication": {
        "en": "For medications: Always take as prescribed by your doctor. Don't skip doses or adjust dosage without consulting. Report side effects immediately.",
        "hi": "दवाओं के लिए: डॉक्टर के निर्देशानुसार ही लें। बिना सलाह दवा की मात्रा न बदलें या डोज़ न छोड़ें। दुष्प्रभाव होने पर तुरंत बताएं।",
        "mr": "औषधांसाठी: डॉक्टरांनी सांगितल्याप्रमाणेच घ्या. सल्ल्याशिवाय डोस वगळू नका किंवा बदलू नका. दुष्परिणाम झाल्यास त्वरित कळवा.",
    },
    "throat": {
        "en": "For sore throat: Gargle with salt water, drink warm liquids, and use lozenges. If accompanied by fever or lasts over a week, see a doctor.",
        "hi": "गले में खराश के लिए: नमक के पानी से गरारे करें, गर्म तरल पदार्थ पिएं और लोज़ेंजेस लें। यदि बुखार के साथ हो या एक सप्ताह से ज़्यादा रहे, तो डॉक्टर से मिलें।",
        "mr": "घसा खवखवण्यासाठी: मिठाच्या पाण्याने गुळण्या करा, गरम पेय प्या आणि लोझेंजेस घ्या. तापासह असल्यास किंवा आठवड्याभरापेक्षा जास्त राहिल्यास डॉक्टरांना भेटा.",
    },
    "vomit": {
        "en": "For nausea/vomiting: Sip clear liquids slowly, eat small bland portions, and rest. Seek medical help if it persists beyond 24 hours or you can't keep fluids down.",
        "hi": "उल्टी/मतली के लिए: धीरे-धीरे साफ़ तरल पदार्थ पिएं, हल्का भोजन थोड़ी मात्रा में लें और आराम करें। 24 घंटे से अधिक रहने पर या तरल पदार्थ न रुकने पर डॉक्टर से मिलें।",
        "mr": "मळमळ/उलटीसाठी: हळूहळू साधे द्रव प्या, हलका आहार कमी प्रमाणात घ्या आणि आराम करा. 24 तासांपेक्षा जास्त राहिल्यास किंवा द्रव टिकत नसल्यास डॉक्टरांना भेटा.",
    },
    "breathing": {
        "en": "For breathing difficulties: Sit upright and take slow, deep breaths. If shortness of breath occurs at rest or is severe, seek emergency care immediately.",
        "hi": "सांस लेने में कठिनाई के लिए: सीधे बैठें और धीरे-धीरे गहरी सांस लें। आराम के समय भी सांस फूलना या गंभीर होना — तुरंत आपातकालीन सहायता लें।",
        "mr": "श्वास घेण्यास त्रास होत असल्यास: सरळ बसा आणि हळूहळू दीर्घ श्वास घ्या. विश्रांतीच्या वेळीही श्वास घेण्यास त्रास होत असल्यास किंवा तीव्र असल्यास त्वरित आपत्कालीन मदत घ्या.",
    },
}

# Language-specific keyword maps -> canonical key in HEALTH_RESPONSES
KEYWORD_MAP = {
    "en": {
        "headache": "headache", "migraine": "headache", "head pain": "headache",
        "fever": "fever", "temperature": "fever",
        "cold": "cold", "congestion": "cold", "flu": "cold",
        "cough": "cough",
        "stomach": "stomach pain", "stomach pain": "stomach pain", "abdominal": "stomach pain",
        "diarrhea": "diarrhea", "loose motion": "diarrhea",
        "back pain": "back pain", "backache": "back pain",
        "joint pain": "joint pain", "knee pain": "joint pain",
        "sleep": "sleep", "insomnia": "sleep", "tired": "sleep",
        "stress": "stress",
        "anxiety": "anxiety", "anxious": "anxiety",
        "allergy": "allergy", "rash": "allergy", "sneezing": "allergy",
        "exercise": "exercise", "workout": "exercise",
        "diet": "diet", "nutrition": "diet", "weight": "diet",
        "medication": "medication", "medicine": "medication",
        "throat": "throat", "sore throat": "throat",
        "vomit": "vomit", "nausea": "vomit", "vomiting": "vomit",
        "breathing": "breathing", "breath": "breathing", "asthma": "breathing",
    },
    "hi": {
        "सिरदर्द": "headache", "सर दर्द": "headache", "माइग्रेन": "headache",
        "बुखार": "fever", "ज्वर": "fever", "तापमान": "fever",
        "सर्दी": "cold", "जुकाम": "cold", "फ्लू": "cold",
        "खांसी": "cough", "खाँसी": "cough",
        "पेट दर्द": "stomach pain", "पेट में दर्द": "stomach pain", "पेट": "stomach pain",
        "दस्त": "diarrhea", "लूज मोशन": "diarrhea",
        "कमर दर्द": "back pain", "पीठ दर्द": "back pain",
        "जोड़ों का दर्द": "joint pain", "घुटने का दर्द": "joint pain", "जोड़ दर्द": "joint pain",
        "नींद": "sleep", "अनिद्रा": "sleep", "थकान": "sleep",
        "तनाव": "stress", "स्ट्रेस": "stress",
        "चिंता": "anxiety", "घबराहट": "anxiety",
        "एलर्जी": "allergy", "छींक": "allergy", "खुजली": "allergy",
        "व्यायाम": "exercise", "एक्सरसाइज": "exercise",
        "आहार": "diet", "खानपान": "diet", "वजन": "diet",
        "दवा": "medication", "दवाई": "medication",
        "गले में खराश": "throat", "गला": "throat",
        "उल्टी": "vomit", "मतली": "vomit",
        "सांस": "breathing", "सांस लेने": "breathing", "अस्थमा": "breathing",
    },
    "mr": {
        "डोकेदुखी": "headache", "डोके दुखणे": "headache", "मायग्रेन": "headache",
        "ताप": "fever", "तापमान": "fever",
        "सर्दी": "cold", "खोकला सर्दी": "cold", "फ्लू": "cold",
        "खोकला": "cough",
        "पोटदुखी": "stomach pain", "पोट दुखणे": "stomach pain", "पोट": "stomach pain",
        "जुलाब": "diarrhea", "अतिसार": "diarrhea",
        "कमरदुखी": "back pain", "पाठदुखी": "back pain",
        "सांधेदुखी": "joint pain", "गुडघेदुखी": "joint pain", "सांधे दुखणे": "joint pain",
        "झोप": "sleep", "निद्रानाश": "sleep", "थकवा": "sleep",
        "तणाव": "stress", "स्ट्रेस": "stress",
        "चिंता": "anxiety", "टेन्शन": "anxiety",
        "अॅलर्जी": "allergy", "ऍलर्जी": "allergy", "खाज": "allergy", "शिंका": "allergy",
        "व्यायाम": "exercise", "एक्सरसाइज": "exercise",
        "आहार": "diet", "वजन": "diet", "पोषण": "diet",
        "औषध": "medication", "गोळी": "medication",
        "घसा": "throat", "घसा खवखवणे": "throat",
        "उलटी": "vomit", "मळमळ": "vomit",
        "श्वास": "breathing", "दम": "breathing", "अस्थमा": "breathing",
    },
}

FALLBACK_RESPONSES = {
    "en": """I can provide health information on common topics: headaches, fever, cold/cough, stomach issues, back/joint pain, sleep, stress/anxiety, allergies, exercise, diet, and medications.

Please describe your specific health concern in more detail. For serious symptoms or emergencies, always seek immediate medical care (call 108 for ambulance in India).""",
    "hi": """मैं सामान्य स्वास्थ्य विषयों पर जानकारी दे सकता हूँ: सिरदर्द, बुखार, सर्दी/खांसी, पेट की समस्याएं, कमर/जोड़ों का दर्द, नींद, तनाव/चिंता, एलर्जी, व्यायाम, आहार और दवाएं।

कृपया अपनी समस्या के बारे में अधिक विस्तार से बताएं। गंभीर लक्षणों या आपात स्थिति में हमेशा तुरंत चिकित्सा सहायता लें (भारत में एम्बुलेंस के लिए 108 डायल करें)।""",
    "mr": """मी सामान्य आरोग्य विषयांवर माहिती देऊ शकतो: डोकेदुखी, ताप, सर्दी/खोकला, पोटाच्या समस्या, कमर/सांधेदुखी, झोप, तणाव/चिंता, अॅलर्जी, व्यायाम, आहार आणि औषधे.

कृपया तुमच्या समस्येबद्दल अधिक तपशीलवार सांगा. गंभीर लक्षणे किंवा आपत्कालीन स्थितीत नेहमी त्वरित वैद्यकीय मदत घ्या (भारतात रुग्णवाहिकेसाठी 108 डायल करा).""",
}

EMPTY_QUESTION = {
    "en": "Please ask a health-related question.",
    "hi": "कृपया स्वास्थ्य से संबंधित प्रश्न पूछें।",
    "mr": "कृपया आरोग्याशी संबंधित प्रश्न विचारा.",
}


class HealthAgent:
    def __init__(self):
        self.openai_api_key = os.getenv("OPENAI_API_KEY", "")
        self.use_llm = bool(self.openai_api_key)

        if self.use_llm:
            try:
                from langchain.chains import LLMChain
                from langchain.prompts import PromptTemplate
                from langchain.llms import OpenAI

                self.llm = OpenAI(
                    temperature=0.7,
                    max_tokens=250,
                    api_key=self.openai_api_key
                )

                template = """You are a helpful multilingual health information assistant.
Respond ONLY in the following language: {language_name}.
Provide general health information only. Do NOT diagnose conditions or prescribe medications.
Keep responses brief and suggest consulting a doctor for serious concerns.
User question: {question}"""

                self.prompt = PromptTemplate(
                    input_variables=["question", "language_name"],
                    template=template
                )

                self.chain = LLMChain(llm=self.llm, prompt=self.prompt)
            except Exception as e:
                print(f"LLM initialization failed: {e}. Using fallback responses.")
                self.use_llm = False

    def get_health_advice(self, user_question, lang="en"):
        """Get health advice based on user question, in the requested language."""
        if not user_question or not user_question.strip():
            return EMPTY_QUESTION.get(lang, EMPTY_QUESTION["en"])

        question_lower = user_question.lower()
        keyword_map = KEYWORD_MAP.get(lang, KEYWORD_MAP["en"])

        best_key = None
        best_match_length = 0

        for keyword, canonical in keyword_map.items():
            if keyword.lower() in question_lower:
                if len(keyword) > best_match_length:
                    best_key = canonical
                    best_match_length = len(keyword)

        # Also try English keywords as fallback (mixed-language input)
        if not best_key and lang != "en":
            for keyword, canonical in KEYWORD_MAP["en"].items():
                if keyword.lower() in question_lower:
                    if len(keyword) > best_match_length:
                        best_key = canonical
                        best_match_length = len(keyword)

        if best_key:
            response_dict = HEALTH_RESPONSES.get(best_key, {})
            return response_dict.get(lang, response_dict.get("en", ""))

        if self.use_llm:
            try:
                lang_names = {"en": "English", "hi": "Hindi (Devanagari script)", "mr": "Marathi (Devanagari script)"}
                response = self.chain.run(question=user_question, language_name=lang_names.get(lang, "English"))
                return response.strip()
            except Exception as e:
                print(f"LLM error: {e}")

        return FALLBACK_RESPONSES.get(lang, FALLBACK_RESPONSES["en"])

    def format_response(self, response):
        return f"🏥 **ArogyaMitra AI**: {response}"


agent = HealthAgent()


def get_agent():
    return agent
