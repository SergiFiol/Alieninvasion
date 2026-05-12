class GameStats:
	"""Sigue las estadisticas de Alien invasion"""

	def __init__(self, ai_game):
		"""Inicializa estadisticas"""
		self.settings = ai_game.settings
		self.reset_stats()

		#Inicia el juego en estado inactivo
		self.game_active = False

		#La puntuacion mas alta no deberia restablecerse nunca
		self.high_score = 0

	def reset_stats(self):
		"""Inicializa las estadisticas que pueden cambiar durante el juego"""
		self.ships_left = self.settings.ship_limit
		self.score = 0
		self.level = 1