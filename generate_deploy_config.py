import argparse
import os
import yaml


def generate_deploy_config(directory):
    """
    Generates a deploy-config.yaml file based on a clouddeploy.yaml file.

    This function reads a clouddeploy.yaml file from the specified directory,
    extracts the target IDs and profile names from the delivery pipeline stages,
    and uses them to generate a deploy-config.yaml file. The 'name' of the
    profile in the output is taken from the 'profiles' field in the stage,
    and the 'paths' are derived from the 'targetId'.
    """
    clouddeploy_path = os.path.join(directory, "clouddeploy.yaml")
    if not os.path.exists(clouddeploy_path):
        print(f"clouddeploy.yaml not found in {directory}")
        return

    profiles = []
    with open(clouddeploy_path, "r") as f:
        try:
            docs = yaml.safe_load_all(f)
            for data in docs:
                if data and data.get("kind") == "DeliveryPipeline":
                    pipeline = data.get("serialPipeline", {})
                    for stage in pipeline.get("stages", []):
                        if ("targetId" in stage and "profiles" in stage and
                                stage["profiles"]):
                            profile_name = stage["profiles"][0]
                            target_id = stage["targetId"]
                            profiles.append({
                                "name": profile_name,
                                "render": {
                                    "rawYaml": {
                                        "paths": [f"{target_id}.yaml"]
                                    }
                                }
                            })
        except yaml.YAMLError as e:
            print(f"Error parsing clouddeploy.yaml: {e}")
            return

    if not profiles:
        print("No profiles found in clouddeploy.yaml.")
        return

    output_data = {
        "profiles": profiles,
        "deploy": {
            "cloudRun": {}
        }
    }

    with open(os.path.join(directory, "deploy-config.yaml"), "w") as f:
        yaml.dump(output_data, f, default_flow_style=False, sort_keys=False)

    print(f"Successfully generated deploy-config.yaml in {directory}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Generate deploy-config.yaml for cloud deploy.")
    parser.add_argument(
        "directory",
        help="The directory containing the clouddeploy.yaml file.")
    args = parser.parse_args()
    generate_deploy_config(args.directory)
