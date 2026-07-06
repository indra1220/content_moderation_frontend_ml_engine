from PIL import Image, ImageEnhance, ImageStat


def is_dark(image: Image.Image, threshold: float = 40.0) -> bool:
    stat = ImageStat.Stat(image.convert("L"))
    return stat.mean[0] < threshold


def preprocess_image(image: Image.Image) -> Image.Image:
    if image.mode != "RGB":
        image = image.convert("RGB")
    if is_dark(image):
        image = ImageEnhance.Brightness(image).enhance(1.8)
    return image
