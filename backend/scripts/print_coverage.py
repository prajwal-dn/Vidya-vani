from backend.app.curriculum import get_curriculum_coverage_report

rep = get_curriculum_coverage_report()
print(f"Overall Summary:")
print(f"- Board: {rep['board']}")
print(f"- Academic Year: {rep['academic_year']}")
print(f"- Official KTBS Textbooks: {rep['total_official_textbooks']}")
print(f"- Listing Verified: {rep['listing_verified_count']}")
print(f"- Chapter Contents Verified: {rep['chapter_contents_verified_count']}")
print(f"- Full PDF Ingestion: {rep['full_pdf_imported_count']} (Pending authorization)")
print(f"- Authorization Status: {rep['authorization_verified_count']} (Not verified)")
print()
print("| Class & Medium | Subjects | Textbooks | Verified Chapters | Verified Topics | Listing Status | Content Status | Ingestion Status |")
print("|---|---|---|---|---|---|---|---|")
for k, v in rep['classes'].items():
    subs = ", ".join(v['subjects'])
    print(f"| {k} | {subs} | {v['textbooks_count']} | {v['verified_chapters_count']} | {v['verified_topics_count']} | Official Verified | Contents Verified | Pending Authorization |")

