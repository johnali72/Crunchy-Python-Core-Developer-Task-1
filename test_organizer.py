import tempfile
import unittest
from pathlib import Path

from src.organizer import (
    available_destination,
    category_for,
    organize,
    plan_moves,
)


class OrganizerTests(unittest.TestCase):
    def test_category_for_known_extension(self):
        self.assertEqual(category_for(Path("picture.PNG")), "Images")

    def test_category_for_unknown_extension(self):
        self.assertEqual(category_for(Path("data.xyz")), "Others")

    def test_available_destination_avoids_overwrite(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            original = folder / "report.pdf"
            original.write_text("existing", encoding="utf-8")
            self.assertEqual(
                available_destination(original),
                folder / "report_1.pdf",
            )

    def test_plan_moves_lists_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            (folder / "photo.jpg").write_text("image", encoding="utf-8")
            moves = plan_moves(folder)
            self.assertEqual(len(moves), 1)
            self.assertEqual(moves[0][1].parent.name, "Images")

    def test_dry_run_does_not_move_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            original = folder / "notes.txt"
            original.write_text("hello", encoding="utf-8")
            moved, failed = organize(folder, dry_run=True)
            self.assertEqual((moved, failed), (1, 0))
            self.assertTrue(original.exists())
            self.assertFalse((folder / "Documents" / "notes.txt").exists())

    def test_apply_moves_file(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            original = folder / "notes.txt"
            original.write_text("hello", encoding="utf-8")
            moved, failed = organize(folder, dry_run=False)
            self.assertEqual((moved, failed), (1, 0))
            self.assertTrue((folder / "Documents" / "notes.txt").exists())

    def test_empty_folder(self):
        with tempfile.TemporaryDirectory() as temporary:
            self.assertEqual(organize(Path(temporary), dry_run=False), (0, 0))

    def test_missing_folder_raises_error(self):
        with tempfile.TemporaryDirectory() as temporary:
            missing = Path(temporary) / "missing"
            with self.assertRaises(FileNotFoundError):
                organize(missing)


if __name__ == "__main__":
    unittest.main()
