#include <pybind11/pybind11.h>

#include "my_project.hpp"

namespace py = pybind11;

PYBIND11_MODULE(my_project_core, m) {
    py::class_<my_project::Calculator>(m, "Calculator")
        .def(py::init<>())
        .def("add", &my_project::Calculator::add)
        .def("subtract", &my_project::Calculator::subtract);
}
