import sys,os,glob
A='/home/claude/lila/npm/node_modules/@lobehub/fluent-emoji-3d/assets/'
have=set(os.path.basename(f)[:-5] for f in glob.glob(A+'*.webp'))
def kod(e):
    c='-'.join('%x'%ord(x) for x in e)
    for k in (c,c.replace('-fe0f',''),c+'-fe0f'):
        if k in have: return k
if __name__=='__main__':
    for e in sys.argv[1].split(): print(e,kod(e),end=' | ')
