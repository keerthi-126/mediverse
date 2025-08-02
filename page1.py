import streamlit as st
from PIL import Image
import io
import os
import torch
from transformers import AutoProcessor, AutoModelForVision2Seq

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Streamlit title
st.title("Prescription Reader (phi3-prescription-reader)")

# Upload image
uploaded_image = st.file_uploader("Upload an image of a prescription", type=["png", "jpg", "jpeg"])

model_path = "ibm-granite/granite-vision-3.2-2b"
processor = AutoProcessor.from_pretrained(model_path)
model = AutoModelForVision2Seq.from_pretrained(model_path, device_map="auto")


if uploaded_image is not None:
    img = Image.open(uploaded_image)
    st.image(img, caption="Uploaded Prescription Image", use_container_width=True)

    # Save temp file (required because processor uses file URLs)
    os.makedirs("temp", exist_ok=True)
    temp_path = os.path.join("temp", uploaded_image.name)
    img.save(temp_path)

    # Build conversation including image URL and prompt
    conversation = [
        {
            "role": "user",
            "content": [
                {"type": "image", "image":img},
                {"type": "text", "text": "Read the following prescription and extract medicine names and dosagesand provide alternative medication options based on age and drug details."}
            ],
        }
    ]

    if st.button("Submit"):
        # Prepare inputs with processor: tokenize + image features
        inputs = processor.apply_chat_template(
            conversation,
            add_generation_prompt=True,
            tokenize=True,
            return_dict=True,
            return_tensors="pt"
        )

        # Move inputs to device
        inputs = {k: v.to(device) for k, v in inputs.items()}

        # Generate output tokens
        output_ids = model.generate(**inputs, max_new_tokens=100)

        # Decode generated tokens to string
        output_text = processor.decode(output_ids[0], skip_special_tokens=True)

        # Show result
        st.success("Prescription read successfully!")
        st.write("Extracted Medicines and Dosages:", value=output_text)
else:
    st.warning("Please upload an image file.")
