from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from knowledge_checks import render_knowledge_checks, headings, PRIORITY_VENDORS, OPT_IN_EXAMS
from prepare_site import prepare_guide_markdown


class KnowledgeCheckTests(unittest.TestCase):
    def test_exact_separate_lists_and_legacy_headings(self):
        source = """## Knowledge checks

Read first.

### Domain A

1. Question one?
2. Question two?

### Domain B

3. Question three?

## Answer guide

1. First explanation.
2. Second explanation.

---

3. Third explanation.

### Additional reasoning checks

4. **Fourth question?** Fourth explanation.

## Key terms and phrases

Do not change this.
"""
        # Additional reasoning checks are subordinate to the original answer key.
        result = render_knowledge_checks(source, "EX")
        self.assertEqual(result.count('??? question "Show answer for question '), 4)
        for n, prompt, answer in [
            (1, "Question one?", "First explanation."),
            (2, "Question two?", "Second explanation."),
            (3, "Question three?", "Third explanation."),
            (4, "**Fourth question?**", "Fourth explanation."),
        ]:
            self.assertIn(f'**{n}.** {prompt}\n\n??? question "Show answer for question {n}"\n    {answer}',result)
        self.assertIn("## Answer guide\n",result)
        self.assertIn("### Domain B\n",result)
        self.assertIn("### Additional reasoning checks\n",result)
        self.assertTrue(result.endswith("## Key terms and phrases\n\nDo not change this.\n"))
        self.assertEqual(result.count("First explanation."),1)

    def test_mismatched_keys_stay_unchanged(self):
        source = """## Knowledge checks

1. First?
2. Second?

### Answers

1. First answer.
3. Wrong number.

## Readiness checklist

Keep.
"""
        self.assertEqual(render_knowledge_checks(source, "EX"), source)
        duplicate = source.replace("3. Wrong", "1. Wrong")
        self.assertEqual(render_knowledge_checks(duplicate,"EX"),duplicate)
        missing = source.replace("3. Wrong number.\n","")
        self.assertEqual(render_knowledge_checks(missing,"EX"),missing)

    def test_explicit_inline_and_indented_answers(self):
        source = """## Original knowledge checks

1. First question? **Answer:** Answer and links [x](#x).
2. **Second question?** Second explanation.
3. Third question? **Third answer** with detail.
4. Fourth question?

   **Answer:** Fourth explanation.

### Readiness checklist

1. A list unrelated to questions.
"""
        result=render_knowledge_checks(source,"EX")
        self.assertEqual(result.count('??? question "Show answer for question '),4)
        self.assertIn("    **Answer:** Answer and links [x](#x).",result)
        self.assertIn("    Second explanation.",result)
        self.assertIn("    **Third answer** with detail.",result)
        self.assertIn("    **Answer:** Fourth explanation.",result)
        self.assertIn("1. A list unrelated to questions.",result)

    def test_unlabeled_or_multiline_ambiguous_stays_unchanged(self):
        for body in ["1. What is it?\n2. Another question?\n",
                     "1. **What is it?** Some explanation.\n   More text.\n",
                     "1. **Question?** Some answer.\n3. **Wrong number?** Some answer.\n",
                     "```md\n1. **Question?** Some answer.\n```\n"]:
            text="## Knowledge checks\n\n"+body
            self.assertEqual(render_knowledge_checks(text,"EX"),text)

    def test_three_column_table_does_not_touch_followup_table(self):
        source="""## Knowledge checks

Intro.
| # | Question | Answer and reasoning |
|---:|---|---|
| 1 | Question? | Some answer. |
| 2 | Another? | Another answer. |

| Contrast | Remember |
|---|---|
| A vs B | Keep these definitions |
"""
        result=render_knowledge_checks(source,"EX")
        self.assertIn('**1.** Question?\n\n??? question "Show answer for question 1"\n    Some answer.',result)
        self.assertIn('**2.** Another?\n\n??? question "Show answer for question 2"\n    Another answer.',result)
        self.assertTrue(result.endswith("| Contrast | Remember |\n|---|---|\n| A vs B | Keep these definitions |\n"))

    def test_numbered_table_answer_key(self):
        source="""## Knowledge checks

1. First?
2. Second?

### Answer checkpoints

| Check | A defensible answer must include |
|---|---|
| 1 | First answer. |
| 2 | Second answer. |

### Distinctions to explain without notes

Keep me.
"""
        result=render_knowledge_checks(source,"EX")
        self.assertIn('**2.** Second?\n\n??? question "Show answer for question 2"\n    Second answer.',result)
        self.assertIn("### Answer checkpoints\n",result)
        self.assertIn("### Distinctions to explain without notes\n\nKeep me.",result)

    def test_compact_known_google_lists_and_ambiguous_number(self):
        source="""## Original readiness checks

1. First? 2. Second?
3. Third?

## Answer key

1. Answer A. 2. Answer B.
3. Answer C.
"""
        result=render_knowledge_checks(source,"GOOGLE-PROFESSIONAL-CLOUD-ARCHITECT")
        self.assertEqual(result.count('??? question "Show answer for question '),3)
        self.assertIn('**2.** Second?\n\n??? question "Show answer for question 2"\n    Answer B.',result)
        self.assertEqual(render_knowledge_checks(source,"ANOTHER"),source)
        broken=source.replace("2. Answer B.", "7. Answer B.")
        self.assertEqual(render_knowledge_checks(broken,"GOOGLE-PROFESSIONAL-CLOUD-ARCHITECT"),broken)

    def test_scenario_headings_and_answer(self):
        source="""## Part 9: Scenario practice

### Scenario 1

A workflow completed.

**Answer:** Inspect evidence.

### Scenario 2

A deployment failed.

**Answer:** Reconcile state.

---

## Part 10: Next
"""
        result=render_knowledge_checks(source,"GH-300")
        self.assertEqual(result.count('??? question "Show answer for question '),2)
        self.assertIn("### Scenario 1\n",result)
        self.assertIn('A workflow completed.\n\n??? question "Show answer for question 1"\n    **Answer:** Inspect evidence.',result)
        self.assertTrue(result.endswith("---\n\n## Part 10: Next\n"))

    def test_initial_guide_formats_have_expected_pairs_and_preserve_headings(self):
        exams={e['code']:e for e in json.loads((ROOT/"config/exams.json").read_text())['exams']}
        # Representative formats plus the previously unanswered guides. Counts
        # are regression examples, not a requirement to invent content for new guides.
        expected={"AZ-400":48,"AZ-104":48,"DP-900":30,"MB-230":48,
                  "GH-100":6,"GH-200":8,"GH-300":16,"GH-500":8,"GH-600":12,"GH-700":8,"GH-900":12,
                  "AB-330":8,"AB-620":48,"AI-901":36,"PL-900":37,"SC-500":48,
                  "GOOGLE-ASSOCIATE-CLOUD-ENGINEER":50,
                  "GOOGLE-PROFESSIONAL-CLOUD-ARCHITECT":48,"AIB-C01":40,"SAP-C03":21}
        for code,n in expected.items():
            with self.subTest(code=code):
                exam=exams[code]
                self.assertIn(exam["vendor_id"],PRIORITY_VENDORS)
                source=(ROOT/exam["guide_path"]).read_text()
                result=render_knowledge_checks(source,code)
                self.assertEqual(result.count('??? question "Show answer for question '),n)
                self.assertEqual([(b.level,b.title) for b in headings(source.splitlines(keepends=True))],
                                 [(b.level,b.title) for b in headings(result.splitlines(keepends=True))])
                self.assertEqual(result.split("## Key terms and phrases",1)[1],
                                 source.split("## Key terms and phrases",1)[1])

    def test_site_does_not_apply_to_other_vendors_without_opt_in(self):
        exams=json.loads((ROOT/"config/exams.json").read_text())['exams']
        for exam in exams:
            if exam["vendor_id"] in PRIORITY_VENDORS or exam["code"] in OPT_IN_EXAMS:
                continue
            source=(ROOT/exam["guide_path"]).read_text()
            if render_knowledge_checks(source,exam["code"])!=source:
                rendered=prepare_guide_markdown(source,exam)
                self.assertEqual(rendered.count('??? question "Show answer for question '),
                                 source.count('??? question "Show answer for question '))
                return
        self.fail("No outside-vendor fixture found")

    def test_opted_in_other_vendors_render_pairs(self):
        exams = json.loads((ROOT / "config/exams.json").read_text())["exams"]
        for exam in exams:
            if exam["code"] in OPT_IN_EXAMS and exam["vendor_id"] not in PRIORITY_VENDORS:
                source = (ROOT / exam["guide_path"]).read_text()
                result = render_knowledge_checks(source, exam["code"])
                self.assertNotEqual(source, result, exam["code"])
                self.assertEqual(prepare_guide_markdown(source, exam).count('??? question "Show answer for question '),
                                 result.count('??? question "Show answer for question '), exam["code"])

