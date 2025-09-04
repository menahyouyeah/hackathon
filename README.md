# Cloud Deploy Config Generator

This script generates a `deploy-config.yaml` file for use with Google Cloud Deploy.

## Prerequisites

- Python 3
- PyYAML

## Installation

1. Install the required Python libraries:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the script with the directory containing your `clouddeploy.yaml` file as an argument:

   ```bash
   python generate_deploy_config.py <directory>
   ```

   For example:

   ```bash
   python generate_deploy_config.py .
   ```

2. The script will create a `deploy-config.yaml` file in the specified directory.
