"""Fill the lecturer's template with the project's answers.

Reads the template, keeps its cover, student table, question list and
instructions untouched, then writes an "Answers" section that answers each of
the sixteen questions in the order they are asked, with the figures we already
have in docs/screenshots.

    ./venv312/bin/python tools/build_template_report.py
"""
import os
import shutil

import docx
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK

TEMPLATE = "/Users/baichun/Downloads/Final Project Document.docx"
OUT = "docs/Final_Project_Armoire.docx"

MEMBERS = [
    ("Wong Kei Wai Hadassah", "1308584"),
    ("Wang Yaqi (Kirschy)", "1307974"),
    ("Wu Changrui (Ray)", "1338603"),
    ("Zhu Kebaichun (Bacy)", "1307892"),
]

Q = "docs/screenshots/queries"
A = "docs/member_a/screenshots"
S = "docs/screenshots"


def main():
    shutil.copyfile(TEMPLATE, OUT)
    doc = docx.Document(OUT)

    # --- the student table: one row per member -----------------------------
    table = doc.tables[0]
    table.cell(0, 1).text = MEMBERS[0][0]
    table.cell(1, 1).text = MEMBERS[0][1]
    for index, (name, sid) in enumerate(MEMBERS[1:], start=2):
        row = table.add_row()
        row.cells[0].text = f"Member {chr(64 + index)}:"
        row.cells[1].text = f"{name}  {sid}"

    # the template leaves empty paragraphs after its last line; a page break on
    # top of one of them renders as a blank page
    while doc.paragraphs and not doc.paragraphs[-1].text.strip():
        tail = doc.paragraphs[-1]._p
        tail.getparent().remove(tail)



    def h(text, break_before=False):
        p = doc.add_paragraph()
        if break_before:
            p.paragraph_format.page_break_before = True
        r = p.add_run(text)
        r.bold = True
        r.font.size = Pt(12)
        r.font.color.rgb = RGBColor(0x1B, 0x3F, 0xA0)
        p.paragraph_format.space_before = Pt(14)
        return p

    def body(text, size=10):
        p = doc.add_paragraph()
        p.add_run(text).font.size = Pt(size)
        p.paragraph_format.space_after = Pt(5)
        return p

    def shot(path, width=15.5, caption=None):
        if not os.path.exists(path):
            return
        doc.add_picture(path, width=Cm(width))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        if caption:
            c = doc.add_paragraph()
            c.alignment = WD_ALIGN_PARAGRAPH.CENTER
            c.add_run(caption).font.size = Pt(8.5)

    def table(header, rows):
        t = doc.add_table(rows=1, cols=len(header))
        t.style = "Table Grid"
        for i, cell in enumerate(t.rows[0].cells):
            cell.text = header[i]
            for p in cell.paragraphs:
                for r in p.runs:
                    r.bold = True
                    r.font.size = Pt(9)
        for row in rows:
            cells = t.add_row().cells
            for i, value in enumerate(row):
                cells[i].text = str(value)
                for p in cells[i].paragraphs:
                    for r in p.runs:
                        r.font.size = Pt(9)

    # ---- Q1 .. Q16, in the order the template asks them -------------------
    h("1. A schema with at least four tables", break_before=True)
    body("ARMOIRE has six tables: user, category, clothing_item, outfit, "
         "outfit_item and wear_history. The reverse-engineered EER diagram is below.")
    shot(f"{A}/13_EER_Reverse_Engineered.png", 15.5,
         "Figure 1 — the six tables and their relationships.")

    h("2. NOT NULL, UNIQUE and CHECK constraints on every table")
    body("Every table declares NOT NULL on its required columns, UNIQUE on the "
         "natural keys (username, e-mail, category name, outfit name per user), "
         "and CHECK wherever a value has a legal range: price >= 0, wear_count "
         ">= 0, and a wear date no later than today.")
    shot(f"{A}/09_Constraints_List_Part_1.png", 15.0, "Figure 2 — constraints, part 1.")
    shot(f"{A}/10_Constraints_List_Part_2.png", 15.0, "Figure 3 — constraints, part 2.")

    h("3. At least three records in every table")
    body("The lookup data ships in sql/seed.sql and the working wardrobe in "
         "sql/seed_demo_wardrobe.sql: 18 categories, 12 garments, 5 outfits, "
         "37 outfit pieces and 13 wear records.")
    shot(f"{A}/01_Table_Row_Counts.png", 13.0, "Figure 4 — row counts per table.")

    h("4. Retrieval with IN, BETWEEN and LIKE")
    for q, note in (("Q01", "IN — items in a set of categories"),
                    ("Q02", "BETWEEN — items within a price range"),
                    ("Q03", "LIKE — names and tags containing a keyword")):
        body(f"{q} {note}.", size=10)
        shot(f"{Q}/{q}.png", 15.5, f"{q} — result.")

    h("5. Three queries using the set operators (UNION, INTERSECT, EXCEPT)")
    for q, note in (("Q04", "UNION — outerwear together with the most-worn pieces"),
                    ("Q05", "INTERSECT — pieces that are both outerwear and above average"),
                    ("Q06", "EXCEPT — pieces that appear in no outfit")):
        body(f"{q} {note}. MySQL has no MINUS; EXCEPT is the same operation.")
        shot(f"{Q}/{q}.png", 15.5, f"{q} — result.")

    h("6. Three join queries, of which two are outer joins")
    body("Q07 is an inner join. Q08 is a LEFT OUTER JOIN and Q09 a RIGHT OUTER "
         "JOIN; the empty cells in their results are the rows an inner join would "
         "have dropped, which is exactly what the question asks for. Q09b is an "
         "extra: FULL OUTER is not supported by MySQL, so it is emulated with "
         "LEFT UNION RIGHT.")
    for q, note in (("Q07", "INNER JOIN — every item with its category"),
                    ("Q08", "LEFT OUTER JOIN — every item, including those no outfit uses"),
                    ("Q09", "RIGHT OUTER JOIN — every outfit, including those never worn"),
                    ("Q09b", "FULL OUTER emulated — the many-to-many link, both ways")):
        body(f"{q} {note}.", size=10)
        shot(f"{Q}/{q}.png", 15.5, f"{q} — result.")

    h("7. Three nested queries")
    for q, note in (("Q10", "items worn more often than this user's average"),
                    ("Q11", "items that never appear in any outfit (NOT IN)"),
                    ("Q12", "the category holding the most items")):
        body(f"{q} — {note}.")
        shot(f"{Q}/{q}.png", 15.5, f"{q} — result.")

    h("8. Two queries using GROUP BY and HAVING")
    for q, note in (("Q13", "items and average price per category, keeping categories above a threshold"),
                    ("Q14", "which outfits are actually worn, and how often (HAVING count > 1)")):
        body(f"{q} — {note}.")
        shot(f"{Q}/{q}.png", 15.5, f"{q} — result.")

    h("9. At least two views, each combining two or three tables")
    body("v_item_wear_stats joins clothing_item to category and to the wear "
         "history; v_outfit_details joins outfit, outfit_item and clothing_item. "
         "Both are used by the reports and by the cursor.")
    shot(f"{A}/02_Views_Registered.png", 14.0, "Figure 5 — the two views registered.")
    shot(f"{A}/05_View_Item_Wear_Statistics.png", 15.0, "Figure 6 — v_item_wear_stats output.")
    shot(f"{A}/06_View_Outfit_Details.png", 15.0, "Figure 7 — v_outfit_details output.")

    h("10. One cursor and one trigger")
    body("sp_stale_items walks the wardrobe with a cursor and lists the pieces "
         "untouched for ninety days. Seven triggers keep the data honest: three "
         "on outfit_item enforce that an outfit and its pieces share one owner, "
         "and four on wear_history validate the date and maintain wear_count on "
         "insert, update and delete.")
    shot(f"{A}/04_Procedure_Registered.png", 14.0, "Figure 8 — the cursor procedure.")
    shot(f"{A}/07_Cursor_Stale_Items.png", 15.0, "Figure 9 — the cursor output.")
    shot(f"{A}/03_Triggers_Registered.png", 14.0, "Figure 10 — the triggers.")
    shot(f"{A}/08_Trigger_Insert_Rollback_2_3_2.png", 15.0,
         "Figure 11 — the trigger raising an error on an invalid insert.")

    h("11. An application for the schema (Flask and MySQL)")
    body("The application is written in Python with Flask and MySQL. The SQL is "
         "hand-written rather than generated by an ORM, because the joins, the "
         "triggers and the cursor are what this project is demonstrating.")

    h("12. The main form page")
    body("A visitor lands on the main form page: the proposition on the left, the "
         "sign-in panel on the right. The same page becomes the dashboard once a "
         "session exists.")
    shot(f"{S}/app_01_landing_signin.png", 15.5, "Figure 12 — the main form page for a visitor.")

    h("13. A continuous form and a single form for every table")
    for name, cap in (("app_03_closet_list", "CLOTHING_ITEM, continuous form"),
                      ("app_04_item_form", "CLOTHING_ITEM, single record form"),
                      ("app_05_outfit_form", "OUTFIT, single record form"),
                      ("app_06_wear_form", "WEAR_HISTORY, single record form"),
                      ("app_07_outfit_list", "OUTFIT, continuous form"),
                      ("app_08_wear_list", "WEAR_HISTORY, continuous form")):
        shot(f"{S}/{name}.png", 15.0, cap)

    h("14. A report for two tables")
    body("Two reports are provided and both print: wear frequency for "
         "CLOTHING_ITEM, and the outfit report with its pieces.")
    shot(f"{S}/app_13_report_wear.png", 15.5, "Figure — report 1: wear frequency.")
    shot(f"{S}/app_14_report_outfits.png", 15.5, "Figure — report 2: outfits and their pieces.")

    h("15. Opening the database shows the main form first")
    body("The application's first screen is the main form page; the dashboard is "
         "only rendered once a session exists, so opening the site never shows "
         "another user's data.")

    h("16. Summary (under 300 words)")
    body("ARMOIRE is a multi-user wardrobe that answers a small, ordinary "
         "question: what do I actually wear? The database holds six entity tables "
         "and one table written by a cursor. A trigger keeps each item's wear "
         "count correct whenever a wear is logged, two views join the wardrobe to "
         "its categories and outfits, and the reports are grouped and ranked by "
         "the same counts.")
    body("The interesting part was the security boundary. Every table except the "
         "category lookup holds private data, so the application never trusts an "
         "identifier from the browser: the owner is part of the SQL predicate, "
         "the URL carries a UUID, and a record owned by somebody else is answered "
         "with 404 rather than 403. Writing the fifteen tests forced us to think "
         "about the failures we would otherwise have missed, particularly the "
         "tampered outfit form that tries to attach another user's garment.")
    body("We also learned how much of a database exercise is decided before any "
         "SQL is written: the order the scripts run in, whether images live "
         "inside the static folder, and whether the seed data can actually "
         "demonstrate a trigger.")

    doc.save(OUT)
    print("written:", OUT)


if __name__ == "__main__":
    main()
