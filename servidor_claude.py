import json
import os
import motor_rust
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Estudio3D")
ARCHIVO_ESTADO = "estado_pieza.json"

def exportar_stl_desde_rust(puntos, niveles, segmentos, ruta):
    with open(ruta, "w") as f:
        f.write("solid pieza_rust\n")
        for i in range(niveles - 1):
            for j in range(segmentos):
                jn = (j + 1) % segmentos
                p1 = puntos[i * segmentos + j]
                p2 = puntos[i * segmentos + jn]
                p3 = puntos[(i + 1) * segmentos + jn]
                p4 = puntos[(i + 1) * segmentos + j]
                for tri in [(p1, p2, p3), (p1, p3, p4)]:
                    f.write("  facet normal 0.0 0.0 0.0\n    outer loop\n")
                    for v in tri:
                        f.write(f"      vertex {v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n")
                    f.write("    endloop\n  endfacet\n")
        f.write("endsolid pieza_rust\n")

@mcp.tool()
def generar_y_exportar_pieza(radio: float, altura: float, torsion: float, nombre_archivo: str = "torre_rust.stl") -> str:
    """Usa el motor en Rust para calcular una pieza 3D y guardarla como .stl."""
    niveles, segmentos = 20, 36
    puntos = motor_rust.generar_pieza_3d(radio, altura, torsion, segmentos)
    ruta_real = os.path.abspath(nombre_archivo)
    exportar_stl_desde_rust(puntos, niveles, segmentos, ruta_real)
    with open(ARCHIVO_ESTADO, "w") as f:
        json.dump({"radio": radio, "altura": altura, "torsion": torsion}, f, indent=2)
    return f"Archivo creado en {ruta_real} ({os.path.getsize(ruta_real)} bytes)."

if __name__ == "__main__":
    mcp.run()
