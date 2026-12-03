# -*- coding: utf-8 -*-
"""
Gurukulam Kundli CRM - Universal Offline Cities & Coordinates Database
Integrated with:
1. Curated primary fast-access Indian & World astrological centers (All 36 Maharashtra districts, key talukas & pilgrimage hubs).
2. 721,229+ complete worldwide places database (including all 557,211+ Indian statutory cities,
   towns, tehsils, and census urban centres from GeoNames & Census of India).
3. Dual-Language Search Support: Seamless search in English or Marathi (Devanagari) script
   with phonetic transliteration & Marathi place alias mapping.
"""

import os
import re
import sqlite3

# Fast-access benchmark cities (prioritizing Maharashtra & key regional centers)
OFFLINE_CITIES = [
    {"name": "Karmala", "country": "India", "state": "Maharashtra", "lat": 18.4116, "lon": 75.1966, "tz": 5.5, "district": "Solapur", "mr": "करमाळा"},
    {"name": "Karmala, Solapur", "country": "India", "state": "Maharashtra", "lat": 18.4116, "lon": 75.1966, "tz": 5.5, "mr": "करमाळा, सोलापूर"},
    {"name": "Manjargaon (Karmala)", "country": "India", "state": "Maharashtra", "lat": 18.4350, "lon": 75.1820, "tz": 5.5, "district": "Solapur", "mr": "मांजरगाव (करमाळा)"},
    {"name": "Solapur", "country": "India", "state": "Maharashtra", "lat": 17.6599, "lon": 75.9064, "tz": 5.5, "mr": "सोलापूर"},
    {"name": "Pandharpur", "country": "India", "state": "Maharashtra", "lat": 17.6776, "lon": 75.3284, "tz": 5.5, "district": "Solapur", "mr": "पंढरपूर"},
    {"name": "Barshi", "country": "India", "state": "Maharashtra", "lat": 18.2345, "lon": 75.6928, "tz": 5.5, "district": "Solapur", "mr": "बार्शी"},
    {"name": "Madha", "country": "India", "state": "Maharashtra", "lat": 18.0315, "lon": 75.5175, "tz": 5.5, "district": "Solapur", "mr": "माढा"},
    {"name": "Mohol", "country": "India", "state": "Maharashtra", "lat": 17.8106, "lon": 75.6428, "tz": 5.5, "district": "Solapur", "mr": "मोहोळ"},
    {"name": "Sangola", "country": "India", "state": "Maharashtra", "lat": 17.4333, "lon": 75.1983, "tz": 5.5, "district": "Solapur", "mr": "सांगोला"},
    {"name": "Mangalwedha", "country": "India", "state": "Maharashtra", "lat": 17.5144, "lon": 75.4497, "tz": 5.5, "district": "Solapur", "mr": "मंगळवेढा"},
    {"name": "Malshiras", "country": "India", "state": "Maharashtra", "lat": 17.8500, "lon": 75.0333, "tz": 5.5, "district": "Solapur", "mr": "माळशिरस"},
    {"name": "Akluj", "country": "India", "state": "Maharashtra", "lat": 17.8872, "lon": 75.0253, "tz": 5.5, "district": "Solapur", "mr": "अकलूज"},
    {"name": "Akkalkot", "country": "India", "state": "Maharashtra", "lat": 17.5256, "lon": 76.2044, "tz": 5.5, "district": "Solapur", "mr": "अक्कलकोट"},
    {"name": "Pune", "country": "India", "state": "Maharashtra", "lat": 18.5204, "lon": 73.8567, "tz": 5.5, "mr": "पुणे"},
    {"name": "Baramati", "country": "India", "state": "Maharashtra", "lat": 18.1519, "lon": 74.5772, "tz": 5.5, "district": "Pune", "mr": "बारामती"},
    {"name": "Indapur", "country": "India", "state": "Maharashtra", "lat": 18.1158, "lon": 75.0298, "tz": 5.5, "district": "Pune", "mr": "इंदापूर"},
    {"name": "Daund", "country": "India", "state": "Maharashtra", "lat": 18.4652, "lon": 74.5837, "tz": 5.5, "district": "Pune", "mr": "दौंड"},
    {"name": "Shirur", "country": "India", "state": "Maharashtra", "lat": 18.8268, "lon": 74.3777, "tz": 5.5, "district": "Pune", "mr": "शिरूर"},
    {"name": "Junnar", "country": "India", "state": "Maharashtra", "lat": 19.2064, "lon": 73.8767, "tz": 5.5, "district": "Pune", "mr": "जुन्नर"},
    {"name": "Bhor", "country": "India", "state": "Maharashtra", "lat": 18.1472, "lon": 73.8444, "tz": 5.5, "district": "Pune", "mr": "भोर"},
    {"name": "Alandi", "country": "India", "state": "Maharashtra", "lat": 18.6775, "lon": 73.8967, "tz": 5.5, "district": "Pune", "mr": "आळंदी"},
    {"name": "Dehu", "country": "India", "state": "Maharashtra", "lat": 18.7183, "lon": 73.7667, "tz": 5.5, "district": "Pune", "mr": "देहू"},
    {"name": "Jejuri", "country": "India", "state": "Maharashtra", "lat": 18.2783, "lon": 74.1583, "tz": 5.5, "district": "Pune", "mr": "जेजुरी"},
    {"name": "Mumbai", "country": "India", "state": "Maharashtra", "lat": 19.0760, "lon": 72.8777, "tz": 5.5, "mr": "मुंबई"},
    {"name": "Navi Mumbai", "country": "India", "state": "Maharashtra", "lat": 19.0330, "lon": 73.0297, "tz": 5.5, "mr": "नवी मुंबई"},
    {"name": "Thane", "country": "India", "state": "Maharashtra", "lat": 19.2183, "lon": 72.9781, "tz": 5.5, "mr": "ठाणे"},
    {"name": "Kalyan", "country": "India", "state": "Maharashtra", "lat": 19.2403, "lon": 73.1305, "tz": 5.5, "mr": "कल्याण"},
    {"name": "Dombivli", "country": "India", "state": "Maharashtra", "lat": 19.2184, "lon": 73.0867, "tz": 5.5, "mr": "डोंबिवली"},
    {"name": "Nashik", "country": "India", "state": "Maharashtra", "lat": 19.9975, "lon": 73.7898, "tz": 5.5, "mr": "नाशिक"},
    {"name": "Trimbakeshwar", "country": "India", "state": "Maharashtra", "lat": 19.9328, "lon": 73.5307, "tz": 5.5, "mr": "त्र्यंबकेश्वर"},
    {"name": "Kolhapur", "country": "India", "state": "Maharashtra", "lat": 16.7050, "lon": 74.2433, "tz": 5.5, "mr": "कोल्हापूर"},
    {"name": "Satara", "country": "India", "state": "Maharashtra", "lat": 17.6805, "lon": 74.0183, "tz": 5.5, "mr": "सातारा"},
    {"name": "Karad", "country": "India", "state": "Maharashtra", "lat": 17.2889, "lon": 74.1813, "tz": 5.5, "mr": "कराड"},
    {"name": "Phaltan", "country": "India", "state": "Maharashtra", "lat": 17.9867, "lon": 74.4287, "tz": 5.5, "mr": "फलटण"},
    {"name": "Wai", "country": "India", "state": "Maharashtra", "lat": 17.9489, "lon": 73.8917, "tz": 5.5, "mr": "वाई"},
    {"name": "Mahabaleshwar", "country": "India", "state": "Maharashtra", "lat": 17.9237, "lon": 73.6586, "tz": 5.5, "mr": "महाबळेश्वर"},
    {"name": "Sangli", "country": "India", "state": "Maharashtra", "lat": 16.8524, "lon": 74.5815, "tz": 5.5, "mr": "सांगली"},
    {"name": "Miraj", "country": "India", "state": "Maharashtra", "lat": 16.8276, "lon": 74.6469, "tz": 5.5, "mr": "मिरज"},
    {"name": "Ahmednagar", "country": "India", "state": "Maharashtra", "lat": 19.0948, "lon": 74.7480, "tz": 5.5, "mr": "अहमदनगर (अहिल्यानगर)"},
    {"name": "Shirdi", "country": "India", "state": "Maharashtra", "lat": 19.7667, "lon": 74.4764, "tz": 5.5, "mr": "शिर्डी"},
    {"name": "Sangamner", "country": "India", "state": "Maharashtra", "lat": 19.5772, "lon": 74.2081, "tz": 5.5, "mr": "संगमनेर"},
    {"name": "Kopargaon", "country": "India", "state": "Maharashtra", "lat": 19.8833, "lon": 74.4833, "tz": 5.5, "mr": "कोपरगाव"},
    {"name": "Chhatrapati Sambhajinagar", "country": "India", "state": "Maharashtra", "lat": 19.8762, "lon": 75.3433, "tz": 5.5, "mr": "छत्रपती संभाजीनगर (औरंगाबाद)"},
    {"name": "Dharashiv", "country": "India", "state": "Maharashtra", "lat": 18.1856, "lon": 76.0419, "tz": 5.5, "mr": "धाराशिव (उस्मानाबाद)"},
    {"name": "Tuljapur", "country": "India", "state": "Maharashtra", "lat": 18.0108, "lon": 76.0822, "tz": 5.5, "mr": "तुळजापूर"},
    {"name": "Latur", "country": "India", "state": "Maharashtra", "lat": 18.4088, "lon": 76.5604, "tz": 5.5, "mr": "लातूर"},
    {"name": "Beed", "country": "India", "state": "Maharashtra", "lat": 18.9891, "lon": 75.7601, "tz": 5.5, "mr": "बीड"},
    {"name": "Parli Vaijnath", "country": "India", "state": "Maharashtra", "lat": 18.8488, "lon": 76.5332, "tz": 5.5, "mr": "परळी वैजनाथ"},
    {"name": "Nanded", "country": "India", "state": "Maharashtra", "lat": 19.1383, "lon": 77.3210, "tz": 5.5, "mr": "नांदेड"},
    {"name": "Parbhani", "country": "India", "state": "Maharashtra", "lat": 19.2686, "lon": 76.7708, "tz": 5.5, "mr": "परभणी"},
    {"name": "Jalna", "country": "India", "state": "Maharashtra", "lat": 19.8347, "lon": 75.8816, "tz": 5.5, "mr": "जालना"},
    {"name": "Hingoli", "country": "India", "state": "Maharashtra", "lat": 19.7183, "lon": 77.1472, "tz": 5.5, "mr": "हिंगोली"},
    {"name": "Jalgaon", "country": "India", "state": "Maharashtra", "lat": 21.0077, "lon": 75.5626, "tz": 5.5, "mr": "जळगाव"},
    {"name": "Dhule", "country": "India", "state": "Maharashtra", "lat": 20.9042, "lon": 74.7749, "tz": 5.5, "mr": "धुळे"},
    {"name": "Nandurbar", "country": "India", "state": "Maharashtra", "lat": 21.3742, "lon": 74.2415, "tz": 5.5, "mr": "नंदुरबार"},
    {"name": "Amravati", "country": "India", "state": "Maharashtra", "lat": 20.9320, "lon": 77.7523, "tz": 5.5, "mr": "अमरावती"},
    {"name": "Akola", "country": "India", "state": "Maharashtra", "lat": 20.7002, "lon": 77.0082, "tz": 5.5, "mr": "अकोला"},
    {"name": "Washim", "country": "India", "state": "Maharashtra", "lat": 20.1119, "lon": 77.1350, "tz": 5.5, "mr": "वाशीम"},
    {"name": "Buldhana", "country": "India", "state": "Maharashtra", "lat": 20.5312, "lon": 76.1848, "tz": 5.5, "mr": "बुलढाणा"},
    {"name": "Yavatmal", "country": "India", "state": "Maharashtra", "lat": 20.3888, "lon": 78.1204, "tz": 5.5, "mr": "यवतमाळ"},
    {"name": "Wardha", "country": "India", "state": "Maharashtra", "lat": 20.7453, "lon": 78.6022, "tz": 5.5, "mr": "वर्धा"},
    {"name": "Nagpur", "country": "India", "state": "Maharashtra", "lat": 21.1458, "lon": 79.0882, "tz": 5.5, "mr": "नागपूर"},
    {"name": "Chandrapur", "country": "India", "state": "Maharashtra", "lat": 19.9615, "lon": 79.2961, "tz": 5.5, "mr": "चंद्रपूर"},
    {"name": "Gadchiroli", "country": "India", "state": "Maharashtra", "lat": 20.1809, "lon": 80.0000, "tz": 5.5, "mr": "गडचिरोली"},
    {"name": "Bhandara", "country": "India", "state": "Maharashtra", "lat": 21.1685, "lon": 79.6558, "tz": 5.5, "mr": "भंडारा"},
    {"name": "Gondia", "country": "India", "state": "Maharashtra", "lat": 21.4554, "lon": 80.1961, "tz": 5.5, "mr": "गोंदिया"},
    {"name": "Ratnagiri", "country": "India", "state": "Maharashtra", "lat": 16.9902, "lon": 73.3120, "tz": 5.5, "mr": "रत्नागिरी"},
    {"name": "Sindhudurg", "country": "India", "state": "Maharashtra", "lat": 16.1130, "lon": 73.7020, "tz": 5.5, "mr": "सिंधुदुर्ग"},
    {"name": "Alibag", "country": "India", "state": "Maharashtra", "lat": 18.6584, "lon": 72.8773, "tz": 5.5, "mr": "अलिबाग (रायगड)"},
    {"name": "Palghar", "country": "India", "state": "Maharashtra", "lat": 19.6967, "lon": 72.7699, "tz": 5.5, "mr": "पालघर"},
    {"name": "Vadodara", "country": "India", "state": "Gujarat", "lat": 22.3072, "lon": 73.1812, "tz": 5.5, "mr": "वडोदरा"},
    {"name": "Ahmedabad", "country": "India", "state": "Gujarat", "lat": 23.0225, "lon": 72.5714, "tz": 5.5, "mr": "अहमदाबाद"},
    {"name": "Surat", "country": "India", "state": "Gujarat", "lat": 21.1702, "lon": 72.8311, "tz": 5.5, "mr": "सुरत"},
    {"name": "Delhi", "country": "India", "state": "Delhi", "lat": 28.6139, "lon": 77.2090, "tz": 5.5, "mr": "दिल्ली"},
    {"name": "New Delhi", "country": "India", "state": "Delhi", "lat": 28.6139, "lon": 77.2090, "tz": 5.5, "mr": "नवी दिल्ली"},
    {"name": "Bengaluru", "country": "India", "state": "Karnataka", "lat": 12.9716, "lon": 77.5946, "tz": 5.5, "mr": "बंगळुरू"},
    {"name": "Hyderabad", "country": "India", "state": "Telangana", "lat": 17.3850, "lon": 78.4867, "tz": 5.5, "mr": "हैदराबाद"},
    {"name": "Chennai", "country": "India", "state": "Tamil Nadu", "lat": 13.0827, "lon": 80.2707, "tz": 5.5, "mr": "चेन्नई"},
    {"name": "Kolkata", "country": "India", "state": "West Bengal", "lat": 22.5726, "lon": 88.3639, "tz": 5.5, "mr": "कोलकाता"},
    {"name": "Jaipur", "country": "India", "state": "Rajasthan", "lat": 26.9124, "lon": 75.7873, "tz": 5.5, "mr": "जयपूर"},
    {"name": "Lucknow", "country": "India", "state": "Uttar Pradesh", "lat": 26.8467, "lon": 80.9462, "tz": 5.5, "mr": "लखनौ"},
    {"name": "Varanasi", "country": "India", "state": "Uttar Pradesh", "lat": 25.3176, "lon": 82.9739, "tz": 5.5, "mr": "वाराणसी (काशी)"},
    {"name": "Ayodhya", "country": "India", "state": "Uttar Pradesh", "lat": 26.7922, "lon": 82.1998, "tz": 5.5, "mr": "अयोध्या"},
    {"name": "Mathura", "country": "India", "state": "Uttar Pradesh", "lat": 27.4924, "lon": 77.6737, "tz": 5.5, "mr": "मथुरा"},
    {"name": "Ujjain", "country": "India", "state": "Madhya Pradesh", "lat": 23.1765, "lon": 75.7885, "tz": 5.5, "mr": "उज्जैन"},
    {"name": "Indore", "country": "India", "state": "Madhya Pradesh", "lat": 22.7196, "lon": 75.8577, "tz": 5.5, "mr": "इंदूर"},
    {"name": "Bhopal", "country": "India", "state": "Madhya Pradesh", "lat": 23.2599, "lon": 77.4126, "tz": 5.5, "mr": "भोपाळ"},
    {"name": "Haridwar", "country": "India", "state": "Uttarakhand", "lat": 29.9457, "lon": 78.1642, "tz": 5.5, "mr": "हरिद्वार"},
    {"name": "Dehradun", "country": "India", "state": "Uttarakhand", "lat": 30.3165, "lon": 78.0322, "tz": 5.5, "mr": "डेहराडून"},
    {"name": "Chandigarh", "country": "India", "state": "Chandigarh", "lat": 30.7333, "lon": 76.7794, "tz": 5.5, "mr": "चंदिगढ"},
    {"name": "Patna", "country": "India", "state": "Bihar", "lat": 25.5941, "lon": 85.1376, "tz": 5.5, "mr": "पाटणा"},
    {"name": "Ranchi", "country": "India", "state": "Jharkhand", "lat": 23.3441, "lon": 85.3096, "tz": 5.5, "mr": "रांची"},
    {"name": "Raipur", "country": "India", "state": "Chhattisgarh", "lat": 21.2514, "lon": 81.6296, "tz": 5.5, "mr": "रायपूर"},
    {"name": "Panaji", "country": "India", "state": "Goa", "lat": 15.4909, "lon": 73.8278, "tz": 5.5, "mr": "पणजी (गोवा)"},
    {"name": "London", "country": "United Kingdom", "state": "England", "lat": 51.5074, "lon": -0.1278, "tz": 0.0, "mr": "लंडन"},
    {"name": "New York", "country": "United States", "state": "New York", "lat": 40.7128, "lon": -74.0060, "tz": -5.0, "mr": "न्यू यॉर्क"},
    {"name": "Dubai", "country": "United Arab Emirates", "state": "Dubai", "lat": 25.2048, "lon": 55.2708, "tz": 4.0, "mr": "दुबई"},
    {"name": "Kathmandu", "country": "Nepal", "state": "Bagmati", "lat": 27.7172, "lon": 85.3240, "tz": 5.75, "mr": "काठमांडू"},
]

# Marathi to Canonical English Place Names Dictionary
MARATHI_PLACE_MAP = {
    # Solapur & Astrologer's Regional Centers
    "करमाळा": "Karmala",
    "मांजरगाव": "Manjargaon (Karmala)",
    "मांजरगांव": "Manjargaon (Karmala)",
    "सोलापूर": "Solapur",
    "पंढरपूर": "Pandharpur",
    "बार्शी": "Barshi",
    "माढा": "Madha",
    "मोहोळ": "Mohol",
    "सांगोला": "Sangola",
    "मंगळवेढा": "Mangalwedha",
    "माळशिरस": "Malshiras",
    "अकलूज": "Akluj",
    "अक्कलकोट": "Akkalkot",
    "नातेपुते": "Natepute",
    "कुर्डुवाडी": "Kurduvadi",
    "वैराग": "Vairag",

    # Pune District & Talukas
    "पुणे": "Pune",
    "बारामती": "Baramati",
    "इंदापूर": "Indapur",
    "दौंड": "Daund",
    "शिरूर": "Shirur",
    "जुन्नर": "Junnar",
    "आंबेगाव": "Ambegaon",
    "खेड": "Khed",
    "राजगुरुनगर": "Rajgurunagar",
    "हवेली": "Haveli",
    "मुळशी": "Mulshi",
    "मावळ": "Maval",
    "लोणावळा": "Lonavala",
    "तळेगाव": "Talegaon",
    "वेल्हे": "Velhe",
    "भोर": "Bhor",
    "पुरंदर": "Purandar",
    "सासवड": "Saswad",
    "आळंदी": "Alandi",
    "देहू": "Dehu",
    "जेजुरी": "Jejuri",
    "पिंपरी": "Pimpri",
    "चिंचवड": "Chinchwad",

    # Mumbai & MMR
    "मुंबई": "Mumbai",
    "नवी मुंबई": "Navi Mumbai",
    "ठाणे": "Thane",
    "कल्याण": "Kalyan",
    "डोंबिवली": "Dombivli",
    "उल्हासनगर": "Ulhasnagar",
    "भिवंडी": "Bhiwandi",
    "मीरा भाईंदर": "Mira-Bhayandar",
    "वसई": "Vasai",
    "विरार": "Virar",
    "पालघर": "Palghar",
    "पनवेल": "Panvel",
    "अलिबाग": "Alibag",
    "पेण": "Pen",
    "महाड": "Mahad",
    "कर्जत": "Karjat",
    "रोहा": "Roha",

    # Western Maharashtra
    "सातारा": "Satara",
    "कराड": "Karad",
    "फलटण": "Phaltan",
    "वाई": "Wai",
    "महाबळेश्वर": "Mahabaleshwar",
    "कोरेगाव": "Koregaon",
    "माण": "Man",
    "दहिवाडी": "Dahiwadi",
    "खटाव": "Khatav",
    "वडूज": "Vaduj",
    "पाटण": "Patan",
    "कोल्हापूर": "Kolhapur",
    "इचलकरंजी": "Ichalkaranji",
    "कागल": "Kagal",
    "जयसिंगपूर": "Jaysingpur",
    "गडहिंग्लज": "Gadhinglaj",
    "पन्हाळा": "Panhala",
    "शिरोळ": "Shirol",
    "सांगली": "Sangli",
    "मिरज": "Miraj",
    "इस्लामपूर": "Islampur",
    "तासगाव": "Tasgaon",
    "जत": "Jath",
    "कडेगाव": "Kadegaon",
    "खानापूर": "Khanapur",
    "आटपाडी": "Atpadi",
    "शिराळा": "Shirala",
    "वाळवा": "Walwa",

    # North Maharashtra & Khandesh
    "नाशिक": "Nashik",
    "त्र्यंबकेश्वर": "Trimbakeshwar",
    "मालेगाव": "Malegaon",
    "सिन्नर": "Sinnar",
    "इगतपुरी": "Igatpuri",
    "निफाड": "Niphad",
    "येवला": "Yeola",
    "चांदवड": "Chandwad",
    "दिंडोरी": "Dindori",
    "कळवण": "Kalwan",
    "अहमदनगर": "Ahmednagar",
    "अहिल्यानगर": "Ahmednagar",
    "शिर्डी": "Shirdi",
    "संगमनेर": "Sangamner",
    "कोपरगाव": "Kopargaon",
    "राहाता": "Rahata",
    "राहुरी": "Rahuri",
    "नेवासा": "Newasa",
    "शेवगाव": "Shevgaon",
    "पाथर्डी": "Pathardi",
    "पारनेर": "Parner",
    "श्रीगोंदा": "Shrigonda",
    "जामखेड": "Jamkhed",
    "कर्जत (नगर)": "Karjat",
    "जळगाव": "Jalgaon",
    "भुसावळ": "Bhusawal",
    "चाळीसगाव": "Chalisgaon",
    "धुळे": "Dhule",
    "नंदुरबार": "Nandurbar",
    "शहादा": "Shahada",
    "नवापूर": "Navapur",

    # Marathwada
    "छत्रपती संभाजीनगर": "Chhatrapati Sambhajinagar",
    "संभाजीनगर": "Chhatrapati Sambhajinagar",
    "औरंगाबाद": "Chhatrapati Sambhajinagar",
    "वैजापूर": "Vaijapur",
    "गंगापूर": "Gangapur",
    "पैठण": "Paithan",
    "सिल्लोड": "Sillod",
    "कन्नड": "Kannad",
    "खुलताबाद": "Khuldabad",
    "धाराशिव": "Dharashiv",
    "उस्मानाबाद": "Dharashiv",
    "तुळजापूर": "Tuljapur",
    "उमरगा": "Omerga",
    "कळंब": "Kalamb",
    "भूकर": "Bhokar",
    "परंडा": "Paranda",
    "वाशी": "Washi",
    "लातूर": "Latur",
    "उदगीर": "Udgir",
    "अहमदपूर": "Ahmedpur",
    "औसा": "Ausa",
    "निलंगा": "Nilanga",
    "चाकूर": "Chakur",
    "बीड": "Beed",
    "परळी": "Parli Vaijnath",
    "परळी वैजनाथ": "Parli Vaijnath",
    "अंबाजोगाई": "Ambajogai",
    "माजलगाव": "Majalgaon",
    "गेवराई": "Georai",
    "आष्टी": "Ashti",
    "पाटोदा": "Patoda",
    "धारूर": "Dharur",
    "नांदेड": "Nanded",
    "लोहा": "Loha",
    "कंधार": "Kandhar",
    "मुखेड": "Mukhed",
    "देगलूर": "Deglur",
    "किनवट": "Kinwat",
    "हदगाव": "Hadgaon",
    "परभणी": "Parbhani",
    "गंगाखेड": "Gangakhed",
    "जिंतूर": "Jintur",
    "सेलू": "Selu",
    "पाथरी": "Pathri",
    "मानवत": "Manwath",
    "जालना": "Jalna",
    "भोकरदन": "Bhokardan",
    "परतूर": "Partur",
    "अंबड": "Ambad",
    "हिंगोली": "Hingoli",
    "कळमनुरी": "Kalamnuri",
    "बसमत": "Basmat",
    "औंढा": "Aundha Nagnath",

    # Vidarbha
    "नागपूर": "Nagpur",
    "कामठी": "Kamthi",
    "उमरेड": "Umred",
    "रामटेक": "Ramtek",
    "अमरावती": "Amravati",
    "अचलपूर": "Achalpur",
    "मोर्शी": "Morshi",
    "वरुड": "Warud",
    "चांदूर": "Chandur",
    "अकोला": "Akola",
    "अकोट": "Akot",
    "मुर्तिजापूर": "Murtijapur",
    "बाळापूर": "Balapur",
    "वाशीम": "Washim",
    "कारंजा": "Karanja",
    "मंगरुळपीर": "Mangrulpir",
    "मालेगाव (वाशीम)": "Malegaon",
    "बुलढाणा": "Buldhana",
    "बुलडाणा": "Buldhana",
    "खामगाव": "Khamgaon",
    "शेगाव": "Shegaon",
    "मलकापूर": "Malkapur",
    "चिखली": "Chikhli",
    "मेहकर": "Mehkar",
    "यवतमाळ": "Yavatmal",
    "पुसद": "Pusad",
    "उमरखेड": "Umarkhed",
    "दिग्रस": "Digras",
    "वणी": "Wani",
    "वर्धा": "Wardha",
    "हिंगणघाट": "Hinganghat",
    "आर्वी": "Arvi",
    "चंद्रपूर": "Chandrapur",
    "बल्लारपूर": "Ballarpur",
    "वरोरा": "Warora",
    "गडचिरोली": "Gadchiroli",
    "आरमोरी": "Armori",
    "चामोर्शी": "Chamorshi",
    "भंडारा": "Bhandara",
    "तुमसर": "Tumsar",
    "साकोली": "Sakoli",
    "गोंदिया": "Gondia",
    "तिरोडा": "Tiroda",

    # Konkan
    "रत्नागिरी": "Ratnagiri",
    "चिपळूण": "Chiplun",
    "खेड (रत्नागिरी)": "Khed",
    "दापोली": "Dapoli",
    "गुहागर": "Guhagar",
    "राजापूर": "Rajapur",
    "संगमेश्वर": "Sangameshwar",
    "सिंधुदुर्ग": "Sindhudurg",
    "कणकवली": "Kankavli",
    "कुडाळ": "Kudal",
    "सावंतवाडी": "Sawantwadi",
    "मालवण": "Malvan",
    "वेंगुर्ला": "Vengurla",
    "देवगड": "Devgad",

    # Indian States in Marathi
    "महाराष्ट्र": "Maharashtra",
    "गुजरात": "Gujarat",
    "कर्नाटक": "Karnataka",
    "गोवा": "Goa",
    "मध्य प्रदेश": "Madhya Pradesh",
    "राजस्थान": "Rajasthan",
    "उत्तर प्रदेश": "Uttar Pradesh",
    "उत्तराखंड": "Uttarakhand",
    "दिल्ली": "Delhi",
    "पंजाब": "Punjab",
    "हरियाणा": "Haryana",
    "बिहार": "Bihar",
    "झारखंड": "Jharkhand",
    "पश्चिम बंगाल": "West Bengal",
    "ओडिशा": "Odisha",
    "तामिळनाडू": "Tamil Nadu",
    "केरळ": "Kerala",
    "आंध्र प्रदेश": "Andhra Pradesh",
    "तेलंगणा": "Telangana",
    "आसाम": "Assam",
    "हिमाचल प्रदेश": "Himachal Pradesh",
    "जम्मू आणि काश्मीर": "Jammu and Kashmir",
}

# Devanagari transliteration tables
_VOWEL_MAP = {
    'अ': 'a', 'आ': 'a', 'इ': 'i', 'ई': 'i', 'उ': 'u', 'ऊ': 'u',
    'ऋ': 'ri', 'ए': 'e', 'ऐ': 'ai', 'ओ': 'o', 'औ': 'au',
    'अं': 'an', 'अः': 'ah', 'ॲ': 'a', 'ऑ': 'o'
}

_MATRA_MAP = {
    'ा': 'a', 'ि': 'i', 'ी': 'i', 'ु': 'u', 'ू': 'u',
    'ृ': 'ri', 'े': 'e', 'ै': 'ai', 'ो': 'o', 'ौ': 'au',
    'ं': 'n', 'ँ': 'n', 'ः': 'h', 'ॅ': 'a', 'ॉ': 'o'
}

_CONSONANT_MAP = {
    'क': 'k', 'ख': 'kh', 'ग': 'g', 'घ': 'gh', 'ङ': 'ng',
    'च': 'ch', 'छ': 'chh', 'ज': 'j', 'झ': 'jh', 'ञ': 'ny',
    'ट': 't', 'ठ': 'th', 'ड': 'd', 'ढ': 'dh', 'ण': 'n',
    'त': 't', 'थ': 'th', 'द': 'd', 'ध': 'dh', 'न': 'n',
    'प': 'p', 'फ': 'ph', 'ब': 'b', 'भ': 'bh', 'म': 'm',
    'य': 'y', 'र': 'r', 'ल': 'l', 'व': 'v', 'श': 'sh',
    'ष': 'sh', 'स': 's', 'ह': 'h', 'ळ': 'l', 'क्ष': 'ksh', 'ज्ञ': 'dny'
}

def transliterate_deva_to_en(text: str) -> list[str]:
    """
    Phonetically convert Devanagari text into candidate English search tokens.
    Handles anusvara ('ं' -> 'an'/'am'), virama, matras, and common Marathi variations (v/w, l/sh).
    """
    if not text:
        return []
    s = text.strip()
    if not any('\u0900' <= ch <= '\u097F' for ch in s):
        return [s.lower()]

    res1 = []
    res2 = []
    n = len(s)
    i = 0
    while i < n:
        ch = s[i]
        next_ch = s[i+1] if i + 1 < n else ''
        if ch in _VOWEL_MAP:
            res1.append(_VOWEL_MAP[ch])
            res2.append(_VOWEL_MAP[ch])
        elif ch in _CONSONANT_MAP:
            c1 = _CONSONANT_MAP[ch]
            c2 = 'w' if ch == 'व' else c1
            if next_ch == '्':  # Virama
                res1.append(c1)
                res2.append(c2)
                i += 1
            elif next_ch == 'ं' or next_ch == 'ँ':  # Anusvara directly on consonant (e.g. पं -> pan)
                res1.append(c1 + 'an')
                res2.append(c2 + 'an')
                i += 1
            elif next_ch in _MATRA_MAP:
                m = _MATRA_MAP[next_ch]
                res1.append(c1 + m)
                res2.append(c2 + m)
                i += 1
            else:
                if i + 1 == n or next_ch in (' ', ',', '/', '-'):
                    res1.append(c1)
                    res2.append(c2)
                else:
                    res1.append(c1 + 'a')
                    res2.append(c2 + 'a')
        elif ch in _MATRA_MAP:
            res1.append(_MATRA_MAP[ch])
            res2.append(_MATRA_MAP[ch])
        elif ch in (' ', ',', '/', '-'):
            res1.append(' ')
            res2.append(' ')
        i += 1

    t1 = "".join(res1).strip().lower()
    t2 = "".join(res2).strip().lower()
    t3 = re.sub(r'([bcdfghjklmnpqrstvwxyz])a([bcdfghjklmnpqrstvwxyz])', r'\1\2', t1)

    candidates = []
    for c in [t1, t2, t3]:
        if c and c not in candidates:
            candidates.append(c)
    return candidates

def _to_dms(val: float, is_lat: bool) -> str:
    direction = ("N" if val >= 0 else "S") if is_lat else ("E" if val >= 0 else "W")
    av = abs(val)
    d = int(av)
    m = int((av - d) * 60)
    return f"{d:02d}:{m:02d}:{direction}"

def _get_db_path():
    import sys
    base_dir = os.path.dirname(sys.executable) if getattr(sys, 'frozen', False) else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    paths = [
        os.path.join(base_dir, "data", "world_cities.db"),
        os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "world_cities.db"),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "world_cities.db"),
        os.path.join(getattr(sys, '_MEIPASS', ''), "data", "world_cities.db"),
        r"C:\Users\Admin\Downloads\Vastusaukhyam_Consultancy_PC_Software\Vastusaukhyam_Consultancy_PC_Software\_internal\data\world_cities.db",
        r"E:\Kundli crm\data\world_cities.db",
        r"data\world_cities.db",
    ]
    for p in paths:
        if p and os.path.exists(p):
            return p
    return paths[0]

def search_cities(query: str, limit: int = 35) -> list[dict]:
    """
    Universal search across:
    1. Curated fast-access Maharashtra districts, talukas & Indian hubs in OFFLINE_CITIES.
    2. 721,229+ complete worldwide places database (557,211+ Indian statutory towns, tehsils & villages).
    Supports English & Marathi (Devanagari) inputs with phonetic transliteration.
    """
    if not query or len(query.strip()) < 2:
        return OFFLINE_CITIES[:limit]

    q_raw = query.strip()
    is_devanagari = any('\u0900' <= ch <= '\u097F' for ch in q_raw)

    # 1. Expand search tokens
    search_tokens = []
    
    # Check exact/partial Marathi map matches
    if is_devanagari:
        clean_deva = re.sub(r'[,/\s]+', ' ', q_raw).strip()
        for deva_key, en_val in MARATHI_PLACE_MAP.items():
            if deva_key in clean_deva or clean_deva in deva_key:
                search_tokens.append(en_val.lower())
        
        # Add phonetic transliteration candidates
        for part in re.split(r'[,/\s]+', clean_deva):
            if part:
                search_tokens.extend(transliterate_deva_to_en(part))
    else:
        tokens = [t.strip().lower() for t in re.split(r'[,/\s]+', q_raw) if t.strip()]
        search_tokens.extend(tokens)

    # Clean and deduplicate search tokens
    clean_tokens = []
    for st in search_tokens:
        s_clean = re.sub(r'[^a-z0-9]', '', st)
        if s_clean and s_clean not in clean_tokens:
            clean_tokens.append(s_clean)
    if not clean_tokens:
        clean_tokens = [q_raw.lower()]

    # 2. Check priority in-memory list first
    priority_matches = []
    q_lower = q_raw.lower()
    for c in OFFLINE_CITIES:
        c_name = c["name"].lower()
        c_state = c.get("state", "").lower()
        c_dist = c.get("district", "").lower()
        c_mr = c.get("mr", "").lower()
        full_text = f"{c_name} {c_state} {c_dist} {c_mr}"

        score = 0
        if is_devanagari and (q_raw == c_mr):
            score += 100
        elif is_devanagari and (q_raw in c_mr):
            score += 80
        elif c_name == q_lower:
            score += 100
        elif c_name.startswith(q_lower):
            score += 70
        elif any(c_name == tok for tok in clean_tokens):
            score += 90
        elif any(c_name.startswith(tok) for tok in clean_tokens):
            score += 60
        elif any(tok in full_text for tok in clean_tokens):
            score += 30

        if score > 0:
            priority_matches.append((score, c))

    priority_matches.sort(key=lambda x: -x[0])
    priority_matches = [c for _, c in priority_matches]

    db_path = _get_db_path()
    if not os.path.exists(db_path):
        return priority_matches[:limit] if priority_matches else OFFLINE_CITIES[:limit]

    # 3. Search SQLite world_cities.db (557,211 Indian locations)
    try:
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        
        main_token = clean_tokens[0]
        # Query with prefix and substring matching
        cur.execute("""
            SELECT name, country, state, lat, lng, timezone_offset
            FROM cities
            WHERE name LIKE ? OR name LIKE ?
            ORDER BY
                CASE WHEN LOWER(state) = 'maharashtra' THEN 0 ELSE 1 END,
                CASE WHEN country = 'IN' THEN 0 ELSE 1 END,
                CASE WHEN LOWER(name) = ? THEN 0 ELSE 1 END,
                LENGTH(name) ASC
            LIMIT ?
        """, (f"{main_token}%", f"%{main_token}%", main_token, limit * 2))
        rows = cur.fetchall()

        # If secondary tokens present (e.g. ['karmala', 'solapur']), score and re-rank
        if len(clean_tokens) > 1:
            scored_rows = []
            for r in rows:
                r_text = f"{r[0]} {r[1]} {r[2]}".lower()
                score = 0
                for sec_t in clean_tokens[1:]:
                    if sec_t in r_text:
                        score += 10
                if (r[2] or '').lower() == 'maharashtra':
                    score += 5
                scored_rows.append((score, r))
            scored_rows.sort(key=lambda x: -x[0])
            rows = [r for _, r in scored_rows]

        conn.close()

        db_results = [
            {
                "name": r[0],
                "country": r[1] or "India",
                "state": r[2] or "",
                "lat": round(float(r[3]), 4),
                "lon": round(float(r[4]), 4),
                "tz": float(r[5]) if r[5] is not None else 5.5,
            }
            for r in rows
        ]

        # Merge priority matches first, then DB results without duplicates
        combined = []
        seen = set()
        for c in priority_matches:
            k = (c["name"].lower(), c.get("state", "").lower())
            if k not in seen:
                combined.append(c)
                seen.add(k)
        for c in db_results:
            k = (c["name"].lower(), c.get("state", "").lower())
            if k not in seen:
                combined.append(c)
                seen.add(k)

        return combined[:limit]

    except Exception as e:
        return priority_matches[:limit] if priority_matches else OFFLINE_CITIES[:limit]

def find_city(place_name: str) -> dict:
    """Find the exact or best matching city with typo tolerance."""
    if not place_name:
        return OFFLINE_CITIES[0]

    p = place_name.strip()
    p_lower = p.lower()

    # 1. Check exact match in OFFLINE_CITIES
    for c in OFFLINE_CITIES:
        if c["name"].lower() == p_lower or c.get("mr", "").lower() == p_lower:
            return c

    # 2. Search query
    results = search_cities(p, limit=5)
    if results:
        return results[0]

    # 3. Typo tolerance: try prefix
    if len(p) >= 4:
        sub_results = search_cities(p[:4], limit=3)
        if sub_results:
            return sub_results[0]

    return OFFLINE_CITIES[0]  # Default to Karmala/Solapur
