class Settings:
	""" Clase para guardar toda la configuracion de Alien invasion"""

	def __init__(self):
		""" Inicializa la configuración del juego"""
		#Configuración de la pantalla
		self.screen_width = 1200
		self.screen_height = 800
		self.bg_color = (230, 230, 230)

		#Configuración de la nave
		self.ship_limit = 3

		#Configuración de las balas
		self.bullet_width = 3
		self.bullet_height = 15
		self.bullet_color = (255, 0, 0)
		self.bullets_allowed = 3

		#Configuración del alien
		self.fleet_drop_speed = 10

		#Rapidez con la que se acelera el juego
		self.speedup_scale = 1.1

		#Lo rapido que aumenta el valor de los puntos 
		self.score_scale = 1.5

		self.initialize_dynamic_settings()

	def initialize_dynamic_settings(self):
		"""Inicializa las configuraciones dinamicas"""
		self.ship_speed = 0.5
		self.bullet_speed = 1.0
		self.alien_speed = 0.1

		#fleet direction 1 es derecha, -1 izquierda
		self.fleet_direction = 1

		#Puntuacion
		self.alien_points=50

	def increase_speed(self):
		"""Incrementa las configuraciones de velocidad"""
		self.ship_speed *= self.speedup_scale
		self.bullet_speed *= self.speedup_scale
		self.alien_speed *= self.speedup_scale

		self.alien_points = int(self.alien_points * self.score_scale)