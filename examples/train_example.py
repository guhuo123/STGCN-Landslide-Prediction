"""
Example script for training STGCN model on landslide data
示例脚本：在滑坡数据上训练STGCN模型
"""

import os
import sys
import argparse
from pathlib import Path

# Add project to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from data_loader.data_utils import data_gen, weight_matrix
from models.trainer import model_train
from models.tester import model_test
from utils.math_graph import scaled_laplacian, cheb_poly_approx
import tensorflow as tf


def run_example():
    """
    Simple example to run STGCN training

    Usage:
        python examples/train_example.py
        python examples/train_example.py --n_route 228 --epoch 50
    """

    parser = argparse.ArgumentParser(description='STGCN Training Example')

    # Data parameters
    parser.add_argument('--n_route', type=int, default=228,
                        help='Number of monitoring points (nodes)')
    parser.add_argument('--graph', type=str, default='default',
                        help='Path to adjacency matrix file or "default" for PeMSD7')
    parser.add_argument('--data_file', type=str, default='PeMSD7_V_228.csv',
                        help='Data file name in dataset folder')

    # Model parameters
    parser.add_argument('--n_his', type=int, default=10,
                        help='Historical time steps')
    parser.add_argument('--n_pred', type=int, default=9,
                        help='Prediction time steps')
    parser.add_argument('--ks', type=int, default=3,
                        help='Spatial kernel size')
    parser.add_argument('--kt', type=int, default=3,
                        help='Temporal kernel size')

    # Training parameters
    parser.add_argument('--batch_size', type=int, default=8,
                        help='Batch size')
    parser.add_argument('--epoch', type=int, default=50,
                        help='Number of training epochs')
    parser.add_argument('--lr', type=float, default=1e-3,
                        help='Learning rate')
    parser.add_argument('--opt', type=str, default='RMSProp',
                        help='Optimizer: RMSProp, Adam, etc.')
    parser.add_argument('--save', type=int, default=10,
                        help='Save model every N epochs')

    # Inference parameters
    parser.add_argument('--inf_mode', type=str, default='merge',
                        help='Inference mode: merge or step')

    # GPU configuration
    parser.add_argument('--gpu', type=int, default=0,
                        help='GPU device ID')

    args = parser.parse_args()

    print("="*60)
    print("STGCN-Landslide-Prediction Example")
    print("="*60)
    print(f'Training configs: {args}')

    # GPU configuration
    os.environ["CUDA_VISIBLE_DEVICES"] = str(args.gpu)
    config = tf.ConfigProto()
    config.gpu_options.allow_growth = True
    tf.Session(config=config)

    # Prepare parameters
    n, n_his, n_pred = args.n_route, args.n_his, args.n_pred
    Ks, Kt = args.ks, args.kt
    blocks = [[1, 32, 64], [64, 32, 128]]  # Channel configuration

    dataset_dir = str(project_root / 'dataset')

    # Load weighted adjacency matrix
    print(f"\n>> Loading adjacency matrix...")
    if args.graph == 'default':
        graph_file = os.path.join(dataset_dir, f'PeMSD7_W_{n}.csv')
    else:
        graph_file = os.path.join(dataset_dir, args.graph)

    try:
        W = weight_matrix(graph_file)
        print(f"   Adjacency matrix shape: {W.shape}")
    except FileNotFoundError:
        print(f"   ERROR: Could not find {graph_file}")
        return

    # Calculate graph kernels
    print(f">> Calculating graph kernels (Ks={Ks})...")
    L = scaled_laplacian(W)
    Lk = cheb_poly_approx(L, Ks, n)
    tf.add_to_collection(name='graph_kernel',
                         value=tf.cast(tf.constant(Lk), tf.float32))

    # Load and preprocess data
    print(f"\n>> Loading dataset...")
    data_file = os.path.join(dataset_dir, args.data_file)

    try:
        # Split data: train/val/test
        n_train, n_val, n_test = 207, 19, 21

        PeMS = data_gen(data_file,
                       (n_train, n_val, n_test),
                       n,
                       n_his + n_pred)

        print(f"   Data loaded successfully")
        print(f"   Mean: {PeMS.mean:.2f}, STD: {PeMS.std:.2f}")
        print(f"   Train/Val/Test: {n_train}/{n_val}/{n_test}")
    except Exception as e:
        print(f"   ERROR: {e}")
        return

    # Train model
    print(f"\n>> Starting training...")
    print(f"   Batch size: {args.batch_size}")
    print(f"   Epochs: {args.epoch}")
    print(f"   Learning rate: {args.lr}")

    try:
        model_train(PeMS, blocks, args)
        print(f"\n>> Training completed!")
    except Exception as e:
        print(f"   ERROR during training: {e}")
        return

    # Test model
    print(f"\n>> Starting testing...")
    try:
        model_test(PeMS, PeMS.get_len('test'), n_his, n_pred, args.inf_mode)
        print(f"\n>> Testing completed!")
    except Exception as e:
        print(f"   ERROR during testing: {e}")
        return

    print("\n" + "="*60)
    print("Example completed successfully!")
    print("Check output/ directory for results")
    print("="*60)


if __name__ == '__main__':
    run_example()
