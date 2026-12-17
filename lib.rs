use pyo3::prelude::*;
use std::f32::consts::PI;

#[pyfunction]
fn generar_pieza_3d(radio_base: f32, altura: f32, torsion: f32, segmentos: usize) -> Vec<[f32; 3]> {
    let mut vertices = Vec::with_capacity(segmentos * 20);
    let niveles = 20;

    for i in 0..niveles {
        let progreso = i as f32 / (niveles - 1) as f32;
        let y = (progreso - 0.5) * altura;
        let angulo_extra = progreso * torsion;
        let radio_actual = radio_base * (1.0 + 0.25 * (progreso * PI * 2.0).sin());

        for j in 0..segmentos {
            let angulo = (j as f32 / segmentos as f32) * 2.0 * PI + angulo_extra;
            let x = radio_actual * angulo.cos();
            let z = radio_actual * angulo.sin();
            vertices.push([x, y, z]);
        }
    }
    vertices
}

#[pymodule]
fn motor_rust(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(generar_pieza_3d, m)?)?;
    Ok(())
}
