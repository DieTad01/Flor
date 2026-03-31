## De la libreria manim uso todo y de numpy para coordenadas polares
## Son todo un relajo las coordenadas polares
from manim import *
import numpy as np
## Stroke es el contorno
## Fill el relleno

## No se si te gustara pero aqui vamos
class DibujarLirio(Scene): ## Scene es para crear el escenario
    def construct(self): ## Uso un constructor para mostrar todo

        def hojas(flip = 1): ## Si es -1 es de la izquierda y 1 es derecha (Plano cartesiano)
            ## x y z
            ## El z osea el ultimo no cambia porque es el centro de los petalos
            ## Los demas velos alternando
            p0 = np.array([0,           -1.0, 0])             ## Base (Esta en el mero tallo)
            p1 = np.array([flip * 1.2,  0.2, 0])     ## Estado 1
            p2 = np.array([flip * 1.5,  1.5, 0])     ## Estado 2
            p3 = np.array([flip * 0.2,  2.8, 0])     ## Punta
            ## Son puntos en el espacio como te explico tapia
            lado_ext = CubicBezier(p0, p1, p2, p3, color = GREEN_E, stroke_width = 4) ## CubicBezier hace una curva suave entre puntos
            lado_int = CubicBezier(
            p0,
            np.array([flip * 1.6,  0.5, 0]),
            np.array([flip * 2.0,  1.8, 0]),
            p3,
            color=GREEN_E, stroke_width = 4
            )
            return VGroup(lado_ext, lado_int)
        
        tallo = Line (
                ## DOWN UP son vectores
                start = DOWN * 3.5 , ## Empieza desde abajo
                end = ORIGIN, ## Termina a ese recorrido (Me falta experimentar)
                color = GREEN_E, ## Se puede cambiar de colores de verde
                stroke_width = 6,
            )
        
        hoja_derecha = hojas(flip = 1)
        hoja_izquierda = hojas(flip = -1)
        ## A media altura
        hoja_derecha.shift(DOWN * 1.0)
        hoja_izquierda.shift(DOWN * 1.0)
        
        def sepalo(angulo): ## El angulo hace una rotacion en 0, 120, 240 (Ayuda estoy leyendo de gringos)
            ## Esto me costo mucho entender porque es geometria analitica
            sepalo_shape = VMobject()
            ## Son puntos en para poder hacer el petalo y quedaria como poligono recto
            sepalo_shape.set_points_as_corners([
            
                np.array([ 0.0,  0.0, 0]),
                np.array([ 0.28, 0.3, 0]),   
                np.array([ 0.38, 1.0, 0]),   
                np.array([ 0.28, 1.7, 0]),   
                np.array([ 0.0,  2.0, 0]),  
                np.array([-0.28, 1.7, 0]),
                np.array([-0.38, 1.0, 0]),
                np.array([-0.28, 0.3, 0]),
                np.array([ 0.0,  0.0, 0]),
            
            ])
            sepalo_shape.make_smooth()   # Suaviza como en rhino
            sepalo_shape.set_fill(color=PURPLE, opacity = 0.88)
            sepalo_shape.set_stroke(color=PURPLE_E, width = 1.2)
            sepalo_shape.rotate(angulo * DEGREES) ## En degress angulos normales porque esta dificil
            return sepalo_shape
        
        ## Acuerdate que son vectores en grupo
        sepalos = VGroup(
            sepalo(0),
            sepalo(120),
            sepalo(240),
        )

        ## Son las lineas que definen a un sepalo
        def vena(angulo_deg):
            v = Line(
                start = np.array([0, 0.1, 0]),
                end = np.array([0, -1.8, 0]),
                color = YELLOW_E,
                stroke_width = 1.2,
            )
            v.rotate(angulo_deg * DEGREES)
            return v

        ## Para que ocupen los sepalos
        venas = VGroup(
            vena(0),
            vena(120),
            vena(240),
        )

        ## Ahora un petalo normal
        def standard(angulo):
            petal = VMobject()
            ## De nuevo coordenadas 
            petal.set_points_as_corners([
            
                np.array([ 0.0,  0.0, 0]),
                np.array([ 0.22, 0.9, 0]),
                np.array([ 0.0,  2.0, 0]),
                np.array([-0.22, 0.9, 0]),
                np.array([ 0.0,  0.0, 0]),
            
            ])
            ## Ya medio entiendo lo otro asi que copiar y pega aqui
            petal.make_smooth()
            petal.set_fill(color=BLUE_B, opacity = 0.82)
            petal.set_stroke(color=BLUE_E, width = 1.2)
            petal.rotate(angulo * DEGREES)
            return petal
        
        ## Acuerdate que no debe estar juntos con los otros
        ## Los otros empiezan del 0 separados por 120 y estos empiezan del 60
        standards = VGroup(
            standard(60),
            standard(180),
            standard(300),
        )

        ## Sera el pistilo
        centro = Circle(radius = 0.16, color = YELLOW, fill_opacity = 1)
        centro.set_stroke(YELLOW_E, width = 2)

        # Mover todo a posición centrada
        ## Junto todos los vectores
        sepalos.move_to(UP * 0.2)   # sépalos quedan abajo del centro
        venas.move_to(UP * 0.2)     # venas siguen a los sépalos
        standards.move_to(UP * 0.2) # pétalos erectos quedan ARRIBA
        centro.move_to(UP * 0.2)    # pistilo entre ambos grupos
        flor = VGroup(sepalos, venas, standards, centro)
        ##flor.move_to(UP * 1.2)
        ##hoja_derecha.shift(DOWN * 0.2)
        ##hoja_izquierda.shift(DOWN * 0.2)

        ## Aqui viene lo chido
        # 1. Tallo crece desde abajo
        self.play(GrowFromPoint(tallo, tallo.get_start()), run_time = 1.2)

        # 2. Hojas aparecen
        self.play(
            Create(hoja_derecha),
            Create(hoja_izquierda),
            run_time = 1.0
        )

        # 3. Sépalos se despliegan
        self.play(
            ## Empieza todo
            LaggedStart(
                ## Se dentendra hasta que ya no tenga espacio osea los 3
                *[GrowFromCenter(s) for s in sepalos],
                lag_ratio = 0.35
            ),
            run_time = 1.5,
        )

        # 4. Venación aparece
        self.play(
            LaggedStart(
                *[Create(v) for v in venas],
                lag_ratio=0.25,
            ),
            run_time=0.9,
        )

        # 5. Pétalos erectos se abren
        self.play(
            LaggedStart(
                *[GrowFromCenter(p) for p in standards],
                lag_ratio=0.35,
            ),
            run_time=1.2,
        )

        # 6. Centro aparece
        self.play(FadeIn(centro, scale = 0.4), run_time = 0.5)

        # 7. Rotación suave final para mostrar la flor
        self.play(
            Rotate(flor, angle = PI / 8, rate_func=there_and_back, run_time = 2.0)
        )

        ## Que todo corra a ese tiempo
        self.wait(1.5)