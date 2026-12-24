"""Run: uv run --no-project python -m unittest -v   (from this folder)"""

import unittest
from contextlib import redirect_stdout
from io import StringIO

import file_search as final
import main as final_main
import step4_main
import step4_simple as simple
import step5_list
import step5_name
import step5_flag
import step6_filter
from exercise_solution import AtLeastFilter
from file_search import (
    MB, AndFilter, ExtensionFilter, File, Filter, FilterBuilder, Folder,
    LargerThanFilter, NameContainsFilter, NotFilter, OrFilter,
)
from sample import home

ALL = ["report.pdf", "notes.txt", "invoice.pdf", "contract.docx", "plan-draft.docx", "trip.mp4", "Scan.PDF"]


def names(files):
    return [f.name for f in files]


class SharedRules:
    """The same behaviour, in the same order, before and after the redesign."""

    def test_no_match_and_empty_folder(self):
        self.assertEqual(self.find("zip", None), [])
        self.assertEqual(self.find("pdf", None, self.m.Folder("empty", [])), [])

    def test_sub_folders_and_capital_letters(self):
        self.assertEqual(self.find("pdf", None), ["report.pdf", "invoice.pdf", "Scan.PDF"])

    def test_capital_letters_in_the_rule(self):
        self.assertEqual(self.find("PDF", None), ["report.pdf", "invoice.pdf", "Scan.PDF"])

    def test_both_rules(self):
        self.assertEqual(self.find("pdf", 10 * MB), ["report.pdf", "Scan.PDF"])

    def test_bigger_than_is_strict(self):
        folder = self.m.Folder("f", [self.m.File("same", 10 * MB), self.m.File("over", 10 * MB + 1)])
        self.assertEqual(self.find(None, 10 * MB, folder), ["over"])

    def test_extension_needs_the_dot(self):
        folder = self.m.Folder("f", [self.m.File("mypdf", 1), self.m.File("pdf.txt", 1)])
        self.assertEqual(self.find("pdf", None, folder), [])


class TestSimple(SharedRules, unittest.TestCase):
    m = simple

    def find(self, extension, larger_than, folder=None):
        return names(simple.search(folder or home(simple), extension, larger_than))


class TestNameStep(TestSimple):
    def find(self, extension, larger_than, folder=None):
        return names(step5_name.search(folder or home(simple), extension, larger_than))

    def test_name(self):
        for spelling in ("draft", "Draft"):
            self.assertEqual(names(step5_name.search(home(simple), name_contains=spelling)), ["plan-draft.docx"])


class TestListStep(TestSimple):
    def find(self, extension, larger_than, folder=None):
        extensions = None if extension is None else [extension]
        return names(step5_list.search(folder or home(simple), extensions, larger_than))

    def test_a_list_solves_the_strict_meaning(self):
        self.assertEqual(len(step5_list.search(home(simple), ["pdf", "docx"], 10 * MB)), 4)


class TestFinal(SharedRules, unittest.TestCase):
    m = final

    def find(self, extension, larger_than, folder=None):
        rules = []
        if extension is not None:
            rules.append(ExtensionFilter(extension))
        if larger_than is not None:
            rules.append(LargerThanFilter(larger_than))
        return names(final.search(folder or home(final), AndFilter(*rules)))

    def test_extension_spellings(self):
        for spelling in ("pdf", ".pdf", "PDF"):
            self.assertEqual(self.find(spelling, None), ["report.pdf", "invoice.pdf", "Scan.PDF"])

    def test_interface_cannot_be_created(self):
        with self.assertRaises(TypeError):
            Filter()


class TestFilterStep(TestFinal):
    """Step 6's search: filters, but still calling itself. Same answers as the final version."""

    def find(self, extension, larger_than, folder=None):
        rules = []
        if extension is not None:
            rules.append(ExtensionFilter(extension))
        if larger_than is not None:
            rules.append(LargerThanFilter(larger_than))
        return names(step6_filter.search(folder or home(final), AndFilter(*rules)))

    def test_its_trees_match_the_final_search(self):
        for tree in (step6_filter.everything_over_10, step6_filter.any_pdf_or_big_word,
                     step6_filter.big_documents_by_hand):
            self.assertEqual(names(step6_filter.search(home(final), tree)), names(final.search(home(final), tree)))
        self.assertEqual(len(step6_filter.search(home(final), step6_filter.everything_over_10)), 4)
        self.assertEqual(len(step6_filter.search(home(final), step6_filter.any_pdf_or_big_word)), 5)
        self.assertEqual(names(step6_filter.search(home(final), step6_filter.big_documents_by_hand)),
                         ["report.pdf", "contract.docx", "Scan.PDF"])


class TestCombining(unittest.TestCase):
    pdf, word, big = ExtensionFilter("pdf"), ExtensionFilter("docx"), LargerThanFilter(10 * MB)

    def find(self, file_filter):
        return names(final.search(home(final), file_filter))

    def test_one_sentence_two_answers(self):
        """'PDFs or Word files over 10 MB' means 4 files or 5, depending on the grouping."""
        grouped = self.find(AndFilter(OrFilter(self.pdf, self.word), self.big))
        loose = self.find(OrFilter(self.pdf, AndFilter(self.word, self.big)))
        self.assertEqual(grouped, ["report.pdf", "contract.docx", "plan-draft.docx", "Scan.PDF"])
        self.assertEqual(loose, ["report.pdf", "invoice.pdf", "contract.docx", "plan-draft.docx", "Scan.PDF"])

    def test_one_switch_gives_4_or_6_never_5(self):
        counts = [len(step5_flag.search(home(simple), ["pdf", "docx"], 10 * MB, match_any=a)) for a in (False, True)]
        self.assertEqual(counts, [4, 6])

    def test_builder_equals_the_hand_built_filter(self):
        by_hand = AndFilter(OrFilter(self.pdf, self.word), self.big, NotFilter(NameContainsFilter("draft")))
        built = FilterBuilder().extension("pdf", "docx").larger_than(10 * MB).name_without("draft").build()
        self.assertEqual(self.find(by_hand), ["report.pdf", "contract.docx", "Scan.PDF"])
        self.assertEqual(self.find(built), self.find(by_hand))

    def test_builder_reuse_does_not_change_a_built_filter(self):
        builder = FilterBuilder().extension("pdf")
        first = builder.build()
        builder.larger_than(10 * MB)
        self.assertEqual(len(self.find(first)), 3)

    def test_a_new_filter_needs_no_edits(self):
        class StartsWithFilter(Filter):
            def __init__(self, text):
                self._text = text.lower()

            def matches(self, file):
                return file.name.lower().startswith(self._text)

        self.assertEqual(self.find(StartsWithFilter("Invoice")), ["invoice.pdf"])

    def test_and_stops_at_the_first_no(self):
        class Slow(Filter):
            calls = 0

            def matches(self, file):
                Slow.calls += 1
                return True

        self.find(AndFilter(self.pdf, Slow()))
        self.assertEqual(Slow.calls, 3)  # only the 3 PDFs, not all 7 files


class TestTestAndHandOver(unittest.TestCase):
    def test_empty_and_matches_every_file(self):
        self.assertEqual(names(final.search(home(final), step6_filter.AndFilter())), ALL)

    def test_empty_groups_are_refused(self):
        for make in (AndFilter, OrFilter, FilterBuilder().build, FilterBuilder().extension):
            with self.assertRaises(ValueError):
                make()

    def test_very_deep_folders(self):
        def deep(m):
            folder = m.Folder("bottom", [m.File("deep.pdf", 1)])
            for _ in range(5000):
                folder = m.Folder("f", [folder])
            return folder

        with self.assertRaises(RecursionError):
            simple.search(deep(simple), "pdf")
        self.assertEqual(names(final.search(deep(final), ExtensionFilter("pdf"))), ["deep.pdf"])

    def test_exercise(self):
        rules = (ExtensionFilter("exe"), LargerThanFilter(100 * MB), NameContainsFilter("free"))
        suspicious = AtLeastFilter(2, *rules)
        cases = {("setup.exe", 1): False, ("free-game.exe", 1): True, ("free-movie.mp4", 200): True,
                 ("free-game2.exe", 200): True, ("trip.mp4", 300): False}
        for (name, size), expected in cases.items():
            self.assertEqual(suspicious.matches(File(name, size * MB)), expected, name)
        a, b, c = rules
        pairs = OrFilter(AndFilter(a, b), AndFilter(a, c), AndFilter(b, c))
        folder = Folder("f", [File(n, s * MB) for n, s in cases])
        self.assertEqual(final.search(folder, pairs), final.search(folder, suspicious))
        both = AndFilter(suspicious, NotFilter(ExtensionFilter("mp4")))  # it combines like any other filter
        self.assertEqual(names(final.search(folder, both)), ["free-game.exe", "free-game2.exe"])


class TestPrograms(unittest.TestCase):
    def output(self, program):
        with redirect_stdout(StringIO()) as out:
            program.main()
        return out.getvalue().strip()

    def test_programs(self):
        self.assertEqual(self.output(step4_main), "['report.pdf', 'Scan.PDF']")
        self.assertEqual(self.output(final_main), "['report.pdf', 'contract.docx', 'Scan.PDF']")


if __name__ == "__main__":
    unittest.main()
