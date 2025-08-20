"""
Training Data Curation Bot

Enterprise-grade training data curation bot for LLM fine-tuning using Decodo + Python automation.
"""

__version__ = "0.1.0"
__author__ = "Pratik Mandalkar"
__email__ = "pratik.mandalkar22@vit.edu"
__description__ = "Enterprise-grade training data curation bot for LLM fine-tuning"

# Core imports for easy access
from .core.config import settings
from .core.logging import get_logger
from .core.exceptions import TrainingDataBotError

# Main bot class --> manager
from .bot import TrainingDataBot

# Key modules for external use
# Document Reading Department:
from .sources import (
    PDFLoader,           # Worker who reads PDF files
    WebLoader,           # Worker who reads websites
    DocumentLoader,      # Worker who reads text files
    UnifiedLoader,       # Boss who decides which worker to use
)

# Task Creation Department:
from .tasks import (
    QAGenerator,               # Worker who makes questions and answers
    ClassificationGenerator,   # Worker who sorts things into categories
    SummarizationGenerator,    # Worker who makes short summaries
    TaskTemplate,              # The instruction sheets for workers --> tells what to do...
)

# Support Services Import
from .decodo import DecodoClient              # Internet Scraper
from .preprocessing import TextPreprocessor   # Text Cleaner
from .evaluation import QualityEvaluator      # Quality Inspector
from .storage import DatasetExporter          # Packager


# Public API definition --> what Customer can buy!
__all__ = [
    # Core
    "TrainingDataBot",
    "settings",
    "get_logger",
    "TrainingDataBotError",
    
    # Sources
    "PDFLoader",
    "WebLoader", 
    "DocumentLoader",
    "UnifiedLoader",
    
    # Tasks
    "QAGenerator",
    "ClassificationGenerator",
    "SummarizationGenerator",
    "TaskTemplate",
    
    # Services
    "DecodoClient",
    "TextPreprocessor", 
    "QualityEvaluator",
    "DatasetExporter",
] 


# NOTE : __init__.py helps avoid long import paths and lets you organize + expose only what you want.