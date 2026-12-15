import json,sys
k,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
W=json.load(open(f'/home/claude/v/tr/{k}_words.json'))
print(' '.join(f'{w[0]:.1f}:{w[2]}' for w in W if a<=w[0]<=b))
