from rkllm.api import RKLLM
import os
import sys

if len(sys.argv) != 3:
    print(f"Usage: python <model_parent_dir> <rkllm_model_output_path>")
    sys.exit(1)

model_path = sys.argv[1]
rkllm_model = sys.argv[2]

# Ensure Python knows to use the GPU via CUDA environment arrays
os.environ['CUDA_VISIBLE_DEVICES'] = '0'

# 1. Initialize the correct RKLLM instance
llm = RKLLM()

# 2. Load the Hugging Face structure using the exact API name
print("Loading Hugging Face model directory into memory...")
ret = llm.load_huggingface(model=model_path, device='cuda')

if ret != 0:
    print("Failed to load the Hugging Face model files!")
    exit(ret)

# 3. Trigger the math calculation matrices to build and quantize for NPU
print("Building and quantizing the model to w8a8 precision for RK3588...")
ret = llm.build(
    do_quantization=True,
    optimization_level=1,
    quantized_dtype='w8a8',
    quantized_algorithm='normal',
    target_platform='rk3588',
    num_npu_core=3
)

if ret != 0:
    print("Model optimization compilation build phase failed!")
    exit(ret)

# 4. Save out the standalone execution artifact file
print("Exporting the final deployment binary file...")
ret = llm.export_rkllm(rkllm_model)

if ret != 0:
    print("Export phase failed!")
    exit(ret)

print(f"Success! Your deployment asset {rkllm_model}' is ready for your board.")
