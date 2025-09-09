# Ubuntu Image Fetcher

*"I am because we are"* - Ubuntu Philosophy

A Python tool for mindfully collecting images from the web, inspired by Ubuntu principles of community, respect, and sharing.

## Features

- Downloads images from provided URLs
- Creates organized directory structure
- Handles errors gracefully
- Respects web resources and connections

## Installation

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the script:
```bash
python ubuntu_image_fetcher.py
```

Enter an image URL when prompted, and the tool will:
- Fetch the image respectfully
- Save it to the `Fetched_Images` directory
- Handle any connection issues gracefully

## Ubuntu Principles

- **Community**: Connects to the wider web community
- **Respect**: Handles errors without crashing
- **Sharing**: Organizes images for later sharing
- **Practicality**: Serves real needs

## Example

```
Welcome to the Ubuntu Image Fetcher
A tool for mindfully collecting images from the web

Please enter the image URL: https://example.com/ubuntu-wallpaper.jpg
✓ Successfully fetched: ubuntu-wallpaper.jpg
✓ Image saved to Fetched_Images/ubuntu-wallpaper.jpg

Connection strengthened. Community enriched.
```