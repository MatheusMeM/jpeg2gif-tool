# JPEG2GIF Tool V0.4

## Overview

JPEG2GIF is a user-friendly tool designed to convert multiple JPEG images into a single GIF file. The tool allows for batch uploads, easy reordering of images, and customization of the GIF output, including delay between frames and loop settings. Version V0.4 ensures accurate timing for frame delays and utilizes the PIL library for GIF creation.

## Features

- **Batch Upload**: Upload multiple JPEG images at once.
- **Reorder Images**: Drag and drop images to reorder them before conversion.
- **Customization Options**: 
  - Set delay time between frames.
  - Choose the number of loops (0 for infinite looping).
- **High-Quality Output**: Smooth transitions and optimized file size.
- **Intuitive UI**: Simple, Apple-inspired design with drag-and-drop functionality.
- **Cross-Platform Compatibility**: Compatible with major operating systems (Windows, macOS, Linux).

## Requirements

- Python 3.7+
- Flask
- PIL (Pillow)
- imageio


## Usage

### Access the Application

Open a web browser and navigate to [http://127.0.0.1:5000](http://127.0.0.1:5000).

### Upload Images

Drag and drop your JPEG images into the designated area or click to upload.

### Reorder Images

After uploading, reorder the images as needed by dragging them.

### Customize GIF

Set the delay between frames (in milliseconds) and the number of loops. Click "Create GIF".

### Download GIF

Once the GIF is created, it will be available for download.

## Troubleshooting

**Issue**: The GIF timing is incorrect.

**Solution**: Ensure that you are setting the delay correctly in milliseconds.

**Issue**: No images found to create GIF.

**Solution**: Make sure you have selected and uploaded images before creating the GIF.

## Changelog

### V0.4

- **Fixed**: Correct handling of delay between frames using PIL for GIF creation.
- **Improved**: Logging for easier debugging and verification of the GIF creation process.
- **Updated**: Complete code refactor for improved performance and maintainability.

### V0.3

- Initial version with core functionalities for image upload, reordering, and GIF creation.
