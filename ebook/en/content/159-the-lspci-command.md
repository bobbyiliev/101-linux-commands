# The `lspci` command

The `lspci` command lists the PCI devices in your computer, such as the graphics card, network card, sound card and storage controllers.

## What it does

PCI and PCI Express are the connections (buses) that link most internal hardware to the processor. `lspci` lists every device it finds on these buses, one per line, with its address, type and name.

Use `lspci` to find out which graphics or network card a machine has, to check whether Linux sees a new card, or to find out which driver a device uses. This is often the first step when a device does not work.

With no options, `lspci` prints one short line per device. `lspci` is part of the `pciutils` package. If it is missing, install it with `sudo apt install pciutils` on Ubuntu and Debian, or `sudo dnf install pciutils` on Fedora and RHEL. You can run it as a normal user, but some details need `sudo`.

## Syntax

```bash
lspci [OPTIONS]
```

- `OPTIONS` choose how much detail to show and which devices to list. With no options, `lspci` lists all devices in short form.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-k` | | Shows the kernel driver that each device uses |
| `-v` | | Shows more details. Use `-vv` or `-vvv` for even more |
| `-nn` | | Shows the names and the numeric vendor and device IDs |
| `-n` | | Shows only the numeric IDs, without names |
| `-s SLOT` | | Shows only the device at address `SLOT`, for example `-s 00:02.0` |
| `-d VENDOR:DEVICE` | | Shows only devices with these IDs, for example `-d 10de:` for all NVIDIA devices |
| `-t` | | Shows the devices as a tree |
| `-D` | | Always shows the domain number in the address |
| `-mm` | | Prints output in a format for scripts |
| `-x` | | Shows a hex dump of the start of the configuration space |

## Examples

### 1. List all PCI devices

```bash
lspci
```

Example output:

```text
00:00.0 Host bridge: Intel Corporation Comet Lake-U v1 4c Host Bridge/DRAM Controller (rev 0c)
00:02.0 VGA compatible controller: Intel Corporation CometLake-U GT2 [UHD Graphics] (rev 02)
00:14.0 USB controller: Intel Corporation Comet Lake PCH-LP USB 3.1 xHCI Host Controller
00:14.3 Network controller: Intel Corporation Comet Lake PCH-LP CNVi WiFi
00:17.0 SATA controller: Intel Corporation Comet Lake SATA AHCI Controller
00:1f.3 Audio device: Intel Corporation Comet Lake PCH-LP cAVS
02:00.0 Non-Volatile memory controller: Samsung Electronics Co Ltd NVMe SSD Controller SM981/PM981/PM983
```

Each line has three parts:

1. The address in the form `bus:device.function`, such as `00:02.0`.
2. The device class, such as `VGA compatible controller` (a graphics card) or `Network controller`.
3. The vendor and the device name.

### 2. Find the graphics card

```bash
lspci | grep -i -E 'vga|3d|display'
```

Example output:

```text
00:02.0 VGA compatible controller: Intel Corporation CometLake-U GT2 [UHD Graphics] (rev 02)
```

`grep -i` ignores upper and lower case. Some graphics cards appear as `3D controller` or `Display controller`, so the pattern looks for all three.

### 3. Find the network cards

```bash
lspci | grep -i -E 'network|ethernet'
```

`Ethernet controller` is a wired network card, and `Network controller` is usually a Wi-Fi card.

### 4. See which driver a device uses

```bash
lspci -k -s 00:02.0
```

Example output:

```text
00:02.0 VGA compatible controller: Intel Corporation CometLake-U GT2 [UHD Graphics] (rev 02)
	Subsystem: Dell CometLake-U GT2 [UHD Graphics]
	Kernel driver in use: i915
	Kernel modules: i915
```

`Kernel driver in use` is the driver that runs the device now. If this line is missing, no driver is loaded and the device does not work. `Kernel modules` lists the drivers that can handle it.

### 5. Show the numeric IDs

```bash
lspci -nn -s 00:14.3
```

Example output:

```text
00:14.3 Network controller [0280]: Intel Corporation Comet Lake PCH-LP CNVi WiFi [8086:02f0]
```

`[8086:02f0]` is the vendor ID and the device ID. `8086` is Intel. Search the web for these IDs when you look for a driver. They are more exact than the name.

### 6. Show all devices from one vendor

```bash
lspci -d 10de:
```

This lists only NVIDIA devices (vendor ID `10de`). Other common vendor IDs are `8086` for Intel, `1002` for AMD graphics and `10ec` for Realtek.

### 7. Show the devices as a tree

```bash
lspci -tv
```

Example output:

```text
-[0000:00]-+-00.0  Intel Corporation Comet Lake-U v1 4c Host Bridge/DRAM Controller
           +-02.0  Intel Corporation CometLake-U GT2 [UHD Graphics]
           +-14.0  Intel Corporation Comet Lake PCH-LP USB 3.1 xHCI Host Controller
           +-1d.0-[02]----00.0  Samsung Electronics Co Ltd NVMe SSD Controller SM981/PM981/PM983
```

The tree shows which bridges the devices are connected to. Here, the NVMe disk is behind the bridge at `1d.0`.

### 8. Show full details of one device

```bash
sudo lspci -vv -s 02:00.0
```

This prints everything `lspci` knows about the device, including the PCI Express link speed (`LnkSta`). Without `sudo`, some lines show `<access denied>`.

## Tips and common mistakes

- If a new card does not appear in `lspci`, Linux cannot see it. Check that it is seated correctly and enabled in the BIOS or UEFI settings.
- If a device shows `Device 1234` or a number instead of a name, the device database is too old. Run `sudo update-pciids` to download a new one.
- `lspci` lists only PCI devices. USB devices, such as a mouse or a USB Wi-Fi stick, are not included. Use `lsusb` for them.
- In a virtual machine, `lspci` shows the virtual devices that the hypervisor provides, such as `Red Hat, Inc. Virtio network device`.

## Try it yourself

1. Run `lspci` and find your graphics card and your network card.
2. Run `lspci -k` and find the driver in use for your network card.
3. Run `lspci -nn | grep -i audio` to see the IDs of your sound device.

## Going further

- `lspci -mm` and `lspci -vmm` print output in a fixed format for scripts.
- `-x`, `-xxx` and `-xxxx` show hex dumps of the configuration space. These are only useful for driver development. `-xxx` and `-xxxx` need root.
- The device names come from the file `pci.ids`, which `update-pciids` keeps up to date.

## Related commands

- `lsusb`: lists USB devices.
- `lsblk`: lists disks and partitions.
- `lscpu`: shows details about the processor.
- `lsmod`: lists the kernel modules (drivers) that are loaded.
- `dmidecode`: shows hardware details from the BIOS, such as the model and the memory modules.
