# STGCN-Landslide-Prediction Package

__version__ = "1.0.0"
__author__ = "Your Name"
__description__ = "Spatio-Temporal Graph Convolutional Networks for InSAR-based Landslide Displacement Prediction"

# Import key modules
try:
    from data_loader.data_utils import data_gen, weight_matrix
    from models.base_model import build_model, model_save
    from models.trainer import model_train
    from models.tester import model_test
    from utils.math_graph import scaled_laplacian, cheb_poly_approx
    from utils.math_utils import *
except ImportError as e:
    print(f"Warning: Could not import some modules: {e}")

__all__ = [
    "data_gen",
    "weight_matrix",
    "build_model",
    "model_save",
    "model_train",
    "model_test",
    "scaled_laplacian",
    "cheb_poly_approx",
]
