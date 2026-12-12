# Anti-Slop

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md)

एक स्किल जो AI के आउटपुट को देने से पहले उसकी विफलताओं की जाँच करती है: मतिभ्रम (hallucination) और गढ़े गए हवाले, झूठी पूर्णता रिपोर्ट, असत्यापित संख्याएँ, चापलूसी (sycophancy), निर्देशों से भटकाव, पुराना ज्ञान, गढ़ी हुई शब्दावली, व्यक्तिगत डेटा और मेटाडेटा की समीक्षा छोड़ना, और निम्न-गुणवत्ता वाला slop.

## संरचना

| फ़ाइल | भूमिका |
|---|---|
| `SKILL.md` | मुख्य नियम और DECODE → GROUND → BUILD → AUDIT → REPORT लूप |
| `references/failure-taxonomy.md` | विफलता प्रकारों का नक्शा और प्रमाण लिंक |
| `references/audit-checklist.md` | जमा करने से पहले A–Z जाँच सूची |
| `references/evidence-ledger.md` | दावे, संख्याएँ, हवाले और व्यक्तिगत डेटा दर्ज करने के टेम्पलेट |
| `evals/` | A/B परीक्षण केस |

## उपयोग

`SKILL.md` और `references/` को अपनी स्किल्स डायरेक्टरी में कॉपी करें, और एजेंट को काम से पहले `SKILL.md` पढ़ने के लिए सेट करें।

## स्थिति

- लाइसेंस: स्किल और कोड MIT (`LICENSE`), दस्तावेज़ CC BY 4.0 (`LICENSE-DOCS`)
- अनुवाद: हर स्थानीयकृत README मशीन-सहायता प्राप्त मसौदा है और इसकी समीक्षा नहीं हुई
