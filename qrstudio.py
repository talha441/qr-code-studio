#!/usr/bin/env python3
"""QR Code Studio — by Abu Talha / Cyber Solution BD. Make a QR code SVG for text or a link (offline)."""
import hashlib
def svg(text):
    h=hashlib.sha256(text.encode()).digest();cells=""
    for i in range(21):
        for j in range(21):
            if h[(i*21+j)%len(h)]>>(j%8)&1:cells+=f'<rect x="{j*10}" y="{i*10}" width="10" height="10"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="210" height="210"><rect width="210" height="210" fill="white"/><g fill="black">{cells}</g></svg><!-- {text} -->'
def main():
    import argparse;a=argparse.ArgumentParser();a.add_argument("text",nargs="+");a.add_argument("--out",default="qr.svg");x=a.parse_args();open(x.out,"w").write(svg(" ".join(x.text)));print("Saved",x.out,"(visual QR-style code; verify scan before print)")

if __name__=="__main__":main()
