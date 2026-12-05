# The `dmidecode` command

The `dmidecode` command shows hardware details that the BIOS or UEFI firmware reports, such as the computer model, serial number, motherboard and memory modules.

## What it does

The firmware of a computer (BIOS or UEFI) keeps a table with information about the hardware. This table is called DMI or SMBIOS. `dmidecode` reads it and prints it in a readable form.

Use `dmidecode` to find the manufacturer and model of a machine, its serial number, the BIOS version, or how many memory slots it has and which ones are in use. This helps when you buy more RAM, update the BIOS, or contact support.

With no options, `dmidecode` prints every entry in the table, which is a very long output. Most of the time you choose one type with `-t` or one value with `-s`. `dmidecode` needs root rights, so run it with `sudo`.

## Syntax

```bash
sudo dmidecode [OPTIONS]
```

- `OPTIONS` choose which part of the table to show. With no options, `dmidecode` shows everything.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-t TYPE` | `--type TYPE` | Shows only entries of `TYPE`, such as `system`, `memory` or the number `17` |
| `-s KEYWORD` | `--string KEYWORD` | Shows only one value, such as `system-serial-number` |
| `-q` | `--quiet` | Shows less extra information, such as unknown and inactive entries |
| `-H HANDLE` | `--handle HANDLE` | Shows only the entry with the given handle number |
| `-u` | `--dump` | Shows the raw data of each entry without decoding it |
| | `--dump-bin FILE` | Saves the raw table to a binary file |
| | `--from-dump FILE` | Reads the table from a file saved with `--dump-bin` |
| `-V` | `--version` | Shows the version and exits |
| `-h` | `--help` | Shows the help message |

The most useful type keywords for `-t` are:

| Keyword | Type numbers | What it shows |
|:---|:---|:---|
| `bios` | 0, 13 | BIOS or UEFI vendor, version and date |
| `system` | 1, 12, 15, 23, 32 | Manufacturer, model, serial number and UUID |
| `baseboard` | 2, 10, 41 | Motherboard model and serial number |
| `chassis` | 3 | Case type, such as desktop, laptop or rack server |
| `processor` | 4 | CPU socket, model and speed |
| `memory` | 5, 6, 16, 17 | Memory slots and installed modules |
| `cache` | 7 | CPU caches |
| `slot` | 9 | Expansion slots, such as PCI Express |

## Examples

### 1. Show the computer model and manufacturer

```bash
sudo dmidecode -t system
```

Example output:

```text
# dmidecode 3.5
Getting SMBIOS data from sysfs.
SMBIOS 3.2.0 present.

Handle 0x0001, DMI type 1, 27 bytes
System Information
	Manufacturer: Dell Inc.
	Product Name: OptiPlex 7090
	Version: Not Specified
	Serial Number: 1A2B3C4
	UUID: 4c4c4544-0041-3210-8033-b1c04f4b3233
	Wake-up Type: Power Switch
	SKU Number: 0A2B
	Family: OptiPlex
```

Fields that the manufacturer did not fill in show `Not Specified`.

### 2. Show one value

```bash
sudo dmidecode -s system-serial-number
```

Example output:

```text
1A2B3C4
```

The `-s` option prints only the value, which is useful in scripts. Other common keywords are `system-manufacturer`, `system-product-name`, `bios-version`, `bios-release-date` and `baseboard-product-name`. Run `dmidecode -s` without a keyword to see the full list.

### 3. Check the BIOS version

```bash
sudo dmidecode -t bios -q
```

Example output:

```text
BIOS Information
	Vendor: Dell Inc.
	Version: 1.15.0
	Release Date: 03/14/2023
	ROM Size: 32 MB
	BIOS Revision: 1.15
```

Compare the version with the newest one on the manufacturer's website before you update the BIOS.

### 4. See the installed memory modules

```bash
sudo dmidecode -t 17
```

Example output:

```text
Handle 0x0040, DMI type 17, 92 bytes
Memory Device
	Size: 16 GB
	Form Factor: SODIMM
	Locator: DIMM A
	Type: DDR4
	Speed: 3200 MT/s
	Manufacturer: Samsung
	Part Number: M471A2K43EB1-CWE

Handle 0x0041, DMI type 17, 92 bytes
Memory Device
	Size: No Module Installed
	Form Factor: SODIMM
	Locator: DIMM B
	Type: Unknown
	Speed: Unknown
```

Type 17 is one entry per memory slot. Here, slot `DIMM A` has a 16 GB DDR4 module and slot `DIMM B` is empty.

### 5. Find the maximum memory the board supports

```bash
sudo dmidecode -t 16
```

Example output:

```text
Physical Memory Array
	Location: System Board Or Motherboard
	Use: System Memory
	Maximum Capacity: 64 GB
	Number Of Devices: 2
```

`Number Of Devices` is the number of memory slots.

### 6. Show a short memory summary

```bash
sudo dmidecode -t 17 | grep -E '^\s+(Size|Locator|Type|Speed):'
```

Example output:

```text
	Size: 16 GB
	Locator: DIMM A
	Type: DDR4
	Speed: 3200 MT/s
	Size: No Module Installed
	Locator: DIMM B
	Type: Unknown
	Speed: Unknown
```

`grep` keeps only the lines you care about.

## Tips and common mistakes

- Without `sudo`, `dmidecode` fails with a `Permission denied` message.
- The data comes from the firmware. Some manufacturers fill it in poorly, so fields can be empty, wrong or `Not Specified`, or show text such as `To Be Filled By O.E.M.`.
- In a virtual machine, `dmidecode` shows the virtual hardware. For example, `system-product-name` may print `VirtualBox` or `KVM`. In a container, it often shows nothing.
- Serial numbers and UUIDs identify your machine. Remove them before you share the output in public.
- `dmidecode` works on x86 computers and on some ARM servers. Many small ARM boards, such as the Raspberry Pi, have no DMI table.

## Try it yourself

1. Run `sudo dmidecode -s system-product-name` to see the model of your computer.
2. Run `sudo dmidecode -t 17` and count how many memory slots are in use.
3. Run `sudo dmidecode -t bios -q` and find the BIOS release date.

## Going further

- Some values are also readable without `sudo` in the directory `/sys/class/dmi/id/`, for example `cat /sys/class/dmi/id/product_name`.
- `sudo dmidecode --dump-bin dmi.bin` saves the raw table. You can read it later, also on another machine, with `dmidecode --from-dump dmi.bin`.
- The tool `lshw` (not always installed) shows a hardware list that combines DMI data with information from the kernel.

## Related commands

- `lscpu`: shows details about the processor.
- `lspci`: lists PCI devices, such as graphics and network cards.
- `lsblk`: lists disks and partitions.
- `free`: shows how much memory is in use.
- `uname`: shows the kernel version and architecture.
