import socket
import threading
from queue import Queue

# Number of threads
THREADS = 100

# Timeout for socket
TIMEOUT = 1

# Queue for tasks
queue = Queue()

# Lock for clean printing
print_lock = threading.Lock()


def scan_port(ip, port):
    """Scan a single port on a given IP"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(TIMEOUT)
        result = sock.connect_ex((ip, port))

        with print_lock:
            if result == 0:
                print(f"[OPEN]  {ip}:{port}")
            else:
                print(f"[CLOSED] {ip}:{port}")

        sock.close()
    except Exception as e:
        with print_lock:
            print(f"[ERROR] {ip}:{port} -> {e}")


def worker():
    """Thread worker function"""
    while True:
        ip, port = queue.get()
        scan_port(ip, port)
        queue.task_done()


def start_threads():
    """Start worker threads"""
    for _ in range(THREADS):
        t = threading.Thread(target=worker)
        t.daemon = True
        t.start()


def add_tasks(ips, ports):
    """Add scan tasks to queue"""
    for ip in ips:
        for port in ports:
            queue.put((ip, port))


def main():
    print("=== Python Port Scanner ===")

    # Input IPs (comma separated)
    ip_input = input("Enter IP(s) (comma separated): ")
    ips = [ip.strip() for ip in ip_input.split(",")]

    # Input port range
    start_port = int(input("Start Port: "))
    end_port = int(input("End Port: "))

    ports = range(start_port, end_port + 1)

    print(f"\nScanning {len(ips)} IP(s) from port {start_port} to {end_port}...\n")

    # Start threads
    start_threads()

    # Add tasks
    add_tasks(ips, ports)

    # Wait for completion
    queue.join()

    print("\n✅ Scanning Completed!")


if __name__ == "__main__":
    main()
