
import unittest
from PIL import Image, ImageDraw

from reliability.image_quality import check_image_quality


class TestImageQuality(unittest.TestCase):

    # Test 1: Good-quality image
    def test_clear_image(self):
        image = Image.new("RGB", (300, 300), "gray")
        draw = ImageDraw.Draw(image)
        draw.rectangle((80, 80, 220, 220), fill="green")

        result = check_image_quality(image)

        self.assertTrue(result["is_usable"])

    # Test 2: Very small image
    def test_small_image(self):
        image = Image.new("RGB", (50, 50), "gray")

        result = check_image_quality(image)

        self.assertFalse(result["is_usable"])

    # Test 3: Very dark image
    def test_dark_image(self):
        image = Image.new("RGB", (300, 300), "black")

        result = check_image_quality(image)

        self.assertIn("Image is too dark", result["issues"])

    # Test 4: Blurry or unclear image
    def test_blurry_image(self):
        image = Image.new("RGB", (300, 300), "white")
        draw = ImageDraw.Draw(image)

        # Draw sharp patterns
        for x in range(0, 300, 20):
            draw.line((x, 0, x, 300), fill="black", width=3)

        # Apply blur
        from PIL import ImageFilter
        image = image.filter(ImageFilter.GaussianBlur(radius=10))

        result = check_image_quality(image)

        self.assertIn("Image may be blurry", result["issues"])

    # Test 5: No image provided
    def test_missing_image(self):
        result = check_image_quality(None)

        self.assertFalse(result["is_usable"])


if __name__ == "__main__":
    unittest.main()
