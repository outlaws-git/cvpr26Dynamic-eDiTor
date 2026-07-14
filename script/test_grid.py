import sys
sys.path.append('../src')
sys.path.append('../src/4DGaussians')
from argparse import ArgumentParser, Namespace
from arguments import ModelParams, PipelineParams, OptimizationParams, ModelHiddenParams
from scene import Scene, GaussianModel
from utils_ours.camtime_grid_utils import build_camtime_grid
import re

parser = ArgumentParser()
lp = ModelParams(parser)
hp = ModelHiddenParams(parser)
op = OptimizationParams(parser)
args = parser.parse_args(['-s', '../data/DyNeRF/coffee_martini'])
args.source_path = '../data/DyNeRF/coffee_martini'
args.model_path = '../output/editor_test/coffee_martini_red_shirt'
args.checkpoint_path = '/mnt/hdd4tb/nithira_storage/Dyanamic_eDiTor_results/coffee_martini_vaporwave'
args.edit_fps = 1
args.layer_range = '0,29'
args.square_window = True
args.sh_degree = 3
args.eval = True
args.white_background = False
args.resolution = 1

gaussians = GaussianModel(3, hp.extract(args))
scene = Scene(lp.extract(args), gaussians, load_iteration=30000, shuffle=False)
frames = scene.getFPSAdjustedTrainCameras(target_fps=1, original_fps=30)

with open('debug_grid.txt', 'w') as f:
    f.write(f"Total frames: {len(frames)}\n")
    cam_to_list = {}
    for c in frames:
        try:
            cam_idx = int(re.findall(r'\d+', c.cam_id)[0])
            cam_to_list.setdefault(cam_idx, []).append(c)
        except:
            f.write(f"Regex failed for: {c.cam_id}\n")
    for k, v in cam_to_list.items():
        f.write(f"Cam {k}: {len(v)} frames\n")
