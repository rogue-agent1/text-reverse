#!/usr/bin/env python3
"""text_reverse - Text reversal."""
import sys,argparse,json
def main():
    p=argparse.ArgumentParser(description="Text reverser")
    p.add_argument("text")
    p.add_argument("--mode",choices=["chars","words","lines","sentences"],default="chars")
    args=p.parse_args()
    if args.mode=="chars":r=args.text[::-1]
    elif args.mode=="words":r=" ".join(args.text.split()[::-1])
    elif args.mode=="lines":r="\n".join(args.text.splitlines()[::-1])
    elif args.mode=="sentences":
        import re;sents=re.split(r"(?<=[.!?])\s+",args.text);r=" ".join(sents[::-1])
    print(json.dumps({"input":args.text,"mode":args.mode,"reversed":r}))
if __name__=="__main__":main()
