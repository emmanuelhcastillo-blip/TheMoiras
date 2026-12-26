extends Control
## TheMoiras — interfaz Godot: pega un tema, llama a la API local
## (app.py en http://127.0.0.1:8765) y muestra probabilidad e informe.
## Sin claves ni servicios pagos.

var tema: TextEdit
var salida: RichTextLabel
var http: HTTPRequest

func _ready() -> void:
	tema = TextEdit.new()
	tema.placeholder_text = "Pega cualquier noticia, tema o pregunta…"
	tema.custom_minimum_size = Vector2(680, 160)
	add_child(tema)
	var boton := Button.new()
	boton.text = "Hilar · Medir · Cortar"
	boton.position = Vector2(0, 180)
	boton.pressed.connect(_analizar)
	add_child(boton)
	salida = RichTextLabel.new()
	salida.position = Vector2(0, 240)
	salida.custom_minimum_size = Vector2(680, 900)
	add_child(salida)
	http = HTTPRequest.new()
	http.request_completed.connect(_respuesta)
	add_child(http)

func _analizar() -> void:
	var cuerpo := JSON.stringify({"tema": tema.text, "web": true})
	http.request("http://127.0.0.1:8765/api/analizar",
		["Content-Type: application/json"], HTTPClient.METHOD_POST, cuerpo)

func _respuesta(_r: int, codigo: int, _h: PackedStringArray, datos: PackedByteArray) -> void:
	if codigo != 200:
		salida.text = "Sin conexión con el motor local (app.py)."
		return
	var d: Dictionary = JSON.parse_string(datos.get_string_from_utf8())
	salida.text = d.get("informe", "Sin informe.")
