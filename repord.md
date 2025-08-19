# Docker Image Comparison

## Fat Image
- Size: 12.6 GB
- Number of layers: 15
- Extra tools: All Python build dependencies, apt packages, and cache remain

## Slim Image
- Size: 11.2 GB
- Number of layers: 11
- Extra tools: Only runtime dependencies; build tools excluded

## Further optimization 
Python libraries constitute the bulk of the image size. Thus, size could be further reduced by removing all unnecessary components from libraries, such as cuda support, tests, and all other components that are not necessary for cpu-based inference.