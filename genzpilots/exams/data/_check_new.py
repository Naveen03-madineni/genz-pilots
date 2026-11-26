from exams.models import Question

checks = [
    ("search-rescue", "COSPAS-SARSAT"),  # keep, not a proof of replace
]
# New stems that exist only after replacement
new_stems = [
    ("search-rescue", "The distress frequency used by the 406 MHz beacon system is:"),
    ("visual-aids", "On a precision approach path indicator, when you are on the correct slope:"),
    ("licensing", "A student pilot flies under the supervision of:"),
    ("airworthiness", "A certificate of airworthiness is issued by:"),
    ("special-ops", "The minimum equipment list in the operations manual is approved by:"),
    ("communications", "Distress traffic is indicated by the spoken signal:"),
    ("accident", "States that may take part in an Annex 13 investigation include the States of:"),
    ("facilitation", "When a State requires a general declaration, the information is limited to:"),
    ("security", "Annex 17 was written after the rise in violent crime against aircraft in the late 1960s, and it deals in particular with:"),
    ("hpl-limits", "Across the years, accidents linked to human performance have been about:"),
    ("crm", "Crew resource management grew into a full programme after:"),
    ("psychology", "Risk, when you are deciding, is weighed by:"),
    ("physiology", "At a typical jet altitude of 35 000 ft, the time of useful consciousness is about:"),
]
old_stems = [
    ("special-ops", "Dangerous goods on passenger aircraft are:"),
    ("communications", "SELCAL is used to:"),
    ("accident", "ADREP is:"),
    ("facilitation", "A deportee is:"),
    ("security", "Transponder code 7500 is used for:"),
    ("hpl-limits", "Hyperventilation is often caused by:"),
    ("crm", "The “sterile cockpit” concept means:"),
    ("physiology", "Time of useful consciousness at 25,000 ft without oxygen is roughly:"),
]
print("--- new ---")
for slug, text in new_stems:
    n = Question.objects.filter(chapter_slug=slug, text=text).count()
    print(n, slug)
print("--- old should be 0 ---")
for slug, text in old_stems:
    n = Question.objects.filter(chapter_slug=slug, text=text).count()
    print(n, slug, text[:40])

from exams.bali_ar_ch11_replacements import CH11_NEW
from exams.bali_ar_ch12_replacements import CH12_NEW
from exams.bali_ar_ch13_replacements import CH13_NEW
from exams.bali_ar_ch14_replacements import CH14_NEW
from exams.bali_ar_ch15_replacements import CH15_NEW
from exams.bali_ar_ch16_replacements import CH16_NEW
from exams.bali_ar_ch18_replacements import CH18_NEW
from exams.bali_ar_ch19_replacements import CH19_NEW
from exams.bali_ar_ch20_replacements import CH20_NEW
from exams.bali_ar_ch21_replacements import CH21_NEW
from exams.bali_ar_ch22_replacements import CH22_NEW
from exams.bali_hf_ch23_replacements import CH23_NEW, CH24_NEW, CH25_NEW, CH26_NEW

groups = [
    ("ch11", CH11_NEW), ("ch12", CH12_NEW), ("ch13", CH13_NEW),
    ("ch14", CH14_NEW), ("ch15", CH15_NEW), ("ch16", CH16_NEW),
    ("ch18", CH18_NEW), ("ch19", CH19_NEW), ("ch20", CH20_NEW),
    ("ch21", CH21_NEW), ("ch22", CH22_NEW),
    ("ch23", CH23_NEW), ("ch24", CH24_NEW), ("ch25", CH25_NEW), ("ch26", CH26_NEW),
]
print("--- full new sets in db ---")
for name, items in groups:
    missing = 0
    for item in items:
        if not Question.objects.filter(chapter_slug=item["chapter"], text=item["q"]).exists():
            missing += 1
    print(name, "in file", len(items), "missing in db", missing)
