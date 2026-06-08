import sys
import qrcode
import qrcode.image.svg

def generate(data: str, output: str = "qr.svg"):
    factory = qrcode.image.svg.SvgPathImage
    img = qrcode.make(data, image_factory=factory)
    img.save(output)
    print(f"Saved: {output}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python generate.py <text> [output.svg]")
        sys.exit(1)
    data = sys.argv[1]
    output = sys.argv[2] if len(sys.argv) > 2 else "qr.svg"
    generate(data, output)
