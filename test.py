import streamlit as st
import numpy as np
from streamlit_drawable_canvas import st_canvas
from PIL import Image, ImageDraw

st.set_page_config(page_title="TSF Pond Area Calculator", page_icon="ꕥ")

st.title("ꕥ TSF Pond Area Calculator")

#up_img = st.file_uploader("Upload a screenshot of your TSF", type=["png"])
up_img = "test.png"
polcount = 0

if up_img:
    
    img = Image.open(up_img)

    #st.write(img.height, img.width)
    #print(img)
    canvas_result = st_canvas(
        fill_color="rgba(0, 0, 255, 0.3)",
        stroke_width=2,
        stroke_color="#FFFFFF",
        background_image=img,
        background_color="#FF0000FF",
        update_streamlit=True,
        height=img.height,
        width=img.width,
        drawing_mode="polygon",
        key="canvas_with_image",
    )

    st.write("1. Draw TSF outline")
    st.write("2. Draw pond outline")

    if canvas_result.json_data is not None:
        for obj in canvas_result.json_data["objects"]:
            if obj["type"] == "path":
                # The 'path' is a list of commands and coordinates like:
                # [["M", x0, y0], ["L", x1, y1], ..., ["Z"]]
                path = obj["path"]
                # Extract only the points (ignore commands like "M", "L", "Z")
                points = [(point[1], point[2]) for point in path if len(point) == 3]

                # Create a blank mask
                mask = Image.new("L", (img.width, img.height), 0)
                ImageDraw.Draw(mask).polygon(points, outline=1, fill=1)

                # Convert mask to numpy array
                mask_np = np.array(mask)

                # Count the pixels inside polygon
                pixels_inside = np.sum(mask_np)
                polcount += 1
                if(polcount == 2):
                    pct = round(pixels_inside/pixels_hist*100,2)
                    st.write(f"Pond size: {pct} %")
                pixels_hist = pixels_inside
                #st.write(f"Pixels inside polygon: {pixels_inside}")
