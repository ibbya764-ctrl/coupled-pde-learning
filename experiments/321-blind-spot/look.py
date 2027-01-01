import pandas as pd,sys
pd.set_option('display.width',230);d=pd.read_csv(sys.argv[1]);d['who']=d.arm+d.tell.map({'raw':'','relation':'|relation','none':'|none'});O=list(d.who.unique())
for g in('known','unknown'):
    for c in('hit','healthy','first','lesson_own','lesson_raw','lesson_translated','lesson_relation'):print('\n',g,c);print(d[d.gains==g].groupby(['change','share','who'],sort=False)[c].mean().unstack()[O].round(2).to_string())
