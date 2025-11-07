# 🇮🇳 Marathi Tokenizer

A simple and efficient tokenizer for Marathi text built using Byte Pair Encoding (BPE) and regex-based tokenization. This project includes a Gradio-based web interface for interactive tokenization with visual token highlighting.

## 📊 Tokenizer Performance

**Benchmark Results (5 MB Data):**
- **Data Size**: 5 MB
- **vocab_size** = 5500
- **Tokens Length**: 12,847,475
- **IDs Length**: 1,433,412
- **Compression Ratio**: **8.96x**

The tokenizer achieves an impressive 8.96x compression ratio, significantly reducing the number of tokens needed to represent Marathi text while maintaining full reconstruction capability.

## 📁 Project Structure

```
TSAI-S11-Tokenizer/
├── README.md                          # Project documentation
├── prompt.md                          # Project requirements and instructions
├── NN_ERA_V3_Session_11.ipynb         # Original Jupyter notebook
├── encoder.json                       # BPE encoder file
├── vocab.bpe                          # BPE vocabulary file
│
└── hugging face spaces/               # Hugging Face Spaces deployment files
    ├── app.py                         # Gradio web application UI
    ├── tokenizer.py                   # Main tokenizer class (combines all modules)
    ├── bpe.py                         # Byte Pair Encoding implementation
    ├── regex_tokenizer.py             # Regex-based tokenization for Marathi
    ├── text_cleaning.py               # Text cleaning and normalization
    ├── requirements.txt               # Python dependencies
    ├── encoder.json                   # BPE encoder mappings
    ├── encoder_5mn.json               # BPE encoder for 5M token vocabulary
    ├── vocab.bpe                      # BPE vocabulary file
    ├── vocab (1).bpe                  # Alternative BPE vocabulary
    └── vocab_5mn.bpe                  # BPE vocabulary for 5M token model
```

## 🚀 Features

- **Marathi Text Tokenization**: Specialized tokenizer for Marathi language using Devanagari script
- **BPE Encoding**: Byte Pair Encoding for efficient subword tokenization
- **Interactive Web UI**: Gradio-based interface with color-coded token visualization
- **Text Cleaning**: Automatic cleaning and normalization of Marathi text
- **Regex Tokenization**: Handles Devanagari script, numbers, currency, hashtags, and punctuation
- **Visual Token Display**: Each token is displayed in a unique color for easy identification

## 📦 Hugging Face Spaces Files

The `hugging face spaces/` directory contains all the necessary files for deploying the tokenizer as a Hugging Face Space:

### Core Application Files

- **`app.py`**: Main Gradio application that provides the web interface
  - Input textbox for Marathi text
  - Color-coded token visualization
  - Sample sentences for quick testing
  - Real-time tokenization on text input

- **`tokenizer.py`**: Main tokenizer module that orchestrates the tokenization pipeline
  - `MarathiTokenizer` class that combines text cleaning, regex tokenization, and BPE encoding
  - Methods: `encode()`, `decode()`, `tokenize_with_info()`, `get_bpe_tokens()`

### Supporting Modules

- **`bpe.py`**: Byte Pair Encoding implementation
  - `load_merges()`: Loads BPE merge rules from encoder JSON
  - `encode_text()`: Encodes text to token IDs using BPE
  - `decode_ids()`: Decodes token IDs back to text

- **`regex_tokenizer.py`**: Regex-based tokenization
  - Handles Devanagari script, numbers, currency symbols, hashtags, mentions
  - Preserves punctuation and special characters

- **`text_cleaning.py`**: Text preprocessing
  - Cleans Marathi text by keeping only Devanagari characters, digits, and selected punctuation
  - Normalizes whitespace

### Configuration Files

- **`requirements.txt`**: Python dependencies
  - `gradio>=4.0.0`: Web UI framework
  - `regex>=2023.0.0`: Advanced regex support for Unicode

- **`encoder_5mn.json`**: BPE encoder mappings for 5M token vocabulary
- **`vocab_5mn.bpe`**: BPE vocabulary file for the 5M token model

## 🛠️ Installation

### Local Setup

1. Clone or download this repository
2. Navigate to the project directory:
   ```bash
   cd "Session 11"
   ```

3. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. Install dependencies:
   ```bash
   cd "hugging face spaces"
   pip install -r requirements.txt
   ```

## 💻 Usage

### Running the Web Application

1. Navigate to the Hugging Face Spaces directory:
   ```bash
   cd "hugging face spaces"
   ```

2. Run the Gradio app:
   ```bash
   python app.py
   ```

3. Open your browser and navigate to the URL shown in the terminal (typically `http://127.0.0.1:7860`)

### Using the Tokenizer Programmatically

```python
from tokenizer import MarathiTokenizer

# Initialize tokenizer
tokenizer = MarathiTokenizer("encoder_5mn.json")

# Encode text
text = "तुम्हाला खूप धन्यवाद।"
token_ids, tokens = tokenizer.encode(text)
print(f"Token IDs: {token_ids}")
print(f"Tokens: {tokens}")

# Decode token IDs
decoded_text = tokenizer.decode(token_ids)
print(f"Decoded: {decoded_text}")

# Get BPE tokens with IDs
bpe_tokens = tokenizer.get_bpe_tokens(text)
for token_str, token_id in bpe_tokens:
    print(f"{token_str} -> {token_id}")
```

## 🎨 Web Interface Features

- **Text Input**: Enter Marathi text in the input box
- **Color-Coded Tokens**: Each BPE token is displayed in a unique color
- **Token Information**: Hover over tokens to see their token IDs
- **Sample Sentences**: Click on example sentences to quickly test the tokenizer
- **Token Count**: Displays the total number of BPE tokens generated

## 📝 Sample Marathi Sentences

The app includes the following sample sentences:

- तुम्हाला खूप धन्यवाद।
- मराठी भाषा माझा अभिमान आहे।
- आजचे हवामान छान आहे।
- मला पुस्तके वाचायला आवडतात।
- तू कुठे जात आहेस?
- हे एक लहान कथा आहे।
- तो खूप मेहनती विद्यार्थी आहे।
- आमची शाळा शहरात आहे।
- जेवण खूप चवदार होते!
- उद्या सकाळी सूर्योदय होईल।

## 🔧 Technical Details

### Tokenization Pipeline

1. **Text Cleaning**: Removes unwanted characters, keeps only Devanagari script, digits, and selected punctuation
2. **Regex Tokenization**: Splits text into tokens using regex patterns that handle:
   - Devanagari script clusters
   - Numbers and currency
   - Hashtags and mentions
   - Punctuation and whitespace
3. **BPE Encoding**: Applies Byte Pair Encoding to each token to create subword tokens

### BPE Implementation

- Starts with UTF-8 byte encoding (256 base tokens)
- Applies merge rules from `encoder_5mn.json` in order
- Each merge creates a new token ID (starting from 256)
- Decoding recursively expands merged tokens back to bytes

## 📄 License

MIT License 

## 🙏 Acknowledgments

- Built as part of the TSAI ERA V4 program
- Inspired by Andrej Karpathy's tokenizer implementations

