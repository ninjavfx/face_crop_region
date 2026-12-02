class FaceCropRegion:
    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {
            "image": ("IMAGE",),
            "crop_data": ("CROP_DATA",),
            "width": ("INT", {"default": 512, "min": 32, "max": 16384, "step": 32}),
            "height": ("INT", {"default": 512, "min": 32, "max": 16384, "step": 32}),
            "x_offset": ("INT", {"default": 0, "min": -99999, "max": 99999, "step": 1}),
            "y_offset": ("INT", {"default": 0, "min": -99999, "max": 99999, "step": 1}),
        }}

    RETURN_TYPES = ("IMAGE", "CROP_DATA")
    RETURN_NAMES = ("crop", "crop_data")
    FUNCTION = "crop"
    CATEGORY = "image"

    def crop(self, image, crop_data, width, height, x_offset=0, y_offset=0):
        if len(image) != 1:
            raise ValueError("Face Crop Region requires a single image.")
        image_height, image_width = image.shape[1:3]
        width = max(32, (width + 16) // 32 * 32)
        height = max(32, (height + 16) // 32 * 32)
        width = min(width, image_width)
        height = min(height, image_height)
        try:
            _, (x1, y1, x2, y2) = crop_data
        except (TypeError, ValueError):
            raise ValueError("No face crop was detected. Select an image with a detectable face.") from None
        left = max(0, min((x1 + x2 - width) // 2 + x_offset, image_width - width))
        top = max(0, min((y1 + y2 - height) // 2 + y_offset, image_height - height))
        right, bottom = left + width, top + height
        return (image[:, top:bottom, left:right, :], ((width, height), (left, top, right, bottom)))


NODE_CLASS_MAPPINGS = {"FaceCropRegion": FaceCropRegion}
NODE_DISPLAY_NAME_MAPPINGS = {"FaceCropRegion": "Face Crop Region"}
