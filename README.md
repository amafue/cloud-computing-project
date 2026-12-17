# Serverless Image Processing with AWS Lambda

Cloud Computing – Final Project | Group 9

## About the project

The idea behind this project was to see how AWS Lambda adapts to changes in workload when processing images.

For this, we implemented an application that automatically processes images whenever they are uploaded to an S3 bucket. We also developed a Python script that simulates different workloads by increasing and decreasing the number of images uploaded per second.

## Architecture

```mermaid
flowchart LR
    A[Python Load Generator] --> B[S3 Input Bucket]
    B -->|Triggers| C[AWS Lambda]
    C --> D[S3 Output Bucket]
    C --> E[Amazon CloudWatch]
```

Whenever an image is uploaded, the Lambda function is triggered and processes the image using Pillow. The processed image is then stored in a separate S3 bucket, while CloudWatch collects performance metrics.

## Technologies used

| Technology | Purpose |
|---|---|
| AWS Lambda | Image processing |
| Amazon S3 | Image storage |
| Amazon CloudWatch | Performance monitoring |
| Python & Boto3 | Implementation and AWS communication |
| Pillow | Image manipulation |
| Pandas & Matplotlib | Data analysis and visualization |

## Image processing

Each uploaded image is converted to grayscale and resized to a maximum of 800 × 800 pixels while maintaining its original proportions.

| Original | Processed |
|:---:|:---:|
| <img src="images/Lucia_Caminos_14.jpg" width="400"> | <img src="images/Lucia_Caminos_14_bw.jpg" width="400"> |
| 2048 × 1152 px | 800 × 450 px |

## How to run

Clone the repository and install the dependencies.

```bash
git clone https://github.com/amafue/cloud-computing-project.git
cd cloud-computing-project
python -m pip install -r requirements.txt
```

Before running the experiment, make sure that:

- AWS credentials are configured locally.
- Both S3 buckets and the Lambda function are deployed.
- The S3 trigger and Pillow layer are configured.
- The bucket names and Lambda function name match your AWS resources.
- A valid image is available at `images/sample.jpg`.

Run the experiment from the root directory.

```bash
python experiments/load_generator.py
```

The collected data is saved in the `results/` directory.

## Experiment and results

We performed 10 runs, each lasting 5 minutes, resulting in a total of 4,200 image uploads.

Each run was divided into five phases. We then calculated the average results for each phase across all 10 runs.

| Phase | Images/s | Avg. max concurrency | Avg. duration (ms) |
|---|:---:|:---:|:---:|
| Warm-up | 1 | 1.2 | 69.90 |
| Ramp-up | 2 | 2.3 | 68.57 |
| Peak | 3 | 3.1 | 68.42 |
| Ramp-down | 1 | 1.2 | 68.17 |
| Idle | 0 | 0 | — |

From the results, we could see that Lambda increased the number of concurrent executions as the workload increased and reduced them again when the workload decreased.

Even when we tripled the upload rate, the average execution time remained relatively stable, with no recorded errors or throttling during the final experiment.

## Authors

- Amanda Fuentes
- Jesutise Olasinde
