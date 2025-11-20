import unittest
from box_stacking import max_stack_height


class TestBoxStacking(unittest.TestCase):

    def test_empty_input(self):
        # No boxes => height 0
        self.assertEqual(max_stack_height([]), 0.0)

    def test_single_box_unlimited_copies(self):
        """
        Single type: (h=3, w=2, d=1)
        Orientations:
          - base 2x1, h=3
          - base 3x1, h=2
          - base 3x2, h=1
        We can stack:
          bottom: base 3x2, h=1
          top:    base 2x1, h=3   (since 3>2 and 2>1)
        Total height = 1 + 3 = 4
        """
        boxes = [(3.0, 2.0, 1.0)]
        self.assertAlmostEqual(max_stack_height(boxes), 4.0)

    def test_two_boxes_can_stack(self):
        
        # Two box types where stacking gives higher height than any single box
        
        boxes = [
            (3.0, 4.0, 2.0),
            (2.0, 3.0, 1.0)
        ]
        result = max_stack_height(boxes)
        self.assertTrue(result > 3.0)  # higher than tallest single height

    def test_equal_bases_cannot_directly_stack(self):
        # If boxes have identical base dims in a given orientation, you can't stack them in that orientation 

        boxes = [
            (1.0, 2.0, 3.0),
            (1.0, 2.0, 3.0)
        ]
        result = max_stack_height(boxes)
        # At least one box's height should be achievable
        self.assertTrue(result >= 3.0)

    def test_mixed_sizes_classic_example(self):
        
        # Example with multiple box types
        # We only assert the stack is taller than any single box
        
        boxes = [
            (4, 6, 7),
            (1, 2, 3),
            (4, 5, 6),
            (10, 12, 32)
        ]
        result = max_stack_height(boxes)
        max_single = max(h for (h, _, _) in boxes)
        self.assertTrue(result > max_single)


if __name__ == '__main__':
    unittest.main()