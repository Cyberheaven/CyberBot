from sqlalchemy import Unicode, UnicodeText, String, MetaData
from sqlalchemy import Column, Integer
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Query, declarative_base, scoped_session


WINNINGPOINTS = 1



class bcolors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


engine = create_engine("sqlite:///test.db", echo=False, pool_size=20, max_overflow=20)
Session = sessionmaker(bind=engine)
s = scoped_session(Session)
Base = declarative_base()

class Leaderboard(Base):
    __tablename__ = "CH Leaderboard"
    def __init__(self,userid, username=None, points=None,guilds=None, wins=None, losses=None,plays=None):
        self.userid = userid
        self.username = username
        self.points = points
        self.wins = wins
        self.guilds = guilds
        self.losses = losses
        self.plays = plays
        Base.metadata.create_all(engine)
        
    id = Column(Integer(), primary_key=True)
    userid = Column(Unicode,unique=True,)
    username = Column(Unicode(),)
    guilds = Column(Unicode())
    points = Column(Integer())
    wins = Column(Integer())
    losses = Column(Integer())
    plays = Column(Integer())
    

    

q = Query(Leaderboard,s)

def exits(userid):
    exists = s.query(Leaderboard.id).filter_by(userid=userid).first()
    if exists is not None:
        return True
    else:
        return False
    
def findAll(term):
    listObj = q.filter_by(ip=term).all()
    return listObj

def test():
    return q.get(0)

def findbyindex(term):
    print(bcolors.WARNING + "Finding by index.." + bcolors.ENDC)
    listObj = q.filter_by(id=term).all()
    return listObj



def add(data):
    try:
        s.add(data)
        s.commit()
    except Exception as E:
        print(E)
        s.rollback()
        pass

def findall(mode=Leaderboard):
    return s.query(mode).all()  


def resetBoard(mode=Leaderboard):
    obj = s.query(mode).all()
    for i in obj:
        i.points = 0
    print(bcolors.OKGREEN + "ALL POINTS ARE RESET" + bcolors.ENDC)
    return


def givePoints(userid):
    obj = q.filter_by(userid=userid).first()
    obj.points = int(obj.points) + 1
    s.commit()
    print(bcolors.OKGREEN + "Database updated sucesfully" + bcolors.ENDC)

def takePoints(userid):
    obj = q.filter_by(userid=userid).first()
    obj.points = int(obj.points) - 1
    s.commit()
    print(bcolors.OKGREEN + "Database updated sucesfully" + bcolors.ENDC)

def play(userid, outcome:bool):
    obj = q.filter_by(userid=userid).first()
    if outcome == True:
        obj.wins = int(obj.wins) + 1
        s.commit()
        print(bcolors.OKGREEN + "Database updated sucesfully" + bcolors.ENDC)
        givePoints(userid=userid)

    elif outcome == False:
        obj.losses = int(obj.losses) + 1
        s.commit()
        print(bcolors.OKGREEN + "Database updated sucesfully" + bcolors.ENDC)
        takePoints(userid)

def updateTarget(target,username=None,keys=None):
    obj = q.filter_by(username=target).all()
    for i in obj:
        i.username = username
    s.commit()
    print(bcolors.OKGREEN + "Database updated sucesfully" + bcolors.ENDC)
    return

