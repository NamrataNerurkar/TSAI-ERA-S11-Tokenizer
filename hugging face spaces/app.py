"""
Gradio app for Marathi tokenizer.
Displays tokenized text with different colors for each token.
"""
import gradio as gr
from tokenizer import MarathiTokenizer

# Initialize tokenizer
tokenizer = MarathiTokenizer("encoder_5mn.json")

# Sample Marathi sentences
SAMPLE_SENTENCES = [
    "तुम्हाला खूप धन्यवाद।",
    "मराठी भाषा माझा अभिमान आहे।",
    "आजचे हवामान छान आहे।",
    "मला पुस्तके वाचायला आवडतात।",
    "तू कुठे जात आहेस?",
    "हे एक लहान कथा आहे।",
    "तो खूप मेहनती विद्यार्थी आहे।",
    "आमची शाळा शहरात आहे।",
    "जेवण खूप चवदार होते!",
    "उद्या सकाळी सूर्योदय होईल।"
]


def generate_color(token):
    """
    Generate a deterministic color for a token based on its content.
    Same token will always get the same color.
    
    Args:
        token: Token string
        
    Returns:
        Hex color string
    """
    # Use a simple hash function that's deterministic
    hash_val = 0
    for char in token:
        hash_val = ((hash_val << 5) - hash_val) + ord(char)
        hash_val = hash_val & 0xFFFFFFFF  # Convert to 32-bit integer
    
    # Generate a color in the pastel range for better visibility
    r = (hash_val & 0xFF0000) >> 16
    g = (hash_val & 0x00FF00) >> 8
    b = hash_val & 0x0000FF
    
    # Make colors much lighter/pastel by mixing heavily with white
    # Use 40% original color + 60% white (240) for very light pastel colors
    r = min(255, int(r * 0.4 + 240 * 0.6))
    g = min(255, int(g * 0.4 + 240 * 0.6))
    b = min(255, int(b * 0.4 + 240 * 0.6))
    
    return f"#{r:02x}{g:02x}{b:02x}"


def tokenize_text(text):
    """
    Tokenize text and return HTML with colored tokens.
    
    Args:
        text: Input Marathi text
        
    Returns:
        HTML string with colored tokens
    """
    if not text or not text.strip():
        return "<p>कृपया मराठी मजकूर प्रविष्ट करा।</p>"
    
    try:
        # Get individual BPE tokens (not regex tokens)
        bpe_tokens = tokenizer.get_bpe_tokens(text, clean=True)
        
        # Generate HTML with colored tokens
        html_parts = ['<div style="font-size: 18px; line-height: 1.8; padding: 20px; background-color: #f5f5f5; border-radius: 8px;">']
        
        for token_str, token_id in bpe_tokens:
            # Generate a color for this BPE token (consistent based on token content)
            color = generate_color(token_str)
            # Escape HTML special characters
            token_escaped = token_str.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')
            html_parts.append(
                f'<span style="background-color: {color}; color: #000; padding: 4px 8px; margin: 2px; '
                f'border-radius: 4px; display: inline-block; font-weight: 500; vertical-align: top;" title="Token ID: {token_id}">'
                f'<div style="text-align: center;">{token_escaped}</div>'
                f'<div style="font-size: 10px; color: #555; margin-top: 2px; font-weight: normal;">{token_id}</div>'
                f'</span>'
            )
        
        html_parts.append('</div>')
        
        # Add token count info
        total_bpe_tokens = len(bpe_tokens)
        info_html = f'<p style="margin-top: 15px; color: #666;"><strong>BPE Tokens: {total_bpe_tokens}</strong></p>'
        html_parts.append(info_html)
        
        return ''.join(html_parts)
    
    except Exception as e:
        return f'<p style="color: red;">Error: {str(e)}</p>'


def decode_tokens(token_ids_str):
    """
    Decode token IDs back to text.
    
    Args:
        token_ids_str: Comma-separated or space-separated token IDs
        
    Returns:
        Decoded text string
    """
    if not token_ids_str or not token_ids_str.strip():
        return "कृपया Token IDs प्रविष्ट करा।"
    
    try:
        # Parse token IDs - handle both comma and space separated
        token_ids_str = token_ids_str.strip()
        if ',' in token_ids_str:
            token_ids = [int(x.strip()) for x in token_ids_str.split(',') if x.strip()]
        else:
            # Space separated
            token_ids = [int(x.strip()) for x in token_ids_str.split() if x.strip()]
        
        # Decode using tokenizer
        decoded_text = tokenizer.decode(token_ids)
        
        return decoded_text
    
    except ValueError as e:
        return f"Error: Invalid token ID format. Please enter comma or space-separated numbers. {str(e)}"
    except Exception as e:
        return f"Error: {str(e)}"


# Create Gradio interface
with gr.Blocks(title="Marathi Tokenizer", theme=gr.themes.Soft()) as app:
    gr.Markdown(
        """
        # 🇮🇳 Marathi Tokenizer
        
        Enter Marathi text below to see it tokenized. Each token will be displayed in a different color.
        """
    )
    
    with gr.Row():
        with gr.Column(scale=2):
            text_input = gr.Textbox(
                label="Marathi Text Input",
                placeholder="येथे मराठी मजकूर टाइप करा...",
                lines=5,
                value=SAMPLE_SENTENCES[0]
            )
            
            tokenize_btn = gr.Button("Tokenize", variant="primary", size="lg")
        
        with gr.Column(scale=3):
            output_html = gr.HTML(label="Tokenized Output")
    
    gr.Markdown("### 📝 Sample Sentences")
    gr.Examples(
        examples=[[sentence] for sentence in SAMPLE_SENTENCES],
        inputs=text_input,
        label="Click on any example to use it"
    )
    
    # Connect the button to the function
    tokenize_btn.click(
        fn=tokenize_text,
        inputs=text_input,
        outputs=output_html
    )
    
    # Also tokenize on text change (optional, can be removed if too slow)
    text_input.submit(
        fn=tokenize_text,
        inputs=text_input,
        outputs=output_html
    )
    
    # Decoder section
    gr.Markdown("---")
    gr.Markdown("### 🔄 Decoder")
    gr.Markdown("Enter token IDs (comma or space-separated) to decode them back to Marathi text.")
    
    with gr.Row():
        with gr.Column(scale=2):
            token_ids_input = gr.Textbox(
                label="Token IDs",
                placeholder="e.g., 275, 3570, 755, 1521, 258, 164",
                lines=2
            )
            decode_btn = gr.Button("Decode", variant="secondary", size="lg")
        
        with gr.Column(scale=3):
            decoded_output = gr.Textbox(
                label="Decoded Text",
                lines=3,
                interactive=False
            )
    
    # Connect decode button
    decode_btn.click(
        fn=decode_tokens,
        inputs=token_ids_input,
        outputs=decoded_output
    )
    
    # Also decode on Enter
    token_ids_input.submit(
        fn=decode_tokens,
        inputs=token_ids_input,
        outputs=decoded_output
    )


if __name__ == "__main__":
    app.launch(share=False)

