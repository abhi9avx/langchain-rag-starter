#!/bin/bash

echo "🚀 Setting up RAG Demo..."

# Create virtual environment
python3 -m venv venv

# Activate and install
source venv/bin/activate
pip install --upgrade pip -q
pip install -r requirements.txt -q

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "  1. source venv/bin/activate"
echo "  2. export OPENAI_API_KEY='your-key-here'"
echo "  3. python rag_demo.py"
