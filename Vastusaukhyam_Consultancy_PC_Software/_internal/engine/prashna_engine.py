"""
Prashna Horary Astrology Calculation Engine (वैदिक व के.पी. प्रश्न कुंडली व कार्यसिद्धी विचार)
Designed for Vastusaukhyam Consultancy (Mentor: Dr. Maheshkumar Sumant Kulkarni)
"""

# Category metadata mapping
PRASHNA_CATEGORIES = {
    "career": {
        "title_mr": "नोकरी / व्यवसाय / पदोन्नती",
        "title_en": "Career / Business / Job Promotion",
        "primary_house": 10,
        "support_houses": [6, 11, 1],
        "karakas": ["Sun", "Saturn", "Mercury", "Jupiter"],
        "desc_mr": "१० वे स्थान (कर्म, मान-सन्मान व अधिकार), ६ वे स्थान (नोकरी व स्पर्धा) आणि ११ वे स्थान (धनलाभ व इच्छापूर्ती)"
    },
    "marriage": {
        "title_mr": "विवाह / प्रेम / दांपत्य संबंध",
        "title_en": "Marriage / Relationship / Soulmate",
        "primary_house": 7,
        "support_houses": [2, 11, 5],
        "karakas": ["Venus", "Jupiter"],
        "desc_mr": "७ वे स्थान (कलत्र, विवाह व जोडीदार), २ वे स्थान (कुटुंब वृद्धी) आणि ११ वे स्थान (इच्छापूर्ती)"
    },
    "wealth": {
        "title_mr": "धनलाभ / आर्थिक स्थिती / कर्ज मुक्ती",
        "title_en": "Wealth / Finance / Debt Clearance",
        "primary_house": 2,
        "support_houses": [11, 9, 5],
        "karakas": ["Jupiter", "Mercury"],
        "desc_mr": "२ रे स्थान (संचित धन व कुटुंब), ११ वे स्थान (आवक व नफा) आणि ९ वे स्थान (भाग्य व समृद्धी)"
    },
    "health": {
        "title_mr": "आरोग्य / रोगमुक्ती / स्वास्थ्य",
        "title_en": "Health / Disease Recovery / Longevity",
        "primary_house": 1,
        "support_houses": [5, 9, 11],
        "affliction_houses": [6, 8, 12],
        "karakas": ["Sun", "Moon", "Jupiter"],
        "desc_mr": "१ ले स्थान (देह व जीवनशक्ती), ५ वे स्थान (आरोग्य सुधारणा) व ६/८ वे स्थान (रोग व अडथळे)"
    },
    "lost_item": {
        "title_mr": "हरवलेली वस्तू / शोध व प्राप्ती",
        "title_en": "Lost Article / Recovery",
        "primary_house": 2,
        "support_houses": [4, 11],
        "karakas": ["Moon", "Mercury"],
        "desc_mr": "२ रे स्थान (हरवलेली मालमत्ता), ४ थे स्थान (घरातील शोध) आणि ११ वे स्थान (वस्तू परत मिळणे)"
    },
    "property": {
        "title_mr": "जमीन / घर / वाहन खरेदी-विक्री",
        "title_en": "Property / Land / Vehicle Purchase",
        "primary_house": 4,
        "support_houses": [11, 9, 1],
        "karakas": ["Mars", "Venus"],
        "desc_mr": "४ थे स्थान (भूमी, भवन, सुख व वाहन) आणि ११ वे स्थान (सौद्यात लाभ व यश)"
    },
    "foreign": {
        "title_mr": "परदेश गमन / व्हिसा / प्रवास",
        "title_en": "Foreign Travel / Visa / Relocation",
        "primary_house": 9,
        "support_houses": [12, 3, 11],
        "karakas": ["Rahu", "Moon", "Jupiter"],
        "desc_mr": "९ वे स्थान (लांबचा प्रवास व उच्च शिक्षण) आणि १२ वे स्थान (परदेश निवास व स्थलांतर)"
    },
    "legal": {
        "title_mr": "कोर्ट कचेरी / वाद / विजय",
        "title_en": "Court Case / Litigation / Victory",
        "primary_house": 6,
        "support_houses": [11, 1, 10],
        "karakas": ["Mars", "Jupiter"],
        "desc_mr": "६ वे स्थान (शत्रू व खटला) आणि ११/१० वे स्थान (न्यायालयात विजय व सन्मान)"
    },
    "general": {
        "title_mr": "इतर सामान्य प्रश्न / कार्यसिद्धी",
        "title_en": "General Query / Wish Fulfillment",
        "primary_house": 1,
        "support_houses": [11, 5, 9],
        "karakas": ["Moon", "Jupiter"],
        "desc_mr": "१ ले स्थान (प्रश्नकर्ता), ५ वे स्थान (संकल्प बुद्धी) आणि ११ वे स्थान (सर्व कार्यसिद्धी)"
    }
}

SIGN_LORDS = {
    1: "Mars", 2: "Venus", 3: "Mercury", 4: "Moon",
    5: "Sun", 6: "Mercury", 7: "Venus", 8: "Mars",
    9: "Jupiter", 10: "Saturn", 11: "Saturn", 12: "Jupiter"
}

RASHI_NAMES_MR = {
    1: "मेष", 2: "वृषभ", 3: "मिथुन", 4: "कर्क",
    5: "सिंह", 6: "कन्या", 7: "तूळ", 8: "वृश्चिक",
    9: "धनु", 10: "मकर", 11: "कुंभ", 12: "मीन"
}

PLANET_NAMES_MR = {
    "Sun": "सूर्य", "Moon": "चंद्र", "Mars": "मंगळ", "Mercury": "बुध",
    "Jupiter": "गुरु", "Venus": "शुक्र", "Saturn": "शनी",
    "Rahu": "राहू", "Ketu": "केतू"
}


def analyze_prashna_kundli(kundli_data: dict, category: str = "career", specific_question: str = "") -> dict:
    """
    Computes Horary (Prashna) analysis, Lagnesh-Karyesh relationship,
    Karya Siddhi probability, timing, and authentic remedies.
    """
    cat_key = category if category in PRASHNA_CATEGORIES else "career"
    cat_info = PRASHNA_CATEGORIES[cat_key]

    meta = kundli_data.get("meta", {})
    planets = kundli_data.get("planets", [])
    bhavas = kundli_data.get("bhavas", [])
    avkahada = kundli_data.get("avkahada", {})

    # 1. Identify Lagna Rashi & Lagnesh
    lagna_sign_num = meta.get("lagna_sign_num", 1)
    if not lagna_sign_num and bhavas:
        lagna_sign_num = bhavas[0].get("sign_num", 1)
    lagna_lord = SIGN_LORDS.get(lagna_sign_num, "Mars")
    lagna_sign_mr = RASHI_NAMES_MR.get(lagna_sign_num, "मेष")

    # 2. Identify Primary Karyesh House & Karyesh Planet
    prim_house_num = cat_info["primary_house"]
    # House sign = ((lagna_sign_num - 1) + (prim_house_num - 1)) % 12 + 1
    karya_sign_num = ((lagna_sign_num - 1) + (prim_house_num - 1)) % 12 + 1
    karya_lord = SIGN_LORDS.get(karya_sign_num, "Saturn")
    karya_sign_mr = RASHI_NAMES_MR.get(karya_sign_num, "मकर")

    # 3. Locate Planets in chart
    def find_p(name):
        return next((p for p in planets if p.get("name_en") == name or p.get("name") == name), {})

    lagnesh_p = find_p(lagna_lord)
    karyesh_p = find_p(karya_lord)
    moon_p = find_p("Moon")
    jup_p = find_p("Jupiter")
    ven_p = find_p("Venus")

    lagnesh_house = int(lagnesh_p.get("house", 1)) if lagnesh_p.get("house") else 1
    karyesh_house = int(karyesh_p.get("house", prim_house_num)) if karyesh_p.get("house") else prim_house_num
    moon_house = int(moon_p.get("house", 1)) if moon_p.get("house") else 1

    # 4. Evaluation Scoring (Classical Prashna Principles)
    score = 50  # baseline

    # (A) Lagnesh Placement
    if lagnesh_house in [1, 4, 7, 10]:
        score += 15  # Kendra
    elif lagnesh_house in [5, 9, 11]:
        score += 18  # Trikona / Labha
    elif lagnesh_house in [6, 8, 12]:
        score -= 15  # Dusthana

    # (B) Karyesh Placement
    if karyesh_house in [1, 4, 7, 10]:
        score += 15
    elif karyesh_house in [5, 9, 11]:
        score += 18
    elif karyesh_house in [6, 8, 12]:
        score -= 15

    # (C) Moon Strength (Chandra Bala is vital in Horary)
    if moon_house in [1, 4, 7, 10, 5, 9, 11]:
        score += 14
    elif moon_house in [6, 8, 12]:
        score -= 12

    # (D) Lagnesh and Karyesh Sambandha
    rel_type = "सामान्य"
    if lagna_lord == karya_lord:
        score += 25
        rel_type = "लग्नेश व कार्येश एकच ग्रह (स्वयं सिद्ध योग)"
    elif lagnesh_house == karyesh_house:
        score += 25
        rel_type = f"लग्नेश व कार्येश यांची {lagnesh_house} व्या भावात युती (Conjunction)"
    else:
        diff = abs(lagnesh_house - karyesh_house)
        if diff in [6]:  # 7 houses apart -> mutual aspect
            score += 20
            rel_type = "लग्नेश व कार्येश यांची समसप्तक परस्पर दृष्टी (Mutual Aspect)"
        elif diff in [4, 8]:  # 5/9 trine
            score += 15
            rel_type = "लग्नेश व कार्येश यांचा नवम-पंचम शुभ संबंध (Trine Harmony)"
        elif diff in [2, 10]:  # 3/11 relation
            score += 12
            rel_type = "लग्नेश व कार्येश यांचा ३/११ शुभ लाभ संबंध"
        elif diff in [5, 7]:  # 6/8 shadashtaka
            score -= 16
            rel_type = "लग्नेश व कार्येश यांचा षडाष्टक (६/८) संबंध (संघर्ष व विलंब)"
        elif diff in [1, 11]:  # 2/12 dwirdwadasha
            score -= 12
            rel_type = "लग्नेश व कार्येश यांचा २/१२ संबंध (खर्च व तात्पुरता अडथळा)"

    # (E) Benefic aspects
    jup_house = int(jup_p.get("house", 0)) if jup_p else 0
    if jup_house in [1, prim_house_num, lagnesh_house, karyesh_house]:
        score += 10

    # Clamp score to 15 .. 98
    final_score = max(15, min(98, score))

    # 5. Verdict Classification
    if final_score >= 75:
        verdict_badge = "🌟 अतिशय शुभ — कार्य निश्चित व त्वरित सिद्ध होईल"
        verdict_grade = "High Success (उत्कृष्ट कार्यसिद्धी)"
        verdict_color = "#059669"
        verdict_bg = "linear-gradient(135deg, #ECFDF5 0%, #D1FAE5 100%)"
        verdict_border = "#059669"
        timing_mr = "अपेक्षित कार्य त्वरित — काही दिवस ते ४ आठवड्यांच्या आत पूर्ण होईल."
        detail_mr = f"प्रश्न कुंडलीतील लग्न राशी {lagna_sign_mr} असून लग्नेश {PLANET_NAMES_MR.get(lagna_lord, lagna_lord)} व {prim_house_num} व्या स्थानाचा कार्येश {PLANET_NAMES_MR.get(karya_lord, karya_lord)} यांच्यात {rel_type} झाला आहे. ग्रहांचे पाठबळ अत्यंत भक्कम असल्याने हे कार्य विनाअडथळा यशस्वी होईल."
        remedy_mr = f"कार्यारंभी श्री गणपती अथर्वशीर्ष पठण करा व कुलदेवतेला मनोभावे नमन करून सुरुवात करावी."
    elif final_score >= 55:
        verdict_badge = "✨ शुभ — योग्य प्रयत्नांनी कार्य सफल होईल"
        verdict_grade = "Favorable (शुभ कार्यसिद्धी)"
        verdict_color = "#D97706"
        verdict_bg = "linear-gradient(135deg, #FFFBEB 0%, #FEF3C7 100%)"
        verdict_border = "#D97706"
        timing_mr = "मध्यम कालावधी — १ ते ३ महिन्यांच्या आत प्रयत्न सफल होतील."
        detail_mr = f"ग्रहांची दिशा सकारात्मक आहे. लग्नेश {PLANET_NAMES_MR.get(lagna_lord, lagna_lord)} हा {lagnesh_house} व्या भावात असून कार्येश {PLANET_NAMES_MR.get(karya_lord, karya_lord)} हा {karyesh_house} व्या भावात आहे. थोड्या सातत्यपूर्ण प्रयत्नांची व संयमाची गरज आहे."
        remedy_mr = f"इष्ट देवतेची आराधना करावी. दररोज सकाळी सूर्याला अर्घ्य देऊन 'ॐ सूर्याय नमः' चा जप करावा."
    elif final_score >= 38:
        verdict_badge = "⚠️ मध्यम / विलंब — अडथळे येतील, सबुरी व उपाय आवश्यक"
        verdict_grade = "Moderate / Delay (विलंब संभवतो)"
        verdict_color = "#B45309"
        verdict_bg = "linear-gradient(135deg, #FEF3C7 0%, #FDE68A 100%)"
        verdict_border = "#F59E0B"
        timing_mr = "काही काळाचा विलंब — अडथळे दूर झाल्यावर कार्य मार्गी लागेल."
        detail_mr = f"लग्नेश व कार्येश यांच्यातील संबंध मध्यम असून कार्यात काही अनपेक्षित अडथळे, गैरसमज अथवा कागदोपत्री विलंब होऊ शकतो. तज्ज्ञांचा सल्ला घेऊनच निर्णय घ्यावेत."
        remedy_mr = f"संकटनाशन गणेश स्तोत्र व मारुती स्तोत्राचे रोज पठण करावे. आवश्यकतेनुसार शनी किंवा राहूची शांती करावी."
    else:
        verdict_badge = "⛔ सध्या प्रतिकूल — घाईगडबड अथवा नवीन सुरुवात टाळावी"
        verdict_grade = "Unfavorable (प्रतिकूल काळ)"
        verdict_color = "#DC2626"
        verdict_bg = "linear-gradient(135deg, #FEF2F2 0%, #FEE2E2 100%)"
        verdict_border = "#DC2626"
        timing_mr = "सध्या निर्णय पुढे ढकलावा — योग्य शुभ मुहूर्ताची वाट पहावी."
        detail_mr = f"वर्तमान मुहूर्तावर प्रश्न लग्न किंवा चंद्रावर अशुभ प्रभाव दिसून येत आहे. सध्या घेतलेला घाईचा निर्णय नुकसानीचा ठरू शकतो, म्हणून सध्या शांत राहणे हिताचे आहे."
        remedy_mr = f"महामृत्युंजय मंत्राचा जप करावा किंवा कुलदेवतेच्या नावाने नारळ ठेवून योग्य शुभ वेळेची प्रतीक्षा करावी."

    return {
        "success": True,
        "category": cat_key,
        "category_title": cat_info["title_mr"],
        "category_desc": cat_info["desc_mr"],
        "specific_question": specific_question or cat_info["title_mr"],
        "timestamp_str": meta.get("tob_str", "") + " " + meta.get("dob_str", ""),
        "place": meta.get("place", "Karmala, Solapur"),
        "score": final_score,
        "verdict_badge": verdict_badge,
        "verdict_grade": verdict_grade,
        "verdict_color": verdict_color,
        "verdict_bg": verdict_bg,
        "verdict_border": verdict_border,
        "timing_mr": timing_mr,
        "detail_mr": detail_mr,
        "remedy_mr": remedy_mr,
        "lagna_rashi": lagna_sign_mr,
        "lagna_lord": PLANET_NAMES_MR.get(lagna_lord, lagna_lord),
        "lagnesh_house": lagnesh_house,
        "karya_house": prim_house_num,
        "karya_rashi": karya_sign_mr,
        "karya_lord": PLANET_NAMES_MR.get(karya_lord, karya_lord),
        "karyesh_house": karyesh_house,
        "moon_rashi": meta.get("rasi_mr") or meta.get("rasi_hi") or meta.get("rasi_en", ""),
        "moon_house": moon_house,
        "moon_nakshatra": meta.get("nakshatra_mr") or meta.get("nakshatra_hi") or meta.get("nakshatra_en", ""),
        "sambandha": rel_type,
        "panchang": {
            "tithi": avkahada.get("tithi", meta.get("tithi", "-")),
            "vaar": avkahada.get("vaar", meta.get("day_of_week", "-")),
            "nakshatra": avkahada.get("nakshatra", meta.get("nakshatra_en", "-")),
            "yoga": avkahada.get("yoga", "-"),
            "karan": avkahada.get("karan", "-")
        }
    }
