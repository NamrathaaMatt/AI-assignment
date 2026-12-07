from PIL import Image, ImageStat, ImageFilter

MIN_WIDTH = 100
MIN_HEIGHT = 100
MIN_BRIGHTNESS = 40
MAX_BRIGHTNESS = 220

# Adjust after testing
MIN_SHARPNESS = 20


def check_image_quality(image):
    if image is None:
        return {
            "is_usable": False,
            "issues": ["No image provided"]
        }

    issues = []

    width, height = image.size

    if width < MIN_WIDTH or height < MIN_HEIGHT:
        issues.append("Image dimensions are too small")

    gray_image = image.convert("L")

    brightness = ImageStat.Stat(gray_image).mean[0]

    if brightness < MIN_BRIGHTNESS:
        issues.append("Image is too dark")
    elif brightness > MAX_BRIGHTNESS:
        issues.append("Image is too bright")

    # Edge-based sharpness measurement
    edges = gray_image.filter(ImageFilter.FIND_EDGES)

    # Standard deviation of edge intensity
    sharpness = ImageStat.Stat(edges).stddev[0]

    if sharpness < MIN_SHARPNESS:
        issues.append("Image may be blurry")

    return {
        "is_usable": len(issues) == 0,
        "width": width,
        "height": height,
        "brightness": round(brightness, 2),
        "sharpness": round(sharpness, 2),
        "issues": issues
    }