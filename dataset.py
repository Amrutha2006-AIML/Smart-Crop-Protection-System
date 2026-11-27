import kagglehub

# Download latest version
path = kagglehub.dataset_download("jawadali1045/20k-multi-class-crop-disease-images")

print("Path to dataset files:", path)