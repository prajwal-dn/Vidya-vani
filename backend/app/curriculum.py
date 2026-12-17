import json
from pathlib import Path


CATALOG_PATH = Path(__file__).resolve().parents[1] / "curriculum" / "catalog.json"


def _load_catalog():
    try:
        return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise RuntimeError("The curriculum metadata catalog could not be loaded.") from error


def get_catalog_overview():
    catalog = _load_catalog()
    textbooks = catalog.get("textbooks", [])
    chapter_contents_verified = sum(
        book.get("chapter_contents_status") == "verified"
        or any(isinstance(c, dict) and c.get("verified") is True for c in book.get("chapters", []))
        for book in textbooks
    )
    return {
        "academic_year": catalog["academic_year"],
        "official_listings": len(textbooks),
        "chapter_contents_verified": chapter_contents_verified,
        "imported_textbooks": sum(
            book.get("import_status") == "imported" for book in textbooks
        ),
        "pending_authorization": sum(
            book.get("authorization_status") != "authorized" for book in textbooks
        ),
        "verified": chapter_contents_verified > 0,
    }


def get_curriculum_catalog(class_level: int, medium: str):
    catalog = _load_catalog()
    listed_textbooks = [
        book for book in catalog.get("textbooks", [])
        if book.get("class_level") == class_level and book.get("medium") == medium
    ]
    textbooks = []
    for book in listed_textbooks:
        chapter_candidates = book.get("chapters", [])
        chapters = []
        for chapter in chapter_candidates:
            if not isinstance(chapter, dict) or chapter.get("verified") is not True:
                continue
            topic_candidates = chapter.get("topics", [])
            topics = [
                topic for topic in topic_candidates
                if isinstance(topic, dict) and topic.get("verified") is True
            ]
            chap_id = str(
                chapter.get("chapter_id")
                or f"{book.get('textbook_id', 'book')}-ch{chapter.get('chapter_number', len(chapters) + 1)}"
            )
            chapters.append({
                **chapter,
                "chapter_id": chap_id,
                "topics": topics,
                "topics_available": bool(topics),
                "unverified_topic_count": len(topic_candidates) - len(topics),
            })

        chapters_available = bool(chapters)
        chapter_contents_status = (
            "verified"
            if chapters_available
            else book.get("chapter_contents_status", "pending_verification")
        )

        textbooks.append({
            **book,
            "chapters": chapters,
            "chapters_available": chapters_available,
            "unverified_chapter_count": len(chapter_candidates) - len(chapters),
            "listing_status": book.get("listing_status", "official_listing_verified"),
            "chapter_contents_status": chapter_contents_status,
            "import_status": book.get("import_status", "pending_authorization"),
            "authorization_status": book.get("authorization_status", "not_verified"),
            "supplementary_mode_allowed": chapters_available and book.get("import_status") != "imported",
        })

    subjects = sorted({book["subject"] for book in textbooks})
    has_any_verified_chapters = any(book["chapters_available"] for book in textbooks)

    if not textbooks:
        message = (
            f"No official {catalog['academic_year']} textbook listings are recorded for "
            f"Class {class_level} {medium}."
        )
    elif has_any_verified_chapters:
        message = (
            f"Official {catalog['academic_year']} KTBS textbook chapter contents are verified "
            f"for Class {class_level} {medium}. Full PDF text ingestion is pending authorization; "
            "supplementary AI teaching is active."
        )
    else:
        message = (
            f"{len(textbooks)} official {catalog['academic_year']} textbook listings were found "
            f"for Class {class_level} {medium}. Their reuse authorization is unverified, so "
            "they are not imported and chapter lists are unavailable."
        )

    return {
        "board": catalog["board"],
        "academic_year": catalog["academic_year"],
        "class_level": class_level,
        "medium": medium,
        "verified": has_any_verified_chapters,
        "license_status": catalog["license_status"],
        "subjects": [
            {
                "name": subject,
                "textbooks": [
                    book for book in textbooks if book["subject"] == subject
                ],
            }
            for subject in subjects
        ],
        "textbooks": textbooks,
        "message": message,
    }


def get_curriculum_coverage_report():
    catalog = _load_catalog()
    textbooks = catalog.get("textbooks", [])
    report = {
        "board": catalog.get("board", "Karnataka State Board"),
        "academic_year": catalog.get("academic_year", "2026-27"),
        "listing_url": catalog.get("listing_url", "https://textbooks.karnataka.gov.in/"),
        "total_official_textbooks": len(textbooks),
        "listing_verified_count": sum(
            book.get("listing_status") == "official_listing_verified" for book in textbooks
        ),
        "chapter_contents_verified_count": sum(
            book.get("chapter_contents_status") == "verified"
            or any(isinstance(c, dict) and c.get("verified") is True for c in book.get("chapters", []))
            for book in textbooks
        ),
        "full_pdf_imported_count": sum(
            book.get("import_status") == "imported" for book in textbooks
        ),
        "authorization_verified_count": sum(
            book.get("authorization_status") == "authorized" for book in textbooks
        ),
        "classes": {},
    }

    for book in textbooks:
        cl = book.get("class_level")
        med = book.get("medium")
        key = f"Class {cl} ({med})"
        if key not in report["classes"]:
            report["classes"][key] = {
                "class_level": cl,
                "medium": med,
                "textbooks_count": 0,
                "verified_chapters_count": 0,
                "verified_topics_count": 0,
                "subjects": set(),
                "textbooks": [],
            }
        class_entry = report["classes"][key]
        class_entry["textbooks_count"] += 1
        class_entry["subjects"].add(book.get("subject"))

        verified_chapters = [
            c for c in book.get("chapters", [])
            if isinstance(c, dict) and c.get("verified") is True
        ]
        topic_count = sum(
            len([t for t in c.get("topics", []) if isinstance(t, dict) and t.get("verified") is True])
            for c in verified_chapters
        )
        class_entry["verified_chapters_count"] += len(verified_chapters)
        class_entry["verified_topics_count"] += topic_count
        class_entry["textbooks"].append({
            "title": book.get("title"),
            "subject": book.get("subject"),
            "part": book.get("part"),
            "listing_status": book.get("listing_status", "official_listing_verified"),
            "chapter_contents_status": "verified" if verified_chapters else "pending_verification",
            "import_status": book.get("import_status", "pending_authorization"),
            "authorization_status": book.get("authorization_status", "not_verified"),
            "verified_chapters": len(verified_chapters),
            "verified_topics": topic_count,
        })

    for entry in report["classes"].values():
        entry["subjects"] = sorted(list(entry["subjects"]))

    return report
