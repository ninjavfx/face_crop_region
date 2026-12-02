# Face Crop Region

A ComfyUI custom node that crops a single image around a region supplied as `CROP_DATA`. It returns the cropped image and updated crop data for the original image.

## Installation

Place this folder in ComfyUI's `custom_nodes` directory and restart ComfyUI. The node has no additional Python dependencies.

## Usage

Add **Face Crop Region** from the `image` category. Connect the original image and compatible `CROP_DATA` from a face-cropping node, then set the desired width, height, and offsets. Positive offsets move the crop right and down.

Width and height are rounded to the nearest multiple of 32 and limited to the image dimensions. The crop is kept inside the image. The input must contain a single image; this node does not detect faces itself.
