# Kali Linux Installed Applications Exporter

A simple Python script that retrieves a list of all installed packages on a Kali Linux system and exports their names and descriptions into a CSV file.

## Overview

This script uses the `dpkg-query` utility to retrieve information about installed Debian packages. It then processes the output and saves the application names and their descriptions into a CSV file named `kali_applications.csv`.

The generated CSV file can be opened with spreadsheet applications such as LibreOffice Calc, Microsoft Excel, or imported into other data-processing tools.

## Features

- Retrieves installed packages using `dpkg-query`.
- Extracts application names and package descriptions.
- Exports the results into a CSV file.
- Uses UTF-8 encoding for compatibility.
- Automatically creates a CSV header.
- Handles package summaries containing tab-separated text.

## Requirements

- Kali Linux or another Debian-based Linux distribution.
- Python 3.x.
- `dpkg-query` utility (normally installed by default).

No additional Python packages are required because the script uses built-in Python modules.

## Installation

Clone this repository:

```bash
git clone https://github.com/USERNAME/REPOSITORY.git
```

Navigate to the project directory:

```bash
cd REPOSITORY
```

## Usage

Run the script using Python 3:

```bash
python3 script.py
```

Replace `script.py` with the actual name of your Python file.

After execution, the script generates:

```text
kali_applications.csv
```

## Output

The generated CSV file contains two columns:

| Column | Description |
|---|---|
| Application | Name of the installed package |
| Comment / Description | Short description of the package |

### Example CSV output

```csv
Application,Comment / Description
bash, GNU Bourne Again SHell
curl, command line tool for transferring data
python3, interactive high-level object-oriented language
```

*Note: The actual output depends on the packages installed on your system.*

## How It Works

1. **Retrieve installed packages**

   The script executes `dpkg-query` using Python's `subprocess` module.

2. **Capture package information**

   It retrieves each package's binary name and summary.

3. **Create the CSV file**

   Python's built-in `csv` module creates the output file and writes the column headers.

4. **Process package information**

   Each line is split into the application name and its description.

5. **Export the results**

   The extracted information is written into `kali_applications.csv`.

6. **Display confirmation**

   Once completed, the script prints a confirmation message.

## Dependencies

| Module / Utility | Purpose |
|---|---|
| `subprocess` | Executes the `dpkg-query` command |
| `csv` | Creates and writes CSV files |
| `dpkg-query` | Retrieves installed package information |

## License

This project is available for educational and personal use. Add your preferred open-source license if you intend to distribute it.

## Author

Created with Python for quickly documenting and exporting installed applications on Kali Linux.
