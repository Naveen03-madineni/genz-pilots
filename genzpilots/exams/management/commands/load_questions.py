import json
from pathlib import Path

from django.core.management.base import BaseCommand

from exams.models import ContentRelease, Question, Subject
from exams.met_question_data import MET_CHAPTERS
from exams.bali_nav_chapters import nav_chapter
from exams.atpl_question_data import ATPL_CHAPTERS
from exams.question_data import (
    AR_CHAPTERS,
    AR_SLUG_REMAP,
    NAV_CHAPTERS,
    NAV_SLUG_REMAP,
    QUESTIONS,
    RAI_CHAPTERS,
    SUBJECTS,
    TG_CHAPTERS,
    ar_chapter,
)

BANK_REVISION = "2027-01-02-rules-air-118"


def spread_correct_answers(questions):
    """Put the keyed answer on A, B, C and D in turn. The correct text does not change."""
    spread = []
    slot = 0
    for question in questions:
        options = list(question.get("options") or [])
        answer = question.get("answer")
        if not isinstance(answer, int) or answer < 0 or answer >= len(options) or len(options) != 4:
            spread.append(question)
            continue
        correct = options[answer]
        others = [option for index, option in enumerate(options) if index != answer]
        target = slot % 4
        slot += 1
        new_options = others[:]
        new_options.insert(target, correct)
        updated = dict(question)
        updated["options"] = new_options
        updated["answer"] = target
        spread.append(updated)
    return spread

CHAPTER_TITLES = {
    c["id"]: c["name"]
    for c in AR_CHAPTERS + MET_CHAPTERS + NAV_CHAPTERS + RAI_CHAPTERS + TG_CHAPTERS
}
for _chapters in ATPL_CHAPTERS.values():
    for _chapter in _chapters:
        CHAPTER_TITLES.setdefault(_chapter["id"], _chapter["name"])


class Command(BaseCommand):
    help = "Load DGCA practice subjects and questions into the database."

    def add_arguments(self, parser):
        parser.add_argument(
            "--if-empty",
            action="store_true",
            help="Skip loading when questions already exist.",
        )
        parser.add_argument(
            "--if-current",
            action="store_true",
            help="Skip loading when this question-bank revision is already loaded.",
        )

    def handle(self, *args, **options):
        if options.get("if_current"):
            current = ContentRelease.objects.filter(key="questions").first()
            if current and current.revision == BANK_REVISION:
                self.stdout.write("Question bank already current; skipped.")
                return
        elif options.get("if_empty") and Question.objects.exists():
            self.stdout.write("Questions already present; skipped.")
            return
        created_subjects = 0
        created_questions = 0
        for index, item in enumerate(SUBJECTS):
            subject, is_new = Subject.objects.update_or_create(
                slug=item["slug"],
                defaults={
                    "name": item["name"],
                    "code": item["code"],
                    "duration": item["duration"],
                    "blurb": item["blurb"],
                    "sort_order": index,
                },
            )
            if is_new:
                created_subjects += 1
            Question.objects.filter(subject=subject).delete()
            rows = QUESTIONS.get(item["slug"], [])
            if item["slug"] == "air-regulations":
                rows = spread_correct_answers(rows)
            for q in rows:
                chapter_slug = q.get("chapter") or ""
                chapter_title = q.get("chapter_title") or ""
                if item["slug"] == "air-regulations" and not chapter_slug:
                    chapter_slug, chapter_title = ar_chapter(q["q"])
                if item["slug"] == "air-regulations":
                    chapter_slug = AR_SLUG_REMAP.get(chapter_slug, chapter_slug)
                if item["slug"] == "air-navigation" and not chapter_slug:
                    chapter_slug = nav_chapter(q["q"])
                if item["slug"] == "air-navigation":
                    chapter_slug = NAV_SLUG_REMAP.get(chapter_slug, chapter_slug)
                if chapter_slug:
                    chapter_title = CHAPTER_TITLES.get(chapter_slug, chapter_title)
                Question.objects.create(
                    subject=subject,
                    chapter_slug=chapter_slug,
                    chapter_title=chapter_title,
                    text=q["q"],
                    options=q["options"],
                    answer=q["answer"],
                    explain=q["explain"],
                    difficulty=q.get("difficulty") or "",
                    syllabus_objective=q.get("syllabus_objective") or "",
                    source_note=q.get("source_note") or "",
                    needs_review=bool(q.get("needs_review")),
                    review_flag=q.get("review_flag") or "",
                    study_ref=q.get("joshi_topic") or "",
                )
                created_questions += 1
        met_rows = []
        for q in QUESTIONS.get("meteorology", []):
            met_rows.append(
                {
                    "chapter": q.get("chapter"),
                    "difficulty": q.get("difficulty"),
                    "syllabus_objective": q.get("syllabus_objective"),
                    "needs_review": bool(q.get("needs_review")),
                    "review_flag": q.get("review_flag") or "",
                    "source_note": q.get("source_note"),
                    "joshi_topic": q.get("joshi_topic") or "",
                    "question": q["q"],
                    "correct_option": q["options"][q["answer"]],
                    "official_exam_item": False,
                    "copied_from_ic_joshi": False,
                }
            )
        record_dir = Path(__file__).resolve().parents[2] / "data"
        record_dir.mkdir(exist_ok=True)
        record_path = record_dir / "met_question_record.json"
        record_path.write_text(
            json.dumps(
                {
                    "title": "Genz Pilots Aviation Meteorology practice record",
                    "disclaimer": "Original practice items mapped to public DGCA Meteorology syllabus headings. I.C. Joshi Aviation Meteorology is recommended reading for the same chapter topics. Not official DGCA exam questions. Not copied from I.C. Joshi.",
                    "count": len(met_rows),
                    "flagged_for_expert_review": sum(1 for row in met_rows if row["needs_review"]),
                    "items": met_rows,
                },
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        ContentRelease.objects.update_or_create(
            key="questions",
            defaults={"revision": BANK_REVISION},
        )
        self.stdout.write(
            self.style.SUCCESS(
                f"Loaded {created_subjects} new subjects and {created_questions} questions. "
                f"MET record: {record_path}"
            )
        )
