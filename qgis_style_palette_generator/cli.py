# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Open Tool contributors
import argparse,json,sys
from pathlib import Path
from . import core
from .io import load_json,load_csv,save_json,save_csv,save_text,output_path

def parser():
    p=argparse.ArgumentParser(description='Generate an original categorized point-layer QML style from field values and a two-color palette.')
    p.add_argument("input",help="Local input file or directory; see README for the expected format.")
    p.add_argument("-o","--output",required=True,help="Output path; JSON/text tools accept - for stdout.")
    p.add_argument("--overwrite",action="store_true",help="Explicitly replace the requested output if it exists.")
    p.add_argument('--field',required=True,help='Exact point-layer attribute field.')
    p.add_argument('--start',default='#2563eb')
    p.add_argument('--end',default='#f59e0b')
    return p

def main(argv=None):
    p=parser();a=p.parse_args(argv)
    try:
        result=core.qml(load_json(a.input),a.field,a.start,a.end)
        save_text(result,a.output,a.overwrite)
        return 0
    except (OSError,ValueError,KeyError,TypeError) as exc:
        print("Error: "+str(exc),file=sys.stderr);return 2
