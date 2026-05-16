import os

# Ogrenci Adi Soyadi: Nihal Okumus
# Ogrenci Numarasi: 1220606011
# Odev Numarasi: 26
# Odev Adi: Disk Scheduling Simulator
# Tarih: 17.05.202

# Bir process, isletim sisteminde calisan programdir. Bu projede her disk istegi,
# bir process'in diskten veri okuma/yazma istegi gibi dusunulebilir.

# File system, dosyalarin diskte nasil saklandigini ve dizinler halinde nasil
# organize edildigini yoneten yapidir. Bu program input dosyasindan veri okuyup
# output dosyasina sonuc yazarak dosya sistemiyle etkilesir.

# Scheduling, isletim sisteminin isleri hangi sirayla calistiracagina veya
# kaynaklari hangi sirayla kullandiracagina karar vermesidir. Disk scheduling ise
# disk kafasinin gelen okuma/yazma isteklerini hangi sirayla karsilayacagini
# belirleyen algoritmalar butunudur.


def parse_input_file(file_path):
    """Read and validate the simulator input file."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Input file not found: {file_path}")

    values = {}

    with open(file_path, "r", encoding="utf-8") as input_file:
        for line_number, line in enumerate(input_file, start=1):
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            if "=" not in line:
                raise ValueError(f"Line {line_number} must use key=value format.")

            key, value = line.split("=", 1)
            values[key.strip().lower()] = value.strip()

    required_keys = {"start", "direction", "disk_size", "requests"}
    missing_keys = required_keys - values.keys()

    if missing_keys:
        raise ValueError(f"Missing required input values: {', '.join(sorted(missing_keys))}")

    try:
        start = int(values["start"])
        disk_size = int(values["disk_size"])
        requests = [int(item.strip()) for item in values["requests"].split(",") if item.strip()]
    except ValueError as error:
        raise ValueError("start, disk_size, and requests must contain numeric values.") from error

    direction = values["direction"].lower()

    validate_input(start, direction, disk_size, requests)

    return start, direction, disk_size, requests


def validate_input(start, direction, disk_size, requests):
    """Validate disk boundaries and request values."""
    if disk_size <= 0:
        raise ValueError("disk_size must be greater than 0.")

    if direction not in {"left", "right"}:
        raise ValueError("direction must be either 'left' or 'right'.")

    if not 0 <= start < disk_size:
        raise ValueError(f"start must be between 0 and {disk_size - 1}.")

    if not requests:
        raise ValueError("requests cannot be empty.")

    invalid_requests = [request for request in requests if request < 0 or request >= disk_size]

    if invalid_requests:
        raise ValueError(
            f"Requests out of disk range 0-{disk_size - 1}: {invalid_requests}"
        )


def total_head_movement(path):
    """Calculate total movement between all adjacent head positions."""
    return sum(abs(path[index] - path[index - 1]) for index in range(1, len(path)))


def fcfs(start, requests):
    """First Come First Served: process requests in their original order."""
    return [start] + requests[:]


def sstf(start, requests):
    """Shortest Seek Time First: always choose the closest pending request."""
    path = [start]
    current = start
    pending = requests[:]

    while pending:
        closest = min(pending, key=lambda request: (abs(request - current), request))
        path.append(closest)
        pending.remove(closest)
        current = closest

    return path

def scan(start, requests, disk_size, direction):
    """SCAN: bir yöne gider, disk sonuna ulaşınca geri döner."""
    path = [start]
    max_track = disk_size - 1

    left = sorted([request for request in requests if request < start], reverse=True)
    right = sorted([request for request in requests if request >= start])

    if direction == "right":
        path.extend(right)

        if left:
            if path[-1] != max_track:
                path.append(max_track)
            path.extend(left)
    else:
        path.extend(left)

        if right:
            if path[-1] != 0:
                path.append(0)
            path.extend(right)

    return path


def c_scan(start, requests, disk_size, direction):
    """C-SCAN: tek yönde gider, sona gelince başa sarar ve devam eder."""
    path = [start]
    max_track = disk_size - 1

    left_ascending = sorted([request for request in requests if request < start])
    left_descending = sorted([request for request in requests if request < start], reverse=True)
    right_ascending = sorted([request for request in requests if request >= start])
    right_descending = sorted([request for request in requests if request >= start], reverse=True)

    if direction == "right":
        path.extend(right_ascending)

        if left_ascending:
            if path[-1] != max_track:
                path.append(max_track)
            if path[-1] != 0:
                path.append(0)
            path.extend(left_ascending)
    else:
        path.extend(left_descending)

        if right_descending:
            if path[-1] != 0:
                path.append(0)
            if path[-1] != max_track:
                path.append(max_track)
            path.extend(right_descending)

    return path

def main():
    input_file = "input/requests.txt"
    output_file = "output/results.txt"

    try:
        start, direction, disk_size, requests = parse_input_file(input_file)

        fcfs_path = fcfs(start, requests)
        fcfs_movement = total_head_movement(fcfs_path)

        sstf_path = sstf(start, requests)
        sstf_movement = total_head_movement(sstf_path)

        scan_path = scan(start, requests, disk_size, direction)
        scan_movement = total_head_movement(scan_path)

        c_scan_path = c_scan(start, requests, disk_size, direction)
        c_scan_movement = total_head_movement(c_scan_path)

        result_text = (
            f"FCFS Path: {fcfs_path}\n"
            f"FCFS Total Head Movement: {fcfs_movement}\n\n"
            f"SSTF Path: {sstf_path}\n"
            f"SSTF Total Head Movement: {sstf_movement}\n\n"
            f"SCAN Path: {scan_path}\n"
            f"SCAN Total Head Movement: {scan_movement}\n\n"
            f"C-SCAN Path: {c_scan_path}\n"
            f"C-SCAN Total Head Movement: {c_scan_movement}\n\n"
            f"=== Karşılaştırma ===\n"
            f"FCFS: {fcfs_movement}\n"
            f"SSTF: {sstf_movement}\n"
            f"SCAN: {scan_movement}\n"
            f"C-SCAN: {c_scan_movement}"
        )

        print("=== Disk Scheduling Sonuçları ===")
        print(result_text)

        # Output klasörünün var olduğundan emin olmak için
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(result_text + "\n")
            
    except Exception as e:
        print(f"Hata: {e}")


if __name__ == "__main__":
    main()
