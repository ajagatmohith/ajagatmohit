"""Create local GIF assets with Pillow; no external services required."""
from PIL import Image, ImageDraw, ImageFont
import math
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
A = BASE / 'assets'; A.mkdir(exist_ok=True)
W=1120
BG='#0a1120'; PANEL='#101d30'; LINE='#263c51'; WHITE='#f2f7ff'; MUTED='#a1b4c8'; TEAL='#62e8d1'; BLUE='#7aabff'; LILAC='#baadff'
PATH='/usr/share/fonts/truetype/dejavu/'
def font(size, kind='regular'):
    choices={'regular':'DejaVuSans.ttf','bold':'DejaVuSans-Bold.ttf','mono':'DejaVuSansMono.ttf'}
    try: return ImageFont.truetype(PATH+choices[kind],size)
    except OSError: return ImageFont.truetype(choices[kind],size)
def txt(d,x,y,s,size=17,fill=WHITE,kind='regular',anchor=None):
    d.text((x,y),s,font=font(size,kind),fill=fill,anchor=anchor)
def rect(d,xy,fill=PANEL,outline=LINE,r=10,width=1): d.rounded_rectangle(xy,r,fill=fill,outline=outline,width=width)
def line(d, pts, color=LINE,width=2): d.line(pts, fill=color, width=width, joint='curve')
def pulse(d,x,y,t,c=TEAL):
    r=4+2*(1+math.sin(t*2*math.pi))/2
    d.ellipse((x-r-3,y-r-3,x+r+3,y+r+3),fill='#244852')
    d.ellipse((x-r,y-r,x+r,y+r),fill=c)
def traveling(d,points,t,c=TEAL):
    distances=[math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(points,points[1:])]
    pos=(t%1)*sum(distances)
    for (a,b),length in zip(zip(points,points[1:]),distances):
        if pos<=length:
            q=pos/max(length,1); pulse(d,a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q,t,c);return
        pos-=length
def canvas(h):
    im=Image.new('RGB',(W,h),BG); d=ImageDraw.Draw(im)
    for x in range(0,W,28): line(d,[(x,0),(x,h)],'#111c2b',1)
    for y in range(0,h,28): line(d,[(0,y),(W,y)],'#111c2b',1)
    rect(d,(8,8,W-9,h-9),BG,'#2b4158',15)
    return im,d
def tag(d,x,y,s,color=TEAL):
    txt(d,x,y,s,13,color,'mono')
def header(d,label,title,subtitle):
    tag(d,32,25,label);txt(d,32,48,title,29,WHITE,'bold');txt(d,32,90,subtitle,16,MUTED)
def foot(d,h,text):
    line(d,[(32,h-40),(W-32,h-40)],LINE,1)
    txt(d,32,h-29,text,12,MUTED,'mono')
def node(d,x,y,w,h,label,sub,color=TEAL):
    rect(d,(x,y,x+w,y+h),PANEL,LINE,9)
    d.rectangle((x+1,y+13,x+4,y+h-13),fill=color)
    size=18
    while d.textlength(label,font=font(size,'bold'))>w-26 and size>13: size-=1
    txt(d,x+14,y+14,label,size,WHITE,'bold')
    txt(d,x+14,y+44,sub,12,MUTED)
def hero(t):
    im,d=canvas(340)
    tag(d,38,32,'DATA ENGINEERING / AI INFRASTRUCTURE')
    txt(d,38,60,'JAGAT MOHITH',43,WHITE,'bold')
    txt(d,38,110,'ANDHAVARAPU',43,WHITE,'bold')
    txt(d,40,172,'Data Engineer  •  Cloud Lakehouse  •  RAG Systems',19,TEAL)
    txt(d,40,203,'Python  /  PySpark  /  AWS  /  Databricks  /  Snowflake',15,MUTED,'mono')
    line(d,[(40,241),(657,241)],LINE,1)
    for x,num,lab in [(40,'500 GB','DAILY PROCESSING'),(255,'10×','ANALYTICS SPEED'),(470,'40%','LESS MANUAL REVIEW')]:
        txt(d,x,254,num,29,WHITE,'bold');tag(d,x,295,lab)
    # Infrastructure schematic
    rect(d,(704,28,1086,312),'#0e192a','#375368',13)
    tag(d,724,45,'DATA PLATFORM / CONCEPT VIEW')
    for i,(a,b,c) in enumerate([('INGEST','Python · Kafka',TEAL),('LAKEHOUSE','Spark · Delta Lake',BLUE),('RETRIEVE','Pinecone · RAG',LILAC)]):
        y=78+72*i; node(d,760,y,296,60,a,b,c)
    line(d,[(737,107),(737,251)],'#487586',2)
    for y in (107,179,251): line(d,[(737,y),(759,y)],'#487586',2)
    traveling(d,[(737,107),(737,251),(759,251)],t)
    traveling(d,[(737,107),(737,179),(759,179)],(t+.4)%1,BLUE)
    for k in range(3):
        q=(t+k/3)%1; pulse(d,730+q*324,292,q,TEAL)
    return im
def lakehouse(t):
    h=320; im,d=canvas(h)
    header(d,'LAKEHOUSE / DATA FLOW','From raw events to reliable analytics','Conceptual architecture • batch and streaming patterns')
    nodes=[(35,'Sources','Docs + events',TEAL),(250,'Ingestion','Kafka / Airflow',TEAL),(465,'Lakehouse','Spark / Delta',BLUE),(680,'Validation','dbt / schemas',BLUE),(895,'Consumers','BI / AI',LILAC)]
    for x,a,b,c in nodes: node(d,x,151,190,72,a,b,c)
    for i in range(4):
        x=nodes[i][0]+190; x2=nodes[i+1][0]
        line(d,[(x,187),(x2,187)],'#467986',2)
        traveling(d,[(x,187),(x2,187)],(t*1.0+i*.23)%1,TEAL)
    for i,(x,_,_,c) in enumerate(nodes):
        d.ellipse((x+11,236,x+19,244),fill=c)
        txt(d,x+28,231,['Extract','Orchestrate','Transform','Check quality','Serve'][i],13,MUTED)
    foot(d,h,'Illustrative data engineering workflow  |  Not connected to live systems')
    return im
def rag(t):
    h=352; im,d=canvas(h)
    header(d,'AI DATA INFRASTRUCTURE / RAG','Grounded retrieval starts with data','Conceptual document-processing and evaluation workflow')
    stages=[(35,'Document ingest','AWS S3 / Glue',TEAL),(250,'Chunk + embed','Python / LlamaIndex',TEAL),(465,'Vector index','Pinecone',BLUE),(680,'Retrieve context','Semantic search',BLUE),(895,'RAG evaluation','Relevance / quality',LILAC)]
    for x,a,b,c in stages: node(d,x,139,190,72,a,b,c)
    for i in range(4):
        x=stages[i][0]+190; x2=stages[i+1][0]
        line(d,[(x,175),(x2,175)],'#467986',2)
        traveling(d,[(x,175),(x2,175)],(t+i*.21)%1,TEAL)
    points=[(990,211),(990,263),(345,263),(345,211)]
    line(d,points,'#725faf',2)
    traveling(d,points,(t+.2)%1,LILAC)
    rect(d,(548,245,775,280),'#1b1a35','#725faf',7)
    txt(d,661,263,'QUALITY FEEDBACK LOOP',12,LILAC,'mono',anchor='mm')
    foot(d,h,'Illustrative project pattern  |  Evaluation feedback supports retrieval quality')
    return im
def save(fn,name):
    imgs=[fn(i/36).quantize(colors=128,method=Image.Quantize.MEDIANCUT) for i in range(36)]
    imgs[0].save(A/name,save_all=True,append_images=imgs[1:],duration=110,loop=0,optimize=True,disposal=1)
    fn(0).save(A/(name.replace('.gif','-still.png')),optimize=True)
for fn,name in [(hero,'hero.gif'),(lakehouse,'lakehouse-flow.gif'),(rag,'rag-evaluation.gif')]: save(fn,name)
