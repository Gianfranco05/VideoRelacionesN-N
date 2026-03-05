from sqlmodel import Session, select
from app.modules.hero.models import Hero, HeroTeamLink
from app.modules.team.models import Team

# Función para AGREGAR al equipo [cite: 258, 259]
def add_hero_to_team(session: Session, hero_id: int, team_id: int):
    hero = session.get(Hero, hero_id) # [cite: 260]
    team = session.get(Team, team_id) # [cite: 261]
    if not hero or not team: 
        return None # [cite: 262]
    
    # Evitar duplicados [cite: 263]
    existing = session.exec(
        select(HeroTeamLink).where(
            HeroTeamLink.hero_id == hero_id, # [cite: 268]
            HeroTeamLink.team_id == team_id  # [cite: 269]
        )
    ).first() # [cite: 270]
    
    if not existing: # [cite: 271]
        link = HeroTeamLink(hero_id=hero_id, team_id=team_id) # [cite: 272]
        session.add(link)
        session.commit() # [cite: 273]
        
    return session.get(Hero, hero_id) # [cite: 274]

# Función para QUITAR del equipo [cite: 275]
def remove_hero_from_team(session: Session, hero_id: int, team_id: int):
    link = session.exec(
        select(HeroTeamLink).where(
            HeroTeamLink.hero_id == hero_id, # [cite: 277]
            HeroTeamLink.team_id == team_id  # [cite: 278]
        )
    ).first() # [cite: 276]
    
    if not link: 
        return None # [cite: 279]
        
    session.delete(link) # [cite: 280]
    session.commit() # [cite: 281]
    return session.get(Hero, hero_id) # [cite: 282]