# setup.sh
#!/bin/bash

# Install required packages
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('punkt'); nltk.download('vader_lexicon')"

# Run the Streamlit app
streamlit run streamlit_app.py
