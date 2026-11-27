import argparse
import webbrowser

def main():
    # 1. Inisialisasi parser untuk menangkap argumen terminal
    parser = argparse.ArgumentParser(
        prog="valdo",
        description="Custom CLI tool sederhana untuk memproses target."
    )

    # 2. Argumen wajib (contoh: valdo google.com)
    parser.add_argument(
        "target",
        help="Nama domain atau URL target (contoh: google.com)"
    )

    # 3. Argumen opsional / flag (contoh: -o atau --open)
    parser.add_argument(
        "-o", "--open",
        action="store_true",
        help="Buka target langsung di browser default"
    )

    # 4. Membaca input yang diketik user di terminal
    args = parser.parse_args()
    url = args.target if args.target.startswith("http") else f"https://{args.target}"

    print(f"[*] Target diterima : {args.target}")
    print(f"[*] Format URL      : {url}")

    # 5. Eksekusi jika user menambahkan flag --open
    if args.open:
        print(f"[+] Membuka {url} di browser...")
        webbrowser.open(url)

if __name__ == "__main__":
    main()