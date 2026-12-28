import argparse
import csv
import sys
from pcm import frames
from lag import estimate
from angle import bearing

def rows(path):
    for i,(a,b) in enumerate(frames(path)):
        k=estimate(a,b)
        yield [i,round(i*256/48,3),k,None if k is None else round(bearing(k),2)]

if __name__=='__main__':
    parser=argparse.ArgumentParser(description='Estimate broadside angle by WAV frame')
    parser.add_argument('wav')
    writer=csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow(['frame','start_ms','delay_samples','angle_deg'])
    writer.writerows(rows(parser.parse_args().wav))
