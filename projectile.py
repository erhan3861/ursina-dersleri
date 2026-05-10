from ursina import *

app = Ursina()

# --- DÜNYA AYARLARI ---
ground = Entity(model='plane', texture='grass', collider='box', scale=64)
EditorCamera() # Fare ile etrafa bakmanızı sağlar

# Fırlatılacak nesneleri takip etmek için bir liste
projectiles = []

def create_projectile(type='basketball'):
    if type == 'basketball':
        # Basketbol topu: Hafif ve turuncu
        ball = Entity(model='sphere', color=color.orange, scale=0.4, 
                      collider='sphere', position=(0, 1, 0))
        ball.velocity = Vec3(0, 10, 15) # Yukarı ve ileri hız
        ball.gravity = 15               # Yerçekimi etkisi
        
    else:
        # Gülle: Ağır, siyah ve daha hızlı fırlatılır
        ball = Entity(model='sphere', color=color.black, scale=0.7, 
                      collider='sphere', position=(0, 1, 0))
        ball.velocity = Vec3(0, 8, 25)
        ball.gravity = 25               # Daha ağır olduğu için daha hızlı düşer
        
    projectiles.append(ball)

def update():
    for p in projectiles:
        # Hız vektörünü konuma ekle
        p.position += p.velocity * time.dt
        
        # Yerçekimini hıza uygula (Y ekseninde yavaşlatma)
        p.velocity += Vec3(0, -p.gravity, 0) * time.dt
        
        # Yere çarpma kontrolü
        if p.y < 0.2:
            p.y = 0.2
            # Çarptığında enerjisinin bir kısmını kaybederek seker (Sürtünme/Sekme)
            p.velocity.y *= -0.5 
            p.velocity.x *= 0.9
            p.velocity.z *= 0.9
            
            # Eğer hızı çok azalmışsa hareketi durdur
            if abs(p.velocity.y) < 0.1:
                p.velocity = Vec3(0,0,0)

def input(key):
    if key == 'b': # 'B' tuşu Basketbol topu atar
        create_projectile('basketball')
    if key == 'c': # 'C' tuşu Cannon (Gülle) atar
        create_projectile('cannon')

Text(text='[B] - Basketbol Topu | [C] - Gulle', position=(-0.5, 0.4), scale=2)

app.run()
