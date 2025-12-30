import sys
import re
import argparse

def bump_file(file_path, current_version, new_version, pattern):
    with open(file_path, 'r') as f:
        content = f.read()
    
    if current_version not in content:
        print(f"Warning: Current version {current_version} not found in {file_path}")
    
    # Simple replace if precise pattern matching is hard, or regex if provided
    if pattern:
        new_content = re.sub(pattern.format(v=re.escape(current_version)), 
                             pattern.format(v=new_version), 
                             content)
    else:
        new_content = content.replace(current_version, new_version)
        
    if content == new_content:
        print(f"No changes made to {file_path}")
    else:
        with open(file_path, 'w') as f:
            f.write(new_content)
        print(f"Updated {file_path} to {new_version}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--new_version", required=True)
    parser.add_argument("--current_version", required=True)
    args = parser.parse_args()

    # Bump pyproject.toml
    bump_file("pyproject.toml", args.current_version, args.new_version, 
              pattern=r'version = "{v}"')

    # Bump README.md
    bump_file("README.md", args.current_version, args.new_version,
              pattern=r'\*\*Version:\*\* {v}')
