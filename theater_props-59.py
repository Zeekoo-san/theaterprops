# === Stage 59: Тесты основных операций ===
# Project: TheaterProps
import unittest


class TestTheaterItem(unittest.TestCase):
    def setUp(self):
        from theater_props.item import TheaterItem
        self.item = TheaterItem("sword", "weapon", "prop_room", "new")

    def test_creation_defaults(self):
        self.assertEqual(self.item.name, "sword")
        self.assertEqual(self.item.category, "weapon")
        self.assertEqual(self.item.storage, "prop_room")
        self.assertEqual(self.item.condition, "new")

    def test_creation_with_condition(self):
        item = TheaterItem("cape", "costume", "wardrobe", "worn")
        self.assertEqual(item.condition, "worn")

    def test_set_condition(self):
        self.item.set_condition("damaged")
        self.assertEqual(self.item.condition, "damaged")

    def test_set_name(self):
        self.item.set_name("magic staff")
        self.assertEqual(self.item.name, "magic staff")

    def test_set_category(self):
        self.item.set_category("props")
        self.assertEqual(self.item.category, "props")

    def test_set_storage(self):
        self.item.set_storage("stage_left")
        self.assertEqual(self.item.storage, "stage_left")

    def test_is_available(self):
        self.assertTrue(self.item.is_available())
        self.item.set_condition("in_use")
        self.assertFalse(self.item.is_available())

    def test_invalid_condition_raises(self):
        with self.assertRaises(ValueError):
            self.item.set_condition("unknown_state")

    def test_invalid_category_raises(self):
        with self.assertRaises(ValueError):
            self.item.set_category("not_a_category")

    def test_invalid_storage_raises(self):
        with self.assertRaises(ValueError):
            self.item.set_storage("nowhere")


if __name__ == "__main__":
    unittest.main()
