from django.db import models

class Evaluacion(models.Model):
    # Datos del alumno (tomados de la cabecera del PDF)
    nombre_alumno = models.CharField(max_length=100, verbose_name="Nombre del alumno")
    grado = models.CharField(max_length=50, verbose_name="Curso")
    edad = models.IntegerField(blank=True, null=True)
    
    # Datos del tutor y contacto
    email_tutor = models.EmailField()
    relacion = models.CharField(max_length=50)
    
    # Resultados Globales
    fecha_evaluacion = models.DateTimeField(auto_now_add=True)
    nivel_riesgo = models.CharField(max_length=100, blank=True, null=True, verbose_name="Diagnóstico (Ej. Sin riesgo)")

    def __str__(self):
        return f"Evaluación de {self.nombre_alumno} - {self.fecha_evaluacion.strftime('%d/%m/%Y')}"


class MetricaHabilidad(models.Model):
    evaluacion = models.ForeignKey(Evaluacion, on_delete=models.CASCADE, related_name="habilidades")
    
    # Bloque principal (Ej: "Aritmética" o "Reconocimiento de cantidades")
    categoria = models.CharField(max_length=100)
    
    # Ejercicio/Habilidad específica (Ej: "Subitización", "Suma", "Conteo")
    habilidad = models.CharField(max_length=100)
    
    # Las dos variables principales del test en percentiles (0 al 100)
    precision = models.IntegerField(default=0, verbose_name="Precisión")
    velocidad = models.IntegerField(default=0, verbose_name="Velocidad (Latencia)")

    def __str__(self):
        return f"{self.habilidad} ({self.categoria}) - {self.evaluacion.nombre_alumno}"