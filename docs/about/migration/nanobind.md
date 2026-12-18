# Migrating after the switch to nanobind

## Overview

Scipp's Python bindings were re-implemented using [nanobind](https://nanobind.readthedocs.io/) (previously [pybind11](https://pybind11.readthedocs.io/)).

## Functions and methods

Functions and methods implemented in C++ are nanobind objects instead of built-in functions.
Repeated access to a bound method produces distinct method objects that compare unequal, for example `var.copy == var.copy` returns `False`.
They cannot be pickled or copied. Pickle the Scipp object and retrieve the method on the restored instance.

## Initialization

A second call to `__init__` on an initialized instance raises `TypeError`.
Subclasses that return a cached instance from `__new__` should call the base initializer only once, or cache instances in a factory.

Subclasses of C++ types no longer fail on construction if they forget to call
`super().__init__`.
Instead, they fail on first use.

## Iterators

Iterators over Scipp objects do not support `weakref.ref`.

Mapping iterators (over `Coords`, `Masks`, or `Dataset`) return shallow copies of the values.
This means that mappings of data arrays cannot be modified via iterators.

## Interpreter shutdown

If Scipp objects are still alive when the interpreter exits, nanobind reports them as leaked on stderr.
This happens, for example, when a daemon thread holds them, or in a pytest run that executes a Hypothesis test and has Scipp objects in `pytest.mark.parametrize` or `@example` arguments.
See the `testing guide <../../reference/testing.rst>`_.

## Boolean scalars

A boolean scalar created from a float, for example with `sc.scalar(0.5, dtype=bool)`, takes the truth value of the float, as `sc.array` and NumPy do.
Previously, the float was truncated to an integer, so `0.5` gave `False`, and NaN and infinity raised an error.

## Element indexing

`values` that are not NumPy arrays, such as those of string or object variables, raise `IndexError` for any out-of-range index.
Negative indices count from the end when assigning, as they do when reading.
Previously, assigning with a negative or out-of-range index, or reading with a negative index beyond the start, accessed elements outside the view or memory outside the array.
