#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# type: ignore

# Compiled with Coconut version 3.4.0-post_dev144

"""Built-in Coconut utilities."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev144', '39', True)
_coconut_own_path = _coconut_sys.path.pop(0) if _coconut_sys.path and _coconut_sys.path[0] == _coconut_os.path.dirname(_coconut_os.path.abspath(__file__)) else None
try:
    __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
except NameError:
    pass
else:
    if __file__ and '__coconut_cache__' in __file__:
        _coconut_file_comps = []
        while __file__:
            __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
            if not _coconut_file_comp:
                _coconut_file_comps.append(__file__)
                break
            if _coconut_file_comp != '__coconut_cache__':
                _coconut_file_comps.append(_coconut_file_comp)
        __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))
_coconut_cached__coconut__ = _coconut_sys.modules.get('_coconut_cached__coconut__', _coconut_sys.modules.get('__coconut__'))

import functools as _coconut_functools
_coconut_getattr = getattr
def _coconut_wraps(base_func):
    def wrap(new_func):
        new_func_module = _coconut_getattr(new_func, "__module__")
        _coconut_functools.update_wrapper(new_func, base_func)
        if new_func_module is not None:
            new_func.__module__ = new_func_module
        return new_func
    return wrap
from builtins import dict, map, super, zip, filter, reversed, enumerate, min, max, isinstance, issubclass
py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_min, py_max, py_round, py_isinstance, py_issubclass = bytes, chr, dict, hex, input, int, map, object, oct, open, print, range, str, super, zip, filter, reversed, enumerate, repr, min, max, round, isinstance, issubclass
_coconut_py_str, _coconut_py_super, _coconut_py_dict, _coconut_py_min, _coconut_py_max, _coconut_py_isinstance, _coconut_py_issubclass, _coconut_type = str, super, dict, min, max, isinstance, issubclass, type
exec("_coconut_exec = exec")
class _coconut_partial(_coconut_functools.partial):
    if "__init__" in _coconut_functools.partial.__dict__:  # PyPy's has to be called
        def __new__(_coconut_cls, *args, **kwargs):
            self = _coconut_functools.partial.__new__(_coconut_cls, *args, **kwargs)
            self.__name__ = _coconut.getattr(args[0] if args else self.func, "__name__", None)
            return self
    else:  # much faster than overriding __new__
        def __init__(_coconut_self, *args, **kwargs):
            _coconut_self.__name__ = _coconut.getattr(args[0], "__name__", None)
    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return _coconut.types.MethodType(self, obj)
    @property
    def __signature__(self):
        return _coconut.inspect.signature(_coconut_functools.partial(self.func, *self.args, **self.keywords))
    def __repr__(self):
        return "functools.partial({0})".format(", ".join([_coconut.repr(self.func)] + [_coconut.repr(a) for a in self.args] + ["{0}={1}".format(k, _coconut.repr(v)) for k, v in self.keywords.items()]))
py_breakpoint = breakpoint
py_sum, py_pow = _coconut_py_sum, _coconut_py_pow = sum, pow
if _coconut_sys.version_info < (3, 10):
    class _coconut_anext_awaitable(object):
        # what anext returns when it's given a default
        __slots__ = ("awaitable", "default", "iterator")
        def __init__(self, awaitable, default):
            self.awaitable = awaitable
            self.default = default
            self.iterator = None
        def _coconut_call(self, name, *args):
            if self.iterator is None:
                await_method = _coconut.getattr(_coconut_type(self.awaitable), "__await__", None)
                # (what @types.coroutine gives, and, on Python 2, any generator, doesn't have __await__)
                self.iterator = _coconut.iter(self.awaitable) if await_method is None else await_method(self.awaitable)
            try:
                return _coconut.next(self.iterator) if name is None else _coconut.getattr(self.iterator, name)(*args)
            except _coconut.StopAsyncIteration:
                raise _coconut.StopIteration(self.default)
        def __await__(self):
            return self
        def __iter__(self):
            return self
        def __next__(self):
            return self._coconut_call(None)
        next = __next__
        def send(self, value):
            return self._coconut_call(None) if value is None else self._coconut_call("send", value)
        def throw(self, *args):
            return self._coconut_call("throw", *args)
        def close(self):
            return self._coconut_call("close")
    def anext(async_iterator, *default):
        """Return the next item from the async iterator. If default is given and the async iterator is exhausted, it is returned instead of raising StopAsyncIteration."""
        if _coconut.len(default) > 1:
            raise _coconut.TypeError("anext expected at most 2 arguments, got " + _coconut.str(1 + _coconut.len(default)))
        anext_method = _coconut.getattr(_coconut_type(async_iterator), "__anext__", None)
        if anext_method is None:
            raise _coconut.TypeError("'" + _coconut_type(async_iterator).__name__ + "' object is not an async iterator")
        awaitable = anext_method(async_iterator)
        return _coconut_anext_awaitable(awaitable, default[0]) if default else awaitable
if _coconut_sys.version_info < (3, 16):
    def _coconut_get_stop_args(name, stop_exception, args, kwargs):
        # get (the callable, a tuple of the stop_value if there is one, the stop_exception) from what iter or aiter was given
        if not args:
            raise _coconut.TypeError(name + "() is missing its first argument, which can only be positional")
        if _coconut.len(args) > 2:
            raise _coconut.TypeError(name + "() takes at most 2 positional arguments (" + _coconut.str(_coconut.len(args)) + " given)")
        func, stop_values = args[0], args[1:]
        if "stop_value" in kwargs:
            if stop_values:
                raise _coconut.TypeError(name + "() got multiple values for argument 'stop_value'")
            stop_values = (kwargs.pop("stop_value"),)
        stop_exception = kwargs.pop("stop_exception", stop_exception)
        if kwargs:
            raise _coconut.TypeError(name + "() got an unexpected keyword argument '" + _coconut.min(kwargs) + "'")
        if not _coconut.callable(func):
            raise _coconut.TypeError(name + "() needs something callable to use stop_value or stop_exception, not '" + _coconut_type(func).__name__ + "'")
        for exc_type in stop_exception if _coconut.isinstance(stop_exception, _coconut.tuple) else (stop_exception,):
            if not (_coconut.isinstance(exc_type, _coconut_type) and _coconut.issubclass(exc_type, _coconut.BaseException)):
                raise _coconut.TypeError(name + "() stop_exception must be an exception class or a tuple of them")
        return func, stop_values, stop_exception
    class _coconut_base_callable_iterator(object):
        __slots__ = ("func", "stop_values", "stop_exception")
        def __init__(self, func, stop_values, stop_exception):
            self.func = func
            self.stop_values = stop_values
            self.stop_exception = stop_exception
        def __reduce__(self):
            return (self.__class__, (self.func, self.stop_values, self.stop_exception))
        def _coconut_should_stop(self, item):
            for stop_value in self.stop_values:
                if stop_value is item or stop_value == item:
                    return True
            return False
    class _coconut_callable_iterator(_coconut_base_callable_iterator):
        __slots__ = ()
        def __iter__(self):
            return self
        def __next__(self):
            # (which is None once it has stopped, which can also happen during the call)
            func = self.func
            if func is not None:
                wrong_stop = None
                try:
                    item = func()
                except self.stop_exception:
                    pass
                except _coconut.StopIteration as err:
                    wrong_stop = err
                else:
                    if self.func is not None and not self._coconut_should_stop(item):
                        return item
                if wrong_stop is not None:
                    runtime_err = _coconut.RuntimeError("callable raised StopIteration")
                    runtime_err.__cause__ = wrong_stop
                    raise runtime_err
                self.func = None
            raise _coconut.StopIteration()
        next = __next__
    def _coconut_iter(*args, **kwargs):
        # iter, but with Python 3.16's arguments
        if not kwargs:
            return _coconut.iter(*args)
        has_stop_exception = "stop_exception" in kwargs
        func, stop_values, stop_exception = _coconut_get_stop_args("iter", _coconut.StopIteration, args, kwargs)
        if not has_stop_exception:
            return _coconut.iter(func, *stop_values)
        return _coconut_callable_iterator(func, stop_values, stop_exception)
    class _coconut_callable_anext(object):
        # what the __anext__ of _coconut_callable_aiter returns, which acts like a coroutine
        __slots__ = ("items", "iterator")
        def __init__(self, items):
            self.items = items
            self.iterator = None
        def _coconut_resume(self, name, *args):
            items, self.items = self.items, None
            if items is None:
                raise _coconut.RuntimeError("cannot reuse already awaited __anext__()")
            if self.iterator is None and name == "throw":
                raise args[-1 if _coconut.len(args) > 1 and _coconut.isinstance(args[-1], _coconut.BaseException) else 0]
            if self.iterator is not None or items.func is not None:
                wrong_stop = None
                try:
                    if self.iterator is None:
                        awaitable = items.func()
                        await_method = _coconut.getattr(_coconut_type(awaitable), "__await__", None)
                        if await_method is not None:
                            self.iterator = await_method(awaitable)
                        # (what @types.coroutine gives, and, below Python 3.5, any coroutine, doesn't have __await__)
                        elif _coconut_sys.version_info < (3, 5) or _coconut.inspect.isawaitable(awaitable):
                            self.iterator = _coconut.iter(awaitable)
                        else:
                            raise _coconut.TypeError("'" + _coconut_type(awaitable).__name__ + "' object can't be awaited")
                    try:
                        if name is None:
                            waiting_for = _coconut.next(self.iterator)
                        else:
                            method = _coconut.getattr(self.iterator, name, None)
                            if method is None and name == "throw":
                                raise args[0]
                            waiting_for = method(*args)
                    except _coconut.StopIteration as stop:
                        item = stop.args[0] if stop.args else None
                    else:
                        self.items = items
                        return waiting_for
                except items.stop_exception:
                    pass
                except (_coconut.StopIteration, _coconut.StopAsyncIteration) as err:
                    wrong_stop = err
                else:
                    if not items._coconut_should_stop(item):
                        raise _coconut.StopIteration(item)
                if wrong_stop is not None:
                    runtime_err = _coconut.RuntimeError("callable raised " + _coconut_type(wrong_stop).__name__)
                    runtime_err.__cause__ = wrong_stop
                    raise runtime_err
                items.func = None
            raise _coconut.StopAsyncIteration()
        def __await__(self):
            return self
        def __iter__(self):
            return self
        def __next__(self):
            return self._coconut_resume(None)
        next = __next__
        def send(self, value):
            return self._coconut_resume(None) if value is None else self._coconut_resume("send", value)
        def throw(self, *args):
            return self._coconut_resume("throw", *args)
        def close(self):
            close = None if self.items is None else _coconut.getattr(self.iterator, "close", None)
            self.items = None
            if close is not None:
                close()
    class _coconut_callable_aiter(_coconut_base_callable_iterator):
        __slots__ = ()
        def __aiter__(self):
            return self
        def __anext__(self):
            return _coconut_callable_anext(self)
    def aiter(*args, **kwargs):
        """aiter(async_iterable) -> async iterator
        aiter(callable, stop_value, *, stop_exception=StopAsyncIteration) -> async iterator

        Return an AsyncIterator for an AsyncIterable object, or, if it's given a stop_value or stop_exception (which is an exception class or a
        tuple of them), one that calls callable and awaits the result for each item, until that's equal to stop_value or raises stop_exception."""
        if kwargs or _coconut.len(args) != 1:
            return _coconut_callable_aiter(*_coconut_get_stop_args("aiter", _coconut.StopAsyncIteration, args, kwargs))
        async_iterable, = args
        aiter_method = _coconut.getattr(_coconut_type(async_iterable), "__aiter__", None)
        if aiter_method is None:
            raise _coconut.TypeError("'" + _coconut_type(async_iterable).__name__ + "' object is not an async iterable")
        async_iterator = aiter_method(async_iterable)
        if _coconut.getattr(_coconut_type(async_iterator), "__anext__", None) is None:
            raise _coconut.TypeError("aiter() returned not an async iterator of type '" + _coconut_type(async_iterator).__name__ + "'")
        return async_iterator
else:
    _coconut_iter = iter
if _coconut_sys.platform in ("emscripten", "wasi") and (3, 13) <= _coconut_sys.version_info < (3, 14, 8):
    import operator as _coconut_operator
    if _coconut_getattr(_coconut_operator.methodcaller.__call__, "__code__", None) is None:
        class _coconut_methodcaller(object):
            __slots__ = ("_name", "_args", "_kwargs")
            __doc__ = _coconut_operator.methodcaller.__doc__
            def __init__(*args, **kwargs):
                if _coconut.len(args) < 2:
                    raise _coconut.TypeError("methodcaller needs at least one argument, the method name")
                self = args[0]
                if not _coconut.isinstance(args[1], _coconut.str):
                    raise _coconut.TypeError("method name must be a string")
                self._name = args[1]
                self._args = args[2:]
                self._kwargs = kwargs
            def __call__(self, obj):
                return _coconut.getattr(obj, self._name)(*self._args, **self._kwargs)
            def __repr__(self):
                return "operator.methodcaller(" + ", ".join([_coconut.repr(self._name)] + [_coconut.repr(arg) for arg in self._args] + [k + "=" + _coconut.repr(v) for k, v in self._kwargs.items()]) + ")"
            def __reduce__(self):
                if not self._kwargs:
                    return (self.__class__, (self._name,) + self._args)
                return (_coconut_functools.partial(self.__class__, self._name, **self._kwargs), self._args)
        _coconut_methodcaller.__module__ = "operator"
        _coconut_methodcaller.__name__ = _coconut_methodcaller.__qualname__ = "methodcaller"
        _coconut_operator.methodcaller = _coconut_methodcaller
if _coconut_sys.version_info < (3, 10):
    EncodingWarning = Warning
if _coconut_sys.version_info < (3, 13):
    PythonFinalizationError = RuntimeError
if _coconut_sys.version_info < (3, 15):
    ImportCycleError = ImportError
def _coconut_lazy_module(name, on_import=None, attr=None, importer_globals=None, submodule=None, parent=None, external=None):
    if submodule is not None and parent is not None:
        # (for 'lazy import a.b', where parent is what a was before: a lazy module a that hasn't been loaded yet just
        #  also imports a.b once it is, and a module a that's already imported along with a.b stays as it is)
        parent_state = _coconut_type(parent).__dict__.get("_coconut_lazy_state")
        if parent_state is not None:
            if parent_state[3] == name and parent_state[0] is None and parent_state[1] is None:
                parent_state[2].append(submodule)
                return parent
        elif _coconut.isinstance(parent, _coconut.types.ModuleType) and _coconut.getattr(parent, "__name__", None) == name and submodule in _coconut_sys.modules:
            return parent
    # (the module, or the error importing it, the submodules to import along with it, and its name)
    state = [None, None, [] if submodule is None else [submodule], name]
    def import_module(mod_name):
        import importlib
        return importlib.import_module(mod_name)
    def load():
        if state[0] is None and state[1] is None:
            try:
                mod_name = name
                if mod_name.startswith("."):
                    # (a relative import, resolved against the package of the module that has it, as Python does)
                    level = _coconut.len(mod_name) - _coconut.len(mod_name.lstrip("."))
                    package = importer_globals.get("__package__")
                    if package is None:
                        # (Python 2 only sets __package__ once a module has done a relative import itself)
                        package = importer_globals["__name__"] if "__path__" in importer_globals else importer_globals["__name__"].rpartition(".")[0]
                    if not package:
                        raise _coconut.ImportError("attempted relative import with no known parent package")
                    package_parts = package.rsplit(".", level - 1)
                    if _coconut.len(package_parts) < level:
                        raise _coconut.ImportError("attempted relative import beyond top-level package")
                    mod_name = package_parts[0] + ("." + mod_name[level:] if mod_name[level:] else "")
                mod = import_module(mod_name)
                for submodule_name in state[2]:
                    import_module(submodule_name)
                if attr is not None and not _coconut.hasattr(mod, attr):
                    # (as in 'from xml import dom', where the name is a submodule that hasn't been imported yet)
                    try:
                        import_module(mod_name + "." + attr)
                    except _coconut.ImportError as err:
                        if _coconut.getattr(err, "name", None) not in (None, mod_name + "." + attr):
                            raise
                    if not _coconut.hasattr(mod, attr):
                        raise _coconut.ImportError("cannot import name '%s' from '%s'" % (attr, mod_name))
            except _coconut.ImportError as err:
                state[1] = err if external is None else _coconut.missing_package(err, name, *external)
            else:
                state[0] = mod
                loaded = _coconut.getattr(state[0], attr) if attr is not None else state[0]
                # (but not the descriptor methods, which lazy objects for 'lazy from' imports always define below)
                for cls in _coconut_type(loaded).__mro__:
                    for attr_name, attr_val in _coconut.vars(cls).items():
                        if attr_name.startswith("__") and attr_name.endswith("__") and attr_name not in ("__get__", "__set__", "__delete__", "__set_name__") and _coconut.callable(attr_val):
                            try:
                                _coconut_type.__setattr__(lazy_obj, attr_name, make_lazy_method(attr_name))
                            except _coconut.Exception:
                                pass
                if on_import is not None:
                    on_import(mod)
        if state[1] is not None:
            raise state[1]
        if attr is not None:
            return _coconut.getattr(state[0], attr)
        return state[0]
    if attr is None:
        from types import ModuleType as base
    else:
        base = _coconut_type
    class lazy_obj(base):
        _coconut_lazy_state = state
        def _coconut_lazy_load(cls):
            return load()
        def __getattr__(cls, name):
            return _coconut.getattr(load(), name)
        def __setattr__(cls, name, value):
            _coconut.setattr(load(), name, value)
        def __dir__(cls):
            return _coconut.dir(load())
        def __instancecheck__(cls, inst):
            return _coconut.isinstance(inst, load())
        def __subclasscheck__(cls, sub):
            return _coconut.issubclass(sub, load())
    def make_lazy_method(method_name):
        def lazy_method(cls, *args, **kwargs):
            loaded = load()
            return _coconut.getattr(_coconut_type(loaded), method_name)(loaded, *args, **kwargs)
        return lazy_method
    if attr is not None:
        def __get__(cls, obj, objtype=None):
            # (so that, as with a normal import, a function lazily imported in a class is a method of it, both before
            #  and after it's loaded)
            loaded = load()
            loaded_get = _coconut.getattr(_coconut_type(loaded), "__get__", None)
            return loaded if loaded_get is None else loaded_get(loaded, obj, objtype)
        _coconut_type.__setattr__(lazy_obj, "__get__", __get__)
    for method_name in ("__repr__", "__call__", "__or__", "__ror__", "__reduce__", "__reduce_ex__", "__str__", "__hash__", "__format__", "__eq__", "__lt__", "__le__", "__gt__", "__ge__", "__contains__", "__iter__", "__reversed__", "__getitem__", "__setitem__", "__delitem__", "__missing__", "__add__", "__sub__", "__mul__", "__floordiv__", "__truediv__", "__mod__", "__pow__", "__matmul__", "__divmod__", "__neg__", "__pos__", "__abs__", "__invert__", "__and__", "__xor__",  "__lshift__", "__rshift__", "__enter__", "__exit__", "__aiter__", "__await__", "__aenter__", "__aexit__", "__copy__", "__deepcopy__"):
        _coconut_type.__setattr__(lazy_obj, method_name, make_lazy_method(method_name))
    return lazy_obj(_coconut_py_str(name)) if attr is None else lazy_obj(_coconut_py_str(name), (), {})
def _coconut_lazy_get(obj):
    lazy_load = _coconut_type(obj).__dict__.get("_coconut_lazy_load")
    return obj if lazy_load is None else lazy_load(obj)
@_coconut_wraps(_coconut_py_super)
def _coconut_super(type=None, object_or_type=None, _methods=(classmethod, staticmethod, property)):
    in_comp = type is _coconut_super
    if type is None or in_comp:
        if object_or_type is not None and not in_comp:
            raise _coconut.TypeError("invalid use of super()")
        frame = _coconut_sys._getframe(1)
        while in_comp and frame.f_code.co_name in ("<setcomp>", "<dictcomp>"):
            frame = frame.f_back
        get_class = frame.f_locals.get("_coconut_get_class")
        self = object_or_type if in_comp else frame.f_locals[frame.f_code.co_varnames[0]]
        classes = []
        for cls in _coconut_type(self).__mro__ + (self.__mro__ if _coconut.isinstance(self, _coconut_type) else ()):
            for func in cls.__dict__.values():
                if _coconut.isinstance(func, _methods):
                    func = _coconut.getattr(func, "__func__", None) or func.fget
                if _coconut.isinstance(func, _coconut.types.FunctionType) and _coconut.any(_coconut.getattr(_coconut.getattr(func, attr, func), "__code__", None) is frame.f_code for attr in ("_coconut_tco_func", "__wrapped__")):
                    classes.append(cls)
        try:
            cls = None if get_class is None else get_class()
        except (_coconut.NameError, _coconut.AttributeError):
            cls = None
        if classes and cls not in classes:
            cls = classes[-1]
        if cls is None:
            raise _coconut.RuntimeError("super(): __class__ cell not found")
        return _coconut_py_super(cls, self)
    return _coconut_py_super(type, object_or_type)
super = py_super
class _coconut:
    import collections, copy, functools, types, itertools, operator, threading, os, warnings, contextlib, weakref, time
    TYPE_CHECKING = False
    class _coconut_lazy_import(object):
        """Decorator for a function that imports a module, making it a class attribute that imports the module the first time it's used (and then replaces itself with the module), so that compiled code doesn't have to import modules it never uses when it starts up."""
        __slots__ = ("load",)
        def __init__(self, load):
            self.load = load
        def __get__(self, obj, objtype=None):
            mod = self.load()
            other_mod = objtype.__dict__.get(self.load.__name__)
            if other_mod is not self:
                return other_mod
            _coconut.setattr(objtype, self.load.__name__, mod)
            return mod
    external_packages = {'aenum': ('aenum', 'enum needs', ((2, 7), None), (3, 4)), 'anyio': ('anyio', 'async_map needs', ((3, 6), None), None), 'async_generator': ('async_generator', 'async generators compiled with --target 3.5 need', ((3, 5), None), None), 'backports.functools_lru_cache': ('backports.functools-lru-cache', 'memoize needs', ((2, 6), None), (3, 2)), 'concurrent.futures': ('futures', 'concurrent.futures needs', ((2, 6), (3,)), (3, 2)), 'dataclasses': ('dataclasses', 'dataclasses needs', ((3, 6), (3, 7)), (3, 7)), 'exceptiongroup': ('exceptiongroup', 'except* clauses and ExceptionGroup need', ((3, 7), None), (3, 11)), 'numpy': ('numpy', "Coconut's support for arrays needs", ((2, 7), None), None), 'trollius': ('trollius', 'async functions need', ((2, 7), (3,)), (3, 5)), 'tstr': ('tstr', 'template strings (t"...") need', ((3, 10), None), (3, 14)), 'typing': ('typing', 'typing needs', ((2, 7), (3, 5)), (3, 5)), 'typing_extensions': ('typing_extensions', 'newer features of typing need', ((2, 7), None), None)}
    @staticmethod
    def missing_package(err, mod_name=None, needed_by=None, unneeded_ver=None):
        """Get the error to raise for the given one from importing the given module of one of the external packages: if that's because the package isn't installed, one that says what needs it (needed_by, if given, including the verb), below what version of Python (unneeded_ver, if given), and how to install it, and otherwise the same one. (If err is None, the package isn't available. Without a module, err is instead the AttributeError from looking up what was imported in Coconut's version of a module.)"""
        if mod_name is None:
            cause = _coconut.getattr(err, "__cause__", None)
            return cause if _coconut.isinstance(cause, _coconut.ImportError) else _coconut.ImportError(_coconut.str(err))
        exc_type = _coconut.ImportError
        if err is not None:
            if _coconut_type(err).__name__ == "ModuleNotFoundError":
                exc_type = _coconut_type(err)
            elif _coconut_sys.version_info >= (3, 6) or not _coconut.str(err).startswith(("No module named ", "import of ")):
                return err
            not_found = _coconut.getattr(err, "name", None) or _coconut.str(err).split(" ")[-1]
            if not (mod_name + ".").startswith(not_found + ".") and not (_coconut_sys.version_info < (3,) and mod_name.endswith("." + not_found)):
                return err
        package, default_needed_by, (first_ver, end_ver), default_unneeded_ver = _coconut.external_packages[mod_name]
        unneeded_ver = unneeded_ver or default_unneeded_ver
        message = (needed_by or default_needed_by) + " the " + package + " package"
        if unneeded_ver is not None and _coconut_sys.version_info < unneeded_ver:
            message += " below Python " + ".".join(_coconut.str(ver) for ver in unneeded_ver)
        if _coconut_sys.version_info < first_ver:
            message += ", which is only available for Python " + ".".join(_coconut.str(ver) for ver in first_ver) + " and up"
        elif end_ver is not None and _coconut_sys.version_info >= end_ver:
            message += ", which isn't available for Python %s.%s" % _coconut_sys.version_info[:2]
        else:
            message += " (run 'pip install " + package + "' to fix)"
        new_err = exc_type(message)
        new_err.name = mod_name
        new_err.__cause__ = err
        return new_err
    @_coconut_lazy_import
    def traceback():
        import traceback
        return traceback
    @_coconut_lazy_import
    def multiprocessing():
        import multiprocessing
        return multiprocessing
    @_coconut_lazy_import
    def multiprocessing_dummy():
        from multiprocessing import dummy
        return dummy
    @_coconut_lazy_import
    def inspect():
        import inspect
        return inspect
    @_coconut_lazy_import
    def array():
        import array
        return array
    @_coconut_lazy_import
    def pickle():
        import pickle
        return pickle
    import copyreg
    @_coconut_lazy_import
    def asyncio():
        import asyncio
        return asyncio
    @_coconut_lazy_import
    def asyncio_helpers():
        helpers_ns = {"types": _coconut.types, "functools": _coconut.functools}
        _coconut_exec('class asyncio_From(object):\n    """What a coroutine compiled for a target below Python 3.3 yields to await something."""\n    __slots__ = ("awaitable",)\n    def __init__(self, awaitable):\n        self.awaitable = awaitable\nclass asyncio_Return(StopIteration):\n    """Raised to return a value from a coroutine compiled for a target below Python 3.4."""\n@types.coroutine\ndef _coconut_yield_to_loop(value):\n    return (yield value)\ndef asyncio_coroutine(gen_func):\n    """Decorator that turns an async function compiled for a target below Python 3.5 into a native coroutine function."""\n    gen_func = types.coroutine(gen_func)\n    @functools.wraps(gen_func)\n    async def coroutine_func(*args, **kwargs):\n        gen = gen_func(*args, **kwargs)\n        resume, arg = gen.send, None\n        while True:\n            try:\n                yielded = resume(arg)\n            except StopIteration as stop:\n                return stop.value\n            except RuntimeError as err:\n                if isinstance(err.__cause__, asyncio_Return):\n                    return err.__cause__.value\n                raise\n            try:\n                if isinstance(yielded, asyncio_From):\n                    arg = await yielded.awaitable\n                else:\n                    arg = await _coconut_yield_to_loop(yielded)\n            except BaseException as err:\n                resume, arg = gen.throw, err\n            else:\n                resume = gen.send\n    return coroutine_func', helpers_ns)
        return helpers_ns
    @_coconut_lazy_import
    def asyncio_From():
        return _coconut.asyncio_helpers["asyncio_From"]
    @_coconut_lazy_import
    def asyncio_Return():
        return _coconut.asyncio_helpers["asyncio_Return"]
    @_coconut_lazy_import
    def asyncio_coroutine():
        return _coconut.asyncio_helpers["asyncio_coroutine"]
    if _coconut_sys.version_info < (3, 11):
        @staticmethod
        def import_exc_groups():
            """Get (BaseExceptionGroup, ExceptionGroup) from the exceptiongroup package, or, if it isn't installed, exception classes that take their place, which nothing is an instance of (so that except clauses and isinstance checks for them just don't match) and which say what's missing if they're instantiated."""
            err = None
            if _coconut_sys.version_info >= (3, 7):
                try:
                    import exceptiongroup
                except _coconut.ImportError as import_err:
                    err = _coconut.missing_package(import_err, "exceptiongroup")
                    if err is import_err:
                        raise
                    err = import_err
                else:
                    return exceptiongroup.BaseExceptionGroup, exceptiongroup.ExceptionGroup
            class BaseExceptionGroup(_coconut.BaseException):
                """Takes the place of BaseExceptionGroup when the exceptiongroup package isn't installed."""
                def __new__(cls, *args, **kwargs):
                    raise _coconut.missing_package(err, "exceptiongroup")
                @_coconut.classmethod
                def __class_getitem__(cls, params):
                    return cls
            class ExceptionGroup(BaseExceptionGroup, _coconut.Exception):
                """Takes the place of ExceptionGroup when the exceptiongroup package isn't installed."""
            return BaseExceptionGroup, ExceptionGroup
        @_coconut_lazy_import
        def BaseExceptionGroup():
            _coconut.BaseExceptionGroup, _coconut.ExceptionGroup = _coconut.import_exc_groups()
            return _coconut.BaseExceptionGroup
        @_coconut_lazy_import
        def ExceptionGroup():
            return _coconut.BaseExceptionGroup and _coconut.ExceptionGroup
    else:
        BaseExceptionGroup, ExceptionGroup = BaseExceptionGroup, ExceptionGroup
    async_generator = _coconut_lazy_module("async_generator", on_import=lambda async_generator: _coconut_register_async_generator(async_generator), external=())
    if _coconut_sys.version_info < (3, 14):
        tstr = _coconut_lazy_module("tstr", external=())
    else:
        tstr = _coconut_lazy_module("string.templatelib")
    OrderedDict = collections.OrderedDict
    import collections.abc as abc
    @_coconut_lazy_import
    def typing():
        typing = _coconut.types.ModuleType('typing')
        real_typing = import_err = None
        try:
            import typing_extensions
        except _coconut.ImportError as err:
            import_err = err
        else:
            for name in _coconut.dir(typing_extensions):
                if not name.startswith("__"):
                    _coconut.setattr(typing, name, _coconut.getattr(typing_extensions, name))
        typing.__doc__ = "Coconut version of typing that makes use of typing.typing_extensions when possible.\n\n" + (_coconut.getattr(typing, "__doc__", None) or "The typing module is not available at runtime in Python 3.4 or earlier; try hiding your typedefs behind an 'if TYPE_CHECKING:' block.")
        class needs_typing_extensions(_coconut.object):
            """What takes the place of something in typing that needs typing_extensions, which says so once it's used."""
            __slots__ = ("name", "unneeded_ver")
            def __init__(self, name, unneeded_ver):
                self.name = name
                self.unneeded_ver = unneeded_ver
            def __repr__(self):
                return "typing." + self.name
            def __call__(self, *args, **kwargs):
                if import_err is None:
                    raise _coconut.ImportError("typing." + self.name + " needs a newer version of the typing_extensions package below Python " + ".".join(_coconut.str(ver) for ver in self.unneeded_ver))
                raise _coconut.missing_package(import_err, "typing_extensions", "typing." + self.name + " needs", self.unneeded_ver)
            def __getitem__(self, item):
                return self()
        import typing as real_typing
        for name in _coconut.dir(real_typing):
            if not _coconut.hasattr(typing, name):
                _coconut.setattr(typing, name, _coconut.getattr(real_typing, name))
        if _coconut_sys.version_info < (3, 10):
            if not _coconut.hasattr(typing, "ParamSpec"):
                def ParamSpec(name, *args, **kwargs):
                    """Runtime mock of typing.ParamSpec for Python 3.9 and earlier."""
                    return typing.TypeVar(name)
                typing.ParamSpec = ParamSpec
            for name in ("TypeAlias", "Concatenate"):
                if not _coconut.hasattr(typing, name):
                    _coconut.setattr(typing, name, needs_typing_extensions(name, (3, 10)))
        if _coconut_sys.version_info < (3, 11):
            if not _coconut.hasattr(typing, "TypeVarTuple"):
                def TypeVarTuple(name, *args, **kwargs):
                    """Runtime mock of typing.TypeVarTuple for Python 3.10 and earlier."""
                    return typing.TypeVar(name)
                typing.TypeVarTuple = TypeVarTuple
            if not _coconut.hasattr(typing, "Unpack"):
                typing.Unpack = needs_typing_extensions("Unpack", (3, 11))
        if _coconut_sys.version_info < (3, 12):
            try:
                typing.TypeVar("_coconut_T", infer_variance=True)
            except _coconut.TypeError:
                def drop_infer_variance(func):
                    """Make TypeVar(..., infer_variance=True) work when the installed typing_extensions doesn't support it."""
                    def without_infer_variance(name, *args, **kwargs):
                        kwargs.pop("infer_variance", None)
                        return func(name, *args, **kwargs)
                    return without_infer_variance
                typing.TypeVar = drop_infer_variance(typing.TypeVar)
        if _coconut_sys.version_info < (3, 13):
            try:
                typing.TypeVar("_coconut_T", default=None)
            except _coconut.TypeError:
                def drop_type_param_default(func):
                    """Make type parameter defaults (PEP 696) work when the installed typing_extensions doesn't support them."""
                    def without_default(name, *args, **kwargs):
                        kwargs.pop("default", None)
                        return func(name, *args, **kwargs)
                    return without_default
                for name in ("TypeVar", "ParamSpec", "TypeVarTuple"):
                    if _coconut.hasattr(typing, name):
                        _coconut.setattr(typing, name, drop_type_param_default(_coconut.getattr(typing, name)))

        def typing_getattr(name):
            if real_typing is not None and _coconut.hasattr(real_typing, "__getattr__"):
                try:
                    return real_typing.__getattr__(name)
                except _coconut.AttributeError:
                    pass
            if import_err is None or name.startswith("__"):
                raise _coconut.AttributeError("typing.%s is not available on the current Python version and couldn't be looked up in typing_extensions; try hiding your typedefs behind an 'if TYPE_CHECKING:' block" % (name,))
            package_err = _coconut.missing_package(import_err, "typing_extensions", "typing." + name + " isn't available on Python %s.%s itself, so looking it up needs" % _coconut_sys.version_info[:2])
            err = _coconut.AttributeError(_coconut.str(package_err))
            err.__cause__ = package_err
            raise err
        typing.__getattr__ = typing_getattr
        return typing
    @_coconut_lazy_import
    def NamedTuple():
        from typing import NamedTuple
        return NamedTuple
    zip_longest = itertools.zip_longest
    numpy = _coconut_lazy_module("numpy", external=())
    numpy_modules = ('numpy', 'torch', 'jaxlib', 'pandas', 'xarray')
    xarray_modules = ('xarray',)
    pandas_modules = ('pandas',)
    jax_numpy_modules = ('jaxlib',)
    tee_type = type(itertools.tee((), 1)[0])
    reiterables = abc.Sequence, abc.Mapping, abc.Set
    UserDict, UserList = collections.UserDict, collections.UserList
    fmappables = list, tuple, dict, set, frozenset, bytes, bytearray, UserDict, UserList
    mappings_from_dicts = collections.Counter, collections.ChainMap, types.MappingProxyType
    abc.Sequence.register(collections.deque)
    Ellipsis, NotImplemented, NotImplementedError, BaseException, Exception, AttributeError, ImportError, IndexError, KeyError, NameError, TypeError, ValueError, StopIteration, GeneratorExit, RuntimeError, TimeoutError, all, any, bool, bytes, callable, chr, classmethod, compile, complex, dict, dir, enumerate, eval, filter, float, frozenset, getattr, hasattr, hash, id, int, isinstance, issubclass, iter, len, list, locals, globals, map, min, max, next, object, ord, property, range, reversed, set, setattr, slice, sorted, str, sum, super, tuple, vars, zip, repr, ascii, print, bytearray, StopAsyncIteration, __import__ = Ellipsis, NotImplemented, NotImplementedError, BaseException, Exception, AttributeError, ImportError, IndexError, KeyError, NameError, TypeError, ValueError, StopIteration, GeneratorExit, RuntimeError, TimeoutError, all, any, bool, bytes, callable, chr, classmethod, compile, complex, dict, dir, enumerate, eval, filter, float, frozenset, getattr, hasattr, hash, id, int, isinstance, issubclass, iter, len, list, locals, globals, map, min, max, next, object, ord, property, range, reversed, set, setattr, slice, sorted, str, sum, super, tuple, vars, zip, repr, ascii, print, bytearray, StopAsyncIteration, __import__
    str_like_types = str, bytes, bytearray
    missing_item = object()
    at_runtime = True
    @staticmethod
    def get_class(get_cell, get_by_name):
        """Get what __class__ is in a method, which is given both as Python 3 has it and as what the method's class is called, for Python 2 and for type checkers."""
        return (get_cell if _coconut_sys.version_info >= (3,) else get_by_name)()
    @staticmethod
    def super_class(get_cell, get_by_name):
        """Get the class to give super() in a comprehension, which is given as Python 3 has it, and as what it's called for type checkers. (Python 2's super() finds it itself.)"""
        return get_cell() if _coconut_sys.version_info >= (3,) else _coconut_super
    @staticmethod
    def super_obj(obj, get_cls):
        """Get the given object, which type checkers see as an instance of the class that the given function returns."""
        return obj
    class union_base:
        __slots__ = ()
        def __new__(cls, *args, **kwargs):
            variants = cls.__dict__.get("_coconut_union_variants")
            if variants is not None:
                raise _coconut.TypeError("union '" + cls.__name__ + "' can't be instantiated itself (instantiate one of its variants instead: " + ", ".join(variants) + ")")
            new = _coconut.super(_coconut.union_base, cls).__new__
            if new is _coconut.object.__new__:
                if args or kwargs:
                    for base in cls.__mro__[:-1]:
                        if "__init__" in base.__dict__:
                            break
                    else:
                        raise _coconut.TypeError(cls.__name__ + "() takes no arguments")
                return new(cls)
            return new(cls, *args, **kwargs)
        def __init_subclass__(cls, **kwargs):
            _coconut.super(_coconut.union_base, cls).__init_subclass__(**kwargs)
            if "_coconut_union_variants" not in cls.__dict__ and cls.__new__ is _coconut.union_base.__new__:
                mro = cls.__mro__
                for base in mro[mro.index(_coconut.union_base) + 1:]:
                    if "__new__" in base.__dict__:
                        if base is not _coconut.object:
                            cls.__new__ = base.__dict__["__new__"]
                        break
    class union_variant:
        __slots__ = ()
    @staticmethod
    def union_variant_bases(from_bases, *own_bases):
        """Get the base classes other than its union that a class variant with the given base classes has, if from_bases are the ones that its union has, which it can't repeat."""
        own_bases = [base for base in own_bases if base is not _coconut.object]
        bases, from_bases = [], _coconut.list(from_bases)
        for base in own_bases:
            if base in from_bases:
                index = from_bases.index(base)
                bases += [from_base for from_base in from_bases[:index] if from_base not in own_bases]
                from_bases = from_bases[index + 1:]
            bases.append(base)
        return _coconut.tuple(bases + [_coconut.union_variant] + from_bases)
    @staticmethod
    def class_named(name, _methods=(classmethod, staticmethod)):
        """Decorator that gives a class that's defined under an internal name (the base class of a union or of a generic data type, or a class or function whose name another case of a case def uses for something else) its name, including in its methods' qualified names, which errors show, and in namedtuple's docstring."""
        def set_name(cls):
            if not _coconut.isinstance(cls, (_coconut_type, _coconut.types.FunctionType)):
                return cls
            old_name, old_qualname = cls.__name__, _coconut.getattr(cls, "__qualname__", "")
            cls.__name__ = name
            if old_qualname.endswith(old_name):
                cls.__qualname__ = old_qualname[:-_coconut.len(old_name)] + name
            for attr in _coconut.tuple(cls.__dict__.values()):
                func = attr.__func__ if _coconut.isinstance(attr, _methods) else attr
                if _coconut.isinstance(func, _coconut.types.FunctionType) and _coconut.getattr(func, "__qualname__", "") in (old_qualname + "." + func.__name__, old_name + "." + func.__name__):
                    func.__qualname__ = cls.__qualname__ + "." + func.__name__
            if (cls.__doc__ or "").startswith(old_name + "("):
                cls.__doc__ = name + cls.__doc__[_coconut.len(old_name):]
            return cls
        return set_name
    @staticmethod
    def where_func(func):
        """Decorator for the functions of a where block in a class body, which type checkers see as staticmethod, since those functions aren't methods."""
        return func
    @staticmethod
    def hide_temp_vars(namespace):
        """Delete the temporary variables that the pattern matching in the body of a class set from the given namespace of the class, and have the rest be deleted from the class once it's made if they would otherwise become members of it (see class_temp_vars_proc in Coconut's compiler)."""
        for name in [name for name in namespace if name.startswith(("__coconut_match_", "__coconut_case_match_", "__coconut_case_fact_", "__coconut_m_"))]:
            del namespace[name]
        if "__classdict__" in namespace:
            del namespace["__classdict__"]
        if _coconut_sys.version_info >= (3, 6):
            namespace["__coconut_temp_vars_hook__"] = _coconut.temp_vars_hook(namespace)
    class temp_vars_hook:
        """Deletes the temporary variables in the body of the class that this is defined in from the class if it's a Protocol, which would otherwise require everything that's checked against it to have them. What's evaluated later can still get them from the namespace that the body was run in."""
        __slots__ = ("namespace",)
        def __init__(self, namespace):
            self.namespace = namespace
        def __get__(self, obj, objtype=None):
            return self
        def __set_name__(self, owner, name):
            _coconut_type.__delattr__(owner, name)
            if _coconut.any(base.__name__ == "Protocol" and base.__dict__.get("_is_protocol") for base in owner.__bases__):
                classdict_cell = self.namespace.get("__classdictcell__")
                if classdict_cell is not None:
                    classdict_cell.cell_contents = self.namespace
                for attr in _coconut.tuple(owner.__dict__):
                    if attr.startswith(("_coconut_", "__coconut_")) and attr.rstrip("_")[-1:].isdigit():
                        _coconut_type.__delattr__(owner, attr)
    @staticmethod
    def next_data_method(self, name, own):
        """Get the method of self with the given name that comes after own, the one that Coconut gave its data type, other than tuple's (which comes before those of the data type's other base classes), or None if there isn't one."""
        bases = _coconut.iter(self.__class__.__mro__)
        for base in bases:
            if base.__dict__.get(name) is own:
                break
        for base in bases:
            method = base.__dict__.get(name, own)
            if method is not own and base is not _coconut.tuple:
                return method.__get__(self, self.__class__) if _coconut.hasattr(method, "__get__") else method
        return None
    @staticmethod
    def union_hash(self):
        """The __hash__ of a union variant that has an __eq__ of its own (which on its own would make it unhashable) but gets its __hash__ from the with: block of its union."""
        method = _coconut.next_data_method(self, "__hash__", _coconut.union_hash)
        if method is None:
            raise _coconut.TypeError("unhashable type: '" + self.__class__.__name__ + "'")
        return method()
    @staticmethod
    def data_add(self, other):
        """The __add__ of a data type with base classes, which, unlike tuple's, is the one that they define, if any."""
        method = _coconut.next_data_method(self, "__add__", _coconut.data_add)
        return _coconut.NotImplemented if method is None else method(other)
    @staticmethod
    def data_mul(self, other):
        """The __mul__ of a data type with base classes (see data_add)."""
        method = _coconut.next_data_method(self, "__mul__", _coconut.data_mul)
        return _coconut.NotImplemented if method is None else method(other)
    @staticmethod
    def data_rmul(self, other):
        """The __rmul__ of a data type with base classes (see data_add)."""
        method = _coconut.next_data_method(self, "__rmul__", _coconut.data_rmul)
        return _coconut.NotImplemented if method is None else method(other)
    @staticmethod
    def unannotate_match(func):
        """Remove the annotations of the parameters that the given pattern-matching function matches its patterns against, which are only for type checkers."""
        if _coconut_sys.version_info >= (3, 14):
            if func.__annotate__ is not None:
                _coconut_annotate_match(func)
        elif _coconut.getattr(func, "__annotations__", None):
            func.__annotations__ = {"return": func.__annotations__["return"]} if "return" in func.__annotations__ else {}
    def data_reversed(self):
        """The __reversed__ of a data type with base classes, which goes through its own __len__ and __getitem__, as reversed does for a data type without any, rather than being the one that they define, if any."""
        return (self[i] for i in _coconut.range(_coconut.len(self) - 1, -1, -1))
    data_reversed._coconut_is_derived = True
    data_reversed = staticmethod(data_reversed)
    @staticmethod
    def data_fields_make(cls, iterable, _new=tuple.__new__, _tuple=tuple, _len=len):
        """The _make of a data type, which counts the fields it gets without going through its __len__ (which namedtuple's goes through)."""
        fields = _tuple(iterable)
        if _len(fields) != _len(cls._fields):
            raise _coconut.TypeError("Expected %d arguments, got %d" % (_len(cls._fields), _len(fields)))
        return _new(cls, fields)
    @staticmethod
    def data_fields_replace(_self, **kwds):
        """The _replace of a data type, which gets its fields without going through its __iter__ (which namedtuple's goes through)."""
        result = _coconut.tuple.__new__(_self.__class__, _coconut.map(kwds.pop, _self._fields, _coconut.tuple.__iter__(_self)))
        if kwds:
            raise _coconut.TypeError("Got unexpected field names: " + _coconut.repr(_coconut.list(kwds)))
        return result
    @staticmethod
    def data_copy_replace(_self, **kwds):
        """The __replace__ of a data type, which copy.replace uses, and which goes through its _replace (rather than being namedtuple's, which doesn't know about starred fields or patterns)."""
        return _self._replace(**kwds)
    @staticmethod
    def data_fields_asdict(self):
        """The _asdict of a data type, which gets its fields without going through its __iter__ (which namedtuple's goes through)."""
        return (_coconut.dict if _coconut_sys.version_info >= (3, 8) else _coconut.OrderedDict)(_coconut.zip(self._fields, _coconut.tuple.__iter__(self)))
    @staticmethod
    def data_fields_repr(self):
        """The __repr__ of a data type, which gets its fields without going through its __len__ and __iter__ (which namedtuple's goes through on PyPy 2)."""
        return self.__class__.__name__ + "(" + ", ".join(_coconut.map("%s=%r".__mod__, _coconut.zip(self._fields, _coconut.tuple.__iter__(self)))) + ")"
    @staticmethod
    def runtime_checkable(cls):
        """What the class that an &: makes is decorated with, which is typing.runtime_checkable if all of the protocols that it's an intersection of are runtime-checkable, since inheriting from protocols that are isn't enough (isinstance gives a DeprecationWarning on Python 3.15+, and will raise a TypeError on 3.20+), and otherwise does nothing, unless one of them is for a comparison, which makes it never runtime-checkable (but type checkers always see it as typing.runtime_checkable)."""
        if _coconut.any(base.__dict__.get("_is_runtime_protocol") is False and base.__name__.startswith("_coconut_") for base in cls.__bases__):
            cls._is_runtime_protocol = False
            return cls
        for base in cls.__bases__:
            if base is not _coconut.typing.Protocol and _coconut.getattr(base, "_is_protocol", False) and not base.__dict__.get("_is_runtime_protocol"):
                return cls
        return _coconut.typing.runtime_checkable(cls) if _coconut.getattr(cls, "_is_protocol", False) else cls
    unpacked_items = tuple
    @staticmethod
    def unpacked_mapping(mapping):
        """Copy the given mapping before what comes after it in a display or call is evaluated, as Python 3.9+ does by itself."""
        return _coconut_dict_merge(mapping)
    @staticmethod
    def with_single_constraint(type_var, constraint):
        """Get the given type variable with the given type as its only constraint, which typing.TypeVar doesn't allow (but type parameters do)."""
        if not _coconut.hasattr(type_var, "__constraints__"):
            return type_var
        constraints = _coconut.typing.TypeVar(type_var.__name__, constraint, constraint).__constraints__[:1]
        if _coconut_sys.version_info < (3, 12):
            type_var.__constraints__ = constraints
            return type_var
        # on Python 3.12+, __constraints__ is read-only, so a function with a type parameter has to make the type variable
        has_default = _coconut_sys.version_info >= (3, 13) and type_var.has_default()
        namespace = _coconut_py_dict(constraint=constraints[0], default=type_var.__default__ if has_default else None)
        _coconut_exec("def func[" + type_var.__name__ + ": (constraint,)" + (" = default" if has_default else "") + "](): pass", namespace)
        new_type_var, = namespace["func"].__type_params__
        new_type_var.__module__ = type_var.__module__
        if _coconut_sys.version_info < (3, 13) and _coconut.hasattr(type_var, "has_default"):
            new_type_var.has_default, new_type_var.__default__ = type_var.has_default, type_var.__default__
        return new_type_var
    class namedtuple_fields_probe(collections.namedtuple("namedtuple_fields_probe", ("field",))):
        __slots__ = ()
        def __getitem__(self, index):
            return True
        def __len__(self):
            return 0
    try:
        namedtuple_fields_use_overrides = namedtuple_fields_probe(False).field is not False
    except IndexError:
        namedtuple_fields_use_overrides = True
    del namedtuple_fields_probe
    @staticmethod
    def data_field_getters(num_fields):
        """The properties for the fields of a data type where namedtuple's go through its own __getitem__ or __len__ rather than reading the tuple of its fields (see namedtuple_fields_use_overrides)."""
        def field_getter(index):
            def data_field_get(self):
                return _coconut_tuple_getitem(self, index)
            return _coconut.property(data_field_get, doc="Alias for field number %d" % (index,))
        return _coconut.tuple(field_getter(index) for index in _coconut.range(num_fields))
    class data_hide_base_types:
        """Hides the types of the fields of the data type that this is defined in that the namedtuple that it gets them from has, which are strings with names in them that only what's in the function or class that the data type is in can see, from typing.get_type_hints, since the data type itself has them too."""
        __slots__ = ()
        def __set_name__(self, owner, name):
            for base in owner.__mro__[1:]:
                if "_fields" in _coconut.vars(base):
                    base.__annotations__ = {}
                    break
    @staticmethod
    def data_star_field_getter(index, name):
        """The property for the starred field of a data type, which is all the elements of the tuple of its fields from the given index on."""
        field_slice = _coconut.slice(index, None)
        def data_star_field_get(self):
            return _coconut_tuple_getitem(self, field_slice)
        data_star_field_get.__name__ = _coconut_py_str(name)
        return _coconut.property(data_star_field_get, doc="Alias for all the fields from field number %d on" % (index,))
    @staticmethod
    def match_must_be_total(unhandled):
        """Only ever used by type checkers, for exhaustiveness checking."""
    match_must_handle_union = union_leftover = tuple_leftover = fields_of = match_unhandled = match_must_be_total
    @staticmethod
    def match_already_handled():
        """Only ever used by type checkers, for exhaustiveness checking."""
    @staticmethod
    def match_class(cls, cls_again):
        """Only ever used by type checkers, for checking the types of the names patterns bind."""
        return cls
class _coconut_numpy_array_meta(_coconut_type):
    """Metaclass of a class that every numpy array type is a subclass of, which, once registered as a Sequence, makes numpy arrays Sequences without having to import numpy, whatever imports it."""
    def __subclasscheck__(cls, subcls, _coconut=_coconut, _coconut_sys=_coconut_sys):
        ndarray = _coconut.getattr(_coconut_sys.modules.get("numpy"), "ndarray", None)
        return ndarray is not None and _coconut.issubclass(subcls, ndarray)
_coconut_numpy_array = _coconut_numpy_array_meta('_coconut_numpy_array', (_coconut.object,), {})
_coconut.abc.Sequence.register(_coconut_numpy_array)
class _coconut_cls_bases:
    """Stand-in for base classes of a class compiled for Python 2 with keyword arguments or starred base classes, which makes the class's metaclass create it from its real base classes, with its keyword arguments, once, as Python 3 does. Some code taken from six under the terms of its MIT license."""
    __slots__ = ("bases", "kwargs")
    def __new__(cls, bases, kwargs):
        if _coconut_sys.version_info < (3, 7):
            return cls.temp_base(kwargs, bases)
        self = _coconut.object.__new__(cls)
        self.bases = bases
        self.kwargs = kwargs
        return self
    @property
    def __bases__(self):
        return self.bases
    def __mro_entries__(self, orig_bases):
        stand_ins = [b for b in orig_bases if _coconut.isinstance(b, _coconut_cls_bases)]
        if stand_ins[0] is not self:
            return ()
        kwargs = _coconut_py_dict()
        for stand_in in stand_ins:
            kwargs.update(stand_in.kwargs)
        orig_bases = _coconut.tuple(real_b for b in orig_bases for real_b in (b.bases if _coconut.isinstance(b, _coconut_cls_bases) else (b,)))
        return (self.temp_base(kwargs, _coconut.types.resolve_bases(orig_bases), orig_bases),)
    @_coconut.classmethod
    def temp_base(cls, kwargs, bases, orig_bases=None):
        """Make a temporary base class whose metaclass creates the class with kwargs from its real base classes: bases, resolved from orig_bases (on Python 3.7+), or else its base classes with bases in place of the temporary base class."""
        kwargs = _coconut_py_dict(kwargs)
        meta = kwargs.pop("metaclass", None)
        meta_is_cls = meta is None or _coconut.isinstance(meta, _coconut_type)
        if meta is None:
            meta = _coconut_type(bases[0]) if bases else _coconut_type
        winner = meta if meta_is_cls else _coconut_type
        for b in bases:
            b_meta = _coconut_type(b)
            if _coconut.issubclass(winner, b_meta):
                continue
            if _coconut.issubclass(b_meta, winner):
                winner = b_meta
                continue
            raise _coconut.TypeError("metaclass conflict: the metaclass of a derived class must be a (non-strict) subclass of the metaclasses of all its bases")
        if meta_is_cls:
            meta = winner
        def real_bases(this_bases):
            if orig_bases is not None:
                return bases
            return _coconut.tuple(real_b for b in this_bases for real_b in (bases if b is temp_base else (b,)))
        class temp_meta(winner):
            def __new__(cls, name, this_bases, namespace):
                bases = real_bases(this_bases)
                if orig_bases is not None:
                    if _coconut.len(bases) == _coconut.len(orig_bases) and _coconut.all(b is orig_b for b, orig_b in _coconut.zip(bases, orig_bases)):
                        namespace.pop("__orig_bases__", None)
                    else:
                        namespace["__orig_bases__"] = orig_bases
                return meta(name, bases, namespace, **kwargs)
            @_coconut.classmethod
            def __prepare__(cls, name, this_bases, **_):
                prepare = _coconut.getattr(meta, "__prepare__", None)
                return _coconut_py_dict() if prepare is None else prepare(name, real_bases(this_bases), **kwargs)
        temp_base = _coconut_type.__new__(temp_meta, _coconut_py_str("temporary_class"), (), _coconut_py_dict())
        return temp_base
class _coconut_handle_cls_kwargs_type:
    """The type of _coconut_handle_cls_kwargs, where _coconut_handle_cls_kwargs[first_base, keyword_args] gives the first base class of a class with keyword arguments when compiling for Python 2 (which type checkers see as typing.Annotated[first_base, keyword_args])."""
    __slots__ = ()
    def __getitem__(self, base_and_kwargs):
        base, kwargs = base_and_kwargs
        if _coconut.isinstance(base, _coconut_cls_bases):
            return _coconut_cls_bases(base.bases, kwargs)
        return _coconut_cls_bases((base,), kwargs)
_coconut_handle_cls_kwargs = _coconut_handle_cls_kwargs_type()
def _coconut_handle_cls_stargs(*args):
    """Stand-in for the starred base classes of a class compiled for Python 2."""
    if _coconut_sys.version_info >= (3, 7):
        return _coconut_cls_bases(args, _coconut_py_dict())
    temp_names = ["_coconut_base_cls_%s" % (i,) for i in _coconut.range(_coconut.len(args))]
    ns = _coconut_py_dict(_coconut.zip(temp_names, args))
    _coconut_exec("class _coconut_cls_stargs_base(" + ", ".join(temp_names) + "): pass", ns)
    return ns["_coconut_cls_stargs_base"]
def _coconut_unpack(values, before, after, nested=()):
    """Unpack values for an assignment to starred targets, which Python 2 doesn't have, as in 'a, *b, (c, *d) = values', by giving
    the number of targets before and after the starred one the values that go in them, and a list of the rest to the starred one.

    nested has the arguments for unpacking what goes in each of the targets that have starred targets in them, which, as in
    Python, isn't done until the targets before it have been assigned (and before and after are None if none of values's own
    targets are starred)."""
    values = _coconut.iter(values)
    if after is not None:
        values = _coconut.list(values)
        rest_end = _coconut.len(values) - after
        if rest_end < before:
            raise _coconut.ValueError("not enough values to unpack (expected at least " + _coconut.str(before + after) + ", got " + _coconut.str(_coconut.len(values)) + ")")
        values[before:rest_end] = [values[before:rest_end]]
    for i, value in _coconut.enumerate(values):
        yield _coconut_unpack(value, *nested[i]) if i in nested else value
def _coconut_parts_hash(parts):
    hashes = []
    for part in parts:
        if part.__class__ is _coconut.tuple:
            hashes.append(_coconut_parts_hash(part))
            continue
        try:
            hashes.append(_coconut.hash(part))
        except (_coconut.TypeError, _coconut.ValueError):
            if _coconut.isinstance(part, _coconut.slice):
                hashes.append(_coconut_parts_hash((_coconut.slice, part.start, part.stop, part.step)))
            else:
                hashes.append(_coconut.id(part))
    return _coconut.hash(_coconut.tuple(hashes))
def _coconut_parts_eq(parts, other_parts):
    if _coconut.len(parts) != _coconut.len(other_parts):
        return False
    for part, other_part in _coconut.zip(parts, other_parts):
        if part is other_part:
            continue
        if part.__class__ is _coconut.tuple or other_part.__class__ is _coconut.tuple:
            if part.__class__ is not other_part.__class__ or not _coconut_parts_eq(part, other_part):
                return False
            continue
        if not _coconut.isinstance(part, (_coconut_baseclass, _coconut_partial)):
            try:
                _coconut.hash(part)
                _coconut.hash(other_part)
            except (_coconut.TypeError, _coconut.ValueError):
                if not (_coconut.isinstance(part, _coconut.slice) and _coconut.isinstance(other_part, _coconut.slice) and _coconut_parts_eq((part.start, part.stop, part.step), (other_part.start, other_part.stop, other_part.step))):
                    return False
                continue
        if part != other_part:
            return False
    return True
class _coconut_baseclass:
    __slots__ = ("__weakref__",)
    def __reduce_ex__(self, _):
        return self.__reduce__()
    def _coconut_parts(self):
        reduced = self.__reduce__()
        if not _coconut.isinstance(reduced, _coconut.tuple):
            return None
        parts = (reduced[0],) + _coconut.tuple(reduced[1])
        for ind, part in _coconut.enumerate(parts):
            if part.__class__ is reiterable and (part is _coconut.getattr(self, "iter", None) or _coconut.any(part is it for it in _coconut.getattr(self, "iters", ()))):
                parts = parts[:ind] + (part.iter,) + parts[ind + 1:]
        if _coconut.len(reduced) > 2:
            state = reduced[2]
            if _coconut.isinstance(state, _coconut_py_dict):
                for k in _coconut.sorted(state):
                    parts += (k, state[k])
            else:
                parts += (state,)
            parts += reduced[3:]
        return parts
    def __eq__(self, other):
        if self is other:
            return True
        if self.__class__ is not other.__class__:
            return _coconut.NotImplemented
        try:
            parts = self._coconut_parts()
            return parts is not None and _coconut_parts_eq(parts, other._coconut_parts())
        except _coconut.Exception:
            return False
    def __hash__(self):
        parts = self._coconut_parts()
        if parts is None:
            return _coconut.id(self)
        return _coconut_parts_hash(parts)
    def __setstate__(self, setvars):
        for k, v in setvars.items():
            _coconut.setattr(self, k, v)
    def __iter_getitem__(self, index):
        getitem = _coconut.getattr(self, "__getitem__", None)
        if getitem is None:
            raise _coconut.NotImplementedError
        return getitem(index)
    def __bool__(self):
        return True
_coconut_plain_types = _coconut.frozenset(_coconut_type(obj) for obj in (1, 1 << 64, 1.0, 1j, "", b"", _coconut_py_str(""), _coconut.len))
_coconut_max_hashed_parts = 1000
def _coconut_func_eq(self, other):
    """Whether two functions made by Coconut are the same function, comparing without recursion or calling any __eq__ that isn't Python's own."""
    if self is other:
        return True
    get_parts = _coconut_same_parts.get(_coconut_type(self))
    if get_parts is None or _coconut_type(self) is not _coconut_type(other):
        return _coconut.NotImplemented
    try:
        seen = {}
        pending = [(get_parts(self), get_parts(other))]
        while pending:
            parts, other_parts = pending.pop()
            if _coconut.len(parts) != _coconut.len(other_parts):
                return False
            for part, other_part in _coconut.zip(parts, other_parts):
                cls = _coconut_type(part)
                if cls is not _coconut_type(other_part):
                    return False
                if cls in _coconut_plain_types:
                    if not (part is other_part or part == other_part) or (not part or cls is _coconut.complex) and _coconut.repr(part) != _coconut.repr(other_part):
                        return False
                    continue
                if part is other_part:
                    continue
                get_parts = _coconut_same_parts.get(cls)
                if get_parts is None:
                    return False
                ids = (_coconut.id(part), _coconut.id(other_part))
                if ids not in seen:
                    seen[ids] = (part, other_part)
                    pending.append((get_parts(part), get_parts(other_part)))
        return True
    except _coconut.Exception:
        return False
def _coconut_func_hash(self):
    """The hash that goes with _coconut_func_eq."""
    if _coconut_type(self) not in _coconut_same_parts:
        return _coconut.object.__hash__(self)
    hashed = []
    pending = [self]
    for obj in pending:
        hashed.append(_coconut.id(_coconut_type(obj)))
        for part in _coconut_same_parts[_coconut_type(obj)](obj)[:_coconut_max_hashed_parts]:
            cls = _coconut_type(part)
            if cls is _coconut_type(_coconut.len):
                hashed += (part.__name__, _coconut.id(_coconut.getattr(part, "__self__", None)))
            elif cls in _coconut_plain_types:
                hashed.append(part)
            elif cls in _coconut_same_parts:
                pending.append(part)
            else:
                hashed.append(_coconut.id(part))
        if _coconut.len(hashed) > _coconut_max_hashed_parts or _coconut.len(pending) > _coconut_max_hashed_parts:
            break
    return _coconut.hash(_coconut.tuple(hashed))
_coconut_partial.__eq__ = _coconut_func_eq
_coconut_partial.__hash__ = _coconut_func_hash
class _coconut_base_callable(_coconut_baseclass):
    __slots__ = ()
    __eq__ = _coconut_func_eq
    __hash__ = _coconut_func_hash
    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return _coconut.types.MethodType(self, obj)
class _coconut_Sentinel(_coconut_baseclass):
    __slots__ = ()
    def __repr__(self):
        return "..."
    def __reduce__(self):
        if self is _coconut_sentinel:
            return _coconut_py_str("_coconut_sentinel")
        return (self.__class__, ())
_coconut_sentinel = _coconut_Sentinel()
def _coconut_shared_builtin_subclasshook(cls, other, _coconut=_coconut):
    shared_as = cls.__dict__.get("_coconut_shared_as")
    if shared_as is not None:
        for base in _coconut.getattr(other, "__mro__", ()):
            if base.__dict__.get("_coconut_shared_as") == shared_as:
                return True
    return _coconut.NotImplemented
_coconut_shared_builtin = _coconut_type(_coconut.abc.Sequence)(_coconut_py_str("_coconut_shared_builtin"), (_coconut.object,), {"__slots__": (), "__subclasshook__": _coconut.classmethod(_coconut_shared_builtin_subclasshook)})
def _coconut_name_to_pickle_by(obj):
    """Get the qualified name that obj can be found at, so it can be pickled by name, or None if it can't be found."""
    name = _coconut.getattr(obj, "__qualname__", None) or _coconut.getattr(obj, "__name__", None)
    module = _coconut_sys.modules.get(_coconut.getattr(obj, "__module__", None))
    if name is None or module is None:
        return None
    found = module
    for attr in name.split("."):
        found = _coconut.getattr(found, attr, None)
    return _coconut_py_str(name) if found is obj else None
_coconut_FunctionType, _coconut_copied_func_attrs = _coconut.types.FunctionType, _coconut.functools.WRAPPER_ASSIGNMENTS
_coconut_copies_annotate, _coconut_copies_type_params = "__annotate__" in _coconut_copied_func_attrs, "__type_params__" in _coconut_copied_func_attrs
_coconut_knows_copied_func_attrs = _coconut_copied_func_attrs == ("__module__", "__name__", "__qualname__", "__doc__", "__annotate__" if _coconut_copies_annotate else "__annotations__") + (("__type_params__",) if _coconut_copies_type_params else ())
def _coconut_update_wrapper(wrapper, func):
    """functools.update_wrapper, except that the attributes of a class (which include its methods) aren't copied, and __wrapped__ is set on Python 2 too."""
    if _coconut_knows_copied_func_attrs and _coconut_type(func) is _coconut_FunctionType:
        wrapper.__module__ = func.__module__
        wrapper.__name__ = func.__name__
        wrapper.__qualname__ = func.__qualname__
        wrapper.__doc__ = func.__doc__
        if _coconut_copies_annotate:
            wrapper.__annotate__ = func.__annotate__
        else:
            wrapper.__annotations__ = func.__annotations__
        if _coconut_copies_type_params:
            wrapper.__type_params__ = func.__type_params__
        if func.__dict__:
            wrapper.__dict__.update(func.__dict__)
    elif _coconut_sys.version_info < (3,):
        try:
            _coconut.functools.update_wrapper(wrapper, func, updated=() if _coconut.isinstance(func, _coconut_type) else _coconut.functools.WRAPPER_UPDATES)
        except _coconut.AttributeError:
            pass
    else:
        for attr in _coconut_copied_func_attrs:
            value = _coconut.getattr(func, attr, _coconut_sentinel)
            if value is not _coconut_sentinel:
                _coconut.setattr(wrapper, attr, value)
        if not _coconut.isinstance(func, _coconut_type):
            wrapper.__dict__.update(_coconut.getattr(func, "__dict__", ()))
    wrapper.__wrapped__ = func
def _coconut_get_base_module(obj):
    return obj.__class__.__module__.split(".", 1)[0]
def _coconut_array_namespace(obj):
    """Get the array API standard namespace of obj, if it's an array API array from a library that doesn't get Coconut's built-in numpy support, else None."""
    get_namespace = _coconut.getattr(obj.__class__, "__array_namespace__", None)
    if get_namespace is None or _coconut_get_base_module(obj) in _coconut.numpy_modules:
        return None
    return get_namespace(obj)
def _coconut_array_indices(arr):
    """Iterate over all the multidimensional indices of the array arr."""
    return _coconut.itertools.product(*(_coconut.range(n) for n in arr.shape))
def _coconut_xarray_to_pandas(obj):
    import xarray
    if _coconut.isinstance(obj, xarray.Dataset):
        return obj.to_dataframe()
    elif _coconut.isinstance(obj, xarray.DataArray):
        return obj.to_series()
    else:
        return obj.to_pandas()
def _coconut_xarray_concat(arrs, axis):
    """Concatenate the given arrays using xarray.concat, or return None if they have to be concatenated as pandas objects."""
    import xarray
    if _coconut.all(_coconut.isinstance(a, xarray.Dataset) for a in arrs):
        dims = _coconut.tuple(arrs[0].dims)
        if axis or not dims:
            return None
    else:
        new_dims = {}
        arrs = _coconut.list(arrs)
        for i, a in _coconut.enumerate(arrs):
            num_new_dims = 0
            while a.__class__ is _coconut.list and _coconut.len(a) == 1:
                a = a[0]
                num_new_dims += 1
            if _coconut.isinstance(a, xarray.DataArray):
                arrs[i] = a
                new_dims[i] = num_new_dims
            elif _coconut_get_base_module(arrs[i]) in _coconut.pandas_modules + _coconut.xarray_modules:
                return None
        dims = _coconut.max([arrs[i].dims for i in _coconut.sorted(new_dims)], key=_coconut.len)
        arrs = [
            xarray.DataArray(_coconut.numpy.asarray(a), dims=dims) if i not in new_dims
            else a.expand_dims(dims[:new_dims[i]]) if new_dims[i]
            else a
            for i, a in _coconut.enumerate(arrs)
        ]
    for a in arrs:
        if _coconut.set(a.dims) != _coconut.set(dims):
            raise _coconut.ValueError("can't concatenate xarray objects with different dimensions: " + _coconut.repr(dims) + " and " + _coconut.repr(_coconut.tuple(a.dims)))
    return xarray.concat(arrs, dim=dims[axis], data_vars="all", coords="different", compat="equals", join="exact")
def _coconut_to_numpy(obj):
    """Convert obj to a numpy array if it's from pandas or xarray, whose own indexing uses labels."""
    obj_module = _coconut_get_base_module(obj)
    if obj_module in _coconut.pandas_modules:
        return obj.to_numpy()
    if obj_module in _coconut.xarray_modules:
        import xarray
        return (obj.to_dataframe() if _coconut.isinstance(obj, xarray.Dataset) else obj).to_numpy()
    return obj
def _coconut_shared_class(name, cls, cached_module=None):
    """Get the class that all copies of the header in this process (e.g. a library's and its user's, possibly from different versions of Coconut) use for the given built-in, given this copy's version of it, cls. That's the first copy's class, since an except clause only catches subclasses of the class it names, updated if cls has a newer _coconut_shared_version. (Headers from Coconut 3.3.1 and older don't register theirs, and look for it in cached_module, so it's looked for and put there too.)"""
    key = _coconut_py_str("_coconut_" + name)
    shared = _coconut_sys.__dict__.get(key)
    if shared is None and cached_module is not None:
        shared = _coconut.getattr(cached_module, name, None)
    uses_cls = shared is None
    if uses_cls:
        shared = cls
    elif shared is not cls and _coconut.getattr(shared, "_coconut_shared_version", 1) < cls._coconut_shared_version:
        uses_cls = True
        for attr, value in _coconut.list(cls.__dict__.items()):
            if attr not in ("__module__", "__qualname__", "__dict__", "__weakref__", "__doc__"):
                try:
                    _coconut.setattr(shared, attr, value)
                except (_coconut.AttributeError, _coconut.TypeError):
                    pass
    shared = _coconut_sys.__dict__.setdefault(key, shared)
    if uses_cls and _coconut_sys.version_info < (3,):
        module = _coconut_sys.modules.get(__name__)
        if _coconut.getattr(module, "_coconut_shared_class", None) is _coconut_shared_class:
            _coconut_sys.__dict__.setdefault("_coconut_shared_class_modules", []).append(module)
    if name == "MatchError" and _coconut_py_str("_coconut_cached__coconut__") not in _coconut_sys.modules:
        cached_holder = _coconut.types.ModuleType(_coconut_py_str("_coconut_cached__coconut__"))
        cached_holder.MatchError = shared
        _coconut_sys.modules.setdefault(_coconut_py_str("_coconut_cached__coconut__"), cached_holder)
    return shared
class CoconutWarning(Warning):
    """Exception class used for all Coconut warnings."""
    __slots__ = ()
    _coconut_shared_version = 1
CoconutWarning = _coconut_shared_class("CoconutWarning", CoconutWarning)
_coconut_CoconutWarning = CoconutWarning
class MatchError(_coconut_baseclass, Exception):
    """Pattern-matching error. Has attributes .pattern, .value, and .message."""
    max_val_repr_len = 500
    _coconut_shared_version = 3
    def __init__(self, pattern=None, value=None, _unmatched_kwargs=(), _left_out=None):
        self.pattern = pattern
        self.value = value
        self._unmatched_kwargs = _coconut.tuple(_unmatched_kwargs)
        self._left_out = _left_out
        self._message = None
    @property
    def message(self):
        if self._message is None:
            val_repr = _coconut.repr(self.value)
            self._message = "pattern-matching failed for %s in %s" % (_coconut.repr(self.pattern), val_repr if _coconut.len(val_repr) <= self.max_val_repr_len else val_repr[:self.max_val_repr_len] + "...")
            if self._unmatched_kwargs:
                self._message += " (unmatched keyword arguments: " + ", ".join(self._unmatched_kwargs) + ")"
            self._message += self._get_left_out_hint()
            _coconut.Exception.__init__(self, self._message)
        return self._message
    def _get_left_out_hint(self):
        if _coconut.isinstance(self._left_out, _coconut.tuple):
            self._left_out = _coconut_left_out_hint(*self._left_out)
        return self._left_out or ""
    def __repr__(self):
        self.message
        return _coconut.Exception.__repr__(self)
    def __str__(self):
        self.message
        return _coconut.Exception.__str__(self)
    def __unicode__(self):
        self.message
        return _coconut.Exception.__unicode__(self)
    def __reduce__(self):
        return (self.__class__, (self.pattern, self.value), {"_message": self._message, "_unmatched_kwargs": self._unmatched_kwargs, "_left_out": self._get_left_out_hint()})
    def __setstate__(self, state):
        _coconut_baseclass.__setstate__(self, state)
        if self._message is not None:
            _coconut.Exception.__init__(self, self._message)
MatchError = _coconut_shared_class("MatchError", MatchError, _coconut_cached__coconut__)
class _coconut_base_FunctionMatchError(MatchError):
    """Base class for the MatchErrors that the patterns of an addpattern function raise when they don't match.

    Each pattern that doesn't match raises one, so these skip MatchError.__init__ (which would make every
    one of them slower to raise) and only fill in .pattern and .value (and the others) from .args when they're needed."""
    __init__ = _coconut.Exception.__init__
    pattern_iterators = None
    def args_left(self, args, kwargs):
        """Get what the pattern after the one that raised this, which was called with args and kwargs, should be called with."""
        return (args, kwargs) if self.pattern_iterators is None else self.pattern_iterators.args_left(args, kwargs)
    def __getattr__(self, name):
        if name in ("pattern", "value", "_message", "_unmatched_kwargs", "_left_out"):
            MatchError.__init__(self, *self.args[:4])
        # (not object.__getattribute__, which on Python 2 is that of Coconut's own object class, which PyPy only lets take instances of it)
        return _coconut.Exception.__getattribute__(self, name)
_coconut_tuple, _coconut_MethodType, _coconut_BuiltinFunctionType, _coconut_functools_partial = _coconut.tuple, _coconut.types.MethodType, _coconut.types.BuiltinFunctionType, _coconut.functools.partial
def _coconut_tail_call(_coconut_func, *args, **kwargs):
    """Make a tail call of _coconut_func, for the loop of the tail call optimized function that it's returned to to make.

    Tail calls are tuples that start with this function, which nothing else can return, since they're the fastest objects to make and recognize.
    What comes next is what the loop has to call, which for a tail call optimized function is the function that it wraps (see _coconut_tail_call_of)."""
    tail_caller = _coconut_tail_call_of(_coconut_func)
    if tail_caller is not _coconut_func:
        return tail_caller(*args, **kwargs)
    return (_coconut_tail_call, _coconut_func, args, kwargs)
def _coconut_tco(func):
    def tail_caller(*args, **kwargs):
        return (_coconut_tail_call, func, args, kwargs)
    def tail_call_optimized_func(*args, **kwargs):
        # (passing on empty **kwargs is slower, and some built-ins, like string.templatelib.Template, even reject it)
        result = func(*args, **kwargs) if kwargs else func(*args)  # use 'coconut --no-tco' to clean up your traceback
        while _coconut_type(result) is _coconut_tuple and result and result[0] is _coconut_tail_call:
            _, call_func, args, kwargs = result
            result = call_func(*args, **kwargs) if kwargs else call_func(*args)  # use 'coconut --no-tco' to clean up your traceback
        return result
        tail_caller
    if _coconut_knows_copied_func_attrs:
        _coconut_update_wrapper(tail_call_optimized_func, func)
        tail_call_optimized_func.__kwdefaults__ = func.__kwdefaults__
    else:
        _coconut.functools.update_wrapper(tail_call_optimized_func, func)
    tail_call_optimized_func.__defaults__ = func.__defaults__
    tail_call_optimized_func._coconut_tco_func = func
    return tail_call_optimized_func
_coconut_has_param_kinds = _coconut_sys.version_info >= (3, 8) and _coconut_sys.implementation.name == "cpython"
def _coconut_def_params(pos_only=0, kwd_only=0, required=(), star_arg=False, dubstar_arg=False):
    """Make a function with parameters that are all normal ones into one whose first pos_only parameters are positional-only, and whose
    last ones are, in order, kwd_only keyword-only ones (where the ones whose indices are in required have no default), *args if star_arg,
    and **kwargs if dubstar_arg (which is the order that Python stores them in), for targets without syntax for all of those kinds of
    parameters."""
    def make_params(func):
        code, defaults = func.__code__, func.__defaults__ or ()
        num_after_pos = kwd_only + star_arg + dubstar_arg
        num_pos, num_pos_defaults = code.co_argcount - num_after_pos, _coconut.len(defaults) - num_after_pos
        pos_names, kwd_names = code.co_varnames[:num_pos], code.co_varnames[num_pos:num_pos + kwd_only]
        kwd_defaults = _coconut_py_dict((name, defaults[num_pos_defaults + i]) for i, name in _coconut.enumerate(kwd_names) if i not in required)
        if _coconut_has_param_kinds:
            func.__code__ = code.replace(co_argcount=num_pos, co_posonlyargcount=pos_only, co_kwonlyargcount=kwd_only, co_flags=code.co_flags | (4 if star_arg else 0) | (8 if dubstar_arg else 0))
            func.__defaults__, func.__kwdefaults__ = defaults[:num_pos_defaults] or None, kwd_defaults or None
            func_with_params = func
        else:
            required_pos_names, by_name = pos_names[:num_pos - num_pos_defaults], _coconut.frozenset(pos_names[pos_only:] + kwd_names)
            def func_with_params(*args, **kwargs):
                extra_kwargs = {}
                if not by_name.issuperset(kwargs):
                    for name in _coconut.list(kwargs):
                        if name not in by_name:
                            extra_kwargs[name] = kwargs.pop(name)
                    if not dubstar_arg:
                        passed_pos_only = [name for name in pos_names[:pos_only] if name in extra_kwargs]
                        if passed_pos_only:
                            raise _coconut_params_error(func, "got some positional-only arguments passed as keyword arguments: '" + ", ".join(passed_pos_only) + "'")
                        raise _coconut_params_error(func, "got an unexpected keyword argument '" + _coconut.next(_coconut.iter(extra_kwargs)) + "'")
                if _coconut.len(args) > num_pos and not star_arg:
                    raise _coconut_params_error(func, "takes " + ("from " + _coconut.str(num_pos - num_pos_defaults) + " to " if num_pos_defaults else "") + _coconut.str(num_pos) + " positional argument" + ("s" if num_pos != 1 or num_pos_defaults else "") + " but " + _coconut.str(_coconut.len(args)) + (" were" if _coconut.len(args) != 1 else " was") + " given")
                for kind, missing in (("positional", [name for name in required_pos_names[_coconut.len(args):] if name not in kwargs]), ("keyword-only", [kwd_names[i] for i in required if kwd_names[i] not in kwargs])):
                    if missing:
                        raise _coconut_params_error(func, "missing " + _coconut.str(_coconut.len(missing)) + " required " + kind + " argument" + ("s" if _coconut.len(missing) != 1 else "") + ": " + ", ".join("'" + name + "'" for name in missing))
                if star_arg:
                    kwargs[code.co_varnames[num_pos + kwd_only]] = args[num_pos:]
                if dubstar_arg:
                    kwargs[code.co_varnames[num_pos + kwd_only + star_arg]] = extra_kwargs
                return func(*args[:num_pos], **kwargs)
            _coconut_update_wrapper(func_with_params, func)
        func_with_params._coconut_param_defaults = defaults
        return func_with_params
    return make_params
def _coconut_params_error(func, message):
    return _coconut.TypeError(_coconut.getattr(func, "__qualname__", func.__name__) + "() " + message)
_coconut_tco_code = _coconut_tco(lambda: None).__code__
_coconut_tco_tail_caller_cell = _coconut_tco_code.co_freevars.index("tail_caller")
def _coconut_tail_call_of(func):
    """Get what a tail call of func calls, as in 'return _coconut_tail_call_of(func)(*args)' in a tail call optimized function.

    That's a function that returns a tail call of func, for the loop of the tail call optimized function to make in its place,
    if func can return tail calls itself (it's a tail call optimized function, a pattern-matching function defined with
    addpattern, a method or partial of one, or a composition that ends with one), and func itself otherwise, since then
    making the tail call would only call func from that loop (the frame of the tail call optimized function stays on the
    stack while it runs, as it would if the function weren't tail call optimized).

    The tail calls of a tail call optimized function call the function that it wraps, rather than starting another loop. Those
    are exactly the functions with _coconut_tco_code, and what makes their tail calls is read from their closure, since decorators
    that use functools.wraps copy attributes like _coconut_tco_func onto their wrappers, which may themselves be tail call optimized."""
    func_type = _coconut_type(func)
    if func_type is _coconut_FunctionType:
        if func.__code__ is not _coconut_tco_code:
            return func
        return func.__closure__[_coconut_tco_tail_caller_cell].cell_contents
    if func_type is _coconut_type or func_type is _coconut_BuiltinFunctionType:
        return func
    if func_type is _coconut_MethodType:
        method_func = func.__func__
        method_func_type = _coconut_type(method_func)
        if method_func_type is _coconut_FunctionType:
            if method_func.__code__ is not _coconut_tco_code:
                return func
            tail_caller = method_func.__closure__[_coconut_tco_tail_caller_cell].cell_contents
        elif method_func_type is _coconut_base_pattern_func:
            tail_caller = method_func._coconut_tail_caller
        else:
            return func
        return tail_caller if func.__self__ is None else _coconut_MethodType(tail_caller, func.__self__)
    if func_type is _coconut_base_pattern_func:
        return func._coconut_tail_caller
    if func_type is _coconut_partial or func_type is _coconut_functools_partial:
        tail_caller = _coconut_tail_call_of(func.func)
        return func if tail_caller is func.func else _coconut_functools_partial(tail_caller, *func.args, **func.keywords)
    if func_type is _coconut_complex_partial:
        return func if _coconut_tail_call_of(func.func) is func.func else func._coconut_tail_caller
    if func_type is _coconut_base_compose and func._coconut_func_infos:
        last_func = func._coconut_func_infos[-1][0]
        return func if _coconut_tail_call_of(last_func) is last_func else func._coconut_tail_caller
    return func
def _coconut_is_reiterable(iterable):
    """Whether iterable is known to give the same items every time it's iterated over."""
    if _coconut.isinstance(iterable, (_coconut.list, _coconut.tuple)):
        return True
    if _coconut_type(iterable) in _coconut_iterator_types:
        return False
    while _coconut.isinstance(iterable, _coconut_lazy_slice):
        iterable = iterable.iter
    return _coconut.isinstance(iterable, _coconut.reiterables) or _coconut.isinstance(iterable, _coconut_base_parallel_map) and not iterable.stream
@_coconut_wraps(_coconut.itertools.tee)
def tee(iterable, n=2):
    if n < 0:
        raise _coconut.ValueError("tee: n cannot be negative")
    elif n == 0:
        return ()
    if not _coconut.hasattr(_coconut_type(iterable), "__iter__"):
        _coconut_check_iterable(tee, iterable)
    if n == 1:
        return (iterable,)
    elif _coconut_is_reiterable(iterable):
        return (iterable,) * n
    else:
        if _coconut.getattr(iterable, "__getitem__", None) is not None or _coconut.isinstance(iterable, (_coconut.tee_type, _coconut.abc.Sized, _coconut.abc.Container)):
            existing_copies = [iterable]
            while _coconut.len(existing_copies) < n:
                try:
                    copy = _coconut.copy.copy(iterable)
                except _coconut.TypeError:
                    break
                else:
                    existing_copies.append(copy)
            else:
                return _coconut.tuple(existing_copies)
        return _coconut.itertools.tee(iterable, n)
def _coconut_iter_source(self, might_be):
    return (self.iter,)
def _coconut_iters_sources(self, might_be):
    return self.iters
def _coconut_is_used_up(iterable, might_be=False):
    """Whether going through iterable takes its items from an iterator, so that going through it again only gives what's left: it's either an iterator or a lazy iterable, such as a map, over one. Only counts the parts of a chain that haven't been evaluated yet, any of which could be an iterator, if might_be."""
    if _coconut.isinstance(iterable, (_coconut.list, _coconut.tuple)):
        return False
    get_sources = _coconut.getattr(_coconut_type(iterable), "_coconut_sources", None)
    if get_sources is None:
        return _coconut.isinstance(iterable, _coconut.abc.Iterator) and _coconut.iter(iterable) is iterable
    return _coconut.any(_coconut_is_used_up(source, might_be) for source in get_sources(iterable, might_be))
def _coconut_check_iterable(cls, iterable):
    """Raise an error that says what cls is called if iterable, whose type has no __iter__, can't be iterated over."""
    if not _coconut.hasattr(_coconut_type(iterable), "__getitem__"):
        try:
            _coconut.iter(iterable)
        except _coconut.TypeError:
            is_iterable = False
        else:
            is_iterable = True
        if not is_iterable:
            raise _coconut.TypeError(cls.__name__ + ": '" + _coconut_type(iterable).__name__ + "' object is not iterable")
def _coconut_not_callable_error(cls, func):
    return _coconut.TypeError(cls.__name__ + ": '" + _coconut_type(func).__name__ + "' object is not callable")
class _coconut_has_iter(_coconut_baseclass):
    __slots__ = ("iter",)
    _coconut_sources = _coconut_iter_source
    def __new__(cls, iterable):
        try:
            _coconut_type(iterable).__iter__
        except _coconut.AttributeError:
            _coconut_check_iterable(cls, iterable)
        self = _coconut.super(_coconut_has_iter, cls).__new__(cls)
        self.iter = iterable
        return self
    def get_new_iter(self):
        """Tee the underlying iterator."""
        return _coconut_reiterable_attr(self, "iter")
    def __fmap__(self, func):
        return map(func, self)
class _coconut_failed_iterator(_coconut_baseclass):
    """Raises the given error again every time its next item is needed."""
    __slots__ = ("error", "traceback", "context")
    def __init__(self, error, traceback=None):
        self.error = error
        self.traceback = traceback
        self.context = _coconut.getattr(error, "__context__", None)
    def __iter__(self):
        return self
    def __next__(self):
        if _coconut_sys.version_info >= (3,):
            self.error.__traceback__ = self.traceback
            self.error.__context__ = self.context
        raise self.error
    def __reduce__(self):
        return (self.__class__, (self.error,))
def _coconut_get_failed_iterator():
    """Get what to replace an iterator with once it has raised the error that's being handled, or None if it can still be used.

    An iterator can't be used after an error, since a generator just ends there, and something like Python's map skips the item, neither of which can be told apart from the right items."""
    _, err, traceback = _coconut_sys.exc_info()
    traceback = traceback and traceback.tb_next
    if not _coconut.isinstance(err, _coconut.Exception):
        return _coconut_failed_iterator(_coconut.RuntimeError("cannot get the rest of the items, since " + _coconut_type(err).__name__ + " interrupted getting one of them"))
    if traceback is None and _coconut_type(err) is _coconut.ValueError and err.args == ("generator already executing",):
        return None
    return _coconut_failed_iterator(err, traceback)
def _coconut_get_source(iterable):
    """Get an iterator over iterable that can be looped over in parts."""
    source = _coconut.iter(iterable)
    if not _coconut.hasattr(source, "__iter__") or _coconut.iter(source) is not source:
        return _coconut.map(_coconut.next, _coconut.itertools.repeat(source))
    return source
class reiterable(_coconut_has_iter):
    """Allow an iterator to be iterated over multiple times with the same results.

    reiterable objects are thread-safe: they can be iterated over and indexed into from multiple threads at once,
    and the underlying iterator is only ever advanced by one thread at a time."""
    __slots__ = ("lock", "cache", "source")
    _coconut_sources = None
    def __new__(cls, iterable):
        # (generators are neither reiterable nor copyable, which is slow to check for anything else)
        is_generator = _coconut_type(iterable) is _coconut.types.GeneratorType
        if not is_generator and _coconut_is_reiterable(iterable):
            return iterable
        self = _coconut.super(reiterable, cls).__new__(cls, iterable)
        self.lock = _coconut.threading.RLock()
        # (objects that look like they can be copied are copied instead of cached; tee objects can be copied, but their copies aren't thread-safe)
        if not is_generator and not _coconut.isinstance(iterable, _coconut.tee_type) and (_coconut.getattr(iterable, "__getitem__", None) is not None or _coconut.isinstance(iterable, (_coconut.abc.Sized, _coconut.abc.Container))):
            self.source = None
            self.cache = None
        else:
            self.source = iterable if is_generator else _coconut_get_source(iterable)
            self.cache = []
        return self
    def _get_copy(self):
        """Copy the underlying iterable, or return _coconut_sentinel if its items are cached instead."""
        if self.cache is None:
            try:
                return _coconut.copy.copy(self.iter)
            except _coconut.TypeError:
                with self.lock:
                    if self.cache is None:
                        self.source = _coconut_get_source(self.iter)
                        self.cache = []
        return _coconut_sentinel
    def _source_failed(self):
        """Remember the error from getting an item from the source, which is being handled in the function that called this."""
        if self.source is not None and not _coconut.isinstance(self.source, _coconut_failed_iterator):
            self.source = _coconut_get_failed_iterator() or self.source
    def _cache_to(self, num_items):
        """Make sure the first num_items items are cached, returning whether there are that many."""
        cache = self.cache
        if _coconut.len(cache) >= num_items:
            return True
        with self.lock:
            while _coconut.len(cache) < num_items:
                source = self.source
                if source is None:
                    return False
                try:
                    item = _coconut.next(source)
                except _coconut.StopIteration:
                    self.source = None
                    return False
                except:
                    self._source_failed()
                    self = source = None
                    raise
                cache.append(item)
        return True
    def _iter_cache(self):
        """Iterate over the cached items, caching more as needed."""
        cache = self.cache
        lock = self.lock
        ind = 0
        while True:
            while ind < _coconut.len(cache):
                yield cache[ind]
                ind += 1
            lock.acquire()
            has_lock = True
            try:
                if ind < _coconut.len(cache):
                    continue
                source = self.source
                if source is None:
                    return
                for item in source:
                    cache.append(item)
                    ind += 1
                    has_lock = False
                    lock.release()
                    yield item
                    lock.acquire()
                    has_lock = True
                    if ind < _coconut.len(cache) or self.source is not source:
                        break
                else:
                    self.source = None
                    return
            except:
                if has_lock:
                    self._source_failed()
                self = source = None
                raise
            finally:
                if has_lock:
                    lock.release()
    def get_new_iter(self):
        """Get a new iterator over the underlying iterable, starting from the beginning."""
        new_iter = self._get_copy()
        if new_iter is _coconut_sentinel:
            return self._iter_cache()
        return new_iter
    def __iter__(self):
        if self.cache is not None:
            return _coconut.iter(self.cache) if self.source is None else self._iter_cache()
        return _coconut.iter(self.get_new_iter())
    def __repr__(self):
        return "reiterable(%s)" % (_coconut.repr(self.iter),)
    def __reduce__(self):
        return (self.__class__, (self.iter,))
    def __reduce_ex__(self, _):
        if self.cache is None:
            return self.__reduce__()
        with self.lock:
            return (self.__class__, (self.iter,), {"cache": _coconut.list(self.cache), "source": self.source})
    def __setstate__(self, setvars):
        with self.lock:
            _coconut_has_iter.__setstate__(self, setvars)
    def __copy__(self):
        return self
    def __getitem__(self, index):
        if self.cache is not None:
            if _coconut.isinstance(index, _coconut.slice):
                return _coconut_iter_getitem_by_iteration(self, index)
            index = _coconut.operator.index(index)
            if index >= 0:
                if not self._cache_to(index + 1):
                    raise _coconut.IndexError(".$[] index out of range")
                return self.cache[index]
        return _coconut_iter_getitem(self.get_new_iter(), index)
    def __reversed__(self):
        new_iter = self._get_copy()
        if new_iter is not _coconut_sentinel:
            return reversed(new_iter)
        with self.lock:
            source = self.source
            if source is not None:
                try:
                    for item in source:
                        self.cache.append(item)
                except:
                    self._source_failed()
                    self = source = None
                    raise
                self.source = None
        return reversed(self.cache)
    def __len__(self):
        if self.cache is not None or not _coconut_is_sized(self.iter):
            raise _coconut_no_len_error(self)
        return _coconut.len(self.iter)
    def __contains__(self, elem):
        return elem in self.get_new_iter()
    def count(self, elem):
        """Count the number of times elem appears in the iterable."""
        return _coconut_count_in(self.get_new_iter(), elem)
    def index(self, elem):
        """Find the index of the first occurrence of elem in the iterable."""
        return _coconut_index_in(self.get_new_iter(), elem, self)
# (these are the types to check for first, since asking the abstract base classes in reiterables about them takes much longer)
_coconut_plain_reiterables = (_coconut.list, _coconut.tuple, reiterable, _coconut.range, _coconut.str, _coconut.dict, _coconut.set, _coconut.frozenset)
_coconut.reiterables = _coconut_plain_reiterables + _coconut.reiterables
def _coconut_lazy_list(items):
    """Make the lazy list with the items that the given generator evaluates."""
    self = _coconut.object.__new__(reiterable)
    self.iter = self.source = items
    self.lock = _coconut.threading.RLock()
    self.cache = []
    return self
_coconut_reiterable_lock = _coconut.threading.RLock()
def _coconut_reiterable_attr(obj, attr):
    """Replace the iterable in the given attribute of obj with a reiterable of it, returning that reiterable.

    Thread-safe, such that two threads can never wrap the same iterator in two different reiterables."""
    iterable = _coconut.getattr(obj, attr)
    if _coconut.isinstance(iterable, _coconut_plain_reiterables):
        return iterable
    with _coconut_reiterable_lock:
        new_iter = reiterable(_coconut.getattr(obj, attr))
        _coconut.setattr(obj, attr, new_iter)
    return new_iter
def _coconut_reiterable_attrs(obj, attr):
    """Replace the iterables in the given attribute of obj with reiterables of them, returning those reiterables.

    Thread-safe, such that two threads can never wrap the same iterator in two different reiterables."""
    iterables = _coconut.getattr(obj, attr)
    for iterable in iterables:
        if not _coconut.isinstance(iterable, _coconut_plain_reiterables):
            break
    else:
        return iterables
    with _coconut_reiterable_lock:
        new_iters = _coconut.tuple(reiterable(it) for it in _coconut.getattr(obj, attr))
        _coconut.setattr(obj, attr, new_iters)
    return new_iters
def _coconut_is_sized(iterable):
    """Check whether iterable is Sized, quickly for most iterables, since checking against the ABC is slow."""
    return _coconut.isinstance(iterable, (_coconut.tuple, _coconut.list)) or _coconut.hasattr(iterable.__class__, "__len__") and _coconut.isinstance(iterable, _coconut.abc.Sized)
def _coconut_no_len_error(obj):
    """The TypeError that len() raises for an object that doesn't know its length."""
    return _coconut.TypeError("object of type '%s' has no len()" % (obj.__class__.__name__,))
def _coconut_reverse_for_iter(iterable):
    """Python's reversed(iterable), for iterating over Coconut's reversed() of it, which, when iterable can't be reversed (e.g. it's an iterator), can still be indexed and sliced, but not iterated over."""
    try:
        return _coconut.reversed(iterable)
    except _coconut.TypeError:
        if _coconut.getattr(iterable, "__reversed__", None) is not None:
            raise
    if _coconut.isinstance(iterable, (_coconut.dict,) + _coconut_dict_view_types):
        return _coconut.reversed(_coconut.list(iterable))
    raise _coconut.TypeError("'%s' object is not reversible, so reversed() of it can be indexed and sliced but not iterated over (use reversed(list(...)) to iterate over it in reverse)" % (iterable.__class__.__name__,))
def _coconut_iter_raising(err):
    """An iterator that raises err once it's iterated over, for errors that Python's built-ins would replace with their own if __iter__ raised them (str.join replaces any TypeError from it)."""
    raise err
    yield
def _coconut_reversed_arg(iterable):
    """Coconut's reversed() of iterable, for passing to a built-in like map that iterates over its arguments right away: if it can't be iterated over, raise the error explaining why now, since PyPy's built-ins replace it with their own."""
    reversed_iterable = reversed(iterable)
    if _coconut.isinstance(reversed_iterable, reversed) and _coconut.getattr(reversed_iterable, "next_iter", None) is None:
        _coconut_reverse_for_iter(reversed_iterable.iter)
    return reversed_iterable
def _coconut_reversed_items(iterable):
    """The items of iterable in reverse, by going through all of them if it can't be reversed."""
    try:
        return _coconut_reversed_arg(iterable)
    except _coconut.TypeError as err:
        if _coconut.getattr(err, "_coconut_never_ends", False) or _coconut_never_ends(iterable):
            raise
    return _coconut.tuple(iterable)[::-1]
def _coconut_reversed_tuple(iterable):
    """A tuple of the items of a lazy iterable in reverse, without using it up."""
    if _coconut_never_ends(iterable):
        raise _coconut_not_reversible_error(iterable)
    return _coconut.tuple(_coconut.copy.copy(iterable))[::-1]
def _coconut_not_reversible_error(obj):
    err = _coconut.TypeError(_coconut.repr(obj) + " object is not reversible")
    err._coconut_never_ends = _coconut_never_ends(obj)
    return err
def _coconut_never_ends(iterable):
    """Whether iterable is known to be infinite, because it's made from a count, or an iterate or cycle without times."""
    if not _coconut.isinstance(iterable, _coconut_baseclass):
        return False
    if _coconut.isinstance(iterable, count):
        return True
    if _coconut.hasattr(iterable, "times"):
        return iterable.times is None
    if _coconut.isinstance(iterable, _coconut_lazy_slice) and (iterable.length is not None or iterable.stop is not None) or _coconut.getattr(iterable, "_coconut_ends_early", False):
        return False
    if _coconut.isinstance(iterable, reiterable):
        return _coconut_never_ends(iterable.iter)
    get_sources = _coconut.getattr(_coconut_type(iterable), "_coconut_sources", None)
    if get_sources is None:
        return False
    sources = get_sources(iterable, False)
    if not _coconut.isinstance(iterable, (map, zip)) or _coconut.isinstance(iterable, zip_longest):
        return _coconut.any(_coconut_never_ends(it) for it in sources)
    return _coconut.len(sources) > 0 and _coconut.all(_coconut_never_ends(it) for it in sources)
def _coconut_slice_needs_len(index):
    """Whether slicing by index counts from the end or backwards, which needs the length of what's being sliced."""
    return (index.start is not None and index.start < 0) or (index.stop is not None and index.stop < 0) or (index.step is not None and index.step < 0)
def _coconut_slice_for_len(index, length):
    """Turn the slice index into one that picks the same indices from the start of anything with at least length items."""
    positions = _coconut.range(length)[index]
    if not positions:
        return _coconut.slice(0, 0)
    return _coconut.slice(positions.start, positions.stop if positions.stop >= 0 else None, positions.step)
def _coconut_get_len(iterable):
    """Get the length of iterable, or None if it doesn't know its length."""
    if _coconut_type(iterable) is reiterable and iterable.cache is not None:
        return None
    if not _coconut_is_sized(iterable):
        return None
    try:
        iter_len = iterable.__len__()
    except _coconut.TypeError:
        return None
    return None if iter_len is _coconut.NotImplemented else iter_len
def _coconut_get_lens(iterables):
    """Get the lengths of iterables, or None if any of them doesn't know its length."""
    iter_lens = []
    for it in iterables:
        iter_len = _coconut.len(it) if _coconut.isinstance(it, (_coconut.tuple, _coconut.list)) else _coconut_get_len(it)
        if iter_len is None:
            return None
        iter_lens.append(iter_len)
    return iter_lens
_coconut_plain_sequences = (_coconut.list, _coconut.tuple)
def _coconut_is_in(iterable, elem):
    """Whether elem is one of the items of the given reiterable iterable."""
    if _coconut_type(iterable) in _coconut_plain_sequences:
        return elem in iterable
    if not _coconut.isinstance(iterable, _coconut.str_like_types):
        try:
            return elem in iterable
        except _coconut.TypeError:
            if not _coconut.isinstance(iterable, (_coconut.abc.Set, _coconut.abc.Mapping)):
                raise
    return _coconut.any(item is elem or item == elem for item in iterable)
def _coconut_count_in(iterable, elem):
    """Count the number of times elem appears in the given reiterable iterable."""
    if _coconut_type(iterable) in _coconut_plain_sequences:
        return iterable.count(elem)
    if _coconut.isinstance(iterable, (_coconut.abc.Set, _coconut.abc.Mapping)):
        return _coconut.int(_coconut_is_in(iterable, elem))
    count_method = _coconut.getattr(iterable, "count", None)
    if count_method is not None and not _coconut.isinstance(iterable, _coconut.str_like_types):
        return count_method(elem)
    return _coconut.sum(1 for item in iterable if item is elem or item == elem)
def _coconut_index_in(iterable, elem, obj=None):
    """Find the index of the first occurrence of elem in the given reiterable iterable."""
    index_method = _coconut.getattr(iterable, "index", None)
    if index_method is not None and not _coconut.isinstance(iterable, _coconut.str_like_types):
        return index_method(elem)
    for ind, item in _coconut.enumerate(iterable):
        if item is elem or item == elem:
            return ind
    raise _coconut.ValueError("%r is not in %r" % (elem, iterable if obj is None else obj))
def _coconut_iter_contains(self, elem):
    """Check whether elem is in the iterable (without using it up)."""
    return _coconut.any(item is elem or item == elem for item in _coconut.copy.copy(self))
def _coconut_iter_count(self, elem):
    """Count the number of times elem appears in the iterable (without using it up)."""
    return _coconut.sum(1 for item in _coconut.copy.copy(self) if item is elem or item == elem)
def _coconut_iter_index(self, elem):
    """Find the index of the first occurrence of elem in the iterable (without using it up)."""
    for ind, item in _coconut.enumerate(_coconut.copy.copy(self)):
        if item is elem or item == elem:
            return ind
    raise _coconut.ValueError("%r is not in %r" % (elem, self))
def _coconut_caching_reiterable(iterable):
    """Make iterable reiterable by caching its items, even if it could be copied instead."""
    reit = reiterable(iterable)
    if reit is not iterable and reit.cache is None:
        # (no other thread can have this new reiterable yet)
        reit.source = _coconut_get_source(iterable)
        reit.cache = []
    return reit
def _coconut_is_deep_reiterable(iterable, levels):
    """Whether iterable, and its items down to the given number of levels, can already be iterated over multiple times."""
    if not _coconut_is_reiterable(iterable):
        return False
    # (only containers can be looked into, since getting the items of anything else could evaluate ones that are never used, as in xs :: ys)
    return not levels or _coconut.isinstance(iterable, (_coconut.abc.Sequence, _coconut.abc.Mapping, _coconut.abc.Set)) and _coconut.all(_coconut_is_deep_reiterable(it, levels - 1) for it in iterable)
def _coconut_deep_reiterable(iterable, levels):
    """Make iterable, and its items down to the given number of levels, reiterable."""
    if _coconut_is_deep_reiterable(iterable, levels):
        return iterable
    if levels:
        iterable = (_coconut_deep_reiterable(it, levels - 1) for it in iterable)
    return reiterable(iterable)
def _coconut_iter_getitem_special_case(iterable, start, stop, step):
    iterable = _coconut.itertools.islice(iterable, start, None)
    cache = _coconut.collections.deque(_coconut.itertools.islice(iterable, -stop), maxlen=-stop)
    for index, item in _coconut.enumerate(iterable):
        cached_item = cache.popleft()
        if index % step == 0:
            yield cached_item
        cache.append(item)
def _coconut_iter_getitem(iterable, index):
    """Iterator slicing works just like sequence slicing, including support for negative indices and slices, and support for `slice` objects in the same way as can be done with normal slicing.

    Coconut's iterator slicing is very similar to Python's `itertools.islice`, but unlike `itertools.islice`, Coconut's iterator slicing supports negative indices, and will preferentially call an object's `__iter_getitem__` (always used if available) or `__getitem__` (only used if the object is a collections.abc.Sequence). Coconut's iterator slicing is also optimized to work well with all of Coconut's built-in objects, only computing the elements of each that are actually necessary to extract the desired slice.

    Some code taken from more_itertools under the terms of its MIT license.
    """
    iterable_type = _coconut_type(iterable)
    if iterable_type is _coconut.list or iterable_type is _coconut.tuple or iterable_type is _coconut.range:
        try:
            return iterable[index]
        except _coconut.TypeError:
            if not _coconut.isinstance(index, _coconut.slice):
                raise
        return _coconut_iter_getitem_by_iteration(iterable, index)
    obj_iter_getitem = _coconut.getattr(iterable, "__iter_getitem__", None)
    is_sequence_getitem = obj_iter_getitem is None and iterable_type not in _coconut_iterator_types and (_coconut.isinstance(iterable, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(iterable, _coconut.abc.Sequence))
    if is_sequence_getitem:
        obj_iter_getitem = _coconut.getattr(iterable, "__getitem__", None)
    if obj_iter_getitem is not None:
        try:
            result = obj_iter_getitem(index)
        except _coconut.NotImplementedError:
            pass
        except _coconut.TypeError:
            if not (is_sequence_getitem and _coconut.isinstance(index, _coconut.slice)):
                raise
        else:
            return result
    return _coconut_iter_getitem_by_iteration(iterable, index)
def _coconut_sized_slice(obj, obj_len, index):
    """Lazily slice obj, a reiterable of length obj_len that can be indexed into, by the slice index."""
    start, stop, step = index.indices(obj_len)
    return _coconut_sized_lazy_slice(obj, start, None, step, _coconut.len(_coconut.range(start, stop, step)))
def _coconut_iter_getitem_by_iteration(iterable, index):
    """Iterator slicing by iterating over iterable.

    Slicing a reiterable (anything that isn't its own iterator) gives a reiterable."""
    if not _coconut.isinstance(index, _coconut.slice):
        index = _coconut.operator.index(index)
        if index < 0:
            cache = _coconut.collections.deque(iterable, maxlen=-index)
            if _coconut.len(cache) < -index:
                raise _coconut.IndexError(".$[] index out of range")
            return cache[0]
        result = _coconut.next(_coconut.itertools.islice(iterable, index, index + 1), _coconut_sentinel)
        if result is _coconut_sentinel:
            raise _coconut.IndexError(".$[] index out of range")
        return result
    start = _coconut.operator.index(index.start) if index.start is not None else None
    stop = _coconut.operator.index(index.stop) if index.stop is not None else None
    step = _coconut.operator.index(index.step) if index.step is not None else 1
    if step == 0:
        raise _coconut.ValueError("slice step cannot be zero")
    if start is None and stop is None and step == -1:
        obj_reversed = _coconut.getattr(iterable, "__reversed__", None)
        if obj_reversed is not None:
            try:
                result = obj_reversed()
            except _coconut.NotImplementedError:
                pass
            except _coconut.TypeError as err:
                if _coconut.getattr(err, "_coconut_never_ends", False) or _coconut_never_ends(iterable):
                    raise
            else:
                if result is not _coconut.NotImplemented:
                    if _coconut.iter(result) is result and _coconut.iter(iterable) is not iterable:
                        return reversed(iterable)
                    return result
    if _coconut.iter(iterable) is not iterable:
        iter_len = _coconut_get_len(iterable) if _coconut.isinstance(iterable, _coconut.reiterables) else None
        if iter_len is not None:
            start, stop, step = _coconut.slice(start, stop, step).indices(iter_len)
            return _coconut_lazy_slice(iterable, start, None, step, _coconut.len(_coconut.range(start, stop, step)))
        if step > 0:
            return _coconut_lazy_slice(iterable, 0 if start is None else start, stop, step, None)
    if step >= 0:
        start = 0 if start is None else start
        if start < 0:
            cache = _coconut.collections.deque(_coconut.enumerate(iterable, 1), maxlen=-start)
            len_iter = cache[-1][0] if cache else 0
            i = _coconut.max(len_iter + start, 0)
            if stop is None:
                j = len_iter
            elif stop >= 0:
                j = _coconut.min(stop, len_iter)
            else:
                j = _coconut.max(len_iter + stop, 0)
            n = j - i
            if n <= 0:
                return ()
            if n < -start or step != 1:
                cache = _coconut.tuple(_coconut.itertools.islice(cache, 0, n, step))
            return map(_coconut.operator.itemgetter(1), cache)
        elif stop is None or stop >= 0:
            return _coconut.itertools.islice(iterable, start, stop, step)
        else:
            return _coconut_iter_getitem_special_case(iterable, start, stop, step)
    else:
        start = -1 if start is None else start
        if stop is not None and stop < 0:
            n = -stop - 1
            cache = _coconut.collections.deque(_coconut.enumerate(iterable, 1), maxlen=n)
            len_iter = cache[-1][0] if cache else 0
            if start < 0:
                i, j = start, stop
            else:
                i, j = _coconut.min(start - len_iter, -1), None
            return map(_coconut.operator.itemgetter(1), _coconut.tuple(cache)[i:j:step])
        else:
            if stop is not None:
                m = stop + 1
                iterable = _coconut.itertools.islice(iterable, m, None)
            if start < 0:
                i = start
                n = None
            elif stop is None:
                i = None
                n = start + 1
            else:
                i = None
                n = start - stop
            if n is not None:
                if n <= 0:
                    return ()
                iterable = _coconut.itertools.islice(iterable, 0, n)
            return _coconut.tuple(iterable)[i::step]
class _coconut_attritemgetter(_coconut_base_callable):
    __slots__ = ("attr", "is_iter_and_items")
    def __init__(self, attr, *is_iter_and_items):
        self.attr = attr
        self.is_iter_and_items = is_iter_and_items
    def __call__(self, obj):
        out = obj
        if self.attr is not None:
            out = _coconut.getattr(out, self.attr)
        for is_iter, item in self.is_iter_and_items:
            if is_iter:
                out = _coconut_iter_getitem(out, item)
            else:
                out = out[item]
        return out
    def __repr__(self):
        return "." + (self.attr or "") + "".join(("$" if is_iter else "") + "[" + _coconut.repr(item) + "]" for is_iter, item in self.is_iter_and_items)
    def __reduce__(self):
        return (self.__class__, (self.attr,) + self.is_iter_and_items)
class _coconut_compostion_baseclass(_coconut_base_callable):
    def __init__(self, func, *func_infos):
        self._coconut_set_funcs(func, func_infos)
    def _coconut_set_funcs(self, func, func_infos):
        _coconut_update_wrapper(self, func)
        if _coconut.isinstance(func, self.__class__):
            self._coconut_func = func._coconut_func
            func_infos = func._coconut_func_infos + func_infos
        else:
            self._coconut_func = func
        for f_info in func_infos:
            if _coconut.isinstance(f_info[0], self.__class__):
                func_infos = _coconut.tuple(self._coconut_flatten_infos(func_infos))
                break
        self._coconut_func_infos = func_infos
    def _coconut_flatten_infos(self, func_infos):
        """Replace the functions in func_infos that are compositions themselves with the functions that they compose."""
        for f_info in func_infos:
            f = f_info[0]
            if _coconut.isinstance(f, self.__class__):
                yield (f._coconut_func,) + f_info[1:]
                for inner_info in f._coconut_func_infos:
                    yield inner_info
            else:
                yield f_info
    def __reduce__(self):
        return (self.__class__, (self._coconut_func,) + self._coconut_func_infos)
class _coconut_base_compose(_coconut_compostion_baseclass):
    __slots__ = ()
    def __init__(self, func, *func_infos):
        self._coconut_set_funcs(func, func_infos)
        self._coconut_plain_funcs = None
    def _coconut_is_plain(self):
        """Whether this composition doesn't use any star or none-aware pipes."""
        for _, stars, none_aware in self._coconut_func_infos:
            if stars != 0 or none_aware:
                return False
        return True
    def __call__(_coconut_self, *args, **kwargs):
        arg = _coconut_self._coconut_func(*args, **kwargs) if kwargs else _coconut_self._coconut_func(*args)
        plain_funcs = _coconut_self._coconut_plain_funcs
        if plain_funcs is None:
            plain_funcs = _coconut_self._coconut_plain_funcs = _coconut_self._coconut_get_plain_funcs() if _coconut_self._coconut_is_plain() else ()
        if plain_funcs:
            for f in plain_funcs:
                arg = f(arg)
            return arg
        return _coconut_self._coconut_call_funcs(_coconut_self._coconut_func_infos, arg)
    def _coconut_get_plain_funcs(self):
        return _coconut.tuple([_coconut_unary_func(f_info[0]) if _coconut.callable(f_info[0]) else self._coconut_not_callable(f_info[0]) for f_info in self._coconut_func_infos])
    def _coconut_not_callable(self, func):
        """Get what to call in place of func, which isn't callable, which raises an error that says what composition func is in, since that can have been made far from where it's called."""
        def not_callable(arg):
            raise _coconut.TypeError("'" + _coconut_type(func).__name__ + "' object is not callable (in the composition " + _coconut.repr(self) + ")")
        return not_callable
    def _coconut_tail_caller(_coconut_self, *args, **kwargs):
        func_infos = _coconut_self._coconut_func_infos
        last_func, stars, none_aware = func_infos[-1]
        return _coconut_self._coconut_call_funcs(func_infos[:-1] + ((_coconut_tail_call_of(last_func), stars, none_aware),), _coconut_self._coconut_func(*args, **kwargs))
    def _coconut_call_funcs(_coconut_self, func_infos, arg):
        """Call the functions with the given infos on arg in order."""
        for f, stars, none_aware in func_infos:
            if none_aware and arg is None:
                return arg
            if stars == 0:
                arg = f(arg)
            elif stars == 1:
                arg = f(*arg)
            elif stars == 2:
                arg = f(**arg)
            else:
                raise _coconut.RuntimeError("invalid internal stars value " + _coconut.repr(stars) + " in " + _coconut.repr(_coconut_self) + " (you should report this at https://github.com/evhub/coconut/issues/new)")
        return arg
    def __repr__(self):
        return _coconut.repr(self._coconut_func) + " " + " ".join(".." + "?"*none_aware + "*"*stars + "> " + _coconut.repr(f) for f, stars, none_aware in self._coconut_func_infos)
def _coconut_unary_func(func):
    """Get a function that does what calling func with one argument does, which is much faster than func if it's a right section like (.+1) or a composition of two functions."""
    func_type = _coconut_type(func)
    if func_type is _coconut_complex_partial:
        if func._right_arg is not _coconut_sentinel and not func.keywords:
            section_func, right_arg = func.func, func._right_arg
            return lambda arg: section_func(arg, right_arg)
    elif func_type is _coconut_base_compose:
        if _coconut.len(func._coconut_func_infos) == 1 and func._coconut_is_plain():
            first_func, second_func = _coconut_unary_func(func._coconut_func), _coconut_unary_func(func._coconut_func_infos[0][0])
            return lambda arg: second_func(first_func(arg))
    return func
def _coconut_map_iter(func, *iters):
    """Python's map(func, *iters), but if func is a right section or a composition, it calls what func would call itself, which is much faster."""
    func_type = _coconut_type(func)
    if func_type is _coconut_complex_partial:
        if _coconut.len(iters) == 1 and func._right_arg is not _coconut_sentinel and not func.keywords:
            return _coconut.map(func.func, iters[0], _coconut.itertools.repeat(func._right_arg))
    elif func_type is _coconut_base_compose:
        func_infos = func._coconut_func_infos
        if _coconut.len(func_infos) <= 16 and func._coconut_is_plain():
            iterator = _coconut_map_iter(func._coconut_func, *iters)
            for f_info in func_infos:
                f = f_info[0]
                iterator = _coconut_map_iter(f, iterator) if _coconut_type(f) is _coconut_complex_partial else _coconut.map(f, iterator)
            return iterator
    return _coconut.map(func, *iters)
class _coconut_async_compose(_coconut_compostion_baseclass):
    __slots__ = ()
    async def __call__(self, *args, **kwargs):
        arg = await self._coconut_func(*args, **kwargs)
        for f, await_f in self._coconut_func_infos:
            arg = f(arg)
            if await_f:
                arg = await arg
        return arg
    def __repr__(self):
        return _coconut.repr(self._coconut_func) + " " + " ".join("`and_then" + "_await"*await_f + "` " + _coconut.repr(f) for f, await_f in self._coconut_func_infos)
def and_then(first_async_func, second_func):
    """Compose an async function with a normal function.

    Effectively equivalent to:
        def and_then[**T, U, V](
            first_async_func: async (**T) -> U,
            second_func: U -> V,
        ) -> async (**T) -> V =
            async def (*args, **kwargs) => (
                first_async_func(*args, **kwargs)
                |> await
                |> second_func
            )
    """
    return _coconut_async_compose(first_async_func, (second_func, False))
def and_then_await(first_async_func, second_async_func):
    """Compose two async functions.

    Effectively equivalent to:
        def and_then_await[**T, U, V](
            first_async_func: async (**T) -> U,
            second_async_func: async U -> V,
        ) -> async (**T) -> V =
            async def (*args, **kwargs) => (
                first_async_func(*args, **kwargs)
                |> await
                |> second_async_func
                |> await
            )
    """
    return _coconut_async_compose(first_async_func, (second_async_func, True))
def _coconut_forward_compose(func, *funcs):
    """Forward composition operator (..>).

    (..>)(f, g) is effectively equivalent to (*args, **kwargs) => g(f(*args, **kwargs))."""
    return _coconut_base_compose(func, *[(f, 0, False) for f in funcs])
def _coconut_back_compose(*funcs):
    """Backward composition operator (<..).

    (<..)(f, g) is effectively equivalent to (*args, **kwargs) => f(g(*args, **kwargs))."""
    return _coconut_forward_compose(*_coconut.reversed(funcs))
def _coconut_forward_none_compose(func, *funcs):
    """Forward none-aware composition operator (..?>).

    (..?>)(f, g) is effectively equivalent to (*args, **kwargs) => g?(f(*args, **kwargs))."""
    return _coconut_base_compose(func, *[(f, 0, True) for f in funcs])
def _coconut_back_none_compose(*funcs):
    """Backward none-aware composition operator (<..?).

    (<..?)(f, g) is effectively equivalent to (*args, **kwargs) => f?(g(*args, **kwargs))."""
    return _coconut_forward_none_compose(*_coconut.reversed(funcs))
def _coconut_forward_star_compose(func, *funcs):
    """Forward star composition operator (..*>).

    (..*>)(f, g) is effectively equivalent to (*args, **kwargs) => g(*f(*args, **kwargs))."""
    return _coconut_base_compose(func, *[(f, 1, False) for f in funcs])
def _coconut_back_star_compose(*funcs):
    """Backward star composition operator (<*..).

    (<*..)(f, g) is effectively equivalent to (*args, **kwargs) => f(*g(*args, **kwargs))."""
    return _coconut_forward_star_compose(*_coconut.reversed(funcs))
def _coconut_forward_none_star_compose(func, *funcs):
    """Forward none-aware star composition operator (..?*>).

    (..?*>)(f, g) is effectively equivalent to (*args, **kwargs) => g?(*f(*args, **kwargs))."""
    return _coconut_base_compose(func, *[(f, 1, True) for f in funcs])
def _coconut_back_none_star_compose(*funcs):
    """Backward none-aware star composition operator (<*?..).

    (<*?..)(f, g) is effectively equivalent to (*args, **kwargs) => f?(*g(*args, **kwargs))."""
    return _coconut_forward_none_star_compose(*_coconut.reversed(funcs))
def _coconut_forward_dubstar_compose(func, *funcs):
    """Forward double star composition operator (..**>).

    (..**>)(f, g) is effectively equivalent to (*args, **kwargs) => g(**f(*args, **kwargs))."""
    return _coconut_base_compose(func, *[(f, 2, False) for f in funcs])
def _coconut_back_dubstar_compose(*funcs):
    """Backward double star composition operator (<**..).

    (<**..)(f, g) is effectively equivalent to (*args, **kwargs) => f(**g(*args, **kwargs))."""
    return _coconut_forward_dubstar_compose(*_coconut.reversed(funcs))
def _coconut_forward_none_dubstar_compose(func, *funcs):
    """Forward none-aware double star composition operator (..?**>).

    (..?**>)(f, g) is effectively equivalent to (*args, **kwargs) => g?(**f(*args, **kwargs))."""
    return _coconut_base_compose(func, *[(f, 2, True) for f in funcs])
def _coconut_back_none_dubstar_compose(*funcs):
    """Backward none-aware double star composition operator (<**?..).

    (<**?..)(f, g) is effectively equivalent to (*args, **kwargs) => f?(**g(*args, **kwargs))."""
    return _coconut_forward_none_dubstar_compose(*_coconut.reversed(funcs))
def _coconut_pipe(x, f):
    """Pipe operator (|>). Equivalent to (x, f) => f(x)."""
    return f(x)
def _coconut_star_pipe(xs, f):
    """Star pipe operator (*|>). Equivalent to (xs, f) => f(*xs)."""
    return f(*xs)
def _coconut_dubstar_pipe(kws, f):
    """Double star pipe operator (**|>). Equivalent to (kws, f) => f(**kws)."""
    return f(**kws)
def _coconut_back_pipe(f, x):
    """Backward pipe operator (<|). Equivalent to (f, x) => f(x)."""
    return f(x)
def _coconut_back_star_pipe(f, xs):
    """Backward star pipe operator (<*|). Equivalent to (f, xs) => f(*xs)."""
    return f(*xs)
def _coconut_back_dubstar_pipe(f, kws):
    """Backward double star pipe operator (<**|). Equivalent to (f, kws) => f(**kws)."""
    return f(**kws)
def _coconut_none_pipe(x, f):
    """Nullable pipe operator (|?>). Equivalent to (x, f) => f(x) if x is not None else None."""
    return None if x is None else f(x)
def _coconut_none_star_pipe(xs, f):
    """Nullable star pipe operator (|?*>). Equivalent to (xs, f) => f(*xs) if xs is not None else None."""
    return None if xs is None else f(*xs)
def _coconut_none_dubstar_pipe(kws, f):
    """Nullable double star pipe operator (|?**>). Equivalent to (kws, f) => f(**kws) if kws is not None else None."""
    return None if kws is None else f(**kws)
def _coconut_back_none_pipe(f, x):
    """Nullable backward pipe operator (<?|). Equivalent to (f, x) => f(x) if x is not None else None."""
    return None if x is None else f(x)
def _coconut_back_none_star_pipe(f, xs):
    """Nullable backward star pipe operator (<*?|). Equivalent to (f, xs) => f(*xs) if xs is not None else None."""
    return None if xs is None else f(*xs)
def _coconut_back_none_dubstar_pipe(f, kws):
    """Nullable backward double star pipe operator (<**?|). Equivalent to (kws, f) => f(**kws) if kws is not None else None."""
    return None if kws is None else f(**kws)
def _coconut_assert(cond, msg=None):
    """Assert operator (assert). Asserts condition with optional message."""
    if not cond:
        assert False, msg if msg is not None else "(assert) got falsey value " + _coconut.repr(cond)
def _coconut_eager_thunk(thunk, class_vars=()):
    """Evaluate thunk now if it doesn't raise NameError (used for iterator chain operands that are just names). class_vars are the
    variables of the class body that it's in, if any, which it can't see."""
    try:
        name = (thunk.__code__.co_names + thunk.__code__.co_freevars)[0] if class_vars else None
        value = class_vars[name] if name in class_vars else thunk()
    except _coconut.NameError:
        return thunk
    return lambda: value
def _coconut_assert_msg(expr, *names_and_values):
    """Build the error message for a failed assert of a simple comparison."""
    shown_values = []
    for i in _coconut.range(0, _coconut.len(names_and_values), 2):
        try:
            value_repr = _coconut.repr(names_and_values[i + 1])
        except _coconut.Exception:
            value_repr = "<unrepresentable value>"
        if _coconut.len(value_repr) > 1000:
            value_repr = value_repr[:1000] + "..."
        shown_values.append(names_and_values[i] + " = " + value_repr)
    return "assert " + expr + " failed (" + ", ".join(shown_values) + ")"
def _coconut_raise(exc=None, from_exc=None):
    """Raise operator (raise). Raises exception with optional cause."""
    if exc is None:
        raise
    if from_exc is not None:
        raise exc from from_exc
    raise exc
def _coconut_bool_and(a, b):
    """Boolean and operator (and). Equivalent to (a, b) => a and b."""
    return a and b
def _coconut_bool_or(a, b):
    """Boolean or operator (or). Equivalent to (a, b) => a or b."""
    return a or b
def _coconut_in(a, b):
    """Containment operator (in). Equivalent to (a, b) => a in b."""
    return a in b
def _coconut_not_in(a, b):
    """Negative containment operator (not in). Equivalent to (a, b) => a not in b."""
    return a not in b
def _coconut_none_coalesce(a, b):
    """None coalescing operator (??). Equivalent to (a, b) => a if a is not None else b."""
    return b if a is None else a
def _coconut_minus(a, b=_coconut_sentinel):
    """Minus operator (-). Effectively equivalent to (a, b=None) => a - b if b is not None else -a."""
    if b is _coconut_sentinel:
        return -a
    return a - b
def _coconut_comma_op(*args):
    """Comma operator (,). Equivalent to (*args) => args."""
    return args
def _coconut_chain_op(*iterables):
    """Iterator chaining operator (::). Equivalent to (*iterables) => flatten(iterables).

    Unlike a :: b, (::)(a, b) evaluates its arguments when it's called, rather than lazily."""
    return flatten(iterables)
def _coconut_if_op(cond, if_true, if_false):
    """If operator (if). Equivalent to (cond, if_true, if_false) => if_true if cond else if_false."""
    return if_true if cond else if_false
_coconut_matmul = _coconut.operator.matmul
_coconut_update_op_funcs = {"%=": _coconut.operator.mod, "&=": _coconut.operator.and_, "**=": _coconut.operator.pow, "*=": _coconut.operator.mul, "+=": _coconut.operator.add, "-=": _coconut.operator.sub, "..**>=": _coconut_forward_dubstar_compose, "..*>=": _coconut_forward_star_compose, "..=": _coconut_back_compose, "..>=": _coconut_forward_compose, "..?**>=": _coconut_forward_none_dubstar_compose, "..?*>=": _coconut_forward_none_star_compose, "..?>=": _coconut_forward_none_compose, "//=": _coconut.operator.floordiv, "/=": _coconut.operator.truediv, "::=": lambda a, b: _coconut_flatten((a, b)), "<**..=": _coconut_back_dubstar_compose, "<**?..=": _coconut_back_none_dubstar_compose, "<**?|=": _coconut_back_none_dubstar_pipe, "<**|=": _coconut_back_dubstar_pipe, "<*..=": _coconut_back_star_compose, "<*?..=": _coconut_back_none_star_compose, "<*?|=": _coconut_back_none_star_pipe, "<*|=": _coconut_back_star_pipe, "<..=": _coconut_back_compose, "<<=": _coconut.operator.lshift, "<?..=": _coconut_back_none_compose, "<?|=": _coconut_back_none_pipe, "<|=": _coconut_back_pipe, ">>=": _coconut.operator.rshift, "??=": _coconut_none_coalesce, "@=": _coconut_matmul, "^=": _coconut.operator.xor, "|**>=": _coconut_dubstar_pipe, "|*>=": _coconut_star_pipe, "|=": _coconut.operator.or_, "|>=": _coconut_pipe, "|?**>=": _coconut_none_dubstar_pipe, "|?*>=": _coconut_none_star_pipe, "|?>=": _coconut_none_pipe}
def _coconut_update_error(obj, step, reason):
    what = "item " + _coconut.repr(step[0]) if _coconut.isinstance(step, _coconut.list) else "attribute '" + step + "'"
    return _coconut.TypeError("cannot update " + what + " of '" + _coconut_type(obj).__name__ + "' object" + reason)
def _coconut_update_value(old, updates):
    """Apply the given (path, op, value) updates, with paths relative to old, to old in order.
    old can be _coconut_sentinel if the first update doesn't need it."""
    new = old
    i = 0
    while i < _coconut.len(updates):
        path, op, value = updates[i]
        if path:
            j = i + 1
            while j < _coconut.len(updates) and updates[j][0]:
                j += 1
            new = _coconut_update(new, *updates[i:j])
            i = j
        else:
            new = value if op == "=" else _coconut_update_op_funcs[op](new, value)
            i += 1
    return new
def _coconut_update_needs_old(updates):
    first_path, first_op, _ = updates[0]
    return first_path or first_op != "="
def _coconut_same_update_step(step, other_step):
    """Whether two steps of update paths are the same, such that updates starting with them can be applied together (if that can't be determined, they're treated as different, which only means more copies)."""
    if _coconut.isinstance(step, _coconut.list):
        if not _coconut.isinstance(other_step, _coconut.list):
            return False
        step, other_step = step[0], other_step[0]
    elif _coconut.isinstance(other_step, _coconut.list):
        return False
    if _coconut_type(step) is not _coconut_type(other_step):
        return False
    try:
        return _coconut.bool(step == other_step)
    except _coconut.Exception:
        return False
_coconut_update_generic_getattributes = (_coconut.object.__getattribute__, _coconut.tuple.__getattribute__, _coconut.list.__getattribute__, _coconut.dict.__getattribute__)
def _coconut_update_round_trips(obj, step):
    """Whether getting step (an attribute name or a one-element list of an index) from obj just gives back what it was last set to, without setting it doing anything else, such that consecutive updates starting with step can be applied together, setting it only once."""
    cls = _coconut_type(obj)
    if _coconut.isinstance(step, _coconut.list):
        return (cls is _coconut.list or cls is _coconut.dict) and not _coconut.isinstance(step[0], _coconut.slice)
    if cls.__setattr__ is not _coconut.object.__setattr__ or cls.__getattribute__ not in _coconut_update_generic_getattributes:
        return False
    for base in cls.__mro__:
        if step in base.__dict__:
            attr_cls = _coconut_type(base.__dict__[step])
            return not (_coconut.hasattr(attr_cls, "__set__") or _coconut.hasattr(attr_cls, "__delete__"))
    return True
def _coconut_field_round_trips(cls, name):
    """Whether getting the field name of a namedtuple of type cls just gives back what namedtuple's _replace last set it to."""
    if cls.__getattribute__ not in _coconut_update_generic_getattributes:
        return False
    for base in cls.__mro__:
        if name in base.__dict__:
            if "_fields" in base.__dict__:
                return not _coconut.namedtuple_fields_use_overrides or _coconut.all(_coconut.next(b for b in cls.__mro__ if method in b.__dict__) is _coconut.tuple for method in ("__getitem__", "__len__"))
            return _coconut.getattr(_coconut.getattr(base.__dict__[name], "fget", None), "__name__", None) == "data_field_get"
    return False
def _coconut_update_indexer(obj, step):
    """Get the given attribute of obj if it's an indexer, such as the loc or iloc of a pandas or xarray object, whose items are those of obj, so that setting them changes obj, and otherwise None."""
    if _coconut_get_base_module(obj) not in _coconut.pandas_modules + _coconut.xarray_modules:
        return None
    indexer = _coconut.getattr(obj, step)
    if _coconut.hasattr(indexer, "__setitem__") and _coconut.any(_coconut.getattr(indexer, owner, None) is obj for owner in ("obj", "data_array", "dataset")):
        return indexer
    return None
def _coconut_update_new_copy(obj, updates):
    """Make the copy of obj that the given updates get applied to. That's what copy.copy gives, except when they set the items of an array from a library where that shares its items with obj."""
    for path, _, _ in updates:
        if _coconut.len(path) > 1 and _coconut.isinstance(path[1], _coconut.list) and not _coconut.isinstance(path[0], _coconut.list) and _coconut_update_indexer(obj, path[0]) is not None:
            return obj.copy(deep=True)
    indices = [path[0][0] for path, _, _ in updates if _coconut.isinstance(path[0], _coconut.list)]
    if indices:
        obj_module = _coconut_get_base_module(obj)
        if obj_module in _coconut.pandas_modules + _coconut.xarray_modules and not _coconut.hasattr(obj, "copy"):
            return obj
        if obj_module in _coconut.pandas_modules:
            if not _coconut.hasattr(obj, "apply"):
                return obj.copy()
        elif obj_module in _coconut.xarray_modules:
            if _coconut.hasattr(obj, "ndim") or _coconut.any(_coconut.isinstance(index, _coconut.abc.Mapping) for index in indices):
                return obj.copy(deep=True)
        elif obj_module in _coconut.numpy_modules:
            if _coconut.hasattr(obj, "clone"):
                return obj.clone()
        else:
            xp = _coconut_array_namespace(obj)
            if xp is not None:
                new_obj = xp.asarray(obj, copy=True)
                if new_obj is not obj and new_obj.__class__ is obj.__class__:
                    return new_obj
    return _coconut.copy.copy(obj)
def _coconut_update_copy(obj, new_obj, updates, items_only=False):
    """Apply the given updates to new_obj, a fresh shallow copy of obj, in order, by setting its items and attributes."""
    i = 0
    while i < _coconut.len(updates):
        step = updates[i][0][0]
        is_item = _coconut.isinstance(step, _coconut.list)
        if items_only and not is_item:
            raise _coconut_update_error(obj, step, " (only the items of lists, dicts, frozendicts, and tuples can be updated)")
        if is_item and _coconut.len(updates[i][0]) == 1 and updates[i][1] == "=":
            new_obj[step[0]] = updates[i][2]
            i += 1
            continue
        j = i + 1
        if j < _coconut.len(updates) and _coconut_same_update_step(updates[j][0][0], step) and _coconut_update_round_trips(new_obj, step):
            while j < _coconut.len(updates) and _coconut_same_update_step(updates[j][0][0], step):
                j += 1
        step_updates = [(path[1:], op, value) for path, op, value in updates[i:j]]
        needs_old = _coconut_update_needs_old(step_updates)
        if is_item:
            key = step[0]
            new_obj[key] = _coconut_update_value(new_obj[key] if needs_old else _coconut_sentinel, step_updates)
        elif _coconut.len(updates[i][0]) > 1 and _coconut.isinstance(updates[i][0][1], _coconut.list) and _coconut_update_indexer(new_obj, step) is not None:
            _coconut_update_copy(obj, _coconut.getattr(new_obj, step), step_updates)
        else:
            _coconut.setattr(new_obj, step, _coconut_update_value(_coconut.getattr(new_obj, step) if needs_old else _coconut_sentinel, step_updates))
        i = j
def _coconut_replace_substitutes(cls):
    """Whether cls._replace is namedtuple's or a data type's, which just substitute in new field values, using a cls._make that's also namedtuple's or a data type's, and, if cls._replace is namedtuple's, which makes the new object by calling cls on PyPy, a cls.__new__ and cls.__init__ that are also namedtuple's."""
    for method, data_method in (("_replace", "data_fields_replace"), ("_make", "data_fields_make")):
        for base in cls.__mro__:
            if method in base.__dict__:
                if "_fields" not in base.__dict__:
                    func = base.__dict__[method]
                    if _coconut.getattr(_coconut.getattr(func, "__func__", func), "__name__", None) != data_method:
                        return False
                elif method == "_replace":
                    for constructor in ("__new__", "__init__"):
                        owner = _coconut.next(b for b in cls.__mro__ if constructor in b.__dict__)
                        if "_fields" not in owner.__dict__ and owner is not _coconut.tuple and owner is not _coconut.object:
                            return False
                break
        else:
            return False
    return True
_coconut_update_plain_fields_cache = {}
def _coconut_update_plain_fields_uncache(ref, cache=_coconut_update_plain_fields_cache):
    cache.pop(ref, None)
def _coconut_update_plain_fields(cls):
    """Get the names of the fields of namedtuple type cls whose getters just give back what namedtuple's _replace last set them to, if cls._replace and cls._make are namedtuple's (such that _replace just substitutes in the new values), and otherwise None.

    Since this only depends on cls, it's only worked out once for each class (in a cache that doesn't keep classes alive)."""
    plain_fields = _coconut_update_plain_fields_cache.get(_coconut.weakref.ref(cls), _coconut_sentinel)
    if plain_fields is _coconut_sentinel:
        plain_fields = _coconut.frozenset(name for name in cls._fields if _coconut_field_round_trips(cls, name)) if _coconut_replace_substitutes(cls) else None
        _coconut_update_plain_fields_cache[_coconut.weakref.ref(cls, _coconut_update_plain_fields_uncache)] = plain_fields
    return plain_fields
def _coconut_data_star_field(cls):
    """Get the name of the starred field of the given data type, or None if it doesn't have one."""
    for base in cls.__mro__:
        if "_coconut_data_star_field" in base.__dict__:
            return base.__dict__["_coconut_data_star_field"]
        if "_fields" in base.__dict__:
            return None
    return None
def _coconut_update_field(obj, path):
    """Get (field name, rest of path) for the given path into a data type or namedtuple."""
    step = path[0]
    if not _coconut.isinstance(step, _coconut.list):
        return step, path[1:]
    index = step[0]
    if _coconut.isinstance(index, _coconut.slice):
        raise _coconut.TypeError("cannot update a slice of '" + _coconut_type(obj).__name__ + "' object (only integer indices of data types and namedtuples can be updated)")
    index = _coconut.operator.index(index)
    num_items = _coconut.tuple.__len__(obj)
    if index < 0:
        index += num_items
    if not 0 <= index < num_items:
        raise _coconut.IndexError("tuple index out of range")
    fields = obj._fields
    star_field = _coconut_data_star_field(_coconut_type(obj))
    if star_field is not None and index >= _coconut.len(fields) - 1:
        return star_field, ([index - _coconut.len(fields) + 1],) + path[1:]
    return fields[index], path[1:]
def _coconut_replace_fields(obj, kind, changes):
    if kind == "namedtuple":
        return obj._replace(**changes)
    if kind == "dataclass":
        import dataclasses
        return dataclasses.replace(obj, **changes)
    return _coconut_type(obj).__replace__(obj, **changes)
def _coconut_update(obj, *updates, **kwargs):
    """Return a copy of obj with each (path, op, value) update applied in turn, without mutating obj.

    Each path is a tuple of steps, each either an attribute name or a one-element list of an index.
    Data types, namedtuples, dataclasses, and objects that define __replace__ are updated by
    replacing their fields, and any other object by setting its items and attributes on a shallow copy.
    Gives the same result as applying the updates one at a time (including raising the same
    error, if any), but, where doing so can't change the result, only copies obj once, and
    each object along the paths of consecutive updates that start with the same step once.
    The only keyword argument is _coconut_check, which is only there for type checkers, and
    is ignored."""
    cls = _coconut_type(obj)
    if cls is _coconut.list:
        new_obj = obj[:]
        _coconut_update_copy(obj, new_obj, updates, items_only=True)
        return new_obj
    if cls is _coconut.dict:
        new_obj = obj.copy()
        _coconut_update_copy(obj, new_obj, updates, items_only=True)
        return new_obj
    if cls is _coconut.tuple:
        new_items = _coconut.list(obj)
        _coconut_update_copy(obj, new_items, updates, items_only=True)
        return _coconut.tuple(new_items)
    if _coconut.len(updates) == 1:
        plain_fields = _coconut_update_plain_fields_cache.get(_coconut.weakref.ref(cls))
        (path, op, value), = updates
        if plain_fields and _coconut.len(path) == 1 and not _coconut.isinstance(path[0], _coconut.list) and path[0] in plain_fields:
            return obj._replace(**{path[0]: value if op == "=" else _coconut_update_op_funcs[op](_coconut.getattr(obj, path[0]), value)})
    if _coconut.isinstance(obj, (_coconut.list, _coconut.dict)):
        kind = "copy"
    elif _coconut.isinstance(obj, _coconut.tuple) and _coconut.hasattr(cls, "_fields") and _coconut.hasattr(cls, "_replace"):
        kind = "namedtuple"
    elif _coconut.hasattr(cls, "__dataclass_fields__"):
        kind = "dataclass"
    elif _coconut.hasattr(cls, "__replace__"):
        kind = "replace"
    else:
        kind = "copy"
    if kind == "copy":
        if _coconut.isinstance(obj, frozendict):
            new_items = _coconut.dict(obj)
            _coconut_update_copy(obj, new_items, updates, items_only=True)
            return obj | new_items
        if _coconut.len(updates) > 1 and _coconut_get_base_module(obj) in _coconut.xarray_modules:
            for update in updates:
                obj = _coconut_update(obj, update)
            return obj
        new_obj = _coconut_update_new_copy(obj, updates)
        if new_obj is obj:
            raise _coconut_update_error(obj, updates[0][0][0], " without mutating it, since copy.copy doesn't make a new copy of it")
        _coconut_update_copy(obj, new_obj, updates)
        return new_obj
    plain_fields = _coconut_update_plain_fields(cls) if kind == "namedtuple" else None
    if plain_fields is not None:
        # since namedtuple's _replace just substitutes in the new values, and setting one field can't affect any other, all
        #  the changes can be made with one copy, applying the updates in order (as _coconut_update_copy does) such that
        #  they do exactly what applying them one at a time would, including which error they raise, if any
        changes = _coconut.dict()
        num_updates = _coconut.len(updates)
        i = 0
        while i < num_updates:
            path, op, value = updates[i]
            i += 1
            step = path[0]
            if _coconut.len(path) == 1 and not _coconut.isinstance(step, _coconut.list) and step in plain_fields:
                changes[step] = value if op == "=" else _coconut_update_op_funcs[op](changes[step] if step in changes else _coconut.getattr(obj, step), value)
                continue
            if _coconut.isinstance(step, _coconut.list):
                name, rest = _coconut_update_field(obj, path)
            else:
                name, rest = step, path[1:]
            name_updates = [(rest, op, value)]
            if name in plain_fields:
                while i < num_updates and _coconut_same_update_step(updates[i][0][0], step):
                    name_updates.append((_coconut_update_field(obj, updates[i][0])[1],) + updates[i][1:])
                    i += 1
            elif changes:
                obj = obj._replace(**changes)
                changes = _coconut.dict()
            changes[name] = _coconut_update_value(((changes[name] if name in changes else _coconut.getattr(obj, name)) if _coconut_update_needs_old(name_updates) else _coconut_sentinel), name_updates)
            if name not in obj._fields:
                obj._replace(**changes)
        return obj._replace(**changes)
    # otherwise, making a copy might do more than substitute in the new values (e.g. check them), or even make an object
    #  of another type, so the updates are applied one at a time
    for i, (path, op, value) in _coconut.enumerate(updates):
        if i and _coconut_type(obj) is not cls:
            return _coconut_update(obj, *updates[i:])
        if kind != "namedtuple" and _coconut.isinstance(path[0], _coconut.list):
            raise _coconut_update_error(obj, path[0], " (only the attributes of dataclasses and objects that define __replace__ can be updated)")
        name, rest = _coconut_update_field(obj, path) if kind == "namedtuple" else (path[0], path[1:])
        name_updates = ((rest, op, value),)
        changes = _coconut.dict()
        changes[name] = _coconut_update_value(_coconut.getattr(obj, name) if _coconut_update_needs_old(name_updates) else _coconut_sentinel, name_updates)
        obj = _coconut_replace_fields(obj, kind, changes)
    return obj
class _coconut_updater(_coconut_base_callable):
    """Update section (.<path> <op> <value>). Calling it on an object returns an updated copy without mutating the original."""
    __slots__ = ("updates",)
    def __init__(self, *updates):
        self.updates = updates
    def __call__(self, obj):
        return _coconut_update(obj, *self.updates)
    def __repr__(self):
        return " ..> ".join(
            "(." + "".join(
                "[" + _coconut.repr(step[0]) + "]" if _coconut.isinstance(step, _coconut.list)
                else "." + step if i else step
                for i, step in _coconut.enumerate(path)
            ) + " " + op + " " + _coconut.repr(value) + ")"
            for path, op, value in self.updates
        )
    def __reduce__(self):
        return (self.__class__, self.updates)
_coconut_accumulate_takes_func = _coconut_sys.version_info >= (3, 3)
_coconut_accumulate_takes_initial = _coconut_sys.version_info >= (3, 8)
class scan(_coconut_has_iter):
    """Reduce func over iterable, yielding intermediate results,
    optionally starting from initial."""
    __slots__ = ("func", "initial")
    def __new__(cls, function, iterable, initial=_coconut_sentinel):
        if not _coconut.callable(function) and function is not None:
            raise _coconut_not_callable_error(cls, function)
        self = _coconut.super(scan, cls).__new__(cls, iterable)
        self.func = function
        self.initial = initial
        return self
    def __repr__(self):
        return "scan(%r, %s%s)" % (self.func, _coconut.repr(self.iter), "" if self.initial is _coconut_sentinel else ", " + _coconut.repr(self.initial))
    def __reduce__(self):
        return (self.__class__, (self.func, self.iter, self.initial))
    def __copy__(self):
        return self.__class__(self.func, self.get_new_iter(), self.initial)
    def __iter__(self):
        if _coconut_accumulate_takes_func:
            func_args = () if self.func is _coconut.operator.add else (self.func,)
            if self.initial is _coconut_sentinel:
                return _coconut.itertools.accumulate(self.iter, *func_args)
            if _coconut_accumulate_takes_initial and self.initial is not None:
                return _coconut.itertools.accumulate(self.iter, *func_args, initial=self.initial)
        return self._iter_scan()
    def _iter_scan(self):
        acc = self.initial
        if acc is not _coconut_sentinel:
            yield acc
        for item in self.iter:
            if acc is _coconut_sentinel:
                acc = item
            else:
                acc = self.func(acc, item)
            yield acc
    def __len__(self):
        if not _coconut_is_sized(self.iter):
            raise _coconut_no_len_error(self)
        return _coconut.len(self.iter) + (0 if self.initial is _coconut_sentinel else 1)
    __contains__ = _coconut_iter_contains
    count = _coconut_iter_count
    index = _coconut_iter_index
_coconut_dict_view_types = ({}.keys().__class__, {}.values().__class__, {}.items().__class__)
class reversed(_coconut_has_iter):
    __slots__ = ("next_iter",)
    __doc__ = getattr(_coconut.reversed, "__doc__", "<see help(py_reversed)>")
    def __new__(cls, iterable):
        if _coconut.isinstance(iterable, _coconut.range):
            return iterable[::-1]
        next_iter = None
        if _coconut.getattr(iterable, "__reversed__", None) is not None and not _coconut.isinstance(iterable, (_coconut.list, _coconut.tuple)):
            next_iter = _coconut.reversed(iterable)
            if next_iter is _coconut.NotImplemented or _coconut.isinstance(next_iter, _coconut_baseclass) or _coconut.iter(next_iter) is not next_iter or _coconut.getattr(iterable, "__iter__", None) is None and not _coconut.hasattr(iterable, "__getitem__") or _coconut.iter(iterable) is iterable:
                return next_iter
        elif _coconut.isinstance(iterable, (_coconut.list, _coconut.tuple)):
            next_iter = _coconut.reversed(iterable)
        self = _coconut.super(reversed, cls).__new__(cls, iterable)
        self.next_iter = next_iter
        return self
    def __repr__(self):
        return "reversed(%s)" % (_coconut.repr(self.iter),)
    def __reduce__(self):
        return (self.__class__, (self.iter,))
    def __reduce_ex__(self, protocol):
        iterable = self.iter
        if _coconut.isinstance(iterable, _coconut_dict_view_types):
            iterable = _coconut.list(iterable)
        next_iter = self.next_iter
        if next_iter is not None:
            try:
                reduced = next_iter.__reduce_ex__(protocol)
            except _coconut.Exception:
                reduced = None
            if reduced is not None and not (_coconut.isinstance(reduced, _coconut.tuple) and _coconut.isinstance(reduced[0], _coconut_type) and _coconut_name_to_pickle_by(reduced[0]) is None):
                return (self.__class__, (iterable,), next_iter)
        return (self.__class__, (iterable,))
    def __setstate__(self, next_iter):
        self.next_iter = next_iter
    def __copy__(self):
        return self.__class__(self.get_new_iter())
    def __iter__(self):
        try:
            return _coconut.iter(_coconut_reverse_for_iter(self.iter))
        except _coconut.TypeError as err:
            return _coconut_iter_raising(err)
    def __next__(self):
        next_iter = _coconut.getattr(self, "next_iter", None)
        if next_iter is None:
            with _coconut_reiterable_lock:
                next_iter = _coconut.getattr(self, "next_iter", None)
                if next_iter is None:
                    next_iter = self.next_iter = _coconut.iter(_coconut_reverse_for_iter(self.iter))
        return _coconut.next(next_iter)
    def __getitem__(self, index):
        if _coconut.isinstance(index, _coconut.slice):
            return _coconut_iter_getitem(self.iter, _coconut.slice(-(index.start + 1) if index.start is not None else None, -(index.stop + 1) if index.stop is not None else None, -(index.step if index.step is not None else 1)))
        return _coconut_iter_getitem(self.iter, -(index + 1))
    def __reversed__(self):
        return self.iter
    def __len__(self):
        if not _coconut_is_sized(self.iter):
            raise _coconut_no_len_error(self)
        return _coconut.len(self.iter)
    def __contains__(self, elem):
        if _coconut_type(self.iter) in _coconut_plain_sequences:
            return elem in self.iter
        return _coconut_is_in(self.get_new_iter(), elem)
    def count(self, elem):
        """Count the number of times elem appears in the reversed iterable."""
        return _coconut_count_in(self.get_new_iter(), elem)
    index = _coconut_iter_index
    def __fmap__(self, func):
        return self.__class__(map(func, self.iter))
class flatten(_coconut_has_iter):
    """Flatten an iterable of iterables into a single iterable.
    Only flattens the top level of the iterable."""
    __slots__ = ("levels", "flatten_strings", "_given")
    def _coconut_sources(self, might_be):
        parts, more = self.iter, None
        if _coconut.isinstance(parts, reiterable):
            parts, more = parts.cache, parts.source
        return (self.iter,) + (_coconut.tuple(parts) if _coconut.isinstance(parts, (_coconut.list, _coconut.tuple)) else ()) + ((more,) if might_be and more is not None else ())
    def __new__(cls, iterable, levels=1, **kwargs):
        flatten_strings = False
        if kwargs:
            flatten_strings = _coconut.bool(kwargs.pop("flatten_strings", False))
            if kwargs:
                raise _coconut.TypeError(cls.__name__ + "() got unexpected keyword arguments " + _coconut.repr(kwargs))
        if levels is not None:
            levels = _coconut.operator.index(levels)
            if levels < 0:
                raise _coconut.ValueError("flatten: levels cannot be negative")
            if levels == 0:
                return iterable
        if cls is flatten:
            try:
                _coconut_type(iterable).__iter__
            except _coconut.AttributeError:
                _coconut_check_iterable(cls, iterable)
            self = _coconut.object.__new__(cls)
            self.iter = iterable
        else:
            self = _coconut.super(flatten, cls).__new__(cls, iterable)
        self.levels = levels
        self.flatten_strings = flatten_strings
        self._given = _coconut_sentinel
        return self
    def get_new_iter(self):
        """Tee the underlying iterator."""
        if self._given is _coconut_sentinel:
            with _coconut_reiterable_lock:
                if self._given is _coconut_sentinel:
                    given = self.iter
                    self.iter = reiterable(given) if self.levels is None else _coconut_deep_reiterable(given, self.levels)
                    self._given = given
        return self.iter
    def __iter__(self):
        if self.levels is None:
            return self._iter_all_levels()
        if self.levels == 1:
            return _coconut.itertools.chain.from_iterable(self.iter)
        new_iter = self.iter
        for _ in _coconut.range(self.levels):
            new_iter = _coconut.itertools.chain.from_iterable(new_iter)
        return new_iter
    def _iter_all_levels(self, new=False):
        """Iterate over all levels of the iterable."""
        for item in (self.get_new_iter() if new else self.iter):
            if not _coconut.isinstance(item, _coconut.abc.Iterable):
                yield item
            elif not _coconut.isinstance(item, _coconut.str_like_types):
                for subitem in (self.__class__(item, None, flatten_strings=True) if self.flatten_strings else self.__class__(item, None)):
                    yield subitem
            elif self.flatten_strings:
                for char in item:
                    yield char
            else:
                yield item
    def __reversed__(self):
        if self.levels is None:
            return _coconut.reversed(_coconut.tuple(self._iter_all_levels(new=True)))
        reversed_iter = self.get_new_iter()
        for i in _coconut.reversed(_coconut.range(self.levels + 1)):
            reverser = _coconut_reversed_items
            for _ in _coconut.range(i):
                reverser = _coconut_partial(map, reverser)
            reversed_iter = reverser(reversed_iter)
        return self.__class__(reversed_iter, self.levels)
    def __repr__(self):
        return "flatten(" + _coconut.repr(self.iter) + ", " + _coconut.repr(self.levels) + (", flatten_strings=True" if self.flatten_strings else "") + ")"
    def __reduce__(self):
        return (self.__class__, (self.iter, self.levels)) + (({"flatten_strings": True},) if self.flatten_strings else ())
    def __copy__(self):
        copy = self.__class__(self.get_new_iter(), self.levels)
        copy.flatten_strings = self.flatten_strings
        copy._given = self._given
        return copy
    def _coconut_parts(self):
        return (self.__class__, self.iter if self._given is _coconut_sentinel else self._given, self.levels, self.flatten_strings)
    def __contains__(self, elem):
        if self.levels == 1:
            return _coconut.any(elem in it if _coconut_type(it) in _coconut_plain_sequences else _coconut_is_in(it, elem) for it in self.get_new_iter())
        return _coconut_iter_contains(self, elem)
    def count(self, elem):
        """Count the number of times elem appears in the flattened iterable."""
        if self.levels == 1:
            return _coconut.sum(it.count(elem) if _coconut_type(it) in _coconut_plain_sequences else _coconut_count_in(it, elem) for it in self.get_new_iter())
        return _coconut_iter_count(self, elem)
    index = _coconut_iter_index
    def __fmap__(self, func):
        if self.levels == 1:
            return self.__class__(map(_coconut_partial(map, func), self.get_new_iter()))
        return map(func, self)
def _coconut_chain(iterables):
    """Make the :: chain of the given iterables, a lazy list or a tuple."""
    self = _coconut.object.__new__(flatten)
    self.iter = iterables
    self.levels = 1
    self.flatten_strings = False
    self._given = _coconut_sentinel
    return self
class cartesian_product(_coconut_baseclass):
    __slots__ = ("iters", "repeat")
    __doc__ = getattr(_coconut.itertools.product, "__doc__", "Cartesian product of input iterables.") + "\n\nAdditionally supports Cartesian products of numpy arrays."
    def __new__(cls, *iterables, **kwargs):
        repeat = _coconut.operator.index(kwargs.pop("repeat", 1))
        if kwargs:
            raise _coconut.TypeError("cartesian_product() got unexpected keyword arguments " + _coconut.repr(kwargs))
        if repeat == 0:
            iterables = ()
            repeat = 1
        if repeat < 0:
            raise _coconut.ValueError("cartesian_product: repeat cannot be negative")
        if iterables:
            it_modules = [_coconut_get_base_module(it) for it in iterables]
            if it_modules[0] in _coconut.numpy_modules and _coconut.all(mod in _coconut.numpy_modules for mod in it_modules):
                iterables = _coconut.tuple(_coconut_to_numpy(it) for it in iterables)
                if _coconut.any(mod in _coconut.jax_numpy_modules for mod in it_modules):
                    from jax import numpy
                else:
                    numpy = _coconut.numpy
                iterables *= repeat
                dtype = numpy.result_type(*iterables)
                arr = numpy.empty([_coconut.len(a) for a in iterables] + [_coconut.len(iterables)], dtype=dtype)
                for i, a in _coconut.enumerate(numpy.ix_(*iterables)):
                    arr[..., i] = a
                return arr.reshape(-1, _coconut.len(iterables))
            xp = _coconut_array_namespace(iterables[0])
            if xp is not None and _coconut.all(_coconut_array_namespace(it) is xp for it in iterables):
                iterables *= repeat
                dtype = xp.result_type(*iterables)
                grids = xp.meshgrid(*[xp.astype(a, dtype) for a in iterables], indexing="ij")
                return xp.reshape(xp.stack(grids, axis=-1), (-1, _coconut.len(iterables)))
            for it in iterables:
                try:
                    _coconut_type(it).__iter__
                except _coconut.AttributeError:
                    _coconut_check_iterable(cls, it)
        self = _coconut.super(cartesian_product, cls).__new__(cls)
        self.iters = iterables
        self.repeat = repeat
        return self
    def __iter__(self):
        return _coconut.itertools.product(*_coconut_reiterable_attrs(self, "iters"), repeat=self.repeat)
    def __repr__(self):
        return "cartesian_product(" + ", ".join(_coconut.repr(it) for it in self.iters) + (", repeat=" + _coconut.repr(self.repeat) if self.repeat != 1 else "") + ")"
    def __reduce__(self):
        return (self.__class__, self.iters, {"repeat": self.repeat})
    def __copy__(self):
        iters = _coconut_reiterable_attrs(self, "iters")
        return self.__class__(*iters, repeat=self.repeat)
    @property
    def all_iters(self):
        return _coconut.itertools.chain.from_iterable(_coconut.itertools.repeat(self.iters, self.repeat))
    def _get_new_all_iters(self):
        """Tee the underlying iterators, returning them repeated self.repeat times."""
        return _coconut_reiterable_attrs(self, "iters") * self.repeat
    def __len__(self):
        total_len = 1
        for it in self.iters:
            it_len = _coconut_get_len(it)
            if it_len is None:
                raise _coconut_no_len_error(self)
            total_len *= it_len
        return total_len ** self.repeat
    def __getitem__(self, index):
        all_iters = self._get_new_all_iters()
        all_lens = [_coconut_get_len(it) for it in all_iters]
        if _coconut.any(it_len is None for it_len in all_lens):
            return _coconut_iter_getitem_by_iteration(self, index)
        total_len = 1
        for it_len in all_lens:
            total_len *= it_len
        if _coconut.isinstance(index, _coconut.slice):
            return _coconut_sized_slice(self, total_len, index)
        index = _coconut.operator.index(index)
        if index < 0:
            index += total_len
        if not 0 <= index < total_len:
            raise _coconut.IndexError("cartesian_product index out of range")
        items = []
        for it, it_len in _coconut.zip(_coconut.reversed(all_iters), _coconut.reversed(all_lens)):
            items.append(_coconut_iter_getitem(it, index % it_len))
            index //= it_len
        return _coconut.tuple(_coconut.reversed(items))
    def __reversed__(self):
        if _coconut_get_len(self) is None:
            return _coconut_reversed_tuple(self)
        return self[::-1]
    def __contains__(self, elem):
        if _coconut_type(elem) is not _coconut.tuple:
            return _coconut_iter_contains(self, elem)
        for e, it in _coconut.zip_longest(elem, self._get_new_all_iters(), fillvalue=_coconut_sentinel):
            if e is _coconut_sentinel or it is _coconut_sentinel or not _coconut_is_in(it, e):
                return False
        return True
    def count(self, elem):
        """Count the number of times elem appears in the product."""
        if _coconut_type(elem) is not _coconut.tuple:
            return _coconut_iter_count(self, elem)
        total_count = 1
        for e, it in _coconut.zip_longest(elem, self._get_new_all_iters(), fillvalue=_coconut_sentinel):
            if e is _coconut_sentinel or it is _coconut_sentinel:
                return 0
            total_count *= _coconut_count_in(it, e)
            if not total_count:
                return total_count
        return total_count
    def index(self, elem):
        """Find the index of the first occurrence of elem in the product."""
        all_iters = self._get_new_all_iters()
        all_lens = [_coconut_get_len(it) for it in all_iters]
        if _coconut_type(elem) is not _coconut.tuple or _coconut.any(it_len is None for it_len in all_lens):
            return _coconut_iter_index(self, elem)
        index = 0
        for e, it, it_len in _coconut.zip_longest(elem, all_iters, all_lens, fillvalue=_coconut_sentinel):
            if e is _coconut_sentinel or it is _coconut_sentinel or not _coconut_is_in(it, e):
                raise _coconut.ValueError("%r is not in %r" % (elem, self))
            index = index * it_len + _coconut_index_in(it, e)
        return index
    def __fmap__(self, func):
        return map(func, self)
class map(_coconut_baseclass, _coconut.map):
    __slots__ = ("func", "iters")
    _coconut_sources = _coconut_iters_sources
    __doc__ = getattr(_coconut.map, "__doc__", "<see help(py_map)>")
    def __new__(cls, function, *iterables, **kwargs):
        if kwargs:
            strict = kwargs.pop("strict", False)
            if kwargs:
                raise _coconut.TypeError(cls.__name__ + "() got unexpected keyword arguments " + _coconut.repr(kwargs))
            if strict and _coconut.len(iterables) > 1:
                return starmap(function, zip(*iterables, strict=True))
        self = _coconut.map.__new__(cls, function, *iterables)
        self.func = function
        self.iters = iterables
        return self
    def _coconut_same_kind(self, function, *iterables):
        return self.__class__(function, *iterables)
    def __getitem__(self, index):
        if _coconut.len(self.iters) == 1:
            got = _coconut_iter_getitem(self.iters[0], index)
            return self._coconut_same_kind(self.func, got) if _coconut.isinstance(index, _coconut.slice) else self.func(got)
        if _coconut_slice_needs_len(index) if _coconut.isinstance(index, _coconut.slice) else index < 0:
            zipped = zip(*self.iters)[index]
            if not _coconut.isinstance(index, _coconut.slice):
                return self.func(*zipped)
            if _coconut.isinstance(zipped, zip):
                return self._coconut_same_kind(self.func, *zipped.iters)
            return starmap(self.func, zipped)
        if _coconut.isinstance(index, _coconut.slice):
            return self._coconut_same_kind(self.func, *(_coconut_iter_getitem(it, index) for it in self.iters))
        return self.func(*(_coconut_iter_getitem(it, index) for it in self.iters))
    def __reversed__(self):
        if _coconut.len(self.iters) > 1:
            return self._coconut_same_kind(self.func, *zip(*self.iters).__reversed__().iters)
        return self._coconut_same_kind(self.func, *(_coconut_reversed_arg(it) for it in self.iters))
    def __len__(self):
        iters = self.iters
        if _coconut.len(iters) == 1:
            if _coconut_is_sized(iters[0]):
                return _coconut.len(iters[0])
            raise _coconut_no_len_error(self)
        for it in iters:
            if not _coconut_is_sized(it):
                raise _coconut_no_len_error(self)
        return _coconut.min([_coconut.len(it) for it in iters], default=0)
    def __repr__(self):
        return "%s(%r, %s)" % (self.__class__.__name__, self.func, ", ".join((_coconut.repr(it) for it in self.iters)))
    def __reduce__(self):
        return (self.__class__, (self.func,) + self.iters)
    def __copy__(self):
        iters = _coconut_reiterable_attrs(self, "iters")
        return self._coconut_same_kind(self.func, *iters)
    def __iter__(self):
        func = self.func
        func_type = _coconut_type(func)
        if func_type is _coconut_complex_partial or func_type is _coconut_base_compose:
            return _coconut_map_iter(func, *self.iters)
        return _coconut.map(func, *self.iters)
    def __fmap__(self, func):
        return self._coconut_same_kind(_coconut_forward_compose(self.func, func), *self.iters)
    __contains__ = _coconut_iter_contains
    count = _coconut_iter_count
    index = _coconut_iter_index
class _coconut_parallel_map_func_wrapper(_coconut_baseclass):
    __slots__ = ("map_cls", "func", "star")
    def __init__(self, map_cls, func, star):
        self.map_cls = map_cls
        self.func = func
        self.star = star
    def __reduce__(self):
        return (self.__class__, (self.map_cls, self.func, self.star))
    def __call__(self, *args, **kwargs):
        self.map_cls._get_pool_stack().append(None)
        try:
            if self.star:
                assert _coconut.len(args) == 1, "internal process_map/thread_map error (you should report this at https://github.com/evhub/coconut/issues/new)"
                return self.func(*args[0], **kwargs)
            else:
                return self.func(*args, **kwargs)
        except:
            if self.map_cls._print_worker_errors:
                _coconut.print(self.map_cls.__name__ + " error:")
                _coconut.traceback.print_exc()
            raise
        finally:
            assert self.map_cls._get_pool_stack().pop() is None, "internal process_map/thread_map error (you should report this at https://github.com/evhub/coconut/issues/new)"
class _coconut_parallel_map_chunk_wrapper(_coconut_baseclass):
    __slots__ = ("func_wrapper",)
    def __init__(self, func_wrapper):
        self.func_wrapper = func_wrapper
    def __reduce__(self):
        return (self.__class__, (self.func_wrapper,))
    def __call__(self, chunk):
        return [self.func_wrapper(item) for item in chunk]
class _coconut_serial_pool(_coconut_baseclass):
    __slots__ = ("_coconut_may_be_busy", "_coconut_shut_down")
    def imap(self, func, iterable, chunksize=1):
        return _coconut.map(func, iterable)
    imap_unordered = imap
    def terminate(self):
        pass
    close = join = terminate
def _coconut_parallel_map_results_in_time(results, pool, map_name, timeout, chunked):
    """Iterate over the results of a parallel map (given in chunks if chunked), raising TimeoutError if one isn't available within timeout seconds of when this was called."""
    clock = _coconut.getattr(_coconut.time, "monotonic", _coconut.time.time)
    deadline = clock() + timeout
    serial = _coconut.isinstance(pool, _coconut_serial_pool)
    def results_in_time():
        result = None
        while True:
            late = False
            if serial:
                late = clock() >= deadline
                if not late:
                    try:
                        result = _coconut.next(results)
                    except _coconut.StopIteration:
                        return
                    late = clock() > deadline
            else:
                try:
                    result = results.next(deadline - clock())
                except _coconut.StopIteration:
                    return
                except _coconut.multiprocessing.TimeoutError:
                    late = True
            if late:
                pool._coconut_may_be_busy = True
                raise _coconut.TimeoutError(map_name + " result not available within " + _coconut.repr(timeout) + " seconds")
            if chunked:
                for item in result:
                    yield item
            else:
                yield result
    return results_in_time()
class _coconut_base_parallel_map(map):
    __slots__ = ("result", "chunksize", "strict", "stream", "ordered", "timeout", "lock", "next_iter", "given")
    _print_worker_errors = False
    @classmethod
    def _get_pool_stack(cls):
        return cls._threadlocal_ns.__dict__.setdefault("pool_stack", [None])
    @classmethod
    def _new_pool(cls, max_workers=None):
        if _coconut_sys.platform not in ("emscripten", "wasi"):
            return cls._make_pool(max_workers)
        try:
            return cls._make_pool(max_workers)
        except (_coconut.ImportError, _coconut.RuntimeError):
            return _coconut_serial_pool()
    def __new__(cls, function, *iterables, **kwargs):
        self = _coconut.super(_coconut_base_parallel_map, cls).__new__(cls, function, *iterables)
        self.lock = _coconut.threading.RLock()
        self.result = None
        self.next_iter = None
        self.given = None
        self.chunksize = kwargs.pop("chunksize", 1)
        self.strict = kwargs.pop("strict", False)
        self.stream = kwargs.pop("stream", False)
        self.ordered = kwargs.pop("ordered", True)
        self.timeout = kwargs.pop("timeout", None)
        if kwargs:
            raise _coconut.TypeError(cls.__name__ + "() got unexpected keyword arguments " + _coconut.repr(kwargs))
        if not self.stream and cls._get_pool_stack()[-1] is not None:
            return self.to_tuple()
        return self
    def __reduce__(self):
        with self.lock:
            return (self.__class__, (self.func,) + self.iters, {"chunksize": self.chunksize, "strict": self.strict, "stream": self.stream, "ordered": self.ordered, "timeout": self.timeout})
    def _coconut_parts(self):
        with self.lock:
            given = (self.func,) + self.iters if self.given is None else self.given
        return (self.__class__, self.chunksize, self.strict, self.stream, self.ordered, self.timeout) + _coconut.tuple(part.iter if _coconut_type(part) is reiterable else part for part in given)
    def _coconut_same_kind(self, function, *iterables):
        return self.__class__(function, *iterables, chunksize=self.chunksize, strict=self.strict, stream=self.stream, ordered=self.ordered, timeout=self.timeout)
    @staticmethod
    @_coconut.contextlib.contextmanager
    def _shutting_down(pool):
        try:
            yield
        except:
            pool._coconut_shut_down = True
            pool.terminate()
            raise
        else:
            pool._coconut_shut_down = True
            # (once all of a pool's work is done, its workers are left to exit on their own, so they can clean up first (e.g. so that coverage.py can save which lines they ran), but a stream might not have been used up, and a worker might still be stuck on a call that a map timed out waiting for, so pools that streamed or timed out are terminated)
            if _coconut.getattr(pool, "_coconut_may_be_busy", False):
                pool.terminate()
            else:
                pool.close()
                pool.join()
    @classmethod
    @_coconut.contextlib.contextmanager
    def multiple_sequential_calls(cls, max_workers=None):
        """Context manager that causes nested calls to use the same pool."""
        if cls._get_pool_stack()[-1] is None:
            cls._get_pool_stack()[-1] = cls._new_pool(max_workers)
            try:
                with cls._shutting_down(cls._get_pool_stack()[-1]):
                    yield
            finally:
                cls._get_pool_stack()[-1] = None
        elif max_workers is not None:
            cls._get_pool_stack().append(cls._new_pool(max_workers))
            try:
                with cls._shutting_down(cls._get_pool_stack()[-1]):
                    yield
            finally:
                cls._get_pool_stack().pop()
        else:
            yield
    def _execute_map(self):
        pool = self._get_pool_stack()[-1]
        map_func = pool.imap if self.ordered else pool.imap_unordered
        if _coconut.len(self.iters) == 1:
            func_wrapper, args = _coconut_parallel_map_func_wrapper(self.__class__, self.func, False), self.iters[0]
        elif self.strict:
            func_wrapper, args = _coconut_parallel_map_func_wrapper(self.__class__, self.func, True), zip(*self.iters, strict=True)
        else:
            func_wrapper, args = _coconut_parallel_map_func_wrapper(self.__class__, self.func, True), _coconut.zip(*self.iters)
        if _coconut_sys.version_info < (3, 7):
            args = _coconut.iter(args)
            args = _coconut.itertools.chain(_coconut.tuple(_coconut.itertools.islice(args, self.chunksize)), args)
        if self.timeout is None:
            return map_func(func_wrapper, args, self.chunksize)
        chunked = self.chunksize != 1 and not _coconut.isinstance(pool, _coconut_serial_pool)
        if chunked:
            results = map_func(_coconut_parallel_map_chunk_wrapper(func_wrapper), groupsof(self.chunksize, args), 1)
        else:
            results = map_func(func_wrapper, args, self.chunksize)
        return _coconut_parallel_map_results_in_time(results, pool, self.__class__.__name__, self.timeout, chunked)
    def to_tuple(self):
        """Execute the map operation and return the results as a tuple."""
        result = self.result
        if result is not None:
            return result
        # (the lock makes sure the map is only ever executed once, even if multiple threads iterate over it at once)
        with self.lock:
            if self.result is None:
                if _coconut_type(self.iters[0]) is _coconut_failed_iterator:
                    _coconut.next(self.iters[0])
                try:
                    with self.multiple_sequential_calls():
                        result = _coconut.tuple(self._execute_map())
                except:
                    if _coconut.any(_coconut_is_used_up(it) for it in self.iters):
                        failed = _coconut_get_failed_iterator()
                        if failed is not None:
                            if self.given is None:
                                self.given = (self.func,) + self.iters
                            self.func = ident
                            self.iters = (failed,)
                    raise
                if self.given is None:
                    self.given = (self.func,) + self.iters
                self.func = ident
                self.iters = (result,)
                self.result = result
            return self.result
    def _keep_items(self):
        """Keep whatever makes something else out of the iterables from using them up, since these can be iterated over multiple times even when given iterators."""
        if self.result is None and not self.stream:
            _coconut_reiterable_attrs(self, "iters")
    def to_stream(self):
        """Stream the map operation, yielding results one at a time."""
        pool = self._get_pool_stack()[-1]
        if pool is None:
            raise _coconut.RuntimeError("cannot stream outside of " + self.__class__.__name__ + ".multiple_sequential_calls context")
        pool._coconut_may_be_busy = True
        return self._execute_map()
    def __iter__(self):
        if self.stream:
            return self.to_stream()
        else:
            return _coconut.iter(self.to_tuple())
    def __next__(self):
        # (next takes items from its own iterator over the map, one thread at a time, since a pool's iterators can't be shared between threads; when streaming, that iterator only lasts as long as the pool it streams from, since waiting for more from a pool that has shut down would never return)
        with self.lock:
            next_iter = self.next_iter
            if next_iter is None or _coconut.getattr(next_iter[1], "_coconut_shut_down", False):
                next_iter = self.next_iter = (_coconut.iter(self), self._get_pool_stack()[-1] if self.stream else None)
            return _coconut.next(next_iter[0])
    # (these all read both func and iters, which to_tuple changes, so they need the lock)
    def __getitem__(self, index):
        with self.lock:
            self._keep_items()
            return _coconut.super(_coconut_base_parallel_map, self).__getitem__(index)
    def __reversed__(self):
        with self.lock:
            self._keep_items()
            return _coconut.super(_coconut_base_parallel_map, self).__reversed__()
    def __repr__(self):
        with self.lock:
            return _coconut.super(_coconut_base_parallel_map, self).__repr__()
    def __copy__(self):
        with self.lock:
            copy = _coconut.super(_coconut_base_parallel_map, self).__copy__()
            if _coconut.isinstance(copy, _coconut_base_parallel_map):
                copy.given = self.given
            return copy
    def __fmap__(self, func):
        with self.lock:
            self._keep_items()
            return _coconut.super(_coconut_base_parallel_map, self).__fmap__(func)
    def __contains__(self, elem):
        return elem in self.to_tuple()
    def count(self, elem):
        """Count the number of times elem appears in the results."""
        return self.to_tuple().count(elem)
    def index(self, elem):
        """Find the index of the first occurrence of elem in the results."""
        return _coconut_index_in(self.to_tuple(), elem, self)
class process_map(_coconut_base_parallel_map):
    """Multi-process implementation of map. Requires arguments to be pickleable.

    For multiple sequential calls, use:
        with process_map.multiple_sequential_calls():
            ...
    """
    __slots__ = ()
    _threadlocal_ns = _coconut.threading.local()
    _print_worker_errors = _coconut_sys.version_info < (3,)
    @staticmethod
    def _main_is_interactive():
        """Whether __main__ is interactive (e.g. the Coconut interpreter, a notebook, or a Coconut file run without writing it), in which case only forked workers can find things defined in it."""
        main_module = _coconut_sys.modules.get("__main__")
        if main_module is None:
            return False
        main_file = _coconut.getattr(main_module, "__file__", None)
        return main_file is None or _coconut.isinstance(main_file, _coconut.str) and main_file.endswith(('.coco', '.coc', '.coconut'))
    @staticmethod
    def _start_methods():
        """The available multiprocessing start methods, or None if they can't be chosen (Python < 3.4)."""
        get_all_start_methods = _coconut.getattr(_coconut.multiprocessing, "get_all_start_methods", None)
        return None if get_all_start_methods is None else get_all_start_methods()
    @classmethod
    def _make_pool(cls, max_workers=None):
        # a worker that isn't forked first runs the program's file again to get what's defined in it, during which it can't start workers (so it would exit with an error, and then be replaced with another worker that does the same, forever)
        if _coconut.getattr(_coconut.multiprocessing.current_process(), "_inheriting", False):
            return _coconut_serial_pool()
        # prefer fork when __main__ is interactive (fork was the default on Linux before Python 3.14)
        start_methods = cls._start_methods()
        if start_methods is not None and "fork" in start_methods and cls._main_is_interactive():
            return _coconut.multiprocessing.get_context("fork").Pool(max_workers)
        return _coconut.multiprocessing.Pool(max_workers)
    def _execute_map(self):
        # without fork, workers can't find interactively-defined functions and the pool would hang
        start_methods = None if _coconut.isinstance(self._get_pool_stack()[-1], _coconut_serial_pool) else self._start_methods()
        if (
            start_methods is not None
            and "fork" not in start_methods
            and _coconut.getattr(self.func, "__module__", None) == "__main__"
            and self._main_is_interactive()
        ):
            raise _coconut.TypeError("process_map can't use functions defined interactively on platforms without the 'fork' start method, since its worker processes can't find them (define the function in a module instead)")
        return _coconut_base_parallel_map._execute_map(self)
class thread_map(_coconut_base_parallel_map):
    """Multi-thread implementation of map.

    For multiple sequential calls, use:
        with thread_map.multiple_sequential_calls():
            ...
    """
    __slots__ = ()
    _threadlocal_ns = _coconut.threading.local()
    @staticmethod
    def _make_pool(max_workers=None):
        return _coconut.multiprocessing_dummy.Pool(_coconut.multiprocessing.cpu_count() * 5 if max_workers is None else max_workers)
map.using_processes = process_map
map.using_threads = thread_map
def _coconut_strict_zip_iter(iters):
    iters = [_coconut.iter(it) for it in iters]
    while iters:
        items = []
        for it in iters:
            item = _coconut.next(it, _coconut_sentinel)
            if item is _coconut_sentinel:
                break
            items.append(item)
        else:
            yield _coconut.tuple(items)
            continue
        ind, how = _coconut.len(items), "shorter"
        if not ind:
            for ind, it in _coconut.enumerate(iters):
                if ind and _coconut.next(it, _coconut_sentinel) is not _coconut_sentinel:
                    how = "longer"
                    break
            else:
                return
        raise _coconut.ValueError("zip() argument %s is %s than argument%s%s" % (ind + 1, how, " " if ind == 1 else "s 1-", ind))
class zip(_coconut_baseclass, _coconut.zip):
    __slots__ = ("iters", "strict")
    _coconut_sources = _coconut_iters_sources
    __doc__ = getattr(_coconut.zip, "__doc__", "<see help(py_zip)>")
    def __new__(cls, *iterables, **kwargs):
        self = _coconut.zip.__new__(cls, *iterables)
        self.iters = iterables
        self.strict = False
        if kwargs:
            self.strict = kwargs.pop("strict", False)
            if kwargs:
                raise _coconut.TypeError(cls.__name__ + "() got unexpected keyword arguments " + _coconut.repr(kwargs))
        return self
    def __getitem__(self, index):
        if _coconut.isinstance(index, _coconut.slice):
            if not self.strict and _coconut.len(self.iters) > 1 and _coconut_slice_needs_len(index):
                iter_lens = _coconut_get_lens(self.iters)
                if iter_lens is None:
                    if index.step is not None and index.step < 0:
                        return _coconut.tuple(self)[index]
                    return _coconut_iter_getitem_by_iteration(self, index)
                index = _coconut_slice_for_len(index, _coconut.min(iter_lens))
            return self.__class__(*(_coconut_iter_getitem(it, index) for it in self.iters), strict=self.strict)
        if index < 0 and not self.strict and _coconut.len(self.iters) > 1:
            iter_lens = _coconut_get_lens(self.iters)
            if iter_lens is None:
                return _coconut_iter_getitem_by_iteration(self, index)
            index += _coconut.min(iter_lens)
        if index < 0 and _coconut.len(self.iters) > 1 and not self.strict or not self.iters:
            raise _coconut.IndexError("zip index out of range")
        return _coconut.tuple(_coconut_iter_getitem(it, index) for it in self.iters)
    def __reversed__(self):
        if not self.strict and _coconut.len(self.iters) > 1:
            iter_lens = _coconut_get_lens(self.iters)
            if iter_lens is None:
                for it in self.iters:
                    if _coconut_is_used_up(it):
                        _coconut_reversed_arg(it)
                items = _coconut_reversed_tuple(self)
                return self.__class__(*(_coconut.zip(*items) if items else [()] * _coconut.len(self.iters)))
            min_len = _coconut.min(iter_lens)
            if _coconut.max(iter_lens) != min_len:
                return self.__class__(*(_coconut_iter_getitem(it, _coconut_slice_for_len(_coconut.slice(None, None, -1), min_len)) for it in self.iters))
        return self.__class__(*(_coconut_reversed_arg(it) for it in self.iters), strict=self.strict)
    def __len__(self):
        iters = self.iters
        for it in iters:
            if not (_coconut.isinstance(it, (_coconut.tuple, _coconut.list)) or _coconut_is_sized(it)):
                raise _coconut_no_len_error(self)
        return _coconut.min([_coconut.len(it) for it in iters]) if iters else 0
    def __repr__(self):
        return "zip(%s%s)" % (", ".join((_coconut.repr(it) for it in self.iters)), ", strict=True" if self.strict else "")
    def __reduce__(self):
        return (self.__class__, self.iters, {"strict": self.strict})
    def __copy__(self):
        iters = _coconut_reiterable_attrs(self, "iters")
        return self.__class__(*iters, strict=self.strict)
    def __iter__(self):
        if not self.strict:
            return _coconut.zip(*self.iters)
        return _coconut_strict_zip_iter(self.iters)
    def __fmap__(self, func):
        return map(func, self)
    __contains__ = _coconut_iter_contains
    count = _coconut_iter_count
    index = _coconut_iter_index
class zip_longest(zip):
    __slots__ = ("fillvalue",)
    __doc__ = getattr(_coconut.zip_longest, "__doc__", "Version of zip that fills in missing values with fillvalue.")
    def __new__(cls, *iterables, **kwargs):
        self = _coconut.super(zip_longest, cls).__new__(cls, *iterables)
        self.fillvalue = kwargs.pop("fillvalue", None)
        if kwargs:
            raise _coconut.TypeError(cls.__name__ + "() got unexpected keyword arguments " + _coconut.repr(kwargs))
        return self
    def __getitem__(self, index):
        if _coconut.isinstance(index, _coconut.slice):
            if _coconut_slice_needs_len(index):
                iter_lens = _coconut_get_lens(self.iters)
                if index.step is not None and index.step < 0:
                    if iter_lens is None:
                        return _coconut.tuple(self)[index]
                    return _coconut_iter_getitem_by_iteration(self, index)
                if iter_lens is None:
                    return _coconut_iter_getitem_by_iteration(self, index)
                index = _coconut_slice_for_len(index, _coconut.max(iter_lens, default=0))
            return self.__class__(*(_coconut_iter_getitem(it, index) for it in self.iters), fillvalue=self.fillvalue)
        index = _coconut.operator.index(index)
        if index < 0:
            iter_lens = _coconut_get_lens(self.iters)
            if iter_lens is None:
                return _coconut_iter_getitem_by_iteration(self, index)
            index += _coconut.max(iter_lens, default=0)
            if index < 0:
                raise _coconut.IndexError("zip_longest index out of range")
        result = []
        got_non_default = False
        for it in self.iters:
            try:
                result.append(_coconut_iter_getitem(it, index))
            except _coconut.IndexError:
                result.append(self.fillvalue)
            else:
                got_non_default = True
        if not got_non_default:
            raise _coconut.IndexError("zip_longest index out of range")
        return _coconut.tuple(result)
    def __reversed__(self):
        reversed_iters = [_coconut.tuple(reversed(it)) for it in self.iters]
        n = _coconut.max([_coconut.len(it) for it in reversed_iters], default=0)
        return self.__class__(*((self.fillvalue,) * (n - _coconut.len(it)) + it for it in reversed_iters), fillvalue=self.fillvalue)
    def __len__(self):
        iters = self.iters
        for it in iters:
            if not (_coconut.isinstance(it, (_coconut.tuple, _coconut.list)) or _coconut_is_sized(it)):
                raise _coconut_no_len_error(self)
        return _coconut.max([_coconut.len(it) for it in iters]) if iters else 0
    def __repr__(self):
        return "zip_longest(%s, fillvalue=%s)" % (", ".join((_coconut.repr(it) for it in self.iters)), _coconut.repr(self.fillvalue))
    def __reduce__(self):
        return (self.__class__, self.iters, {"fillvalue": self.fillvalue})
    def __copy__(self):
        iters = _coconut_reiterable_attrs(self, "iters")
        return self.__class__(*iters, fillvalue=self.fillvalue)
    def __iter__(self):
        return _coconut.iter(_coconut.zip_longest(*self.iters, fillvalue=self.fillvalue))
class filter(_coconut_baseclass, _coconut.filter):
    __slots__ = ("func", "iter")
    _coconut_sources = _coconut_iter_source
    __doc__ = getattr(_coconut.filter, "__doc__", "<see help(py_filter)>")
    def __new__(cls, function, iterable):
        self = _coconut.filter.__new__(cls, function, iterable)
        self.func = function
        self.iter = iterable
        return self
    def __reversed__(self):
        return self.__class__(self.func, _coconut_reversed_arg(self.iter))
    def __repr__(self):
        return "filter(%r, %s)" % (self.func, _coconut.repr(self.iter))
    def __reduce__(self):
        return (self.__class__, (self.func, self.iter))
    def __copy__(self):
        return self.__class__(self.func, _coconut_reiterable_attr(self, "iter"))
    def __iter__(self):
        return _coconut.iter(_coconut.filter(_coconut_unary_func(self.func), self.iter))
    def __fmap__(self, func):
        return map(func, self)
    __contains__ = _coconut_iter_contains
    count = _coconut_iter_count
    index = _coconut_iter_index
class enumerate(_coconut_baseclass, _coconut.enumerate):
    __slots__ = ("iter", "start")
    _coconut_sources = _coconut_iter_source
    __doc__ = getattr(_coconut.enumerate, "__doc__", "<see help(py_enumerate)>")
    def __new__(cls, iterable, start=0):
        start = _coconut.operator.index(start)
        self = _coconut.enumerate.__new__(cls, iterable, start)
        self.iter = iterable
        self.start = start
        return self
    def __repr__(self):
        return "enumerate(%s, %r)" % (_coconut.repr(self.iter), self.start)
    def __fmap__(self, func):
        return map(func, self)
    def __reduce__(self):
        return (self.__class__, (self.iter, self.start))
    def __copy__(self):
        return self.__class__(_coconut_reiterable_attr(self, "iter"), self.start)
    def __iter__(self):
        return _coconut.iter(_coconut.enumerate(self.iter, self.start))
    def __getitem__(self, index):
        iter_len = _coconut_get_len(self.iter) if _coconut.isinstance(self.iter, _coconut.reiterables) else None
        if _coconut.isinstance(index, _coconut.slice):
            if iter_len is not None:
                positions = _coconut.range(iter_len)[index]
                if positions.step == 1:
                    return self.__class__(_coconut_iter_getitem(self.iter, index), self.start + positions.start)
                return zip(_coconut.range(self.start, self.start + iter_len)[index], _coconut_iter_getitem(self.iter, index))
            if (index.start is None or index.start >= 0) and (index.step is None or index.step == 1):
                return self.__class__(_coconut_iter_getitem(self.iter, index), self.start + (0 if index.start is None else index.start))
            if _coconut.isinstance(self.iter, count):
                return zip(count(self.start)[index], self.iter[index])
            return _coconut_iter_getitem_by_iteration(self, index)
        index = _coconut.operator.index(index)
        if index < 0 and not _coconut.isinstance(self.iter, count):
            if iter_len is None:
                return _coconut_iter_getitem_by_iteration(self, index)
            if index < -iter_len:
                raise _coconut.IndexError("enumerate index out of range")
            return (self.start + iter_len + index, _coconut_iter_getitem(self.iter, index))
        return (self.start + index, _coconut_iter_getitem(self.iter, index))
    def __len__(self):
        if not _coconut_is_sized(self.iter):
            raise _coconut_no_len_error(self)
        return _coconut.len(self.iter)
    __contains__ = _coconut_iter_contains
    count = _coconut_iter_count
    index = _coconut_iter_index
class multi_enumerate(_coconut_has_iter):
    """Enumerate an iterable of iterables. Works like enumerate, but indexes
    through inner iterables and produces a tuple index representing the index
    in each inner iterable. Supports indexing.

    For numpy arrays, uses np.nditer under the hood and supports len, as it
    also does for other arrays (those with __array_namespace__).
    """
    __slots__ = ()
    def __repr__(self):
        return "multi_enumerate(%s)" % (_coconut.repr(self.iter),)
    def __reduce__(self):
        return (self.__class__, (self.iter,))
    def __copy__(self):
        return self.__class__(self.get_new_iter())
    @property
    def is_numpy(self):
        return _coconut_get_base_module(self.iter) in _coconut.numpy_modules
    @property
    def is_array(self):
        return self.is_numpy or _coconut_array_namespace(self.iter) is not None
    def __iter__(self):
        if self.is_numpy:
            it = _coconut.numpy.nditer(_coconut_to_numpy(self.iter), ["multi_index", "refs_ok", "zerosize_ok"], [["readonly"]], order="C")
            for x in it:
                yield it.multi_index, x[()]
        elif self.is_array:
            arr = self.iter
            for multi_ind in _coconut_array_indices(arr):
                yield multi_ind, arr[multi_ind]
        else:
            ind = [-1]
            its = [_coconut_get_source(self.iter)]
            item_types = _coconut.set()
            while its:
                for x in its[-1]:
                    ind[-1] += 1
                    if _coconut_type(x) in item_types:
                        yield _coconut.tuple(ind), x
                    elif _coconut.isinstance(x, _coconut.abc.Iterable) and not _coconut.isinstance(x, _coconut.str_like_types):
                        ind.append(-1)
                        its.append(_coconut_get_source(x))
                        break
                    else:
                        if x.__class__ is _coconut_type(x):
                            item_types.add(_coconut_type(x))
                        yield _coconut.tuple(ind), x
                else:
                    ind.pop()
                    its.pop()
    def __getitem__(self, index):
        if self.is_array and not _coconut.isinstance(index, _coconut.slice):
            index = _coconut.operator.index(index)
            size = _coconut.len(self)
            if index < 0:
                index += size
            if not 0 <= index < size:
                raise _coconut.IndexError("multi_enumerate index out of range")
            arr = _coconut_to_numpy(self.iter)
            multi_ind = []
            for i in _coconut.reversed(arr.shape):
                multi_ind.append(index % i)
                index //= i
            multi_ind = _coconut.tuple(_coconut.reversed(multi_ind))
            return multi_ind, arr[multi_ind]
        return _coconut_iter_getitem_by_iteration(self, index)
    def __len__(self):
        if self.is_array:
            size = 1
            for i in _coconut_to_numpy(self.iter).shape:
                size *= i
            return size
        raise _coconut_no_len_error(self)
    __contains__ = _coconut_iter_contains
    count = _coconut_iter_count
    index = _coconut_iter_index
def _coconut_count_iter(start, step):
    while True:
        yield start
        start += step
class count(_coconut_baseclass):
    __slots__ = ("start", "step")
    __doc__ = getattr(_coconut.itertools.count, "__doc__", "count(start, step) returns an infinite iterator starting at start and increasing by step.")
    def __init__(self, start=0, step=1):
        try:
            start + step
        except _coconut.TypeError as err:
            if step:
                raise _coconut.TypeError(self.__class__.__name__ + ": " + _coconut.str(err)) from None
        except _coconut.Exception:
            pass
        self.start = start
        self.step = step
    def __reduce__(self):
        return (self.__class__, (self.start, self.step))
    def __repr__(self):
        return "count(%s, %s)" % (_coconut.repr(self.start), _coconut.repr(self.step))
    def __iter__(self):
        if not self.step:
            return _coconut.itertools.repeat(self.start)
        try:
            return _coconut.itertools.count(self.start, self.step)
        except _coconut.TypeError:
            return _coconut_count_iter(self.start, self.step)
    def __fmap__(self, func):
        return map(func, self)
    def __contains__(self, elem):
        if not self.step:
            return elem == self.start
        try:
            if self.step > 0 and elem < self.start or self.step < 0 and elem > self.start:
                return False
            return (elem - self.start) % self.step == 0
        except _coconut.TypeError:
            if _coconut.isinstance(self.start, (_coconut.int, _coconut.float)) and _coconut.isinstance(self.step, (_coconut.int, _coconut.float)):
                return False
            raise
    def __getitem__(self, index):
        if _coconut.isinstance(index, _coconut.slice):
            if (index.start is None or index.start >= 0) and (index.stop is None or index.stop >= 0):
                if index.step == 0:
                    raise _coconut.ValueError("slice step cannot be zero")
                reversing = index.step is not None and index.step < 0
                if self.step and reversing and index.start is None:
                    raise _coconut.IndexError("count() slices with a negative step need a start index, since count() has no end")
                new_start, new_step = self.start, self.step
                if self.step and index.start is not None:
                    new_start += self.step * index.start
                if self.step and index.step is not None:
                    new_step *= index.step
                if index.stop is not None:
                    stop = index.stop
                elif not self.step or not reversing:
                    return self.__class__(new_start, new_step)
                else:
                    stop = -1
                if self.step and _coconut.isinstance(self.start, _coconut.int) and _coconut.isinstance(self.step, _coconut.int):
                    return _coconut.range(new_start, self.start + self.step * stop, new_step)
                return map(self.__getitem__, _coconut.range(index.start if index.start is not None else 0, stop, index.step if index.step is not None else 1))
            raise _coconut.IndexError("count() indices cannot be negative")
        if _coconut_type(index) is not _coconut.int:
            index = _coconut.operator.index(index)
        if index < 0:
            raise _coconut.IndexError("count() indices cannot be negative")
        return self.start + self.step * index if self.step else self.start
    def count(self, elem):
        """Count the number of times elem appears in the count."""
        if not self.step:
            return _coconut.float("inf") if elem == self.start else 0
        return _coconut.int(elem in self)
    def index(self, elem):
        """Find the index of elem in the count."""
        if elem not in self:
            raise _coconut.ValueError("%r is not in %r" % (elem, self))
        index = (elem - self.start) // self.step if self.step else 0
        return index if _coconut_type(index) is _coconut.int else _coconut.int(index)
    def __reversed__(self):
        if not self.step:
            return self
        raise _coconut_not_reversible_error(self)
class cycle(_coconut_has_iter):
    """cycle is a modified version of itertools.cycle with a times parameter
    that controls the number of times to cycle through the given iterable
    before stopping."""
    __slots__ = ("times",)
    def __new__(cls, iterable, times=None):
        self = _coconut.super(cycle, cls).__new__(cls, iterable)
        if times is None:
            self.times = None
        else:
            self.times = _coconut.operator.index(times)
            if self.times < 0:
                raise _coconut.ValueError("cycle: times cannot be negative")
        return self
    def __reduce__(self):
        return (self.__class__, (self.iter, self.times))
    def __copy__(self):
        return self.__class__(self.get_new_iter(), self.times)
    def __repr__(self):
        return "cycle(%s, %r)" % (_coconut.repr(self.iter), self.times)
    def __iter__(self):
        if self.times is None:
            iters = self._iter_iters()
        else:
            iters = _coconut.itertools.starmap(self.get_new_iter, _coconut.itertools.repeat((), self.times))
        return _coconut.itertools.chain.from_iterable(iters)
    def _iter_iters(self):
        """Get each new iterator to go through once the last one runs out, forever, unless there's nothing in the first one."""
        new_iter = _coconut.iter(self.get_new_iter())
        for first in new_iter:
            yield (first,)
            yield new_iter
            while True:
                yield self.get_new_iter()
    def __contains__(self, elem):
        return self.times != 0 and _coconut_is_in(self.get_new_iter(), elem)
    def __getitem__(self, index):
        seq = self.get_new_iter()
        iter_len = _coconut_get_len(seq)
        if iter_len is None:
            return _coconut_iter_getitem_by_iteration(self, index)
        is_seq = _coconut.isinstance(seq, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(seq, _coconut.abc.Sequence)
        if not _coconut.isinstance(index, _coconut.slice):
            index = _coconut.operator.index(index)
            if self.times is not None:
                self_len = iter_len * self.times
                if index < 0:
                    index += self_len
                if not 0 <= index < self_len:
                    raise _coconut.IndexError("cycle index out of range")
            elif not iter_len:
                raise _coconut.IndexError("cycle index out of range")
            if is_seq:
                return seq[index % iter_len]
            return _coconut_iter_getitem_by_iteration(seq, index % iter_len)
        if self.times is None:
            if not iter_len:
                return ()
            indices = count()[index]
        else:
            indices = _coconut.range(0, iter_len * self.times)[index]
        if is_seq:
            return map(seq.__getitem__, map(iter_len.__rmod__, indices))
        return map(self.__getitem__, indices)
    def __len__(self):
        if self.times is None or not _coconut_is_sized(self.iter):
            raise _coconut_no_len_error(self)
        return _coconut.len(self.iter) * self.times
    def __reversed__(self):
        if self.times is None:
            raise _coconut_not_reversible_error(self)
        return self.__class__(_coconut_reversed_arg(self.get_new_iter()), self.times)
    def count(self, elem):
        """Count the number of times elem appears in the cycle."""
        iter_count = _coconut_count_in(self.get_new_iter(), elem)
        if self.times is None:
            return _coconut.float("inf") if iter_count else 0
        return iter_count * self.times
    def index(self, elem):
        """Find the index of the first occurrence of elem in the cycle."""
        if elem not in self:
            raise _coconut.ValueError("%r is not in %r" % (elem, self))
        return _coconut_index_in(self.get_new_iter(), elem, self)
class _coconut_lazy_slice(_coconut_baseclass):
    """A lazy slice of a reiterable, which can be iterated over multiple times.

    Gives the elements of iter at indices start, start + step, start + 2*step, ...,
    either exactly length of them or, if length is None, those before index stop (if not None).
    If length is None, step must be positive, and if start or stop is negative, then the slice is
    computed anew from a new iterator over iter each time it's iterated over."""
    __slots__ = ("iter", "start", "stop", "step", "length")
    _coconut_sources = _coconut_iter_source
    def __init__(self, iterable, start, stop, step, length):
        self.iter = iterable
        self.start = start
        self.stop = stop
        self.step = step
        self.length = length
    def __reduce__(self):
        return (self.__class__, (self.iter, self.start, self.stop, self.step, self.length))
    def __copy__(self):
        return self.__class__(_coconut_reiterable_attr(self, "iter"), self.start, self.stop, self.step, self.length)
    def __repr__(self):
        if self.length is None:
            stop = self.stop
        elif not self.length:
            stop = self.start
        else:
            stop = self.start + (self.length - 1) * self.step + (1 if self.step > 0 else -1)
            if stop < 0:
                stop = None
        return "%r$[%s:%s%s]" % (self.iter, "" if self.start == 0 and self.step > 0 else self.start, "" if stop is None else stop, "" if self.step == 1 else ":%s" % (self.step,))
    def _from_end(self):
        """Whether the slice is relative to the unknown end of iter."""
        return self.length is None and (self.start < 0 or self.stop is not None and self.stop < 0)
    def __iter__(self):
        if self.length is None:
            if self._from_end():
                return self._iter_from_end()
            return _coconut.itertools.islice(_coconut.iter(self.iter), self.start, self.stop, self.step)
        if self.step > 0:
            return _coconut.itertools.islice(_coconut.iter(self.iter), self.start, self.start + self.length * self.step, self.step)
        return self._iter_backwards()
    def _iter_from_end(self):
        """Iterate over a slice relative to the end of iter, waiting to go through iter until the first item is asked for,
        since e.g. map(f, it$[-2:]) calls iter() on it$[-2:] without ever using the result."""
        for x in _coconut_iter_getitem_by_iteration(_coconut.iter(self.iter), _coconut.slice(self.start, self.stop, self.step)):
            yield x
    def _iter_backwards(self):
        """Iterate over a slice with a negative step, which requires storing the elements being sliced."""
        if self.length:
            first_index = self.start + (self.length - 1) * self.step
            for x in _coconut.tuple(_coconut.itertools.islice(_coconut.iter(self.iter), first_index, self.start + 1))[::self.step]:
                yield x
    def __len__(self):
        if self.length is None:
            raise _coconut_no_len_error(self)
        return self.length
    def __getitem__(self, index):
        if _coconut.isinstance(index, _coconut.slice):
            if self.length is not None:
                start, stop, step = index.indices(self.length)
                return self.__class__(self.iter, self.start + self.step * start, None, self.step * step, _coconut.len(_coconut.range(start, stop, step)))
            start = 0 if index.start is None else _coconut.operator.index(index.start)
            stop = None if index.stop is None else _coconut.operator.index(index.stop)
            step = 1 if index.step is None else _coconut.operator.index(index.step)
            if step == 0:
                raise _coconut.ValueError("slice step cannot be zero")
            if start >= 0 and (stop is None or stop >= 0) and step > 0 and not self._from_end():
                new_stop = None if stop is None else self.start + self.step * stop
                if self.stop is not None:
                    new_stop = self.stop if new_stop is None else _coconut.min(new_stop, self.stop)
                return _coconut_iter_getitem(self.iter, _coconut.slice(self.start + self.step * start, new_stop, self.step * step))
            if step > 0:
                return _coconut_lazy_slice(self, start, stop, step, None)
            return _coconut_iter_getitem(_coconut.iter(self), index)
        index = _coconut.operator.index(index)
        if self.length is not None:
            if index < 0:
                index += self.length
            if not 0 <= index < self.length:
                raise _coconut.IndexError(_coconut.repr(self) + " index out of range")
        elif index < 0 or self._from_end():
            return _coconut_iter_getitem(_coconut.iter(self), index)
        elif self.stop is not None and self.start + self.step * index >= self.stop:
            raise _coconut.IndexError(_coconut.repr(self) + " index out of range")
        return _coconut_iter_getitem(self.iter, self.start + self.step * index)
    def __reversed__(self):
        if self.length is None:
            raise _coconut_not_reversible_error(self)
        return self[::-1]
    def __fmap__(self, func):
        return map(func, self)
    __contains__ = _coconut_iter_contains
    count = _coconut_iter_count
    index = _coconut_iter_index
class _coconut_sized_lazy_slice(_coconut_lazy_slice):
    """A lazy slice of a reiterable of known length that can be indexed into.

    Iterating over the reiterable is much faster than indexing into it for each item, so the slice iterates over it
    unless that would mean going through many more of its items than the slice has."""
    __slots__ = ()
    def __iter__(self):
        stop = self.start + self.step * self.length
        if self.step > 0 and stop <= 8 * (self.length + 1):
            return _coconut.itertools.islice(_coconut.iter(self.iter), self.start, stop, self.step)
        return _coconut.map(self.iter.__getitem__, _coconut.range(self.start, stop, self.step))
class iterate(_coconut_baseclass):
    """iterate(func, seed) returns the infinite iterator seed, func(seed), func(func(seed)), ...
    (starting from None if no seed is passed).

    If times is passed, only the first times elements are produced (so func is called times - 1 times),
    which additionally enables len, reversed, and negative indices.

    Iterating over an iterate object again starts over from seed, so func should be pure.
    Indexing and slicing are efficient: iterate(func, seed)$[n] just applies func n times."""
    __slots__ = ("func", "seed", "times")
    def __init__(self, func, seed=None, times=None):
        if not _coconut.callable(func):
            raise _coconut_not_callable_error(self.__class__, func)
        self.func = func
        self.seed = seed
        if times is None:
            self.times = None
        else:
            self.times = _coconut.operator.index(times)
            if self.times < 0:
                raise _coconut.ValueError("iterate: times cannot be negative")
    def __reduce__(self):
        return (self.__class__, (self.func, self.seed, self.times))
    def __copy__(self):
        return self.__class__(self.func, self.seed, self.times)
    def __repr__(self):
        return "iterate(%r%s%s)" % (self.func, "" if self.seed is None else ", " + _coconut.repr(self.seed), "" if self.times is None else ", times=%r" % (self.times,))
    def __iter__(self):
        func = _coconut_unary_func(self.func)
        x = self.seed
        if self.times is None:
            while True:
                yield x
                x = func(x)
        elif self.times:
            yield x
            for _ in _coconut.itertools.repeat(None, self.times - 1):
                x = func(x)
                yield x
    def __len__(self):
        if self.times is None:
            raise _coconut_no_len_error(self)
        return self.times
    def __getitem__(self, index):
        if _coconut.isinstance(index, _coconut.slice):
            if self.times is not None:
                start, stop, step = index.indices(self.times)
                return _coconut_lazy_slice(self, start, None, step, _coconut.len(_coconut.range(start, stop, step)))
            start = None if index.start is None else _coconut.operator.index(index.start)
            stop = None if index.stop is None else _coconut.operator.index(index.stop)
            step = 1 if index.step is None else _coconut.operator.index(index.step)
            if step == 0:
                raise _coconut.ValueError("slice step cannot be zero")
            if start is not None and start < 0 or stop is not None and stop < 0 or step < 0 and start is None:
                raise _coconut.IndexError("negative iterate() indices require times to be passed")
            if step > 0 and stop is None:
                return _coconut_lazy_slice(self, 0 if start is None else start, None, step, None)
            if stop is None:
                stop = -1
            start = 0 if start is None else start
            return _coconut_lazy_slice(self, start, None, step, _coconut.len(_coconut.range(start, stop, step)))
        index = _coconut.operator.index(index)
        if index < 0:
            if self.times is None:
                raise _coconut.IndexError("negative iterate() indices require times to be passed")
            index += self.times
        if index < 0 or self.times is not None and index >= self.times:
            raise _coconut.IndexError("iterate index out of range")
        func = _coconut_unary_func(self.func)
        x = self.seed
        for _ in _coconut.itertools.repeat(None, index):
            x = func(x)
        return x
    def __reversed__(self):
        if self.times is None:
            raise _coconut_not_reversible_error(self)
        return self[::-1]
    def count(self, elem):
        """Count the number of times elem appears in the iterate (requires times to be passed)."""
        if self.times is None:
            raise _coconut.TypeError("count() of an infinite iterate requires times to be passed")
        return _coconut_iter_count(self, elem)
    def index(self, elem):
        """Find the index of the first occurrence of elem in the iterate (if times isn't passed, never returns when elem never appears)."""
        return _coconut_iter_index(self, elem)
    def __fmap__(self, func):
        return map(func, self)
class unfold(_coconut_baseclass):
    """unfold(func, seed) builds an iterator from a state, starting from seed (or None if no seed is passed).

    func(state) should return (value, next_state) to yield value and continue from next_state,
    or None to stop. For example, the digits of 1234 from the right are
        unfold(n => None if n == 0 else (n % 10, n // 10), 1234)

    Iterating over an unfold object again starts over from seed, so func should be pure."""
    __slots__ = ("func", "seed")
    def __init__(self, func, seed=None):
        if not _coconut.callable(func):
            raise _coconut_not_callable_error(self.__class__, func)
        self.func = func
        self.seed = seed
    def __reduce__(self):
        return (self.__class__, (self.func, self.seed))
    def __copy__(self):
        return self.__class__(self.func, self.seed)
    def __repr__(self):
        return "unfold(%r%s)" % (self.func, "" if self.seed is None else ", " + _coconut.repr(self.seed))
    def __iter__(self):
        func = self.func
        state = self.seed
        while True:
            result = func(state)
            if result is None:
                return
            value, state = result
            yield value
    def __iter_getitem__(self, index):
        if _coconut.isinstance(index, _coconut.slice):
            start = 0 if index.start is None else _coconut.operator.index(index.start)
            stop = None if index.stop is None else _coconut.operator.index(index.stop)
            step = 1 if index.step is None else _coconut.operator.index(index.step)
            if start >= 0 and (stop is None or stop >= 0) and step > 0:
                return _coconut_lazy_slice(self, start, stop, step, None)
        raise _coconut.NotImplementedError
    def count(self, elem):
        """Count the number of times elem appears in the unfold (never returns if the unfold is infinite)."""
        return _coconut_iter_count(self, elem)
    def index(self, elem):
        """Find the index of the first occurrence of elem in the unfold (never returns if the unfold is infinite and elem never appears)."""
        return _coconut_iter_index(self, elem)
    def __fmap__(self, func):
        return map(func, self)
_coconut.reiterables = _coconut.reiterables + (iterate, unfold)
class windowsof(_coconut_has_iter):
    """Produces an iterable that effectively mimics a sliding window over iterable of the given size.
    The step determines the spacing between windowsof.

    If the size is larger than the iterable, windowsof will produce an empty iterable.
    If that is not the desired behavior, fillvalue can be passed and will be used in place of missing values."""
    __slots__ = ("size", "fillvalue", "step")
    def __new__(cls, size, iterable, fillvalue=_coconut_sentinel, step=1):
        self = _coconut.super(windowsof, cls).__new__(cls, iterable)
        self.size = _coconut.operator.index(size)
        if self.size < 1:
            raise _coconut.ValueError("windowsof: size must be >= 1; not %r" % (self.size,))
        self.fillvalue = fillvalue
        self.step = _coconut.operator.index(step)
        if self.step < 1:
            raise _coconut.ValueError("windowsof: step must be >= 1; not %r" % (self.step,))
        return self
    def __reduce__(self):
        return (self.__class__, (self.size, self.iter, self.fillvalue, self.step))
    def __copy__(self):
        return self.__class__(self.size, self.get_new_iter(), self.fillvalue, self.step)
    def __repr__(self):
        return "windowsof(" + _coconut.repr(self.size) + ", " + _coconut.repr(self.iter) + (", fillvalue=" + _coconut.repr(self.fillvalue) if self.fillvalue is not _coconut_sentinel else "") + (", step=" + _coconut.repr(self.step) if self.step != 1 else "") + ")"
    def __iter__(self):
        if self.step == 1 and self.fillvalue is _coconut_sentinel and _coconut_sys.version_info >= (3,):
            return self._iter_windows()
        return self._iter_windows_with_step_or_fillvalue()
    def _iter_windows(self):
        iters = _coconut.itertools.tee(self.iter, self.size)
        for i in _coconut.range(1, self.size):
            for _ in _coconut.itertools.islice(iters[i], i):
                pass
        for window in _coconut.zip(*iters):
            yield window
    def _iter_windows_with_step_or_fillvalue(self):
        cache = _coconut.collections.deque()
        i = 0
        skip = 0
        for x in self.iter:
            i += 1
            if skip:
                skip -= 1
                continue
            cache.append(x)
            if _coconut.len(cache) == self.size:
                yield _coconut.tuple(cache)
                if self.step >= self.size:
                    cache.clear()
                    skip = self.step - self.size
                else:
                    for _ in _coconut.range(self.step):
                        cache.popleft()
        if self.fillvalue is not _coconut_sentinel and (i < self.size or i % self.step != 0 and cache):
            while _coconut.len(cache) < self.size:
                cache.append(self.fillvalue)
            yield _coconut.tuple(cache)
    def __len__(self):
        iter_len = _coconut_get_len(self.iter)
        if iter_len is None:
            raise _coconut_no_len_error(self)
        if iter_len < self.size:
            return 0 if self.fillvalue is _coconut_sentinel else 1
        num_full_windows = (iter_len - self.size) // self.step + 1
        return num_full_windows + _coconut.int(self.fillvalue is not _coconut_sentinel and iter_len % self.step != 0 and iter_len > num_full_windows * self.step)
    def __getitem__(self, index):
        self_len = _coconut_get_len(self)
        if self_len is None:
            return _coconut_iter_getitem_by_iteration(self, index)
        if _coconut.isinstance(index, _coconut.slice):
            return _coconut_sized_slice(self, self_len, index)
        index = _coconut.operator.index(index)
        if index < 0:
            index += self_len
        if not 0 <= index < self_len:
            raise _coconut.IndexError("windowsof index out of range")
        start = index * self.step
        window = _coconut.tuple(_coconut_iter_getitem(self.get_new_iter(), _coconut.slice(start, start + self.size)))
        if _coconut.len(window) < self.size:
            window += (self.fillvalue,) * (self.size - _coconut.len(window))
        return window
    def __reversed__(self):
        if _coconut_get_len(self) is None:
            return _coconut_reversed_tuple(self)
        return self[::-1]
    __contains__ = _coconut_iter_contains
    count = _coconut_iter_count
    index = _coconut_iter_index
_coconut_batched = _coconut.getattr(_coconut.itertools, "batched", None)
class groupsof(_coconut_has_iter):
    """groupsof(size, iterable) splits iterable into groups (tuples) of the given size.

    If the length of the iterable is not divisible by size, the last group will be shorter.
    If that is not the desired behavior, fillvalue can be passed and will be used to pad the last group."""
    __slots__ = ("size", "fillvalue")
    def __new__(cls, size, iterable, fillvalue=_coconut_sentinel):
        self = _coconut.super(groupsof, cls).__new__(cls, iterable)
        self.size = _coconut.operator.index(size)
        if self.size < 1:
            raise _coconut.ValueError("groupsof: size must be >= 1; not %r" % (self.size,))
        self.fillvalue = fillvalue
        return self
    def __iter__(self):
        if self.fillvalue is not _coconut_sentinel:
            return _coconut.zip_longest(*[_coconut.iter(self.iter)] * self.size, fillvalue=self.fillvalue)
        if _coconut_batched is not None:
            return _coconut_batched(self.iter, self.size)
        return self._iter_groups()
    def _iter_groups(self):
        missing = _coconut.object()
        for group in _coconut.zip_longest(*[_coconut.iter(self.iter)] * self.size, fillvalue=missing):
            if group[-1] is missing:
                group_len = _coconut.len(group) - 1
                while group[group_len - 1] is missing:
                    group_len -= 1
                yield group[:group_len]
                return
            yield group
    def __len__(self):
        iter_len = _coconut_get_len(self.iter)
        if iter_len is None:
            raise _coconut_no_len_error(self)
        return (iter_len + self.size - 1) // self.size
    def __getitem__(self, index):
        self_len = _coconut_get_len(self)
        if self_len is None:
            return _coconut_iter_getitem_by_iteration(self, index)
        if _coconut.isinstance(index, _coconut.slice):
            return _coconut_sized_slice(self, self_len, index)
        index = _coconut.operator.index(index)
        if index < 0:
            index += self_len
        if not 0 <= index < self_len:
            raise _coconut.IndexError("groupsof index out of range")
        start = index * self.size
        group = _coconut.tuple(_coconut_iter_getitem(self.get_new_iter(), _coconut.slice(start, start + self.size)))
        if self.fillvalue is not _coconut_sentinel and _coconut.len(group) < self.size:
            group += (self.fillvalue,) * (self.size - _coconut.len(group))
        return group
    def __reversed__(self):
        if _coconut_get_len(self) is None:
            return _coconut_reversed_tuple(self)
        return self[::-1]
    __contains__ = _coconut_iter_contains
    count = _coconut_iter_count
    index = _coconut_iter_index
    def __repr__(self):
        return "groupsof(" + _coconut.repr(self.size) + ", " + _coconut.repr(self.iter) + (", fillvalue=" + _coconut.repr(self.fillvalue) if self.fillvalue is not _coconut_sentinel else "") + ")"
    def __reduce__(self):
        return (self.__class__, (self.size, self.iter, self.fillvalue))
    def __copy__(self):
        return self.__class__(self.size, self.get_new_iter(), self.fillvalue)
_coconut_no_kwargs = _coconut.frozenset()
class recursive_generator(_coconut_base_callable):
    """Decorator that memoizes a generator (or any function that returns an iterator).
    Particularly useful for recursive generators, which may require recursive_generator to function properly."""
    __slots__ = ("func", "reit_store", "__dict__")
    def __init__(self, func):
        if not _coconut.callable(func):
            raise _coconut_not_callable_error(self.__class__, func)
        self.func = func
        self.reit_store = {}
        _coconut_update_wrapper(self, func)
    def __call__(_coconut_self, *args, **kwargs):
        try:
            key = (0, args, _coconut.frozenset(kwargs.items()) if kwargs else _coconut_no_kwargs)
            _coconut.hash(key)
        except _coconut.TypeError:
            try:
                key = (1, _coconut.pickle.dumps((args, _coconut.sorted(kwargs.items())), -1))
            except _coconut.Exception:
                raise _coconut.TypeError("recursive_generator() requires function arguments to be hashable or pickleable") from None
        reit = _coconut_self.reit_store.get(key)
        if reit is None:
            # (setdefault makes sure all threads get the same reiterable, though not on Python 2's OrderedDict, which is what dict is there)
            reit = _coconut_self.reit_store.setdefault(key, _coconut_caching_reiterable(_coconut_self.func(*args, **kwargs)))
        return reit
    def __repr__(self):
        return "recursive_generator(%r)" % (self.func,)
    def __reduce__(self):
        return _coconut_name_to_pickle_by(self) or (self.__class__, (self.func,))
class _coconut_PatternCalls(_coconut.list):
    """Has an element for each call of one of an addpattern function's patterns that's in progress in any thread, so that pattern-matching functions can quickly check whether _coconut_get_function_match_error might have anything for them to get."""
    __slots__ = ()
    def __reduce__(self):
        return _coconut_py_str("_coconut_pattern_calls")
class _coconut_FunctionMatchErrorNamespace:
    """The threading.local that every copy of the header stores the contexts for _coconut_get_function_match_error in, and the _coconut_pattern_calls that they all keep track of, so that patterns compiled separately (e.g. in a library and in the REPL) can be combined.

    Copies from Coconut 3.4.0, which don't know about _coconut_pattern_calls, use this as if it were the threading.local itself, by getting its __dict__, after which there are always some calls in _coconut_pattern_calls."""
    __slots__ = ("local", "pattern_calls", "old_calls")
    def __init__(self):
        self.local = _coconut.threading.local()
        self.pattern_calls = _coconut_PatternCalls()
        self.old_calls = []
    @_coconut.property
    def __dict__(self):
        if not self.old_calls:
            self.old_calls.append(None)
            self.pattern_calls.append(None)
        return self.local.__dict__
_coconut_function_match_error_ns = _coconut_sys.__dict__.setdefault("_coconut_function_match_error_ns", _coconut_FunctionMatchErrorNamespace())
if _coconut.hasattr(_coconut_function_match_error_ns, "pattern_calls"):
    _coconut_match_error_local, _coconut_pattern_calls = _coconut_function_match_error_ns.local, _coconut_function_match_error_ns.pattern_calls
else:
    _coconut_match_error_local, _coconut_pattern_calls = _coconut_function_match_error_ns, _coconut_PatternCalls([None])
def _coconut_get_function_match_error():
    """Get the MatchError for a pattern-matching function to raise if its arguments don't match, if there are any _coconut_pattern_calls (it's always _coconut_MatchError otherwise).

    Each thread has a stack with an entry for each pattern-matching function call in progress: addpattern
    functions set their entry to their own FunctionMatchError before trying each pattern, and the first
    pattern-matching function to start then takes it (setting it to None), so that only it, and not any
    pattern-matching function that it calls, raises an error that makes the addpattern function try its next pattern."""
    contexts = _coconut_match_error_local.__dict__.get("contexts")
    if contexts:
        exc_class = contexts[-1]
        if exc_class is not None:
            contexts[-1] = None
            return exc_class
    return MatchError
_coconut_lazy_pattern_calls = {}
def _coconut_register_async_generator(async_generator):
    AsyncGenerator = _coconut.getattr(_coconut.getattr(async_generator, "_impl", None), "AsyncGenerator", None)
    if AsyncGenerator is not None:
        _coconut_lazy_pattern_calls[AsyncGenerator] = _coconut_lazy_pattern_calls.get("async_generator")
def _coconut_pattern_first_step(FunctionMatchError, send, value):
    """Advance a coroutine, generator, or async generator that one of an addpattern function's patterns returned for the first time,
    which is when the pattern matches its arguments, such that it raises FunctionMatchError if they don't match."""
    ns_dict = _coconut_match_error_local.__dict__
    contexts = ns_dict.get("contexts")
    if contexts is None:
        contexts = ns_dict["contexts"] = []
    _coconut_pattern_calls.append(None)
    contexts.append(FunctionMatchError)
    try:
        return send(value)
    finally:
        contexts.pop()
        _coconut_pattern_calls.pop()
def _coconut_try_pattern(FunctionMatchError, pattern, args, kwargs):
    """Call one of an addpattern function's patterns, returning (0, the FunctionMatchError) if it doesn't match, (1, result) if it does (or if it
    isn't a pattern-matching function), and (2, result) if result is a coroutine, generator, or async generator that only matches
    the pattern when it's first advanced."""
    ns_dict = _coconut_match_error_local.__dict__
    contexts = ns_dict.get("contexts")
    if contexts is None:
        contexts = ns_dict["contexts"] = []
    depth = _coconut.len(contexts)
    _coconut_pattern_calls.append(None)
    contexts.append(FunctionMatchError)
    try:
        result = pattern(*args, **kwargs)
        matched = contexts[depth] is None
    except FunctionMatchError as err:
        return 0, err
    finally:
        contexts.pop()
        _coconut_pattern_calls.pop()
    return (1 if matched or _coconut_lazy_pattern_calls.get(_coconut_type(result)) is None else 2), result
class _coconut_lazy_signature:
    """The __signature__ of a pattern-matching function, which only makes the inspect.Signature that it stands for once it's used,
    since doing that (and importing inspect) for every pattern-matching function when it's defined would be slow.

    all_params has a string for each of the function's patterns, with the number of its parameters that are positional-only,
    a space, and the parameters of a lambda that takes the same arguments, where '...' is any default that only gets evaluated
    in calls. func_ref is a weak reference to the function, if its parameters might have annotations."""
    __slots__ = ("_coconut_args", "_coconut_signature")
    def __init__(self, all_params, func_ref=None, **kwargs):
        self._coconut_args = (all_params, func_ref)
        self._coconut_signature = None
        if kwargs:
            import inspect
            self._coconut_signature = inspect.Signature(all_params, **kwargs)
    @_coconut.property
    def __class__(self):
        import inspect
        return inspect.Signature
    def _coconut_load(self):
        if self._coconut_signature is None:
            self._coconut_signature = _coconut_make_match_signature(*self._coconut_args)
        return self._coconut_signature
    def __getattr__(self, name):
        return _coconut.getattr(self._coconut_load(), name)
    def __repr__(self):
        return _coconut.repr(self._coconut_load())
    def __str__(self):
        return _coconut.str(self._coconut_load())
    def __eq__(self, other):
        return self._coconut_load() == other
    def __hash__(self):
        return _coconut.hash(self._coconut_load())
    def __reduce__(self):
        return self._coconut_load().__reduce__()
def _coconut_make_match_signature(all_params, func_ref=None):
    """Make the inspect.Signature that a _coconut_lazy_signature stands for."""
    import inspect
    func = None if func_ref is None else func_ref()
    if func is None:
        annotations = {}
    elif _coconut_sys.version_info >= (3, 14):
        import annotationlib
        annotations = annotationlib.get_annotations(func, format=annotationlib.Format.FORWARDREF)
    else:
        annotations = func.__annotations__
    signatures = []
    for params in all_params:
        num_pos_only, params = params.split(" ", 1)
        signatures.append([
            param.replace(
                kind=param.POSITIONAL_ONLY if i < _coconut.int(num_pos_only) else param.kind,
                default=_coconut_sentinel if param.default is _coconut.Ellipsis else param.default,
                annotation=annotations.get(param.name, param.empty),
            ) for i, param in _coconut.enumerate(inspect.signature(_coconut.eval("lambda " + params + ": None")).parameters.values())
        ])
    return inspect.Signature(_coconut_merge_match_params(signatures), return_annotation=annotations.get("return", inspect.Signature.empty))
def _coconut_merge_match_params(signatures):
    """Get the parameters of a function that can be called in any way that a function with any of the given lists of parameters can be.

    The parameters that all of them start with are kept, and whatever else any of them takes goes in *args and **kwargs."""
    from inspect import Parameter
    if _coconut.len(signatures) == 1:
        return signatures[0]
    pos_params = [[param for param in params if param.kind in (param.POSITIONAL_ONLY, param.POSITIONAL_OR_KEYWORD)] for params in signatures]
    kwd_params = [{param.name: param for param in params if param.kind == param.KEYWORD_ONLY} for params in signatures]
    kwd_names = [_coconut.set(param.name for param in params if param.kind in (param.POSITIONAL_OR_KEYWORD, param.KEYWORD_ONLY)) for params in signatures]
    kinds = _coconut.set(param.kind for params in signatures for param in params)
    def merge(name, params, kind):
        """Merge parameters into one, or get None if they only have a default in some of the signatures."""
        if _coconut.len(_coconut.set(param.default is param.empty for param in params)) > 1:
            return None
        default = params[0].default if _coconut.len(_coconut.set(_coconut.repr(param.default) for param in params)) == 1 else _coconut_sentinel
        return Parameter(name, kind, default=default)
    merged = []
    for params in _coconut.zip(*pos_params):
        # (what one of them can only be passed positionally doesn't need to have the name that the others can be passed it by,
        #  as long as that name isn't something else for it)
        kind = _coconut.max(param.kind for param in params)
        names = _coconut.set(param.name for param in params if param.kind == kind)
        if kind == Parameter.POSITIONAL_ONLY:
            names = [name for name in names if not name.startswith("_coconut") and name not in [param.name for param in merged]]
            if _coconut.len(names) != 1:
                names = ["_coconut_match_arg_" + _coconut.str(_coconut.len(merged))]
        elif _coconut.any(param.kind != kind and (names & kwd_names[i] or signatures[i][-1].kind == Parameter.VAR_KEYWORD) for i, param in _coconut.enumerate(params)):
            break
        param = merge(_coconut.next(_coconut.iter(names)), params, kind) if _coconut.len(names) == 1 else None
        if param is None:
            break
        merged.append(param)
    extra_params = [param for params in pos_params for param in params[_coconut.len(merged):]]
    kwd_merged = [merge(name, [params[name] for params in kwd_params], Parameter.KEYWORD_ONLY) for name in kwd_params[0] if _coconut.all(name in params for params in kwd_params)]
    kwd_merged = [param for param in kwd_merged if param is not None]
    names = _coconut.set(param.name for param in merged + kwd_merged if param.kind != param.POSITIONAL_ONLY)
    merged = [param.replace(name="_coconut_match_arg_" + _coconut.str(i)) if param.kind == param.POSITIONAL_ONLY and param.name in names else param for i, param in _coconut.enumerate(merged)]
    names.update(param.name for param in merged)
    def var_param(kind, default_name):
        var_names = _coconut.set(param.name for params in signatures for param in params if param.kind == kind)
        return Parameter(var_names.pop() if _coconut.len(var_names) == 1 and not var_names & names else default_name, kind)
    if extra_params or Parameter.VAR_POSITIONAL in kinds:
        merged.append(var_param(Parameter.VAR_POSITIONAL, "_coconut_match_args"))
    merged += kwd_merged
    if Parameter.POSITIONAL_OR_KEYWORD in [param.kind for param in extra_params] or Parameter.VAR_KEYWORD in kinds or _coconut.any(_coconut.len(params) > _coconut.len(kwd_merged) for params in kwd_params):
        merged.append(var_param(Parameter.VAR_KEYWORD, "_coconut_match_kwargs"))
    return merged
class _coconut_pattern_func_signature:
    """The __signature__ of a _coconut_base_pattern_func, which is made when it's accessed, since patterns can be added at any time."""
    __slots__ = ()
    def __get__(self, obj, objtype=None):
        if obj is None:
            return None
        if _coconut_sys.version_info < (3, 3):
            raise _coconut.AttributeError("__signature__")
        import inspect
        signatures = []
        for func in obj.patterns:
            if not _coconut.getattr(func, "_coconut_is_match", False):
                func = lambda *_coconut_match_args, **_coconut_match_kwargs: None
            signatures.append(_coconut.list(inspect.signature(func).parameters.values()))
        return inspect.Signature(_coconut_merge_match_params(signatures))
class _coconut_base_pattern_func(_coconut_base_callable):
    _coconut_is_match = True
    __signature__ = _coconut_pattern_func_signature()
    def __init__(self, *funcs):
        self.FunctionMatchError = _coconut_type('MatchError', (_coconut_base_FunctionMatchError,), {})
        self.patterns = []
        self.__doc__ = None
        self.__name__ = None
        self.__qualname__ = None
        for func in funcs:
            self.add_pattern(func)
    def add_pattern(self, func):
        if _coconut.isinstance(func, _coconut_base_pattern_func):
            self.patterns += func.patterns
        else:
            self.patterns.append(func)
        self.__doc__ = _coconut.getattr(func, "__doc__", self.__doc__)
        self.__name__ = _coconut.getattr(func, "__name__", self.__name__)
        self.__module__ = _coconut.getattr(func, "__module__", self.__module__)
        self.__qualname__ = _coconut.getattr(func, "__qualname__", self.__qualname__)
    def __call__(_coconut_self, *args, **kwargs):
        patterns = _coconut_self.patterns
        last = _coconut.len(patterns) - 1
        if last:
            FunctionMatchError = _coconut_self.FunctionMatchError
            ns_dict = _coconut_match_error_local.__dict__
            contexts = ns_dict.get("contexts")
            if contexts is None:
                contexts = ns_dict["contexts"] = []
            depth = _coconut.len(contexts)
            _coconut_pattern_calls.append(None)
            contexts.append(None)
            try:
                for i in _coconut.range(last):
                    contexts[depth] = FunctionMatchError
                    try:
                        result = patterns[i](*args, **kwargs)
                    except FunctionMatchError as err:
                        if err.pattern_iterators is not None:
                            args, kwargs = err.pattern_iterators.args_left(args, kwargs)
                        continue
                    if contexts[depth] is not None:
                        lazy_call = _coconut_lazy_pattern_calls.get(_coconut_type(result))
                        if lazy_call is not None:
                            return lazy_call(_coconut_self, i, result, args, kwargs)
                    return result
            finally:
                contexts.pop()
                _coconut_pattern_calls.pop()
        return patterns[last](*args, **kwargs)
    def _coconut_tail_caller(_coconut_self, *args, **kwargs):
        return (_coconut_tail_call, _coconut_self._coconut_tco_func, args, kwargs)
    def _coconut_tco_func(_coconut_self, *args, **kwargs):
        patterns = _coconut_self.patterns
        last = _coconut.len(patterns) - 1
        if last:
            FunctionMatchError = _coconut_self.FunctionMatchError
            ns_dict = _coconut_match_error_local.__dict__
            contexts = ns_dict.get("contexts")
            if contexts is None:
                contexts = ns_dict["contexts"] = []
            depth = _coconut.len(contexts)
            _coconut_pattern_calls.append(None)
            contexts.append(None)
            try:
                for i in _coconut.range(last):
                    contexts[depth] = FunctionMatchError
                    try:
                        result = patterns[i](*args, **kwargs)
                    except FunctionMatchError as err:
                        if err.pattern_iterators is not None:
                            args, kwargs = err.pattern_iterators.args_left(args, kwargs)
                        continue
                    if contexts[depth] is not None:
                        lazy_call = _coconut_lazy_pattern_calls.get(_coconut_type(result))
                        if lazy_call is not None:
                            return lazy_call(_coconut_self, i, result, args, kwargs)
                    return result
            finally:
                contexts.pop()
                _coconut_pattern_calls.pop()
        return _coconut_tail_call(patterns[last], *args, **kwargs)
    def __repr__(self):
        return "addpattern(%r)(*%r)" % (self.patterns[0], self.patterns[1:])
    def __reduce__(self):
        return _coconut_name_to_pickle_by(self) or (self.__class__, _coconut.tuple(self.patterns))
def _coconut_mark_as_match(base_func):
    _coconut.unannotate_match(base_func)
    base_func._coconut_is_match = True
    return base_func
_coconut_mark_new_as_match = _coconut_mark_as_match
_coconut_match_params_decorators = {}
def _coconut_match_params(all_params, annotations=None, closure=None, classdict=None):
    """Decorator for a pattern-matching function that sets its __signature__ to a _coconut_lazy_signature for all_params
    (or, for just one pattern, its string).

    annotations are the sources of the annotations of its parameters, if they or what it returns have any, which are evaluated
    like those of any other function (see _coconut_lazy_annotations), with closure as the names from the functions that it's in,
    and classdict as the namespace of the class that it's a method of."""
    mark = _coconut_match_params_decorators.get(all_params) if annotations is None else None
    if mark is not None:
        return mark
    if _coconut_sys.version_info < (3, 3):
        return _coconut_mark_as_match
    params_tuple = all_params if _coconut.isinstance(all_params, _coconut.tuple) else (all_params,)
    if annotations is None:
        signature = _coconut_lazy_signature(params_tuple)
        def mark(base_func):
            base_func.__signature__ = signature
            return _coconut_mark_as_match(base_func)
        _coconut_match_params_decorators[all_params] = mark
    else:
        def mark(base_func):
            _coconut_annotate_match(base_func, annotations, closure, classdict)
            base_func._coconut_is_match = True
            base_func.__signature__ = _coconut_lazy_signature(params_tuple, _coconut.weakref.ref(base_func))
            return base_func
    return mark
_coconut_new_match_params = _coconut_match_params
def _coconut_annotate_match(func, annotations=(), closure=None, classdict=None):
    """Replace the annotations of the parameters of a pattern-matching function (see _coconut_match_params)."""
    def get_annotations(func_annotations):
        new_annotations = _coconut.dict(annotations)
        if "return" in func_annotations:
            new_annotations.setdefault("return", func_annotations["return"])
        return new_annotations
    globals, type_params = func.__globals__, _coconut.getattr(func, "__type_params__", None)
    if _coconut_sys.version_info >= (3, 14):
        annotate = func.__annotate__
        def __annotate__(format):
            import annotationlib
            if format == annotationlib.Format.VALUE_WITH_FAKE_GLOBALS:
                raise _coconut.NotImplementedError
            new_annotations = get_annotations({} if annotate is None else annotationlib.call_annotate_function(annotate, format, owner=func))
            return new_annotations if format == annotationlib.Format.STRING else _coconut_make_lazy_annotations(new_annotations, globals, classdict, closure, type_params)
        func.__annotate__ = __annotate__
    else:
        func.__annotations__ = _coconut_make_lazy_annotations(get_annotations(func.__annotations__), globals, classdict, closure, type_params)
def _coconut_type_params_dict(type_params):
    """Get a dictionary of the given __type_params__, which only code compiled for Python 3.12+ has, by name."""
    return _coconut.dict((type_param.__name__, type_param) for type_param in type_params or ())
class _coconut_annotation_scope:
    """The names (other than globals) that a _coconut_lazy_annotations can evaluate its annotations with.

    closure has a function for each name, as well as, since Python only mangles the private attributes in code, one for each
    private attribute that the annotations use, with a dot before it, whose code has what that gets mangled to.

    data_fields are the names of the fields of the data type that the annotations are in, if any, whose properties
    can be in classdict, even though its body doesn't define them (see data_field_getters)."""
    __slots__ = ("classdict", "closure", "type_params", "data_fields")
    def __init__(self, classdict, closure, type_params=(), data_fields=()):
        self.classdict = classdict
        self.closure = closure
        self.type_params = type_params
        self.data_fields = data_fields
    def __getitem__(self, name):
        if name in self.type_params:
            return self.type_params[name]
        thunk = self.closure.get(name)
        if self.classdict is not None:
            class_name = name if thunk is None else ((name,) + thunk.__code__.co_names + thunk.__code__.co_freevars)[-1]
            if class_name in self.classdict:
                value = self.classdict[class_name]
                if name not in self.data_fields or not _coconut.isinstance(value, _coconut.property):
                    return value
            class_type_params = _coconut_type_params_dict(self.classdict.get("__type_params__"))
            if name in class_type_params:
                return class_type_params[name]
        if thunk is not None:
            try:
                return thunk()
            except _coconut.NameError:
                pass
        raise _coconut.KeyError(name)
    def evaluate(self, source, globals):
        """Evaluate the source string of an annotation."""
        for name, thunk in self.closure.items():
            if name.startswith("."):
                import re
                source = re.sub(r"\.\s*" + name[1:] + r"\b", "." + thunk.__code__.co_names[-1], source)
        if source.startswith("*"):
            source = "[" + source + "][0]"
        code = _coconut.compile(source.strip(), "<string>", "eval")
        # (the functions in what's given to eval can't see the names in its locals, so the ones of the functions around the
        #  annotation that they use have to be parameters of a function around them, and the ones that only the annotation itself can
        #  see, like those of the class that it's in, have to be in the body of a class)
        inner_names = _coconut.set()
        inner_codes = [const for const in code.co_consts if _coconut.hasattr(const, "co_names")]
        for inner_code in inner_codes:
            inner_names.update(inner_code.co_names)
            inner_codes += [const for const in inner_code.co_consts if _coconut.hasattr(const, "co_names")]
        inner_scope = _coconut_annotation_scope(None, self.closure, self.type_params)
        params = {}
        for name in inner_names:
            if name in self.closure or name in self.type_params:
                try:
                    params[name] = inner_scope[name]
                except _coconut.KeyError:
                    pass
        if not params:
            return _coconut.eval(code, globals, self)
        names = {}
        for name in code.co_names:
            try:
                names[name] = self[name]
            except _coconut.KeyError:
                pass
        namespace = {}
        # (a class named this doesn't mangle private names)
        _coconut_exec("def evaluate(" + ", ".join(params) + ", _coconut_locals=None, _coconut_names=None):\n    class _________:\n        _coconut_locals().update(_coconut_names)\n        _coconut_value = (" + source + ")\n    return _________", globals, namespace)
        return namespace["evaluate"](_coconut_locals=_coconut.locals, _coconut_names=names, **params).__dict__["_coconut_value"]
class _coconut_lazy_annotations(_coconut_py_dict):
    # (this has to be the builtin dict, since Coconut's dict on older Pythons treats all dicts as instances of it)
    """The __annotations__ of a function, class, or module, which (as in Python 3.14) are only evaluated when they're accessed.

    Each annotation starts out as its source string (as with from __future__ import annotations) and is evaluated,
    in the scope it was defined in, when the annotations are first accessed; any annotation that can't be evaluated yet
    (e.g. because it refers to a name that hasn't been defined yet) stays a string until they're accessed again.

    These get made for every function with annotations every time its def runs, so this has no __init__ (see
    _coconut_make_lazy_annotations), and _coconut_get_pending sets up what's only needed to evaluate the annotations."""
    __slots__ = ("_coconut_scope", "_coconut_pending", "_coconut_lock", "_coconut_evaluating")
    def _coconut_get_pending(self):
        """Get the set of the names of the annotations that still have to be evaluated."""
        if self._coconut_pending is None:
            with _coconut_lazy_annotations_lock:
                if self._coconut_pending is None:
                    self._coconut_evaluating = False
                    self._coconut_lock = _coconut.threading.RLock()
                    self._coconut_pending = _coconut.set(_coconut_py_dict.keys(self))
        return self._coconut_pending
    def _coconut_evaluate(self):
        pending = self._coconut_pending
        if not pending and (pending is not None or not self._coconut_get_pending()):
            return
        # (the lock makes other threads wait until the annotations are evaluated)
        with self._coconut_lock:
            # (annotations that access these annotations while they're being evaluated just see them as they are)
            if self._coconut_evaluating or not self._coconut_pending:
                return
            self._coconut_evaluating = True
            try:
                globals, classdict, closure, type_params, data_fields = self._coconut_scope
                closure = closure() if _coconut.callable(closure) else closure or {}
                scope = _coconut_annotation_scope(classdict, closure, type_params, data_fields)
                for name in _coconut.tuple(self._coconut_pending):
                    source = _coconut_py_dict.get(self, name)
                    if not _coconut.isinstance(source, (_coconut.str, _coconut_py_str)):
                        self._coconut_pending.discard(name)
                        continue
                    if source.endswith(" "):
                        _coconut_py_dict.__setitem__(self, name, source[:-1])
                        self._coconut_pending.discard(name)
                        continue
                    try:
                        value = scope.evaluate(source, globals)
                    except _coconut.Exception:
                        pass
                    else:
                        _coconut_py_dict.__setitem__(self, name, value)
                        self._coconut_pending.discard(name)
            finally:
                self._coconut_evaluating = False
    def __setitem__(self, name, value):
        pending = self._coconut_get_pending()
        _coconut_py_dict.__setitem__(self, name, value)
        if _coconut.isinstance(value, (_coconut.str, _coconut_py_str)):
            pending.add(name)
        else:
            pending.discard(name)
    def __delitem__(self, name):
        pending = self._coconut_get_pending()
        _coconut_py_dict.__delitem__(self, name)
        pending.discard(name)
    if _coconut.hasattr(_coconut_py_dict, "__ior__"):
        def __ior__(self, other):
            self._coconut_get_pending()
            return _coconut_py_dict.__ior__(self, other)
    def __getitem__(self, name):
        self._coconut_evaluate()
        return _coconut_py_dict.__getitem__(self, name)
    def get(self, name, default=None):
        self._coconut_evaluate()
        return _coconut_py_dict.get(self, name, default)
    def __iter__(self):
        self._coconut_evaluate()
        return _coconut_py_dict.__iter__(self)
    def keys(self):
        self._coconut_evaluate()
        return _coconut_py_dict.keys(self)
    def values(self):
        self._coconut_evaluate()
        return _coconut_py_dict.values(self)
    def items(self):
        self._coconut_evaluate()
        return _coconut_py_dict.items(self)
    def copy(self):
        self._coconut_evaluate()
        return _coconut.dict(_coconut_py_dict.items(self))
    def __eq__(self, other):
        self._coconut_evaluate()
        if _coconut.isinstance(other, _coconut_lazy_annotations):
            other._coconut_evaluate()
        return _coconut_py_dict.__eq__(self, other)
    def __ne__(self, other):
        return not self.__eq__(other)
    __hash__ = None
    def __repr__(self):
        self._coconut_evaluate()
        return _coconut_py_dict.__repr__(self)
    def __reduce__(self):
        return (_coconut.dict, (self.copy(),))
    def update(self, *args, **kwargs):
        for name, value in _coconut.dict(*args, **kwargs).items():
            self[name] = value
    def setdefault(self, name, default=None):
        if name not in self:
            self[name] = default
        return self[name]
    def pop(self, name, *default):
        self._coconut_evaluate()
        self._coconut_pending.discard(name)
        return _coconut_py_dict.pop(self, name, *default)
    def popitem(self):
        self._coconut_evaluate()
        name, value = _coconut_py_dict.popitem(self)
        self._coconut_pending.discard(name)
        return name, value
    def clear(self):
        pending = self._coconut_get_pending()
        _coconut_py_dict.clear(self)
        pending.clear()
_coconut_lazy_annotations_lock = _coconut.threading.RLock()
def _coconut_make_lazy_annotations(annotations, globals, classdict=None, closure=None, type_params=(), data_fields=()):
    """Make a _coconut_lazy_annotations of the given annotations, to be evaluated in the given scope (see _coconut_annotation_scope),
    where closure can also be a function that returns it, so that it only gets made if the annotations are accessed."""
    lazy_annotations = _coconut_lazy_annotations(annotations)
    lazy_annotations._coconut_scope = (globals, classdict, closure, _coconut_type_params_dict(type_params) if type_params else (), data_fields)
    lazy_annotations._coconut_pending = None
    return lazy_annotations
_coconut_shares_annotations, _coconut_shared_annotations = _coconut_sys.version_info[:2] == (3, 12), {}
def _coconut_same_contents(closure, contents):
    """Whether the variables that the given function uses from the functions around it have the given values."""
    try:
        return _coconut.all(cell.cell_contents is value for cell, value in _coconut.zip(closure.__closure__, contents))
    except _coconut.ValueError:
        return False
def _coconut_share_annotations(func, closure):
    """Give the given function the annotations that all functions made by the same def have, if it makes enough of them, returning whether it did.

    This is only for Python 3.12, where setting __annotations__ gives a function a new version from a different counter than
    the one that the versions of all other functions come from. The interpreter uses versions to tell whether it already
    knows how to call something, so once two functions have the same version, calling one of them can crash it, and
    a def that keeps getting run uses up a lot of versions. So the annotations that it makes are only evaluated once
    in a while, and then put in the __annotations__ that each function already has."""
    code, annotations = func.__code__, func.__annotations__
    made = _coconut_shared_annotations.get(_coconut.id(code))
    if made is None:
        if _coconut.len(_coconut_shared_annotations) >= 4096:
            _coconut_shared_annotations.clear()
        _coconut_shared_annotations[_coconut.id(code)] = [code, 1, None]
        return False
    shared = made[2]
    if shared is not None:
        # (they're only the same if they'd be evaluated in the same scope)
        sources, globals, contents, evaluated = shared
        if func.__globals__ is globals and annotations == sources and (not contents or _coconut_same_contents(closure, contents)):
            annotations.update(evaluated)
            return True
        made[2] = None
    made[1] += 1
    # (evaluating them again only after making twice as many functions keeps this fast for those that don't share annotations)
    if made[1] < 8 or made[1] & (made[1] - 1) or func.__type_params__ or _coconut.isinstance(annotations, _coconut_lazy_annotations):
        return False
    lazy_annotations = _coconut_make_lazy_annotations(annotations, func.__globals__, None, closure)
    evaluated = lazy_annotations.copy()
    # (any that can't be evaluated might just use something that isn't defined yet, but probably not after this many)
    if lazy_annotations._coconut_pending and made[1] < 1024:
        return False
    try:
        contents = _coconut.tuple(cell.cell_contents for cell in _coconut.getattr(closure, "__closure__", None) or ())
    except _coconut.ValueError:
        return False
    made[2] = (_coconut_py_dict(annotations), func.__globals__, contents, evaluated)
    annotations.update(evaluated)
    return True
def _coconut_lazy_annotate_def(obj, classdict=None, closure=None, data_fields=()):
    """Make the annotations of the function that obj was defined as (which may have been decorated) lazy (see _coconut_lazy_annotations)."""
    # (this should never break code that worked when annotations were strings, whatever obj is)
    try:
        is_undecorated = _coconut_type(obj) is _coconut_FunctionType and not _coconut.hasattr(obj, "__wrapped__")
        if _coconut_shares_annotations and is_undecorated and classdict is None and _coconut_share_annotations(obj, closure):
            return
        # find the original function, keeping track of everything around it, which may share its annotations
        #  (including wrappers that are functions themselves, like _coconut_tco, whose globals aren't the original function's)
        func, wrappers, is_plain_func = obj, [], is_undecorated
        while not is_undecorated:
            is_plain_func = _coconut_type(func) is _coconut_FunctionType
            if not is_plain_func and _coconut.isinstance(func, _coconut.property):
                for accessor in (func.fget, func.fset, func.fdel):
                    if accessor is not None:
                        _coconut_lazy_annotate_def(accessor, classdict, closure, data_fields)
                return
            # (classmethods and staticmethods have __func__, and functools.wraps sets __wrapped__)
            inner_func = _coconut.getattr(func, "__func__", None) or _coconut.getattr(func, "__wrapped__", None)
            if inner_func is None:
                break
            wrappers.append(func)
            func = inner_func
            if _coconut.len(wrappers) >= 64:
                break
        if not is_plain_func and not _coconut.hasattr(func, "__code__"):
            return
        annotations = _coconut.getattr(func, "__annotations__", None)
        if not annotations or _coconut.isinstance(annotations, _coconut_lazy_annotations):
            return
        lazy_annotations = _coconut_make_lazy_annotations(annotations, func.__globals__, classdict, closure, _coconut.getattr(func, "__type_params__", None), data_fields)
        for wrapper in wrappers:
            # (functools.wraps copies __annotate__ rather than __annotations__ on Python 3.14+, which makes an equal dictionary)
            wrapper_annotations = _coconut.getattr(wrapper, "__annotations__", None)
            if wrapper_annotations is annotations or wrapper_annotations == annotations:
                try:
                    wrapper.__annotations__ = lazy_annotations
                except _coconut.Exception:
                    pass
        func.__annotations__ = lazy_annotations
    except _coconut.Exception:
        pass
def _coconut_lazy_annotated(func, classdict=None, closure=None):
    """Decorator that makes the annotations of a function lazy before any other decorators (which could look at them) get it."""
    _coconut_lazy_annotate_def(func, classdict, closure, classdict.get("__match_args__", ()) if classdict and "_coconut_is_data" in classdict else ())
    if _coconut_copies_annotate:
        annotations = func.__annotations__
        def __annotate__(format):
            import annotationlib
            if format == annotationlib.Format.VALUE_WITH_FAKE_GLOBALS:
                raise _coconut.NotImplementedError
            return annotationlib.annotations_to_string(annotations) if format == annotationlib.Format.STRING else annotations
        func.__annotate__ = __annotate__
    return func
def _coconut_lazy_annotated_method(func):
    """_coconut_lazy_annotated for a function defined directly in a class body, whose namespace it finds."""
    get_frame = _coconut.getattr(_coconut_sys, "_getframe", None)
    return func if get_frame is None else _coconut_lazy_annotated(func, get_frame(1).f_locals)
def _coconut_lazy_annotated_in(classdict, closure):
    """_coconut_lazy_annotated for a function whose annotations need a closure (see _coconut_make_lazy_annotations)."""
    def make_lazy(func):
        return _coconut_lazy_annotated(func, classdict, closure)
    return make_lazy
class _coconut_lazy_annotations_hook:
    """Make the annotations of the class this is defined in lazy once the class is created (see _coconut_lazy_annotate_namespace)."""
    __slots__ = ("globals", "classdict", "closure", "data_fields")
    def __init__(self, globals, classdict, closure=None, data_fields=()):
        self.globals = globals
        self.classdict = classdict
        self.closure = closure
        self.data_fields = data_fields
    # (being a descriptor keeps things like Enum from treating this as a normal class attribute)
    def __get__(self, obj, objtype=None):
        return self
    def __set_name__(self, owner, name):
        _coconut_type.__delattr__(owner, name)
        try:
            annotations = owner.__annotations__
        except _coconut.Exception:
            return
        if annotations and not _coconut.isinstance(annotations, _coconut_lazy_annotations):
            owner.__annotations__ = _coconut_make_lazy_annotations(annotations, self.globals, self.classdict, self.closure, data_fields=self.data_fields)
def _coconut_lazy_annotate_func(annotate, globals):
    """Make the annotations returned by the given module __annotate__ function lazy (see _coconut_lazy_annotate_namespace)."""
    def __annotate__(format):
        annotations = annotate(format)
        if format == 1 and annotations and not _coconut.isinstance(annotations, _coconut_lazy_annotations):
            annotations = _coconut_make_lazy_annotations(annotations, globals)
        return annotations
    __annotate__._coconut_is_lazy = True
    return __annotate__
def _coconut_lazy_annotate_namespace(namespace, globals, closure=None, string_annotations=False, data_fields=()):
    """Make the __annotations__ of the class or module with the given namespace lazy (see _coconut_lazy_annotations),
    along with the annotations of the functions defined directly in it, if it's a class.

    string_annotations is whether the class has variable annotations that Coconut wrapped in strings,
    and data_fields, if it's a data type, are the names of its fields."""
    classdict = None if namespace is globals else namespace
    if classdict is not None and "__classdict__" in classdict:
        del classdict["__classdict__"]
    annotations = namespace.get("__annotations__")
    if _coconut.isinstance(annotations, _coconut_lazy_annotations):
        if closure:
            scope = annotations._coconut_scope
            annotations._coconut_scope = scope[:2] + (_coconut.dict(_coconut.itertools.chain((scope[2] or {}).items(), closure.items())),) + scope[3:]
    elif annotations is not None:
        namespace["__annotations__"] = _coconut_make_lazy_annotations(annotations, globals, classdict, closure, data_fields=data_fields)
    # on Python 3.14+, code compiled for targets below 3.7 has string-wrapped annotations that use __annotate__
    elif _coconut_sys.version_info >= (3, 14):
        if classdict is not None:
            # the class's __annotate__ only exists once the class has been created
            if string_annotations:
                namespace["_coconut_lazy_annotations_hook"] = _coconut_lazy_annotations_hook(globals, namespace, closure, data_fields)
        elif "__annotate__" in namespace and not _coconut.getattr(namespace["__annotate__"], "_coconut_is_lazy", False):
            namespace["__annotate__"] = _coconut_lazy_annotate_func(namespace["__annotate__"], globals)
    qualname = namespace.get("__qualname__")
    if classdict is not None and qualname is not None:
        for value in _coconut.tuple(namespace.values()):
            try:
                defined = value
                if _coconut.isinstance(defined, _coconut.property):
                    defined = defined.fget or defined.fset or defined.fdel
                defined_qualname = _coconut.getattr(defined, "__qualname__", None) or _coconut.getattr(_coconut.getattr(defined, "__func__", None), "__qualname__", None)
            except _coconut.Exception:
                continue
            if _coconut.isinstance(defined_qualname, _coconut.str) and defined_qualname.startswith(qualname + ".") and "." not in defined_qualname[_coconut.len(qualname) + 1:]:
                _coconut_lazy_annotate_def(value, classdict, closure, data_fields)
class _coconut_TypeAliasType:
    """The type alias made by a type statement below Python 3.12 (see _coconut_type_alias), which, like typing.TypeAliasType, only evaluates its value when it's accessed."""
    def __init__(self, name, evaluate, type_params, module):
        self.__name__ = name
        self.__module__ = module
        self.__type_params__ = type_params
        self.__parameters__ = type_params
        self._coconut_evaluate = evaluate
        self._coconut_evaluated = False
    @property
    def __value__(self):
        if not self._coconut_evaluated:
            self._coconut_value = self._coconut_evaluate()
            self._coconut_evaluated = True
        return self._coconut_value
    def __getitem__(self, params):
        if not self.__type_params__:
            raise _coconut.TypeError("Only generic type aliases are subscriptable")
        if not _coconut.isinstance(params, _coconut.tuple):
            params = (params,)
        GenericAlias = _coconut.getattr(_coconut.types, "GenericAlias", None) or _coconut.getattr(_coconut.typing, "_GenericAlias", None)
        if GenericAlias is None:
            return self
        return GenericAlias(self, params)
    def __or__(self, other):
        return _coconut.typing.Union[self, other]
    def __ror__(self, other):
        return _coconut.typing.Union[other, self]
    def __call__(self, *args, **kwargs):
        # (being callable is what lets type aliases go in typing.Union before Python 3.11)
        raise _coconut.TypeError("Type alias '" + self.__name__ + "' is not callable")
    def __repr__(self):
        return self.__name__
    def __reduce__(self):
        return self.__name__
def _coconut_type_alias(name, source, globals, classdict=None, closure=None, type_params=()):
    """Make the type alias that a type statement defines below Python 3.12, whose value, as on Python 3.12+, is only evaluated when it's accessed.

    The value is the source string of the type, evaluated in the scope of the type statement (see _coconut_annotation_scope).
    On Python 3.12+, this makes a typing.TypeAliasType (with its own type parameters, copied from the given ones)."""
    module = globals.get("__name__")
    def evaluate(params=None):
        names = classdict
        if params is not None:
            # (the type statement's own type parameters replace the given ones)
            names = {} if classdict is None else _coconut.dict(classdict)
            for old_param, new_param in _coconut.zip(type_params, params):
                names[old_param.__name__] = new_param
        return _coconut_annotation_scope(names, {} if closure is None else closure).evaluate(source, globals)
    if _coconut_sys.version_info < (3, 12):
        return _coconut_TypeAliasType(name, evaluate, _coconut.tuple(type_params), module)
    # on Python 3.12+, a type statement makes the type alias, with type parameters copied from the given ones that the value then uses
    from typing import ParamSpec, TypeVarTuple
    param_defs = []
    for i, param in _coconut.enumerate(type_params):
        param_ref = "_coconut_type_params[" + _coconut.str(i) + "]"
        if _coconut.isinstance(param, ParamSpec):
            param_def = "**" + param.__name__
        elif _coconut.isinstance(param, TypeVarTuple):
            param_def = "*" + param.__name__
        else:
            param_def = param.__name__
            if param.__constraints__:
                param_def += ": (" + "".join(param_ref + ".__constraints__[" + _coconut.str(j) + "], " for j in _coconut.range(_coconut.len(param.__constraints__))) + ")"
            elif param.__bound__ is not None:
                param_def += ": " + param_ref + ".__bound__"
        has_default = _coconut.getattr(param, "has_default", None)
        if has_default is not None and has_default() and _coconut_sys.version_info >= (3, 13):
            param_def += " = " + param_ref + ".__default__"
        param_defs.append(param_def)
    namespace = {"__name__": module, "_coconut_type_params": _coconut.tuple(type_params), "_coconut_evaluate": evaluate}
    if param_defs:
        _coconut_exec("type " + name + "[" + ", ".join(param_defs) + "] = _coconut_evaluate((" + "".join(param.__name__ + ", " for param in type_params) + "))", namespace)
    else:
        _coconut_exec("type " + name + " = _coconut_evaluate()", namespace)
    return namespace[name]
class _coconut_type_expr_maker:
    """The type of _coconut.Annotated, where _coconut.Annotated[source, type_expr, *args] gives the type alias for a type expression (type <type>), which type checkers see as typing.Annotated[source, type_expr, *args].

    type_expr is either that type alias or a function to call with the args the first time that the value of the type alias is accessed."""
    __slots__ = ("type_stmts",)
    def __init__(self):
        self.type_stmts = _coconut_py_dict()
    def __getitem__(self, source_type_expr_and_args):
        type_expr, args = source_type_expr_and_args[1], source_type_expr_and_args[2:]
        if not _coconut.isinstance(type_expr, _coconut.types.FunctionType):
            return type_expr
        evaluate = _coconut.functools.partial(type_expr, *args) if args else type_expr
        module = type_expr.__module__
        if _coconut_sys.version_info < (3, 12):
            return _coconut_TypeAliasType(source_type_expr_and_args[0], evaluate, (), module)
        if module not in self.type_stmts:
            namespace = _coconut_py_dict(__name__=module)
            _coconut_exec("def type_stmt(evaluate):\n    type type_expression = evaluate()\n    return type_expression", namespace)
            self.type_stmts[module] = namespace["type_stmt"]
        return self.type_stmts[module](evaluate)
_coconut.Annotated = _coconut_type_expr_maker()
def _coconut_is_type_alias(obj):
    """Whether obj is a type alias: a typing.TypeAliasType, typing_extensions', or that of this or any other Coconut header, or any of those with type arguments."""
    if _coconut.isinstance(obj, _coconut_type):
        return False
    origin = _coconut.getattr(obj, "__origin__", None)
    alias = obj if origin is None else origin
    return not _coconut.isinstance(alias, _coconut_type) and (_coconut.hasattr(_coconut_type(alias), "__value__") or "__value__" in _coconut.getattr(alias, "__dict__", ()))
def _coconut_split_classes(classes, with_aliases=None):
    """Get the classes in what isinstance or issubclass is given as [(class, whether Python's own doesn't accept it but Coconut's does)]. If with_aliases, only the unions that Python's own doesn't accept are split up, and get added to with_aliases."""
    if _coconut.isinstance(classes, _coconut.tuple):
        return [item for cls in _coconut.tuple.__iter__(classes) for item in _coconut_split_classes(cls, with_aliases)]
    if _coconut.isinstance(classes, _coconut_type):
        return [(classes, False)]
    if _coconut_is_type_alias(classes):
        return [(classes, True)]
    typing = _coconut_sys.modules.get("typing")
    UnionType = _coconut.getattr(_coconut.types, "UnionType", None)
    if UnionType is not None and _coconut.isinstance(classes, UnionType) or typing is not None and _coconut.getattr(classes, "__origin__", None) is _coconut.getattr(typing, "Union", _coconut_sentinel):
        args = [item for cls in classes.__args__ for item in _coconut_split_classes(cls, with_aliases)]
        if _coconut_sys.version_info < (3, 10):
            args = [(cls, True) for cls, _ in args]
        if with_aliases is None:
            return args
        if _coconut.any(for_coconut for _, for_coconut in args):
            with_aliases.append(classes)
            return args
    return [(classes, False)]
def _coconut_type_alias_value(alias):
    """Get what the given type alias stands for, with any type arguments that it's given in place of its type parameters."""
    origin = _coconut.getattr(alias, "__origin__", None)
    if origin is None:
        value = alias.__value__
        return _coconut_type(None) if value is None else value
    value = _coconut_type_alias_value(origin)
    type_params, type_args = origin.__type_params__, alias.__args__
    if _coconut.len(type_args) < _coconut.len(type_params):
        type_args += _coconut.tuple(_coconut.getattr(param, "__default__", param) for param in type_params[_coconut.len(type_args):])
    given = _coconut_py_dict(_coconut.zip(type_params, type_args))
    def substitute(value):
        typing = _coconut_sys.modules.get("typing")
        if _coconut.isinstance(value, _coconut.getattr(typing, "TypeVar", ())):
            return given.get(value, value)
        if _coconut.isinstance(value, _coconut_type):
            return value
        params = _coconut.getattr(value, "__parameters__", None)
        if not params or _coconut_is_type_alias(value) and _coconut.getattr(value, "__origin__", None) is None:
            return value
        return value[_coconut.tuple(given.get(param, param) for param in params)]
    return substitute(value)
def _coconut_check_classes(check, obj, classes, seen):
    """Whether check, which is Python's own isinstance or issubclass, holds for obj and any of the classes that _coconut_split_classes gave, where seen has the type aliases that it has already been checked for."""
    for cls, for_coconut in classes:
        if not for_coconut or not _coconut_is_type_alias(cls):
            if check(obj, cls):
                return True
        elif cls not in seen:
            seen.append(cls)
            value = _coconut_type_alias_value(cls)
            try:
                if _coconut_check_classes(check, obj, _coconut_split_classes(value, []), seen):
                    return True
            except _coconut.TypeError as err:
                _coconut_explain_unchecked_alias(err, check, obj, cls, value)
                raise
    return False
def _coconut_explain_unchecked_alias(err, check, obj, alias, value):
    """Add what in the value of the given type alias can't be checked for to the message of err, which Python's own isinstance or issubclass, whichever check is, has just raised for it."""
    frames = _coconut_sys.exc_info()[2]
    while frames.tb_next is not None:
        frames = frames.tb_next
    # (an error that came from a method of one of the classes isn't about that, and one that came from a type alias in the value has already been explained)
    if _coconut.len(err.args) != 1 or _coconut.getattr(err, "_coconut_explained", False) or frames.tb_frame.f_code is not _coconut_check_classes.__code__ and frames.tb_frame.f_globals.get("__name__") not in ("typing", "typing_extensions", "_pypy_generic_alias"):
        return
    parts = _coconut_split_classes(value)
    for cls, _ in parts:
        if _coconut.isinstance(cls, _coconut_type) or _coconut_is_type_alias(cls):
            continue
        try:
            check(obj, cls)
        except _coconut.TypeError:
            origin = _coconut.getattr(alias, "__origin__", None)
            if origin is not None:
                alias = origin
            # (type expressions have names that aren't identifiers, or that only Coconut uses)
            is_named = alias.__name__ != "type_expression" and not alias.__name__.startswith("_coconut") and alias.__name__.replace("_", "a").isalnum()
            message = " (" + ("the type alias " + alias.__name__ if is_named else "the type expression") + (" is " if _coconut.len(parts) == 1 else " contains ") + _coconut.repr(cls)
            origin = _coconut.getattr(cls, "__origin__", None)
            if _coconut.isinstance(origin, _coconut_type):
                is_short = origin.__module__ in (_coconut_type.__module__, _coconut.getattr(alias, "__module__", None))
                message += "; use " + ("" if is_short else origin.__module__ + ".") + origin.__name__ + " instead, since type arguments can't be checked"
            err.args = (err.args[0] + message + ")",)
            err._coconut_explained = True
            return
def _coconut_unchecked_classes(check_name, obj, classes):
    """Called when Python's own isinstance or issubclass, whichever check_name is, has just raised a TypeError. Get what's left to check as in _coconut_split_classes if that was because of a type alias, or else None."""
    with_aliases = []
    classes = _coconut_split_classes(classes, with_aliases)
    first = _coconut.next((i for i, (_, for_coconut) in _coconut.enumerate(classes) if for_coconut), None)
    if first is None:
        return None
    # if the error came from a method of one of the classes, that isn't what it was because of, unless it's a type alias with type arguments (on Pythons where those have one) or one of typing's unions
    with_aliases += [cls for cls, for_coconut in classes if for_coconut]
    frames = _coconut_sys.exc_info()[2].tb_next
    while frames is not None:
        checked = frames.tb_frame.f_locals.get("self")
        if not _coconut.any(checked is cls for cls in with_aliases):
            return None
        frames = frames.tb_next
    if check_name == "__subclasscheck__" and not _coconut.isinstance(_coconut.getattr(obj, "__bases__", None), _coconut.tuple):
        return None
    # what came before the type alias has already been checked, unless the error came from it
    return [item for item in classes[:first] if not _coconut.isinstance(item[0], _coconut_type) and not _coconut.isinstance(_coconut.getattr(_coconut_type(item[0]), check_name, None), _coconut.types.FunctionType)] + classes[first:]
def isinstance(obj, class_or_tuple):
    """isinstance(obj, class_or_tuple) is Python's isinstance, except that it also accepts type aliases (from type statements or type expressions) for anything that it accepts."""
    try:
        return _coconut_py_isinstance(obj, class_or_tuple)
    except _coconut.TypeError:
        classes = _coconut_unchecked_classes("__instancecheck__", obj, class_or_tuple)
        if classes is None:
            raise
    return _coconut_check_classes(_coconut_py_isinstance, obj, classes, [])
def issubclass(cls, class_or_tuple):
    """issubclass(cls, class_or_tuple) is Python's issubclass, except that it also accepts type aliases (from type statements or type expressions) for anything that it accepts as class_or_tuple."""
    try:
        return _coconut_py_issubclass(cls, class_or_tuple)
    except _coconut.TypeError:
        classes = _coconut_unchecked_classes("__subclasscheck__", cls, class_or_tuple)
        if classes is None:
            raise
    return _coconut_check_classes(_coconut_py_issubclass, cls, classes, [])
class _coconut_checkable_type:
    """What _coconut_checkable returns for what isn't a class, which Python's own isinstance treats as Coconut's does what it's for."""
    __slots__ = ("classes",)
    def __init__(self, classes):
        self.classes = classes
    def __instancecheck__(self, obj):
        return _coconut_isinstance(obj, self.classes)
def _coconut_checkable(cls):
    """Get what Python's own isinstance has to be given to do what Coconut's does for cls, which class patterns only call this for if its type isn't type, since that's faster than calling Coconut's isinstance."""
    return cls if _coconut.isinstance(cls, _coconut_type) else _coconut_checkable_type(cls)
def _coconut_matched_class(cls):
    """Get what a class pattern for cls is for, which is cls unless that's a type alias."""
    seen = []
    while _coconut_is_type_alias(cls) and cls not in seen:
        seen.append(cls)
        cls = _coconut_type_alias_value(cls)
    return cls
def _coconut_could_be_type(obj):
    """Whether typing.Union accepts the given object in a type annotation where '|' does too, at least on the newest Python."""
    return obj is None or _coconut.isinstance(obj, (_coconut_type, _coconut.getattr(_coconut.types, "ClassType", _coconut_type), _coconut.str, _coconut_py_str)) or _coconut_type(obj).__module__ in ("typing", "typing_extensions", "types") or _coconut.hasattr(obj, "__supertype__")
def _coconut_type_or(result, *rest):
    """Python's '|' operator, except that it also works on the types in type annotations that only have it on later Pythons."""
    for obj in rest:
        try:
            result = result | obj
        except _coconut.TypeError:
            is_str = [_coconut.isinstance(operand, (_coconut.str, _coconut_py_str)) for operand in (result, obj)]
            if _coconut.all(is_str) or not (_coconut_could_be_type(result) and _coconut_could_be_type(obj)) or not _coconut.hasattr(_coconut.typing, "Union"):
                raise
            result = _coconut.typing.Union[result, obj]
    return result
class _coconut_type_or_maker:
    """The type of _coconut.Union, where _coconut.Union[x, y] is _coconut_type_or(x, y), which type checkers see as typing.Union[x, y]."""
    __slots__ = ()
    def __getitem__(self, operands):
        return _coconut_type_or(*operands)
_coconut.type_or = _coconut_type_or
_coconut.Union = _coconut_type_or_maker()
def addpattern(base_func, *add_funcs, **kwargs):
    """Decorator to add new cases to a pattern-matching function (where the new case is checked last).

    Pass allow_any_func=True to allow any object as the base_func rather than just pattern-matching functions.
    If add_funcs are passed, addpattern(base_func, add_func) is equivalent to addpattern(base_func)(add_func).
    """
    allow_any_func = kwargs.pop("allow_any_func", False)
    if not allow_any_func and not _coconut.getattr(base_func, "_coconut_is_match", False):
        _coconut.warnings.warn("Possible misuse of addpattern with non-pattern-matching function " + _coconut.repr(base_func) + " (pass allow_any_func=True to dismiss)", _coconut_CoconutWarning, 2)
    if kwargs:
        raise _coconut.TypeError("addpattern() got unexpected keyword arguments " + _coconut.repr(kwargs))
    if add_funcs:
        return _coconut_base_pattern_func(base_func, *add_funcs)
    return _coconut_partial(_coconut_base_pattern_func, base_func)
_coconut_addpattern = addpattern
class _coconut_complex_partial_signature:
    """The __signature__ of a _coconut_complex_partial: the parameters of its function that are left, in the order that it takes them."""
    __slots__ = ()
    def __get__(self, obj, objtype=None):
        if obj is None:
            return None
        if _coconut_sys.version_info < (3, 3):
            raise _coconut.AttributeError("__signature__")
        import inspect
        Parameter = inspect.Parameter
        try:
            sig = inspect.signature(_coconut.functools.partial(obj.func, **obj.keywords) if obj.keywords else obj.func)
        except (_coconut.TypeError, _coconut.ValueError):
            raise _coconut.AttributeError("__signature__")
        by_position, others, var_args = [], _coconut.OrderedDict(), None
        for param in sig.parameters.values():
            if param.kind is Parameter.VAR_POSITIONAL:
                var_args = param
            elif param.kind in (Parameter.POSITIONAL_ONLY, Parameter.POSITIONAL_OR_KEYWORD):
                by_position.append(param)
            others[param.name] = param
        required = []
        for i in _coconut.range(obj._arglen + _coconut.len(obj._stargs)):
            if i < _coconut.len(by_position):
                param = by_position[i]
                del others[param.name]
            elif var_args is not None:
                param = var_args.replace(name=var_args.name + "_" + _coconut.str(i), kind=Parameter.POSITIONAL_ONLY)
            else:
                raise _coconut.AttributeError("__signature__")
            if i < obj._arglen and i not in obj._argdict:
                required.append(param)
        if obj._pos_kwargs:
            after_named = False
            for param in _coconut.tuple(others.values()):
                if param.name in obj._pos_kwargs:
                    after_named = after_named or param.kind is Parameter.POSITIONAL_OR_KEYWORD
                elif after_named and param.kind is Parameter.POSITIONAL_OR_KEYWORD:
                    others[param.name] = param.replace(kind=Parameter.KEYWORD_ONLY)
                elif after_named and param.kind is Parameter.VAR_POSITIONAL:
                    del others[param.name]
            required += [others.pop(name, None) or Parameter(name, Parameter.POSITIONAL_ONLY) for name in obj._pos_kwargs]
        return sig.replace(parameters=[param.replace(kind=Parameter.POSITIONAL_ONLY, default=Parameter.empty) for param in required] + _coconut.list(others.values()))
class _coconut_complex_partial(_coconut_base_callable):
    __signature__ = _coconut_complex_partial_signature()
    __slots__ = ("func", "_argdict", "_arglen", "_pos_kwargs", "_stargs", "keywords", "__name__", "_right_arg", "_other_args")
    def __init__(_coconut_self, _coconut_func, _coconut_argdict, _coconut_arglen, _coconut_pos_kwargs, *args, **kwargs):
        _coconut_self.func = _coconut_func
        _coconut_self._argdict = _coconut_argdict
        _coconut_self._arglen = _coconut_arglen
        _coconut_self._pos_kwargs = _coconut_pos_kwargs
        _coconut_self._stargs = args
        _coconut_self.keywords = kwargs
        _coconut_self.__name__ = _coconut.getattr(_coconut_func, "__name__", None)
        if _coconut_arglen == 2 and _coconut.len(_coconut_argdict) == 1 and 1 in _coconut_argdict and not _coconut_pos_kwargs and not args and not kwargs:
            _coconut_self._right_arg = _coconut_argdict[1]
        else:
            _coconut_self._right_arg = _coconut_sentinel
            _coconut_self._other_args = None
    def __reduce__(self):
        return (self.__class__, (self.func, self._argdict, self._arglen, self._pos_kwargs) + self._stargs, {"keywords": self.keywords})
    @property
    def args(self):
        return _coconut.tuple(self._argdict.get(i) for i in _coconut.range(self._arglen)) + self._stargs
    @property
    def required_nargs(self):
        return self._arglen - _coconut.len(self._argdict) + _coconut.len(self._pos_kwargs)
    def __call__(_coconut_self, *args, **kwargs):
        right_arg = _coconut_self._right_arg
        if right_arg is not _coconut_sentinel:
            if _coconut.len(args) == 1 and not kwargs and not _coconut_self.keywords:
                return _coconut_self.func(args[0], right_arg)
        elif _coconut.len(args) == 1 and not kwargs:
            other_args = _coconut_self._other_args
            if other_args is None:
                other_args = _coconut_self._other_args = _coconut_self._coconut_get_other_args()
            if other_args:
                return _coconut_self.func(*(other_args[0] + args + other_args[1]), **_coconut_self.keywords)
        callargs, callkwargs = _coconut_self._coconut_call_args(args, kwargs)
        return _coconut_self.func(*callargs, **callkwargs)
    def _coconut_get_other_args(self):
        """Get the arguments before and after the one that this takes, or an empty tuple if it takes some other number of arguments."""
        missing_inds = [i for i in _coconut.range(self._arglen) if i not in self._argdict]
        if _coconut.len(missing_inds) != 1 or self._pos_kwargs:
            return ()
        args = self.args
        return (args[:missing_inds[0]], args[missing_inds[0] + 1:])
    def _coconut_tail_caller(_coconut_self, *args, **kwargs):
        callargs, callkwargs = _coconut_self._coconut_call_args(args, kwargs)
        return _coconut_tail_call_of(_coconut_self.func)(*callargs, **callkwargs)
    def _coconut_call_args(_coconut_self, args, kwargs):
        """Get the (args, kwargs) to call func with when this is called with the given ones."""
        callargs = []
        argind = 0
        for i in _coconut.range(_coconut_self._arglen):
            if i in _coconut_self._argdict:
                callargs.append(_coconut_self._argdict[i])
            elif argind >= _coconut.len(args):
                raise _coconut_self._coconut_missing_args_error(args)
            else:
                callargs.append(args[argind])
                argind += 1
        for k in _coconut_self._pos_kwargs:
            if k in kwargs:
                raise _coconut.TypeError(_coconut.repr(k) + " is an invalid keyword argument for " + _coconut.repr(_coconut_self))
            elif argind >= _coconut.len(args):
                raise _coconut_self._coconut_missing_args_error(args)
            else:
                kwargs[k] = args[argind]
                argind += 1
        callargs += _coconut_self._stargs
        callargs += args[argind:]
        callkwargs = _coconut_self.keywords.copy()
        callkwargs.update(kwargs)
        return callargs, callkwargs
    def _coconut_missing_args_error(self, args):
        """The TypeError for calling this with only the given arguments, which calls the function by its name, if it has one, as Python's own errors do."""
        func_repr, func_name = _coconut.repr(self.func), _coconut.getattr(self.func, "__name__", None)
        if not _coconut.isinstance(func_name, _coconut_py_str):
            func_name = func_repr
        elif func_name.startswith("_coconut_"):
            func_name = func_name[_coconut.len("_coconut_"):]
        return _coconut.TypeError("expected at least " + _coconut.str(self.required_nargs) + " argument(s) to " + func_name + _coconut.repr(self)[_coconut.len(func_repr):] + ", but got " + _coconut.str(_coconut.len(args)))
    def __repr__(self):
        args = []
        for i in _coconut.range(self._arglen):
            if i in self._argdict:
                args.append(_coconut.repr(self._argdict[i]))
            else:
                args.append("?")
        for arg in self._stargs:
            args.append(_coconut.repr(arg))
        for k in self._pos_kwargs:
            args.append(k + "=?")
        for k, v in self.keywords.items():
            args.append(k + "=" + _coconut.repr(v))
        return "%r$(%s)" % (self.func, ", ".join(args))
def consume(iterable, keep_last=0):
    """consume(iterable, keep_last) fully exhausts iterable and returns the last keep_last elements."""
    return _coconut.collections.deque(iterable, maxlen=keep_last)
class starmap(_coconut_baseclass, _coconut.itertools.starmap):
    __slots__ = ("func", "iter")
    _coconut_sources = _coconut_iter_source
    __doc__ = getattr(_coconut.itertools.starmap, "__doc__", "starmap(func, iterable) = (func(*args) for args in iterable)") + "\n\nIf map_using is passed, instead returns map_using(args => function(*args), iterable)\n(e.g. map_using=process_map), using a function that can be pickled if function can be."
    def __new__(cls, function, iterable, **kwargs):
        map_using = kwargs.pop("map_using", None)
        if kwargs:
            raise _coconut.TypeError(cls.__name__ + "() got unexpected keyword arguments " + _coconut.repr(kwargs))
        if map_using is not None:
            return map_using(_coconut_partial(_coconut_back_star_pipe, function), iterable)
        self = _coconut.itertools.starmap.__new__(cls, function, iterable)
        self.func = function
        self.iter = iterable
        return self
    def __getitem__(self, index):
        if _coconut.isinstance(index, _coconut.slice):
            return self.__class__(self.func, _coconut_iter_getitem(self.iter, index))
        return self.func(*_coconut_iter_getitem(self.iter, index))
    def __reversed__(self):
        return self.__class__(self.func, _coconut_reversed_arg(self.iter))
    def __len__(self):
        if not _coconut_is_sized(self.iter):
            raise _coconut_no_len_error(self)
        return _coconut.len(self.iter)
    def __repr__(self):
        return "starmap(%r, %s)" % (self.func, _coconut.repr(self.iter))
    def __reduce__(self):
        return (self.__class__, (self.func, self.iter))
    def __copy__(self):
        return self.__class__(self.func, _coconut_reiterable_attr(self, "iter"))
    def __iter__(self):
        return _coconut.iter(_coconut.itertools.starmap(self.func, self.iter))
    def __fmap__(self, func):
        return self.__class__(_coconut_forward_compose(self.func, func), self.iter)
    __contains__ = _coconut_iter_contains
    count = _coconut_iter_count
    index = _coconut_iter_index
def _coconut_parallel_starmap(map_cls, function, iterable, **kwargs):
    if "map_using" in kwargs:
        raise _coconut.TypeError("redundant map_using argument to starmap.using_processes/starmap.using_threads")
    return starmap(function, iterable, map_using=_coconut_partial(map_cls, **kwargs))
starmap.using_processes = staticmethod(_coconut_partial(_coconut_parallel_starmap, process_map))
starmap.using_threads = staticmethod(_coconut_partial(_coconut_parallel_starmap, thread_map))
def _coconut_multiset_operand(other, _coconut=_coconut):
    """Make a Counter with each item once out of any set that isn't a Counter, keep Counters and mappings, and give NotImplemented for anything else."""
    if _coconut.isinstance(other, _coconut.collections.Counter):
        return other
    if _coconut.isinstance(other, _coconut.abc.Set):
        return _coconut.collections.Counter(other)
    return other if _coconut.isinstance(other, _coconut.abc.Mapping) else _coconut.NotImplemented
class multiset(_coconut.collections.Counter, _coconut_shared_builtin):
    __slots__ = ()
    _coconut_shared_as = "multiset:2"
    __doc__ = """multiset is a version of set that counts the number of times each element is added.

    Subclass of collections.Counter that additionally implements the full Set and MutableSet
    interfaces (and is registered as a collections.abc.MutableSet). Set operations with other
    sets treat them as having each of their items once."""
    def add(self, item):
        """Add an element to a multiset."""
        self[item] += 1
    def remove(self, item, **kwargs):
        """Remove an element from a multiset; it must be a member."""
        allow_missing = kwargs.pop("allow_missing", False)
        if kwargs:
            raise _coconut.TypeError("multiset.remove() got unexpected keyword arguments " + _coconut.repr(kwargs))
        item_count = self[item]
        if item_count > 0:
            self[item] = item_count - 1
            if item_count - 1 <= 0:
                del self[item]
        elif not allow_missing:
            raise _coconut.KeyError(item)
    def discard(self, item):
        """Remove an element from a multiset if it is a member."""
        return self.remove(item, allow_missing=True)
    def pop(self, *args):
        """With no arguments, remove and return one occurrence of some element of a multiset (raising a KeyError if it's empty).
        With arguments, the same as Counter.pop(item[, default])."""
        if args:
            return _coconut.super(multiset, self).pop(*args)
        not_there = []
        try:
            while self:
                item, item_count = self.popitem()
                if item_count > 0:
                    if item_count > 1:
                        self[item] = item_count - 1
                    return item
                not_there.append((item, item_count))
        finally:
            for item, item_count in _coconut.reversed(not_there):
                self[item] = item_count
        raise _coconut.KeyError("pop from an empty multiset")
    def isdisjoint(self, other):
        """Return True if a multiset has no elements in common with another iterable."""
        if _coconut.isinstance(other, _coconut.collections.Counter):
            return not self & other
        for item in other:
            if self[item] > 0:
                return False
        return True
    def __xor__(self, other):
        other = _coconut_multiset_operand(other)
        return other if other is _coconut.NotImplemented else self - other | other - self
    def __ixor__(self, other):
        other = _coconut_multiset_operand(other)
        if other is _coconut.NotImplemented:
            return other
        right = other - self
        self -= other
        self |= right
        return self
    def count(self, item):
        """Return the number of times an element occurs in a multiset.
        Equivalent to multiset[item], but additionally verifies the count is non-negative."""
        result = self[item]
        if result < 0:
            raise _coconut.ValueError("multiset has negative count for " + _coconut.repr(item))
        return result
    def __fmap__(self, func):
        return self.__class__(_coconut.dict((func(obj), num) for obj, num in self.items()))
    def __rand__(self, other):
        return _coconut.NotImplemented if _coconut.isinstance(other, _coconut.collections.Counter) or not _coconut.isinstance(other, _coconut.abc.Set) else self.__class__(other) & self
    def __rsub__(self, other):
        return _coconut.NotImplemented if _coconut.isinstance(other, _coconut.collections.Counter) or not _coconut.isinstance(other, _coconut.abc.Set) else self.__class__(other) - self
    def __rxor__(self, other):
        return _coconut.NotImplemented if _coconut.isinstance(other, _coconut.collections.Counter) or not _coconut.isinstance(other, _coconut.abc.Set) else self.__class__(other) ^ self
    def __ror__(self, other):
        if _coconut.isinstance(other, _coconut.collections.Counter):
            return _coconut.NotImplemented
        if _coconut.isinstance(other, _coconut.abc.Set):
            return self.__class__(other) | self
        dict_ror = _coconut.getattr(_coconut.super(multiset, self), "__ror__", None)
        return _coconut.NotImplemented if dict_ror is None else dict_ror(other)
    def __add__(self, other):
        out = self.copy()
        out += other
        return out
    def __and__(self, other):
        if not _coconut.isinstance(other, _coconut.collections.Counter):
            other = _coconut_multiset_operand(other)
            if other is _coconut.NotImplemented:
                return other
        out = self.copy()
        out &= other
        return out
    def __or__(self, other):
        if not _coconut.isinstance(other, _coconut.collections.Counter):
            other = _coconut_multiset_operand(other)
            if other is _coconut.NotImplemented:
                return other
        out = self.copy()
        out |= other
        return out
    def __sub__(self, other):
        if not _coconut.isinstance(other, _coconut.collections.Counter):
            other = _coconut_multiset_operand(other)
            if other is _coconut.NotImplemented:
                return other
        out = self.copy()
        out -= other
        return out
    def __iand__(self, other):
        if not _coconut.isinstance(other, _coconut.collections.Counter):
            other = _coconut_multiset_operand(other)
            if other is _coconut.NotImplemented:
                return other
        return _coconut.super(multiset, self).__iand__(other)
    def __ior__(self, other):
        if not _coconut.isinstance(other, _coconut.collections.Counter):
            other = _coconut_multiset_operand(other)
            if other is _coconut.NotImplemented:
                return other
        return _coconut.super(multiset, self).__ior__(other)
    def __isub__(self, other):
        if not _coconut.isinstance(other, _coconut.collections.Counter):
            other = _coconut_multiset_operand(other)
            if other is _coconut.NotImplemented:
                return other
        return _coconut.super(multiset, self).__isub__(other)
    def __pos__(self):
        return self.__class__(_coconut.super(multiset, self).__pos__())
    def __neg__(self):
        return self.__class__(_coconut.super(multiset, self).__neg__())
    if _coconut_sys.version_info < (3, 10):
        def total(self):
            """Compute the sum of the counts in a multiset.
            Note that total_size is different from len(multiset), which only counts the unique elements."""
            return _coconut.sum(self.values())
        def __eq__(self, other):
            if not _coconut.isinstance(other, _coconut.dict):
                return False
            if not _coconut.isinstance(other, _coconut.collections.Counter):
                return _coconut.NotImplemented
            for k, v in self.items():
                if other[k] != v:
                    return False
            for k, v in other.items():
                if self[k] != v:
                    return False
            return True
        __ne__ = _coconut.object.__ne__
        def __le__(self, other):
            other = _coconut_multiset_operand(other)
            if not _coconut.isinstance(other, _coconut.collections.Counter):
                return _coconut.NotImplemented
            for k, v in self.items():
                if not (v <= other[k]):
                    return False
            for k, v in other.items():
                if not (self[k] <= v):
                    return False
            return True
        def __lt__(self, other):
            other = _coconut_multiset_operand(other)
            if not _coconut.isinstance(other, _coconut.collections.Counter):
                return _coconut.NotImplemented
            found_diff = False
            for k, v in self.items():
                if not (v <= other[k]):
                    return False
                found_diff = found_diff or v != other[k]
            for k, v in other.items():
                if not (self[k] <= v):
                    return False
                found_diff = found_diff or self[k] != v
            return found_diff
        def __ge__(self, other):
            if not _coconut.isinstance(other, (_coconut.collections.Counter, _coconut.abc.Set)):
                return _coconut.NotImplemented
            return (other if _coconut.isinstance(other, multiset) else multiset(other)).__le__(self)
        def __gt__(self, other):
            if not _coconut.isinstance(other, (_coconut.collections.Counter, _coconut.abc.Set)):
                return _coconut.NotImplemented
            return (other if _coconut.isinstance(other, multiset) else multiset(other)).__lt__(self)
    else:
        def __le__(self, other):
            return _coconut.super(multiset, self).__le__(other if _coconut.isinstance(other, _coconut.collections.Counter) else _coconut_multiset_operand(other))
        def __lt__(self, other):
            return _coconut.super(multiset, self).__lt__(other if _coconut.isinstance(other, _coconut.collections.Counter) else _coconut_multiset_operand(other))
        def __ge__(self, other):
            return _coconut.super(multiset, self).__ge__(other if _coconut.isinstance(other, _coconut.collections.Counter) else _coconut_multiset_operand(other))
        def __gt__(self, other):
            return _coconut.super(multiset, self).__gt__(other if _coconut.isinstance(other, _coconut.collections.Counter) else _coconut_multiset_operand(other))
_coconut.abc.MutableSet.register(multiset)
if _coconut_sys.version_info < (3, 15):
    class frozendict(_coconut_shared_builtin):
        """frozendict(mapping=(), /, **kwargs) is an immutable, hashable mapping (backported from Python 3.15).
        Like dict, it keeps insertion order, but equality and hashing don't depend on it."""
        __slots__ = ("_coconut_dict", "_coconut_hash")
        _coconut_shared_as = "frozendict:1"
        def __new__(cls, *args, **kwargs):
            if _coconut.len(args) > 1:
                raise _coconut.TypeError("frozendict expected at most 1 argument, got %s" % (_coconut.len(args),))
            if cls is frozendict and args and not kwargs and args[0].__class__ is frozendict:
                return args[0]
            self = _coconut.object.__new__(cls)
            self._coconut_dict = _coconut.dict(*args, **kwargs)
            self._coconut_hash = None
            return self
        @_coconut.classmethod
        def _coconut_from_dict(cls, new_dict):
            self = _coconut.object.__new__(cls)
            self._coconut_dict = new_dict
            self._coconut_hash = None
            return self
        def __getitem__(self, key):
            return self._coconut_dict[key]
        def get(self, key, default=None):
            return self._coconut_dict.get(key, default)
        def __contains__(self, key):
            return key in self._coconut_dict
        def __iter__(self):
            return _coconut.iter(self._coconut_dict)
        def __reversed__(self):
            return _coconut.reversed(self._coconut_dict if _coconut_sys.version_info >= (3, 8) else _coconut.tuple(self._coconut_dict))
        def __len__(self):
            return _coconut.len(self._coconut_dict)
        def keys(self):
            return self._coconut_dict.keys()
        def values(self):
            return self._coconut_dict.values()
        def items(self):
            return self._coconut_dict.items()
        def copy(self):
            if self.__class__ is frozendict:
                return self
            return frozendict._coconut_from_dict(_coconut.dict(self._coconut_dict))
        @_coconut.classmethod
        def fromkeys(cls, iterable, value=None):
            return cls(_coconut.dict.fromkeys(iterable, value))
        def __eq__(self, other):
            if _coconut.isinstance(other, frozendict):
                return self._coconut_dict == other._coconut_dict
            if _coconut.isinstance(other, _coconut.dict):
                return self._coconut_dict == other
            return _coconut.NotImplemented
        def __ne__(self, other):
            result = self.__eq__(other)
            return result if result is _coconut.NotImplemented else not result
        def __hash__(self):
            # (if two threads compute the hash at once, they just both store the same value)
            result = self._coconut_hash
            if result is None:
                result = self._coconut_hash = _coconut.hash(_coconut.frozenset(self._coconut_dict.items()))
            return result
        def __or__(self, other):
            if not _coconut.isinstance(other, _coconut.abc.Mapping):
                return _coconut.NotImplemented
            new_dict = _coconut.dict(self._coconut_dict)
            new_dict.update(other)
            return frozendict._coconut_from_dict(new_dict)
        def __ror__(self, other):
            if not _coconut.isinstance(other, _coconut.dict):
                return _coconut.NotImplemented
            new_dict = other.copy()
            new_dict.update(self._coconut_dict)
            return new_dict
        def __repr__(self):
            return self.__class__.__name__ + ("(" + _coconut.repr(self._coconut_dict) + ")" if self._coconut_dict else "()")
        def __reduce__(self):
            return (self.__class__, (_coconut.dict(self._coconut_dict),), _coconut.getattr(self, "__dict__", None))
        def __copy__(self):
            if self.__class__ is frozendict:
                return self
            new_self = self.__class__(self._coconut_dict)
            state = _coconut.getattr(self, "__dict__", None)
            if state:
                new_self.__dict__.update(state)
            return new_self
        @_coconut.classmethod
        def __class_getitem__(cls, item):
            GenericAlias = _coconut.getattr(_coconut.types, "GenericAlias", None)
            return cls if GenericAlias is None else GenericAlias(cls, item)
    _coconut.abc.Mapping.register(frozendict)
else:
    frozendict = frozendict
_coconut.fmappables = _coconut.fmappables + (frozendict,)
if _coconut_sys.version_info < (3, 15):
    class sentinel(_coconut_shared_builtin):
        """sentinel(name, /, *, repr=None) is a unique object that shows up as name (backported from Python 3.15).
        Copying it gives the same object, as does pickling it if it's assigned to name in the module that made it."""
        _coconut_shared_as = "sentinel:1"
        def __new__(*args, **kwargs):
            if _coconut.len(args) != 2:
                raise _coconut.TypeError("sentinel() takes exactly 1 positional argument (%s given)" % (_coconut.len(args) - 1,))
            name, name_repr = args[1], kwargs.pop("repr", None)
            if kwargs:
                raise _coconut.TypeError("sentinel() got unexpected keyword arguments " + _coconut.repr(kwargs))
            for arg, expected in ((name, "1 must be str"), (name if name_repr is None else name_repr, "'repr' must be str or None")):
                if not _coconut.isinstance(arg, (_coconut.str, _coconut_py_str)):
                    raise _coconut.TypeError("sentinel() argument %s, not %s" % (expected, arg.__class__.__name__))
            self = _coconut.object.__new__(args[0])
            self.__dict__.update((("__name__", name), ("__module__", _coconut_sys._getframe(1).f_globals.get("__name__")), ("_coconut_repr", name if name_repr is None else name_repr)))
            return self
        def __init_subclass__(cls, **kwargs):
            raise _coconut.TypeError("type 'sentinel' is not an acceptable base type")
        def __setattr__(self, attr, value):
            if attr != "__module__":
                raise _coconut.AttributeError("can't set attribute '" + attr + "' of a sentinel")
            self.__dict__["__module__"] = value
        def __repr__(self):
            return _coconut_py_str(self._coconut_repr)
        def __reduce__(self):
            return _coconut_py_str(self.__name__)
        def __copy__(self):
            return self
        def __deepcopy__(self, memo):
            return self
        def __or__(self, other):
            return _coconut.typing.Union[self, other] if _coconut.hasattr(_coconut.typing, "Union") else _coconut.NotImplemented
        def __ror__(self, other):
            return _coconut.typing.Union[other, self] if _coconut.hasattr(_coconut.typing, "Union") else _coconut.NotImplemented
        if _coconut_sys.version_info < (3, 11):
            def __call__(self, *args, **kwargs):
                raise _coconut.TypeError("'sentinel' object is not callable")
else:
    sentinel = sentinel
def _coconut_base_makedata(data_type, args, from_fmap=False, fallback_to_init=False):
    if _coconut.hasattr(data_type, "_make") and _coconut.issubclass(data_type, _coconut.tuple):
        return data_type._make(args)
    if _coconut.issubclass(data_type, (_coconut.range, _coconut.abc.Iterator)):
        return args
    is_str = _coconut.issubclass(data_type, _coconut.str)
    if from_fmap and _coconut.issubclass(data_type, _coconut.str_like_types):
        args = _coconut.tuple(args)
        try:
            joined = "".join(args) if is_str else (_coconut.bytearray if _coconut.issubclass(data_type, _coconut.bytearray) else _coconut.bytes)(args)
        except _coconut.TypeError as err:
            err_msg = _coconut.str(err)
        else:
            return joined if _coconut_type(joined) is data_type else data_type(joined)
        raise _coconut.TypeError("fmap over " + ("a str" if is_str else data_type.__name__) + " puts what the function returns back together into " + ("a str" if is_str else data_type.__name__) + ", so the function has to return " + ("strs" if is_str else "ints") + " (" + err_msg + "); for other results, use map instead of fmap")
    if is_str:
        joined = "".join(args)
        return joined if _coconut_type(joined) is data_type else data_type(joined)
    if fallback_to_init or _coconut.issubclass(data_type, _coconut.fmappables):
        return data_type(args)
    if from_fmap:
        raise _coconut.TypeError("no known __fmap__ implementation for " + _coconut.repr(data_type) + " (pass fallback_to_init=True to fall back on __init__ and __iter__)")
    raise _coconut.TypeError("no known makedata implementation for " + _coconut.repr(data_type) + " (pass fallback_to_init=True to fall back on __init__)")
def makedata(data_type, *args, **kwargs):
    """Construct an object of the given data_type containing the given arguments."""
    fallback_to_init = kwargs.pop("fallback_to_init", False)
    if kwargs:
        raise _coconut.TypeError("makedata() got unexpected keyword arguments " + _coconut.repr(kwargs))
    return _coconut_base_makedata(data_type, args, fallback_to_init=fallback_to_init)
_coconut_makedata = makedata
def _coconut_data_reduce(self):
    """Pickle and copy an object of a Coconut data type by its fields, as makedata does, rather than by passing its fields to its __new__ again, which may not take them (e.g. if it pattern-matches on its arguments) or may change them."""
    cls = self.__class__
    getnewargs = getstate = None
    for base in cls.__mro__:
        base_dict = _coconut.vars(base)
        if getnewargs is None and "__getnewargs__" in base_dict:
            getnewargs = self.__getnewargs__
        if getstate is None and "__getstate__" in base_dict:
            getstate = self.__getstate__
        if "__reduce__" in base_dict:
            break
    if getstate is not None:
        state = getstate()
    else:
        state = _coconut.getattr(self, "__dict__", None)
        if not _coconut.isinstance(state, _coconut.dict) or _coconut.isinstance(state, _coconut.collections.OrderedDict):
            state = None
    if getnewargs is not None:
        reduced = (_coconut.copyreg.__newobj__, (cls,) + _coconut.tuple(getnewargs()))
    else:
        reduced = (_coconut_base_makedata, (cls, _coconut.tuple(_coconut.tuple.__iter__(self))))
    return reduced + (state,) if state else reduced
def _coconut_user_defines(cls, name):
    """Whether the data type cls gets the method name from somewhere other than tuple and object, rather than from them or from derive_data_methods (or not having one, which is what None means for __iter_getitem__)."""
    for base in cls.__mro__:
        base_dict = _coconut.vars(base)
        if name in base_dict:
            return base is not _coconut.tuple and base is not _coconut.object and not _coconut.getattr(base_dict[name], "_coconut_is_derived", False) and not (name == "__iter_getitem__" and base_dict[name] is None)
    return False
def derive_data_methods(cls):
    """Class decorator for data types that derives the comparison and sequence methods that a data type doesn't define from the ones that it does, so that they're consistent with each other, rather than coming from the tuple of its fields.

    From one or more of __lt__, __le__, __gt__, and __ge__, it derives the others, as functools.total_ordering does (which can't for data types, since tuple defines them all). From __getitem__ and __len__, it derives __iter__, and from __iter__, it derives __contains__, count, and index; reversed() and iterator slicing already go through __getitem__ and __len__. It raises a TypeError for a data type that defines other sequence methods without both __getitem__ and __len__, since those would still come from the tuple of its fields."""
    if not (_coconut.isinstance(cls, _coconut_type) and _coconut.issubclass(cls, _coconut.tuple) and _coconut.getattr(cls, "_coconut_is_data", False)):
        if _coconut.isinstance(cls, _coconut_type) and "_coconut_union_variants" in cls.__dict__:
            raise _coconut.TypeError("derive_data_methods can't be applied to union '" + cls.__name__ + "' as a whole; put @derive_data_methods before each of its data variants instead")
        raise _coconut.TypeError("derive_data_methods only works on data types, not " + _coconut.repr(cls) + " (for other classes, use functools.total_ordering to derive comparison methods, or inherit from collections.abc.Sequence to derive sequence methods)")
    def derive(name, method):
        method.__name__ = _coconut_py_str(name)
        method.__qualname__ = _coconut.getattr(cls, "__qualname__", cls.__name__) + "." + name
        method._coconut_is_derived = True
        _coconut.setattr(cls, name, method)
    cmp_defined = [name for name in ("__lt__", "__le__", "__gt__", "__ge__") if _coconut_user_defines(cls, name)]
    if cmp_defined:
        root = _coconut.max(cmp_defined)
        def not_root_and_ne(self, other):
            result = _coconut.getattr(_coconut_type(self), root)(self, other)
            if result is _coconut.NotImplemented:
                return result
            return not result and self != other
        def root_and_ne(self, other):
            result = _coconut.getattr(_coconut_type(self), root)(self, other)
            if result is _coconut.NotImplemented:
                return result
            return result and self != other
        def root_or_eq(self, other):
            result = _coconut.getattr(_coconut_type(self), root)(self, other)
            if result is _coconut.NotImplemented:
                return result
            return result or self == other
        def not_root_or_eq(self, other):
            result = _coconut.getattr(_coconut_type(self), root)(self, other)
            if result is _coconut.NotImplemented:
                return result
            return not result or self == other
        def not_root(self, other):
            result = _coconut.getattr(_coconut_type(self), root)(self, other)
            if result is _coconut.NotImplemented:
                return result
            return not result
        for name, method in (
            (("__gt__", not_root_and_ne), ("__le__", root_or_eq), ("__ge__", not_root)) if root == "__lt__"
            else (("__ge__", not_root_or_eq), ("__lt__", root_and_ne), ("__gt__", not_root)) if root == "__le__"
            else (("__lt__", not_root_and_ne), ("__ge__", root_or_eq), ("__le__", not_root)) if root == "__gt__"
            else (("__le__", not_root_or_eq), ("__gt__", root_and_ne), ("__lt__", not_root))
        ):
            if name not in cmp_defined:
                derive(name, method)
    seq_defined = [name for name in ("__iter__", "__getitem__", "__len__", "__reversed__", "__iter_getitem__") if _coconut_user_defines(cls, name)]
    if seq_defined:
        seq_missing = [name for name in ("__getitem__", "__len__") if name not in seq_defined]
        if seq_missing:
            raise _coconut.TypeError("derive_data_methods can't derive " + " or ".join(seq_missing) + " for data type '" + cls.__name__ + "', which defines " + ", ".join(seq_defined) + ", so " + ("they" if _coconut.len(seq_missing) > 1 else "it") + " would still come from the tuple of its fields; define " + " and ".join(seq_missing) + " too (derive_data_methods derives its other sequence methods from __getitem__ and __len__)")
        if "__iter__" not in seq_defined:
            def __iter__(self):
                return _coconut.iter(_coconut.map(self.__getitem__, _coconut.range(_coconut.len(self))))
            derive("__iter__", __iter__)
        if not _coconut_user_defines(cls, "__contains__"):
            def __contains__(self, value):
                return value in _coconut.iter(self)
            derive("__contains__", __contains__)
        if not _coconut_user_defines(cls, "count"):
            def count(self, value):
                return _coconut.operator.countOf(self, value)
            derive("count", count)
        if not _coconut_user_defines(cls, "index"):
            def index(self, value, *start_stop):
                try:
                    return _coconut.list(self).index(value, *start_stop) if start_stop else _coconut.operator.indexOf(self, value)
                except _coconut.ValueError:
                    pass
                raise _coconut.ValueError(_coconut.repr(value) + " is not in " + self.__class__.__name__)
            derive("index", index)
    return cls
class _coconut_amap(_coconut_baseclass):
    __slots__ = ("func", "aiter")
    def __init__(self, func, aiter):
        self.func = func
        self.aiter = aiter
    def __reduce__(self):
        return (self.__class__, (self.func, self.aiter))
    def __repr__(self):
        return "fmap(" + _coconut.repr(self.func) + ", " + _coconut.repr(self.aiter) + ")"
    def __aiter__(self):
        return self
    async def __anext__(self):
        return self.func(await self.aiter.__anext__())
    async def aclose(self):
        if _coconut.hasattr(self.aiter, "aclose"):
            await self.aiter.aclose()
def fmap(func, obj, **kwargs):
    """fmap(func, obj) creates a copy of obj with func applied to its contents.

    Supports:
    * Coconut data types
    * `str`, `dict`, `list`, `tuple`, `set`, `frozenset`, `bytes`, `bytearray`
    * `dict` (maps over .items())
    * `range`, iterators, and what a `dict`'s .keys(), .values(), and .items() return (gives a lazy `map`)
    * `array.array`, `types.MappingProxyType`, and the containers in `collections`
    * asynchronous iterables
    * numpy arrays (uses np.vectorize)
    * pandas objects (uses .apply)

    Override by defining obj.__fmap__(func).
    """
    starmap_over_mappings = fallback_to_init = False
    if kwargs:
        starmap_over_mappings = kwargs.pop("starmap_over_mappings", False)
        fallback_to_init = kwargs.pop("fallback_to_init", False)
    if kwargs:
        raise _coconut.TypeError("fmap() got unexpected keyword arguments " + _coconut.repr(kwargs))
    obj_fmap = _coconut.getattr(obj, "__fmap__", None)
    if obj_fmap is not None:
        try:
            result = obj_fmap(func)
        except _coconut.NotImplementedError:
            pass
        else:
            if result is not _coconut.NotImplemented:
                return result
    obj_type = _coconut_type(obj)
    if obj_type is _coconut.list or obj_type is _coconut.tuple or obj_type is _coconut.set or obj_type is _coconut.frozenset:
        return obj_type(_coconut_map_iter(func, obj))
    if obj_type is _coconut.dict:
        return obj_type(_coconut.itertools.starmap(func, obj.items()) if starmap_over_mappings else _coconut_map_iter(func, obj.items()))
    if obj_type is _coconut.types.GeneratorType or obj_type is _coconut.range:
        return map(func, obj)
    if obj_type is _coconut.str:
        return _coconut_base_makedata(obj_type, _coconut_map_iter(func, obj), from_fmap=True)
    obj_module = _coconut_get_base_module(obj)
    if obj_module in _coconut.xarray_modules:
        import xarray
        if not _coconut.isinstance(obj, xarray.DataArray):
            return fmap(func, _coconut_xarray_to_pandas(obj)).to_xarray()
        import pandas
        result = pandas.Series(obj.to_numpy().ravel()).apply(func)
        if result.ndim > 1:
            return fmap(func, obj.to_series()).to_xarray()
        return xarray.DataArray(result.to_numpy().reshape(obj.shape), coords=obj.coords, dims=obj.dims, name=obj.name, attrs=obj.attrs)
    if obj_module in _coconut.pandas_modules:
        if not _coconut.hasattr(obj, "apply"):
            return obj.map(func)
        if obj.ndim <= 1:
            return obj.apply(func)
        return obj.apply(func, axis=obj.ndim-1)
    if obj_module in _coconut.jax_numpy_modules:
        import jax.numpy as jnp
        return jnp.vectorize(func)(obj)
    if obj_module in _coconut.numpy_modules:
        if 0 in _coconut.numpy.shape(obj):
            return _coconut.numpy.array(obj)
        return _coconut.numpy.vectorize(func)(obj)
    xp = _coconut_array_namespace(obj)
    if xp is not None:
        if 0 in obj.shape:
            return obj
        return xp.reshape(xp.stack([xp.asarray(func(obj[multi_ind])) for multi_ind in _coconut_array_indices(obj)]), obj.shape)
    obj_aiter = _coconut.getattr(obj, "__aiter__", None)
    if obj_aiter is not None and _coconut_amap is not None:
        try:
            aiter = obj_aiter()
        except _coconut.NotImplementedError:
            pass
        else:
            if aiter is not _coconut.NotImplemented:
                return _coconut_amap(func, aiter)
    if _coconut.isinstance(obj, _coconut.abc.Mapping):
        mapped_obj = (starmap if starmap_over_mappings else map)(func, obj.items())
        if _coconut.isinstance(obj, _coconut.collections.defaultdict):
            return obj.__class__(obj.default_factory, mapped_obj)
        if _coconut.isinstance(obj, _coconut.mappings_from_dicts):
            return obj.__class__(_coconut_py_dict(mapped_obj))
    else:
        if _coconut.isinstance(obj, _coconut.tuple):
            fields = _coconut.tuple.__iter__(obj)
            if _coconut.getattr(_coconut.getattr(obj.__class__, "_make", None), "__func__", None) is _coconut.data_fields_make:
                return obj.__class__._make(_coconut_map_iter(func, fields))
            mapped_obj = _coconut_map(func, fields)
        else:
            try:
                mapped_obj = _coconut_map(func, obj)
            except _coconut.TypeError:
                if _coconut.hasattr(obj, "__iter__") or _coconut.hasattr(obj, "__getitem__"):
                    raise
                mapped_obj = None
            if mapped_obj is None:
                raise _coconut.TypeError("fmap doesn't support '" + obj_type.__name__ + "' objects, which aren't iterable and don't have an __fmap__ method" + (" (fmap takes the function first)" if _coconut.callable(obj) else ""))
        if _coconut.isinstance(obj, _coconut.collections.deque):
            return obj.__class__(mapped_obj, obj.maxlen)
        if not _coconut.isinstance(obj, _coconut.fmappables):
            if _coconut.isinstance(obj, _coconut.abc.MappingView):
                return mapped_obj
            if _coconut.hasattr(obj, "typecode") and _coconut.isinstance(obj, _coconut.array.array):
                return obj.__class__(obj.typecode, mapped_obj)
    return _coconut_base_makedata(obj.__class__, mapped_obj, from_fmap=True, fallback_to_init=fallback_to_init)
def memoize(*args, **kwargs):
    """Decorator that memoizes a function, preventing it from being recomputed
    if it is called multiple times with the same arguments."""
    if not kwargs and _coconut.len(args) == 1 and _coconut.callable(args[0]):
        return _coconut_memoize_helper()(args[0])
    if _coconut.len(kwargs) == 1 and "user_function" in kwargs and _coconut.callable(kwargs["user_function"]):
        return _coconut_memoize_helper()(kwargs["user_function"])
    return _coconut_memoize_helper(*args, **kwargs)
memoize.RECURSIVE = _coconut_memoize_recursive = _coconut_Sentinel()
def _coconut_memoize_helper(maxsize=None, typed=False):
    if maxsize is _coconut_memoize_recursive:
        def memoizer(func):
            """memoize(...)"""
            # (each thread gets its own cache, which only lasts until that thread's outermost call returns)
            local = _coconut.threading.local()
            @_coconut_wraps(func)
            def memoized_func(*args, **kwargs):
                if typed:
                    key = (_coconut.tuple((x, _coconut_type(x)) for x in args), _coconut.tuple((k, _coconut_type(k), v, _coconut_type(v)) for k, v in kwargs.items()))
                else:
                    key = (args, _coconut.tuple(kwargs.items()))
                cache = _coconut.getattr(local, "cache", None)
                if cache is not None:
                    got = cache.get(key, _coconut_sentinel)
                    if got is not _coconut_sentinel:
                        return got
                    got = func(*args, **kwargs)
                    cache[key] = got
                    return got
                local.cache = {}
                try:
                    return func(*args, **kwargs)
                finally:
                    local.cache = None
            memoized_func.__module__ = _coconut.getattr(func, "__module__", None)
            memoized_func.__name__ = _coconut.getattr(func, "__name__", None)
            memoized_func.__qualname__ = _coconut.getattr(func, "__qualname__", None)
            return memoized_func
        return memoizer
    else:
        return _coconut.functools.lru_cache(maxsize, typed)
if _coconut_sys.version_info < (3, 10):
    class _coconut_type_union(_coconut.tuple):
        """What '|' between types gives in the second argument of isinstance or issubclass, which can be a tuple of types but not a union below Python 3.10."""
        __slots__ = ()
        def __or__(self, other):
            if _coconut.len(self) == 1:
                for left, op, right in ((self[0], "__or__", other), (other, "__ror__", self[0])):
                    method = _coconut.getattr(_coconut_type(left), op, None)
                    result = _coconut.NotImplemented if method is None else method(left, right)
                    if result is not _coconut.NotImplemented:
                        return _coconut_unionable(result)
            other = _coconut_unionable(other)
            if not _coconut.isinstance(other, _coconut_type_union):
                return _coconut.NotImplemented
            return _coconut_type_union([_coconut_type(None) if cls is None else cls for cls in self + other])
    def _coconut_unionable(obj):
        """Give the first operand of a '|' in the second argument of isinstance or issubclass a '|' operator if it's one of the things that only have one from Python 3.10 on."""
        if _coconut.isinstance(obj, _coconut_type_union):
            return obj
        if _coconut.getattr(obj, "__origin__", None) is _coconut.getattr(_coconut.typing, "Union", _coconut_type_union):
            return _coconut_type_union(obj.__args__)
        if obj is None or _coconut.isinstance(obj, (_coconut_type, _coconut.getattr(_coconut.types, "ClassType", _coconut_type))) or _coconut_type(obj).__module__ in ("typing", "typing_extensions") or _coconut_is_type_alias(obj):
            return _coconut_type_union((obj,))
        return obj
else:
    def _coconut_unionable(obj):
        """Everything with a '|' operator has it on Python 3.10+."""
        return obj
def _coconut_call_set_names(cls): pass
class _coconut_yield_from:
    """What to iterate over to yield from an iterable below Python 3.3 (PEP 380). It gives each item to yield, and has to be told
    what each yield did: sent has to be set to what it gave, or throw called with what it raised."""
    __slots__ = ("iter", "sent", "thrown", "done", "result")
    def __init__(self, iterable):
        self.iter = _coconut.iter(iterable)
        self.sent = self.result = None
        self.thrown = ()
        self.done = False
    def __iter__(self):
        return self
    def __next__(self):
        if self.thrown:
            (item,), self.thrown = self.thrown, ()
            return item
        if self.done:
            raise _coconut.StopIteration()
        try:
            return _coconut.next(self.iter) if self.sent is None else self.iter.send(self.sent)
        except _coconut.StopIteration as stop:
            self.result = stop.args[0] if stop.args else None
            raise
    def throw(self, err):
        if _coconut.isinstance(err, _coconut.GeneratorExit):
            close = _coconut.getattr(self.iter, "close", None)
            if close is not None:
                close()
            raise
        throw = _coconut.getattr(self.iter, "throw", None)
        if throw is None:
            raise
        try:
            self.thrown = (throw(err) if _coconut_sys.version_info >= (3,) else throw(*_coconut_sys.exc_info()),)
        except _coconut.StopIteration as stop:
            self.result = stop.args[0] if stop.args else None
            self.done = True
class _coconut_gen_return(_coconut.StopIteration):
    """Raised to return a value from a generator compiled for a target below Python 3.3, which doesn't support returning values from generators."""
def _coconut_returning_gen(gen_func):
    """Decorator that lets a generator function compiled for a target below Python 3.3, which returns a value
    by raising _coconut_gen_return, return it on Python 3.7+, where raising StopIteration in a generator is an
    error (PEP 479)."""
    @_coconut.functools.wraps(gen_func)
    def returning_gen_func(*args, **kwargs):
        try:
            return (yield from gen_func(*args, **kwargs))
        except _coconut.RuntimeError as err:
            stop = err.__cause__
            if _coconut.isinstance(stop, _coconut_gen_return):
                return stop.value
            raise
    return returning_gen_func
class _coconut_async_yield_from:
    """Delegates from an async generator to an async iterable, for yield from in async generators (PEP 828)."""
    __slots__ = ("aiter", "result")
    def __init__(self, aiterable):
        self.aiter = _coconut_type(aiterable).__aiter__(aiterable)
        self.result = None
    def stopped(self, stop):
        self.result = _coconut.getattr(stop, "value", stop.args[0] if stop.args else None)
        return True, None
    async def send(self, value):
        try:
            if value is None:
                item = await _coconut_type(self.aiter).__anext__(self.aiter)
            else:
                item = await self.aiter.asend(value)
        except _coconut.StopAsyncIteration as stop:
            return self.stopped(stop)
        return False, item
    async def throw(self, err):
        if _coconut.isinstance(err, _coconut.GeneratorExit):
            aclose = _coconut.getattr(self.aiter, "aclose", None)
            if aclose is not None:
                await aclose()
            raise err
        athrow = _coconut.getattr(self.aiter, "athrow", None)
        if athrow is None:
            raise err
        try:
            item = await athrow(err)
        except _coconut.StopAsyncIteration as stop:
            return self.stopped(stop)
        return False, item
class _coconut_async_gen_return:
    """A value returned from an async generator, which async generators can't natively do below Python 3.16 (PEP 828)."""
    __slots__ = ("value",)
    def __init__(self, value):
        self.value = value
class _coconut_returning_async_gen_wrapper:
    """An async generator that can return a value (PEP 828)."""
    __slots__ = ("agen", "returned")
    def __init__(self, agen):
        self.agen = agen
        self.returned = None
    def __aiter__(self):
        return self
    async def resume(self, method, *args):
        try:
            item = await method(*args)
            while _coconut.isinstance(item, _coconut_async_gen_return):
                self.returned = item
                item = await self.agen.__anext__()
        except _coconut.StopAsyncIteration:
            returned, self.returned = self.returned, None
            if returned is None:
                raise
            stop = _coconut.StopAsyncIteration(returned.value)
            stop.value = returned.value
            raise stop from None
        return item
    def __anext__(self):
        return self.resume(self.agen.__anext__)
    def asend(self, value):
        return self.resume(self.agen.asend, value)
    def athrow(self, *args):
        return self.resume(self.agen.athrow, *args)
    def aclose(self):
        return self.agen.aclose()
    def __getattr__(self, name):
        return _coconut.getattr(self.agen, name)
def _coconut_returning_async_gen(async_gen_func):
    """Decorator that lets an async generator function return a value (PEP 828)."""
    @_coconut.functools.wraps(async_gen_func)
    def returning_async_gen_func(*args, **kwargs):
        return _coconut_returning_async_gen_wrapper(async_gen_func(*args, **kwargs))
    returning_async_gen_func._coconut_returns_async_gen_value = True
    return returning_async_gen_func
def _coconut_next_lazy_pattern(func, i, args, kwargs, kind):
    """Call the patterns after the ith until one matches, returning (i, lazy, result, args, kwargs), where lazy is whether result
    is the given kind of object that only matches its pattern when it's first advanced, and args and kwargs are what it was called with."""
    patterns = func.patterns
    last = _coconut.len(patterns) - 1
    while True:
        i += 1
        if i >= last:
            return i, False, patterns[last](*args, **kwargs), args, kwargs
        status, result = _coconut_try_pattern(func.FunctionMatchError, patterns[i], args, kwargs)
        if status:
            return i, status == 2 and _coconut_lazy_pattern_calls.get(_coconut_type(result)) is _coconut_lazy_pattern_calls[kind], result, args, kwargs
        args, kwargs = result.args_left(args, kwargs)
def _coconut_gen_pattern_call(func, i, gen, args, kwargs):
    """Call an addpattern function whose ith pattern returned the generator gen without having matched its arguments yet."""
    FunctionMatchError = func.FunctionMatchError
    while True:
        try:
            item = _coconut_pattern_first_step(FunctionMatchError, gen.send, None)
        except _coconut.StopIteration as stop:
            return stop.value
        except FunctionMatchError as err:
            args, kwargs = err.args_left(args, kwargs)
            i, lazy, gen, args, kwargs = _coconut_next_lazy_pattern(func, i, args, kwargs, "generator")
            if not lazy:
                return (yield from gen)
        else:
            break
    while True:
        try:
            sent = yield item
        except _coconut.GeneratorExit:
            gen.close()
            raise
        except _coconut.BaseException as err:
            try:
                item = gen.throw(err)
            except _coconut.StopIteration as stop:
                return stop.value
        else:
            if sent is None:
                return (yield from gen)
            try:
                item = gen.send(sent)
            except _coconut.StopIteration as stop:
                return stop.value
def _coconut_named_lazy_pattern_call(lazy_pattern_call):
    """Give what a lazy pattern call returns the name of the function that was called."""
    def named_lazy_pattern_call(func, *call_args):
        out = lazy_pattern_call(func, *call_args)
        try:
            if func.__name__ is not None:
                out.__name__ = func.__name__
            qualname = _coconut.getattr(func, "__qualname__", None)
            if qualname is not None:
                out.__qualname__ = qualname
        except (_coconut.AttributeError, _coconut.TypeError):
            pass
        return out
    return named_lazy_pattern_call
_coconut_lazy_pattern_calls[_coconut.types.GeneratorType] = _coconut_lazy_pattern_calls["generator"] = _coconut_named_lazy_pattern_call(_coconut_gen_pattern_call)
class _coconut_pattern_awaitable:
    """Awaits the coroutine (or the awaitable for an async generator's first item) that one of an addpattern function's patterns returned,
    giving (False, the FunctionMatchError) if the pattern's arguments don't match and (True, result) otherwise."""
    __slots__ = ("FunctionMatchError", "awaitable")
    def __init__(self, FunctionMatchError, awaitable):
        self.FunctionMatchError = FunctionMatchError
        self.awaitable = awaitable
    def __await__(self):
        awaitable = self.awaitable
        try:
            item = _coconut_pattern_first_step(self.FunctionMatchError, awaitable.send, None)
        except _coconut.StopIteration as stop:
            return True, stop.value
        except self.FunctionMatchError as err:
            return False, err
        while True:
            try:
                sent = yield item
            except _coconut.GeneratorExit:
                awaitable.close()
                raise
            except _coconut.BaseException as err:
                try:
                    item = awaitable.throw(err)
                except _coconut.StopIteration as stop:
                    return True, stop.value
            else:
                if sent is None:
                    return True, (yield from awaitable.__await__())
                try:
                    item = awaitable.send(sent)
                except _coconut.StopIteration as stop:
                    return True, stop.value
async def _coconut_coroutine_pattern_call(func, i, coro, args, kwargs):
    """Call an addpattern function whose ith pattern returned the coroutine coro without having matched its arguments yet."""
    while True:
        matched, result = await _coconut_pattern_awaitable(func.FunctionMatchError, coro)
        if matched:
            return result
        args, kwargs = result.args_left(args, kwargs)
        i, lazy, coro, args, kwargs = _coconut_next_lazy_pattern(func, i, args, kwargs, "coroutine")
        if not lazy:
            if _coconut.hasattr(coro, "__await__"):
                return await coro
            return coro
async def _coconut_async_gen_pattern_call(func, i, agen, args, kwargs, returning):
    """Call an addpattern function whose ith pattern returned the async generator agen without having matched its arguments yet,
    where returning is whether to yield a _coconut_async_gen_return of what the async generator returns (PEP 828)."""
    # (and item, which type checkers would otherwise see as possibly unbound below, though done is True when nothing sets it)
    delegator = result = item = None
    while True:
        try:
            matched, item = await _coconut_pattern_awaitable(func.FunctionMatchError, agen.asend(None))
        except _coconut.StopAsyncIteration as stop:
            done, result = True, _coconut.getattr(stop, "value", None)
            break
        if matched:
            delegator = _coconut_async_yield_from(agen)
            done = False
            break
        args, kwargs = item.args_left(args, kwargs)
        i, lazy, agen, args, kwargs = _coconut_next_lazy_pattern(func, i, args, kwargs, "async_generator")
        if not lazy:
            delegator = _coconut_async_yield_from(agen)
            done, item = await delegator.send(None)
            break
    while not done:
        try:
            sent = yield item
        except _coconut.BaseException as err:
            done, item = await delegator.throw(err)
        else:
            done, item = await delegator.send(sent)
    if delegator is not None:
        result = delegator.result
    if returning and result is not None:
        yield _coconut_async_gen_return(result)
_coconut_named_async_gen_pattern_call = _coconut_named_lazy_pattern_call(_coconut_async_gen_pattern_call)
def _coconut_returning_async_gen_pattern_call(func, i, agen, args, kwargs):
    """_coconut_async_gen_pattern_call, as an async generator that returns a value (PEP 828) if any of the patterns' async generators might."""
    returning = func.__dict__.get("_coconut_returns_async_gen_value")
    if returning is None:
        # (native async generators, which nothing marks, can return values as of Python 3.16)
        returning = func._coconut_returns_async_gen_value = _coconut_sys.version_info >= (3, 16) or _coconut.any(_coconut.getattr(pattern, "_coconut_returns_async_gen_value", False) for pattern in func.patterns)
    out = _coconut_named_async_gen_pattern_call(func, i, agen, args, kwargs, returning)
    return _coconut_returning_async_gen_wrapper(out) if returning else out
_coconut_lazy_pattern_calls[_coconut.types.CoroutineType] = _coconut_lazy_pattern_calls["coroutine"] = _coconut_named_lazy_pattern_call(_coconut_coroutine_pattern_call)
_coconut_lazy_pattern_calls[_coconut.types.AsyncGeneratorType] = _coconut_lazy_pattern_calls[_coconut_returning_async_gen_wrapper] = _coconut_lazy_pattern_calls["async_generator"] = _coconut_returning_async_gen_pattern_call
class override(_coconut_baseclass):
    """Declare a method in a subclass as an override of a parent class method.
    Enforces at runtime that the parent class has such a method to be overwritten."""
    __slots__ = ("func",)
    def __init__(self, func):
        self.func = func
        # mark the function as an override like typing.override does
        try:
            func.__override__ = True
        except (_coconut.AttributeError, _coconut.TypeError):
            pass
    def __get__(self, obj, objtype=None):
        self_func_get = _coconut.getattr(self.func, "__get__", None)
        if self_func_get is not None:
            if objtype is None:
                return self_func_get(obj)
            else:
                return self_func_get(obj, objtype)
        if obj is None:
            return self.func
        return _coconut.types.MethodType(self.func, obj)
    def __set_name__(self, obj, name):
        if not _coconut.hasattr(_coconut.super(obj, obj), name):
            raise _coconut.RuntimeError(obj.__name__ + "." + name + " marked with @override but not overriding anything")
    def __reduce__(self):
        return (self.__class__, (self.func,))
def reveal_type(obj):
    """Special function to get MyPy to print the type of the given expression.
    At runtime, reveal_type is the identity function."""
    return obj
def reveal_locals():
    """Special function to get MyPy to print the type of the current locals.
    At runtime, reveal_locals always returns None."""
    pass
def _coconut_dict_merge(*dicts, **kwargs):
    for_func = kwargs.pop("for_func", False)
    assert not kwargs, "error with internal Coconut function _coconut_dict_merge (you should report this at https://github.com/evhub/coconut/issues/new)"
    newdict = {}
    prevlen = 0
    for d in dicts:
        if not _coconut.hasattr(d, "keys"):
            raise _coconut.TypeError("'" + _coconut_type(d).__name__ + "' object is not a mapping")
        newdict.update(d)
        if for_func:
            if _coconut.len(newdict) != prevlen + _coconut.len(d):
                raise _coconut.TypeError("multiple values for the same keyword argument")
            prevlen = _coconut.len(newdict)
    return newdict
def _coconut_implicit_lambda(func):
    """Return the given implicit lambda, (_=None) => <body>, which type checkers see as taking any arguments."""
    return func
def ident(x, **kwargs):
    """The identity function. Generally equivalent to x => x. Useful in point-free programming.
    Accepts one keyword-only argument, side_effect, which specifies a function to call on the argument before it is returned."""
    if kwargs:
        side_effect = kwargs.pop("side_effect", None)
        if kwargs:
            raise _coconut.TypeError("ident() got unexpected keyword arguments " + _coconut.repr(kwargs))
        if side_effect is not None:
            side_effect(x)
    return x
if _coconut_sys.version_info < (3, 11):
    def call(_coconut_f, /, *args, **kwargs):
        """Function application operator function.

        Equivalent to:
            def call(f, /, *args, **kwargs) = f(*args, **kwargs).
        """
        return _coconut_f(*args, **kwargs)
else:
    call = _coconut.operator.call
def safe_call(_coconut_f, /, *args, **kwargs):
    """safe_call is a version of call that catches any Exceptions and
    returns an Expected containing either the result or the error.

    Equivalent to:
        def safe_call(f, /, *args, **kwargs):
            try:
                return Expected(f(*args, **kwargs))
            except Exception as err:
                return Expected(error=err)
    """
    try:
        return _coconut.tuple.__new__(Expected, (_coconut_f(*args, **kwargs), None))
    except _coconut.Exception as err:
        return Expected(error=err)
class Expected(_coconut.collections.namedtuple("Expected", ("result", "error")), _coconut_shared_builtin):
    '''Coconut's Expected built-in is a Coconut data that represents a value
    that may or may not be an error, similar to Haskell's Either.

    Effectively equivalent to:
        NOT_GIVEN = sentinel("NOT_GIVEN")

        data Expected[T, E <: BaseException = BaseException](result: T? = None, error: E? = None):
            def __new__(cls, result: T? | NOT_GIVEN = NOT_GIVEN, error: E? = None):
                if result is NOT_GIVEN and error is None:
                    raise TypeError("Expected must have either a result or an error")
                if result is not NOT_GIVEN and error is not None:
                    raise TypeError("Expected cannot have both a result and an error")
                return makedata(cls, None if result is NOT_GIVEN else result, error)
            def __repr__(self) -> str:
                if self.result is None and self.error is not None:
                    return f"{self.__class__.__name__}(error={self.error!r})"
                return super().__repr__()
            def __bool__(self) -> bool:
                return self.error is None
            def __fmap__[U](self, func: T -> U) -> Expected[U, E]:
                """Maps func over the result if it exists.

                __fmap__ should be used directly only when fmap is not available (e.g. when consuming an Expected in vanilla Python).
                """
                return self.__class__(func(self.result)) if self else self
            def and_then[U, F <: BaseException](self, func: T -> Expected[U, F]) -> Expected[U, E | F]:
                """Maps a T -> Expected[U] over an Expected[T] to produce an Expected[U].
                Implements a monadic bind. Equivalent to fmap ..> .join()."""
                return self |> fmap$(func) |> .join()
            def join[F <: BaseException](self: Expected[Expected[T, F], E]) -> Expected[T, E | F]:
                """Monadic join. Converts Expected[Expected[T]] to Expected[T]."""
                if not self:
                    return self
                if not self.result `isinstance` Expected:
                    raise TypeError("Expected.join() requires an Expected[Expected[_]]")
                return self.result
            def map_error[F <: BaseException](self, func: E -> F) -> Expected[T, F]:
                """Maps func over the error if it exists."""
                return self if self else self.__class__(error=func(self.error))
            def handle[U, F <: BaseException](self, err_type: type[F], handler: F -> U) -> Expected[T | U, E]:
                """Recover from the given err_type by calling handler on the error to determine the result."""
                if not self and isinstance(self.error, err_type):
                    return self.__class__(handler(self.error))
                return self
            def expect_error[F <: BaseException](self, *err_types: type[F]) -> Expected[T, F]:
                """Raise any errors that do not match the given error types."""
                if not self and not isinstance(self.error, err_types):
                    raise self.error
                return self
            def unwrap(self) -> T:
                """Unwrap the result or raise the error."""
                if not self:
                    raise self.error
                return self.result
            def or_else[U, F <: BaseException](self, func: E -> Expected[U, F]) -> Expected[T | U, F]:
                """Return self if no error, otherwise return the result of evaluating func on the error."""
                if self:
                    return self
                got = func(self.error)
                if not got `isinstance` Expected:
                    raise TypeError("Expected.or_else() requires a function that returns an Expected")
                return got
            def result_or_else[U](self, func: E -> U) -> T | U:
                """Return the result if it exists, otherwise return the result of evaluating func on the error."""
                return self.result if self else func(self.error)
            def result_or[U](self, default: U) -> T | U:
                """Return the result if it exists, otherwise return the default.

                Since .result_or() completely silences errors, it is highly recommended that you
                call .expect_error() first to explicitly declare what errors you are okay silencing.
                """
                return self.result if self else default
    '''
    __slots__ = ()
    _coconut_shared_as = "Expected:1"
    _coconut_is_data = True
    __match_args__ = ("result", "error")
    _coconut_data_defaults = {0: None, 1: None}
    _field_defaults = {"result": None, "error": None}
    __annotations__ = {"result": "_coconut.typing.Any", "error": "_coconut.typing.Optional[BaseException]"}
    if not _coconut.hasattr(_coconut.tuple, "__class_getitem__"):
        # (so that Expected[...] works in annotations that are evaluated at runtime, as it does on Python 3.9+)
        def __class_getitem__(cls, item):
            return cls
    def __add__(self, other): return _coconut.NotImplemented
    def __mul__(self, other): return _coconut.NotImplemented
    def __rmul__(self, other): return _coconut.NotImplemented
    __ne__ = _coconut.object.__ne__
    _make = _coconut.classmethod(_coconut.data_fields_make)
    _replace = _coconut.data_fields_replace
    _asdict = _coconut.data_fields_asdict
    __replace__ = _coconut.data_copy_replace
    __reduce__ = _coconut_data_reduce
    if _coconut.namedtuple_fields_use_overrides:
        result, error = _coconut.data_field_getters(2)
    def __eq__(self, other):
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) or self.__class__ is Expected and _coconut_type(other).__dict__.get("_coconut_shared_as") == "Expected:1" else False
    def __hash__(self):
        return _coconut_fields_hash(self) ^ _coconut.hash("Expected" if self.__class__ is Expected else self.__class__)
    def __new__(cls, result=_coconut_sentinel, error=None):
        if result is not _coconut_sentinel and error is not None:
            raise _coconut.TypeError("Expected cannot have both a result and an error")
        if result is _coconut_sentinel and error is None:
            raise _coconut.TypeError("Expected must have either a result or an error")
        if result is _coconut_sentinel:
            result = None
        return _coconut.tuple.__new__(cls, (result, error))
    def __repr__(self):
        if self.result is None and self.error is not None:
            return "%s(error=%r)" % (self.__class__.__name__, self.error)
        return "%s(result=%r, error=%r)" % (self.__class__.__name__, self.result, self.error)
    def __bool__(self):
        return self.error is None
    def __fmap__(self, func):
        """Maps func over the result if it exists.

        __fmap__ should be used directly only when fmap is not available (e.g. when consuming an Expected in vanilla Python).
        """
        if self.__class__ is Expected:
            return self if self.error is not None else _coconut.tuple.__new__(Expected, (func(self.result), None))
        return self.__class__(func(self.result)) if self else self
    def and_then(self, func):
        """Maps a T -> Expected[U] over an Expected[T] to produce an Expected[U].
        Implements a monadic bind. Equivalent to fmap ..> .join()."""
        if self.__class__ is Expected:
            if self.error is not None:
                return self
            result = func(self.result)
            if not _coconut.isinstance(result, Expected):
                raise _coconut.TypeError("Expected.and_then() requires a function that returns an Expected, but it returned an object of type '" + _coconut_type(result).__name__ + "' (for a function that doesn't return an Expected, use fmap)")
            return result
        return self.__fmap__(func).join()
    def join(self):
        """Monadic join. Converts Expected[Expected[T]] to Expected[T]."""
        if not self:
            return self
        if not _coconut.isinstance(self.result, Expected):
            raise _coconut.TypeError("Expected.join() requires an Expected[Expected[_]]")
        return self.result
    def map_error(self, func):
        """Maps func over the error if it exists."""
        return self if self else self.__class__(error=func(self.error))
    def handle(self, err_type, handler):
        """Recover from the given err_type by calling handler on the error to determine the result."""
        if not self and _coconut_isinstance(self.error, err_type):
            return self.__class__(handler(self.error))
        return self
    def expect_error(self, *err_types):
        """Raise any errors that do not match the given error types."""
        if not self and not _coconut_isinstance(self.error, err_types):
            raise self.error
        return self
    def unwrap(self):
        """Unwrap the result or raise the error."""
        if not self:
            raise self.error
        return self.result
    def or_else(self, func):
        """Return self if no error, otherwise return the result of evaluating func on the error."""
        if self:
            return self
        got = func(self.error)
        if not _coconut.isinstance(got, Expected):
            raise _coconut.TypeError("Expected.or_else() requires a function that returns an Expected")
        return got
    def result_or_else(self, func):
        """Return the result if it exists, otherwise return the result of evaluating func on the error."""
        return self.result if self else func(self.error)
    def result_or(self, default):
        """Return the result if it exists, otherwise return the default.

        Since .result_or() completely silences errors, it is highly recommended that you
        call .expect_error() first to explicitly declare what errors you are okay silencing.
        """
        return self.result if self else default
    _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), string_annotations=True, data_fields=("result", "error"))
class flip(_coconut_base_callable):
    """Given a function, return a new function with inverse argument order.
    If nargs is passed, only the first nargs arguments are reversed."""
    __slots__ = ("func", "nargs")
    def __init__(self, func, nargs=None):
        if not _coconut.callable(func):
            raise _coconut_not_callable_error(self.__class__, func)
        self.func = func
        if nargs is None:
            self.nargs = None
        else:
            self.nargs = _coconut.operator.index(nargs)
            if self.nargs < 0:
                raise _coconut.ValueError("flip: nargs cannot be negative")
    def __reduce__(self):
        return (self.__class__, (self.func, self.nargs))
    def __call__(_coconut_self, *args, **kwargs):
        if _coconut_self.nargs is None:
            args = args[::-1]
        elif _coconut_self.nargs != 0:
            args = args[_coconut_self.nargs-1::-1] + args[_coconut_self.nargs:]
        return _coconut_self.func(*args, **kwargs) if kwargs else _coconut_self.func(*args)
    def __repr__(self):
        return "flip(%r%s)" % (self.func, "" if self.nargs is None else ", " + _coconut.repr(self.nargs))
class const(_coconut_base_callable):
    """Create a function that, whatever its arguments, just returns the given value."""
    __slots__ = ("value",)
    def __init__(self, value):
        self.value = value
    def __reduce__(self):
        return (self.__class__, (self.value,))
    def __call__(_coconut_self, *args, **kwargs):
        return _coconut_self.value
    def __repr__(self):
        return "const(%s)" % (_coconut.repr(self.value),)
class _coconut_lifted(_coconut_base_callable):
    __slots__ = ("apart", "func", "func_args", "func_kwargs")
    def __init__(self, apart, func, func_args, func_kwargs):
        self.apart = apart
        self.func = func
        self.func_args = func_args
        self.func_kwargs = func_kwargs
    def __reduce__(self):
        return (self.__class__, (self.apart, self.func, self.func_args, self.func_kwargs))
    def __call__(_coconut_self, *args, **kwargs):
        func_kwargs = _coconut_self.func_kwargs
        if _coconut_self.apart:
            func_args = _coconut_self.func_args
            if _coconut.len(func_args) != _coconut.len(args):
                raise _coconut.ValueError("lift_apart: expected " + _coconut.str(_coconut.len(func_args)) + " positional arguments (one per lifted function) but got " + _coconut.str(_coconut.len(args)))
            new_args = [f(x) for f, x in _coconut.zip(func_args, args)]
            if not func_kwargs and not kwargs:
                return _coconut_self.func(*new_args)
            return _coconut_self.func(*new_args, **_coconut_py_dict((k, func_kwargs[k](kwargs[k])) for k in func_kwargs.keys() | kwargs.keys()))
        new_args = [g(*args, **kwargs) for g in _coconut_self.func_args]
        if not func_kwargs:
            return _coconut_self.func(*new_args)
        return _coconut_self.func(*new_args, **_coconut_py_dict((k, h(*args, **kwargs)) for k, h in func_kwargs.items()))
    def __repr__(self):
        return "lift%s(%r)(%s)" % (("_apart" if self.apart else ""), self.func, ", ".join([_coconut.repr(g) for g in self.func_args] + [k + "=" + _coconut.repr(h) for k, h in self.func_kwargs.items()]))
class lift(_coconut_base_callable):
    """Lift a function up so that all of its arguments are functions that all take the same arguments.

    For a binary function f(x, y) and two unary functions g(z) and h(z), lift works as the S' combinator:
        lift(f)(g, h)(z) == f(g(z), h(z))

    In general, lift is equivalent to:
        def lift(f) = ((*func_args, **func_kwargs) => (*args, **kwargs) => (
            f(*(g(*args, **kwargs) for g in func_args), **{k: h(*args, **kwargs) for k, h in func_kwargs.items()}))
        )

    lift also supports a shortcut form such that lift(f, *func_args, **func_kwargs) is equivalent to lift(f)(*func_args, **func_kwargs).
    """
    __slots__ = ("func",)
    _apart = False
    def __new__(cls, func, *func_args, **func_kwargs):
        if not _coconut.callable(func):
            raise _coconut_not_callable_error(cls, func)
        self = _coconut.super(lift, cls).__new__(cls)
        self.func = func
        if func_args or func_kwargs:
            self = self(*func_args, **func_kwargs)
        return self
    def __reduce__(self):
        return (self.__class__, (self.func,))
    def __repr__(self):
        return "lift%s(%r)" % (("_apart" if self._apart else ""), self.func)
    def __call__(_coconut_self, *func_args, **func_kwargs):
        for func in (func_args + _coconut.tuple(func_kwargs.values()) if func_kwargs else func_args):
            if not _coconut.callable(func):
                raise _coconut_not_callable_error(_coconut_self.__class__, func)
        return _coconut_lifted(_coconut_self._apart, _coconut_self.func, func_args, func_kwargs)
class lift_apart(lift):
    """Lift a function up so that all of its arguments are functions that each take separate arguments.

    For a binary function f(x, y) and two unary functions g(z) and h(z), lift_apart works as the D2 combinator:
        lift_apart(f)(g, h)(z, w) == f(g(z), h(w))

    In general, lift_apart is equivalent to:
        def lift_apart(func) = (*func_args, **func_kwargs) => (*args, **kwargs) => func(
            *(f(x) for f, x in zip(func_args, args, strict=True)),
            **{k: func_kwargs[k](kwargs[k]) for k in func_kwargs.keys() | kwargs.keys()},
        )

    lift_apart also supports a shortcut form such that lift_apart(f, *func_args, **func_kwargs) is equivalent to lift_apart(f)(*func_args, **func_kwargs).
    """
    _apart = True
def _coconut_complex_partial_parts(obj):
    argdict = obj._argdict
    parts = [obj.func, obj._arglen, _coconut.len(argdict), _coconut.len(obj._pos_kwargs), _coconut.len(obj._stargs)]
    for i in _coconut.sorted(argdict):
        parts += (i, argdict[i])
    parts += obj._pos_kwargs
    parts += obj._stargs
    parts += obj.keywords.items()
    return parts
def _coconut_composition_parts(obj):
    parts = [obj._coconut_func]
    for func_info in obj._coconut_func_infos:
        parts += func_info
    return parts
_coconut_same_parts = {
    _coconut.tuple: lambda obj: obj,
    _coconut.frozenset: _coconut.tuple,
    _coconut.slice: lambda obj: (obj.start, obj.stop, obj.step),
    _coconut.range: lambda obj: (obj.start, obj.stop, obj.step),
    frozendict: lambda obj: _coconut.tuple(obj.items()),
    _coconut_MethodType: lambda obj: (obj.__func__, obj.__self__, _coconut.getattr(obj, "im_class", None)),
    _coconut_partial: lambda obj: (obj.func, _coconut.len(obj.args)) + obj.args + _coconut.tuple(obj.keywords.items()),
    _coconut_complex_partial: _coconut_complex_partial_parts,
    _coconut_attritemgetter: lambda obj: (obj.attr, obj.is_iter_and_items),
    _coconut_updater: lambda obj: _coconut.tuple((_coconut.tuple((True, step[0]) if _coconut.isinstance(step, _coconut.list) else step for step in path), op, value) for path, op, value in obj.updates),
    _coconut_base_compose: _coconut_composition_parts,
    _coconut_async_compose: _coconut_composition_parts,
    flip: lambda obj: (obj.func, obj.nargs),
    const: lambda obj: (obj.value,),
    lift: lambda obj: (obj.func,),
    lift_apart: lambda obj: (obj.func,),
    _coconut_lifted: lambda obj: (obj.apart, obj.func, obj.func_args, _coconut.tuple(obj.func_kwargs.items())),
}
if _coconut_sys.version_info >= (3, 4):
    # (what Python's errors call these, as in "unsupported operand type(s) for +: 'partial' and 'int'")
    _coconut_partial.__name__ = _coconut_complex_partial.__name__ = "partial"
    _coconut_base_compose.__name__ = _coconut_async_compose.__name__ = "compose"
    _coconut_lazy_slice.__name__ = _coconut_sized_lazy_slice.__name__ = "lazy_slice"
    _coconut_base_pattern_func.__name__ = "function"
    _coconut_lifted.__name__ = "lift"
def all_equal(iterable, to=_coconut_sentinel):
    """For a given iterable, check whether all elements in that iterable are equal to each other.
    If 'to' is passed, check that all the elements are equal to that value.

    Supports numpy arrays. Assumes transitivity and 'x != y' being equivalent to 'not (x == y)'.
    """
    if _coconut_get_base_module(iterable) in _coconut.numpy_modules:
        iterable = _coconut_to_numpy(iterable)
        return not _coconut.len(iterable) or _coconut.bool((iterable == (iterable[0] if to is _coconut_sentinel else to)).all())
    xp = _coconut_array_namespace(iterable)
    if xp is not None:
        return not iterable.shape[0] or _coconut.bool(xp.all(iterable == (iterable[0, ...] if to is _coconut_sentinel else to)))
    first_item = to
    for item in iterable:
        if first_item is _coconut_sentinel:
            first_item = item
        elif first_item != item:
            return False
    return True
def _coconut_mapreduce_options(kwargs):
    """Get (collection, reduce_func, reduce_func_init, map_using) from the keyword arguments to mapreduce/collectby."""
    collect_in = kwargs.pop("collect_in", None)
    reduce_func = kwargs.pop("reduce_func", None if collect_in is None else False)
    reduce_func_init = kwargs.pop("reduce_func_init", _coconut_sentinel)
    if reduce_func_init is not _coconut_sentinel and not reduce_func:
        raise _coconut.TypeError("reduce_func_init requires reduce_func")
    map_using = kwargs.pop("map_using", None)
    if kwargs:
        raise _coconut.TypeError("mapreduce()/collectby() got unexpected keyword arguments " + _coconut.repr(kwargs))
    collection = collect_in if collect_in is not None else _coconut.collections.defaultdict(_coconut.list) if reduce_func is None else {}
    return collection, reduce_func, reduce_func_init, map_using
def _coconut_collect_keys_and_values(collection, reduce_func, reduce_func_init, keys_and_values):
    """Collect (key, value) pairs into collection, as mapreduce/collectby do."""
    if reduce_func is None:
        for key, val in keys_and_values:
            collection[key].append(val)
    else:
        for key, val in keys_and_values:
            old_val = collection.get(key, reduce_func_init)
            if old_val is not _coconut_sentinel:
                if reduce_func is False:
                    raise _coconut.ValueError("mapreduce()/collectby() got duplicate key " + _coconut.repr(key) + " with reduce_func=False")
                val = reduce_func(old_val, val)
            collection[key] = val
    return collection
def mapreduce(key_value_func, iterable, **kwargs):
    """Map key_value_func over iterable, then collect the values into a dictionary of lists keyed by the keys.

    If reduce_func is passed, instead of collecting the values into lists, reduce over
    the values for each key with reduce_func, effectively implementing a MapReduce operation.

    If collect_in is passed, collect into it (in place) instead of into a new dictionary.
    """
    collection, reduce_func, reduce_func_init, map_using = _coconut_mapreduce_options(kwargs)
    return _coconut_collect_keys_and_values(collection, reduce_func, reduce_func_init, (_coconut.map if map_using is None else map_using)(key_value_func, iterable))
def _coconut_parallel_mapreduce(mapreduce_func, map_cls, *args, **kwargs):
    if "map_using" in kwargs:
        raise _coconut.TypeError("redundant map_using argument to process/thread mapreduce/collectby")
    kwargs["map_using"] = _coconut_partial(map_cls, stream=True, ordered=kwargs.pop("ordered", False), chunksize=kwargs.pop("chunksize", 1), timeout=kwargs.pop("timeout", None))
    with map_cls.multiple_sequential_calls(max_workers=kwargs.pop("max_workers", None)):
        return mapreduce_func(*args, **kwargs)
mapreduce.using_processes = _coconut_partial(_coconut_parallel_mapreduce, mapreduce, process_map)
mapreduce.using_threads = _coconut_partial(_coconut_parallel_mapreduce, mapreduce, thread_map)
def collectby(key_func, iterable, value_func=None, **kwargs):
    """Collect the items in iterable into a dictionary of lists keyed by key_func(item).

    If value_func is passed, collect value_func(item) into each list instead of item.

    If reduce_func is passed, instead of collecting the items into lists, reduce over
    the items for each key with reduce_func, effectively implementing a MapReduce operation.

    If map_using is passed, calculate key_func and value_func by mapping them over
    the iterable using map_using as map. Useful with process_map/thread_map.
    """
    collection, reduce_func, reduce_func_init, map_using = _coconut_mapreduce_options(kwargs)
    if map_using is not None:
        keys_and_values = map_using(_coconut_lifted(False, _coconut_comma_op, (key_func, ident if value_func is None else value_func), {}), iterable)
    elif value_func is None:
        key_func = _coconut_unary_func(key_func)
        if reduce_func is None:
            for item in iterable:
                collection[key_func(item)].append(item)
            return collection
        keys_and_values = ((key_func(item), item) for item in iterable)
    else:
        key_func, value_func = _coconut_unary_func(key_func), _coconut_unary_func(value_func)
        keys_and_values = ((key_func(item), value_func(item)) for item in iterable)
    return _coconut_collect_keys_and_values(collection, reduce_func, reduce_func_init, keys_and_values)
collectby.using_processes = _coconut_partial(_coconut_parallel_mapreduce, collectby, process_map)
collectby.using_threads = _coconut_partial(_coconut_parallel_mapreduce, collectby, thread_map)
def _namedtuple_of(**kwargs):
    """Construct an anonymous namedtuple of the given keyword arguments."""
    return _coconut_mk_anon_namedtuple(kwargs.keys(), of_kwargs=kwargs)
def _coconut_mk_anon_namedtuple(fields, types=None, of_kwargs={}, of_args=(), _coconut_type=None):
    """Make an anonymous namedtuple, with the given fields, of the given arguments.

    _coconut_type is only there for type checkers, and is ignored."""
    if types is None:
        NT = _coconut.collections.namedtuple("_namedtuple_of", fields)
    else:
        NT = _coconut.NamedTuple("_namedtuple_of", [(f, t) for f, t in _coconut.zip(fields, types)])
    _coconut.copyreg.pickle(NT, lambda nt: (_coconut_mk_anon_namedtuple, (nt._fields, types, nt._asdict())))
    if _coconut_sys.version_info < (3, 10):
        NT.__match_args__ = _coconut.property(lambda self: self._fields)
    if of_kwargs or of_args:
        return NT(*of_args, **of_kwargs)
    else:
        return NT
def _coconut_ndim(arr):
    arr_mod = _coconut_get_base_module(arr)
    if (arr_mod in _coconut.numpy_modules or _coconut.hasattr(arr.__class__, "__matconcat__") or _coconut.hasattr(arr.__class__, "__array_namespace__")) and _coconut.hasattr(arr, "ndim"):
        return arr.ndim
    if arr_mod in _coconut.xarray_modules:
        return 2
    arr_dim = 0
    while _coconut.isinstance(arr, _coconut.abc.Sequence) and not _coconut.isinstance(arr, (_coconut.str, _coconut.bytes)):
        if not _coconut.len(arr):
            return arr_dim + 1
        inner_arr = arr[0]
        if inner_arr.__class__ is arr.__class__ and not _coconut.isinstance(arr, (_coconut.list, _coconut.tuple)) and _coconut.len(inner_arr) and inner_arr[0] == inner_arr:
            break
        arr_dim += 1
        arr = inner_arr
    return arr_dim
def _coconut_expand_arr(arr, new_dims):
    if (_coconut_get_base_module(arr) in _coconut.numpy_modules or _coconut.hasattr(arr.__class__, "__matconcat__")) and _coconut.hasattr(arr, "reshape"):
        return arr.reshape((1,) * new_dims + arr.shape)
    xp = _coconut_array_namespace(arr)
    if xp is not None:
        return xp.reshape(arr, (1,) * new_dims + _coconut.tuple(arr.shape))
    for _ in _coconut.range(new_dims):
        arr = [arr]
    return arr
def _coconut_concatenate(arrs, axis):
    for a in arrs:
        if _coconut.hasattr(a.__class__, "__matconcat__"):
            return a.__class__.__matconcat__(arrs, axis=axis)
    arr_modules = [_coconut_get_base_module(a) for a in arrs]
    if _coconut.any(mod in _coconut.xarray_modules for mod in arr_modules):
        result = _coconut_xarray_concat(arrs, axis)
        if result is not None:
            return result
        return _coconut_concatenate([(_coconut_xarray_to_pandas(a) if mod in _coconut.xarray_modules else a) for a, mod in _coconut.zip(arrs, arr_modules)], axis).to_xarray()
    if _coconut.any(mod in _coconut.pandas_modules for mod in arr_modules):
        import pandas
        return pandas.concat(arrs, axis=axis)
    for a in arrs:
        xp = _coconut_array_namespace(a)
        if xp is not None:
            return xp.concat([xp.asarray(a) for a in arrs], axis=axis)
    if _coconut.any(mod in _coconut.jax_numpy_modules for mod in arr_modules):
        import jax.numpy
        return jax.numpy.concatenate(arrs, axis=axis)
    if _coconut.any(mod in _coconut.numpy_modules for mod in arr_modules):
        return _coconut.numpy.concatenate(arrs, axis=axis)
    if not axis:
        return _coconut.list(_coconut.itertools.chain.from_iterable(arrs))
    return [_coconut_concatenate(rows, axis - 1) for rows in _coconut.zip(*arrs)]
def _coconut_arr_concat_op(dim, *arrs):
    """Coconut multi-dimensional array concatenation operator."""
    arr_dims = [_coconut_ndim(a) for a in arrs]
    arrs = [_coconut_expand_arr(a, dim - d) if d < dim else a for a, d in _coconut.zip(arrs, arr_dims)]
    arr_dims.append(dim)
    max_arr_dim = _coconut.max(arr_dims)
    return _coconut_concatenate(arrs, max_arr_dim - dim)
def _coconut_call_or_coefficient(func, *args):
    if _coconut.callable(func):
        return func(*args)
    if not _coconut.isinstance(func, (_coconut.int, _coconut.float, _coconut.complex)) and _coconut_get_base_module(func) not in _coconut.numpy_modules and not _coconut.hasattr(func.__class__, "__array_namespace__"):
        raise _coconut.TypeError("first object in implicit function application and coefficient syntax must be Callable, int, float, complex, or an array")
    func = func
    for x in args:
        func = func * x
    return func
def _coconut_def_op_protocols():
    """Define the protocols that operators in types are, if they aren't already, which isn't done until they're needed, since importing typing is slow."""
    with _coconut_op_protocols_lock:
        if "_coconut_StdlibProtocol" not in _coconut.globals():
            _coconut_make_op_protocols()
_coconut_op_protocols_lock = _coconut.threading.RLock()
def _coconut_make_op_protocols():
    global _coconut_SupportsAdd, _coconut_SupportsAnd, _coconut_SupportsFloordiv, _coconut_SupportsGe, _coconut_SupportsGt, _coconut_SupportsInv, _coconut_SupportsLe, _coconut_SupportsLshift, _coconut_SupportsLt, _coconut_SupportsMatmul, _coconut_SupportsMinus, _coconut_SupportsMod, _coconut_SupportsMul, _coconut_SupportsOr, _coconut_SupportsPow, _coconut_SupportsRshift, _coconut_SupportsTruediv, _coconut_SupportsXor, _coconut_StdlibProtocol
    from typing import Protocol as _coconut_Protocol, runtime_checkable as _coconut_runtime_checkable
    @_coconut_runtime_checkable
    class _coconut_SupportsAdd(_coconut_Protocol):
        """Coconut (+) Protocol. Equivalent to:

            class SupportsAdd[T, U, V](Protocol):
                def __add__(self: T, other: U) -> V:
                    raise NotImplementedError(...)
        """
        def __add__(self, other):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((+) in a typing context is a Protocol)")
    @_coconut_runtime_checkable
    class _coconut_SupportsMinus(_coconut_Protocol):
        """Coconut (-) Protocol. Equivalent to:

            class SupportsMinus[T, U, V](Protocol):
                def __sub__(self: T, other: U) -> V:
                    raise NotImplementedError
                def __neg__(self: T) -> V:
                    raise NotImplementedError
        """
        def __sub__(self, other):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((-) in a typing context is a Protocol)")
        def __neg__(self):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((-) in a typing context is a Protocol)")
    @_coconut_runtime_checkable
    class _coconut_SupportsMul(_coconut_Protocol):
        """Coconut (*) Protocol. Equivalent to:

            class SupportsMul[T, U, V](Protocol):
                def __mul__(self: T, other: U) -> V:
                    raise NotImplementedError(...)
        """
        def __mul__(self, other):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((*) in a typing context is a Protocol)")
    @_coconut_runtime_checkable
    class _coconut_SupportsPow(_coconut_Protocol):
        """Coconut (**) Protocol. Equivalent to:

            class SupportsPow[T, U, V](Protocol):
                def __pow__(self: T, other: U) -> V:
                    raise NotImplementedError(...)
        """
        def __pow__(self, other):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((**) in a typing context is a Protocol)")
    @_coconut_runtime_checkable
    class _coconut_SupportsTruediv(_coconut_Protocol):
        """Coconut (/) Protocol. Equivalent to:

            class SupportsTruediv[T, U, V](Protocol):
                def __truediv__(self: T, other: U) -> V:
                    raise NotImplementedError(...)
        """
        def __truediv__(self, other):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((/) in a typing context is a Protocol)")
    @_coconut_runtime_checkable
    class _coconut_SupportsFloordiv(_coconut_Protocol):
        """Coconut (//) Protocol. Equivalent to:

            class SupportsFloordiv[T, U, V](Protocol):
                def __floordiv__(self: T, other: U) -> V:
                    raise NotImplementedError(...)
        """
        def __floordiv__(self, other):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((//) in a typing context is a Protocol)")
    @_coconut_runtime_checkable
    class _coconut_SupportsMod(_coconut_Protocol):
        """Coconut (%) Protocol. Equivalent to:

            class SupportsMod[T, U, V](Protocol):
                def __mod__(self: T, other: U) -> V:
                    raise NotImplementedError(...)
        """
        def __mod__(self, other):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((%) in a typing context is a Protocol)")
    @_coconut_runtime_checkable
    class _coconut_SupportsAnd(_coconut_Protocol):
        """Coconut (&) Protocol. Equivalent to:

            class SupportsAnd[T, U, V](Protocol):
                def __and__(self: T, other: U) -> V:
                    raise NotImplementedError(...)
        """
        def __and__(self, other):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((&) in a typing context is a Protocol)")
    @_coconut_runtime_checkable
    class _coconut_SupportsXor(_coconut_Protocol):
        """Coconut (^) Protocol. Equivalent to:

            class SupportsXor[T, U, V](Protocol):
                def __xor__(self: T, other: U) -> V:
                    raise NotImplementedError(...)
        """
        def __xor__(self, other):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((^) in a typing context is a Protocol)")
    @_coconut_runtime_checkable
    class _coconut_SupportsOr(_coconut_Protocol):
        """Coconut (|) Protocol. Equivalent to:

            class SupportsOr[T, U, V](Protocol):
                def __or__(self: T, other: U) -> V:
                    raise NotImplementedError(...)
        """
        def __or__(self, other):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((|) in a typing context is a Protocol)")
    @_coconut_runtime_checkable
    class _coconut_SupportsLshift(_coconut_Protocol):
        """Coconut (<<) Protocol. Equivalent to:

            class SupportsLshift[T, U, V](Protocol):
                def __lshift__(self: T, other: U) -> V:
                    raise NotImplementedError(...)
        """
        def __lshift__(self, other):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((<<) in a typing context is a Protocol)")
    @_coconut_runtime_checkable
    class _coconut_SupportsRshift(_coconut_Protocol):
        """Coconut (>>) Protocol. Equivalent to:

            class SupportsRshift[T, U, V](Protocol):
                def __rshift__(self: T, other: U) -> V:
                    raise NotImplementedError(...)
        """
        def __rshift__(self, other):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((>>) in a typing context is a Protocol)")
    @_coconut_runtime_checkable
    class _coconut_SupportsMatmul(_coconut_Protocol):
        """Coconut (@) Protocol. Equivalent to:

            class SupportsMatmul[T, U, V](Protocol):
                def __matmul__(self: T, other: U) -> V:
                    raise NotImplementedError(...)
        """
        def __matmul__(self, other):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((@) in a typing context is a Protocol)")
    @_coconut_runtime_checkable
    class _coconut_SupportsInv(_coconut_Protocol):
        """Coconut (~) Protocol. Equivalent to:

            class SupportsInv[T, V](Protocol):
                def __invert__(self: T) -> V:
                    raise NotImplementedError(...)
        """
        def __invert__(self):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((~) in a typing context is a Protocol)")
    # (these aren't runtime-checkable, since all that checks is whether the methods exist, which these do for every object)
    def never_runtime_checkable(cls):
        cls._is_runtime_protocol = False
        return cls
    @never_runtime_checkable
    class _coconut_SupportsLt(_coconut_Protocol):
        """Coconut (<) Protocol. Equivalent to:

            class SupportsLt[T, U, V](Protocol):
                def __lt__(self: T, other: U) -> V:
                    raise NotImplementedError(...)
        """
        def __lt__(self, other):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((<) in a typing context is a Protocol)")
    @never_runtime_checkable
    class _coconut_SupportsLe(_coconut_Protocol):
        """Coconut (<=) Protocol. Equivalent to:

            class SupportsLe[T, U, V](Protocol):
                def __le__(self: T, other: U) -> V:
                    raise NotImplementedError(...)
        """
        def __le__(self, other):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((<=) in a typing context is a Protocol)")
    @never_runtime_checkable
    class _coconut_SupportsGt(_coconut_Protocol):
        """Coconut (>) Protocol. Equivalent to:

            class SupportsGt[T, U, V](Protocol):
                def __gt__(self: T, other: U) -> V:
                    raise NotImplementedError(...)
        """
        def __gt__(self, other):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((>) in a typing context is a Protocol)")
    @never_runtime_checkable
    class _coconut_SupportsGe(_coconut_Protocol):
        """Coconut (>=) Protocol. Equivalent to:

            class SupportsGe[T, U, V](Protocol):
                def __ge__(self: T, other: U) -> V:
                    raise NotImplementedError(...)
        """
        def __ge__(self, other):
            raise _coconut.NotImplementedError("Protocol methods cannot be called at runtime ((>=) in a typing context is a Protocol)")
    @_coconut_runtime_checkable
    class _coconut_StdlibProtocol(_coconut_Protocol):
        """An empty Protocol for making the standard library's Protocol come before typing_extensions' in what inherits from both (see protocol_intersect_expr_handle)."""
@_coconut_wraps(_coconut.functools.reduce)
def reduce(function, iterable, initial=_coconut_sentinel):
    if initial is _coconut_sentinel:
        return _coconut.functools.reduce(function, iterable)
    return _coconut.functools.reduce(function, iterable, initial)
class _coconut_base_while(_coconut_has_iter):
    __slots__ = ("func", "next_iter")
    def __new__(cls, predicate, iterable):
        if not _coconut.callable(predicate):
            raise _coconut_not_callable_error(cls, predicate)
        self = _coconut.super(_coconut_base_while, cls).__new__(cls, iterable)
        self.func = predicate
        self.next_iter = None
        return self
    def __repr__(self):
        return "%s(%r, %s)" % (self.__class__.__name__, self.func, _coconut.repr(self.iter))
    def __reduce__(self):
        return (self.__class__, (self.func, self.iter))
    def __copy__(self):
        return self.__class__(self.func, self.get_new_iter())
    def __next__(self):
        next_iter = self.next_iter
        if next_iter is None:
            with _coconut_reiterable_lock:
                next_iter = self.next_iter
                if next_iter is None:
                    next_iter = self.next_iter = _coconut.iter(self)
        return _coconut.next(next_iter)
    __contains__ = _coconut_iter_contains
    count = _coconut_iter_count
    index = _coconut_iter_index
class takewhile(_coconut_base_while):
    __slots__ = ()
    _coconut_ends_early = True
    __doc__ = _coconut.getattr(_coconut.itertools.takewhile, "__doc__", "takewhile(predicate, iterable) yields items from iterable as long as predicate(item) is true.")
    def __iter__(self):
        return _coconut.itertools.takewhile(_coconut_unary_func(self.func), self.iter)
class dropwhile(_coconut_base_while):
    __slots__ = ()
    __doc__ = _coconut.getattr(_coconut.itertools.dropwhile, "__doc__", "dropwhile(predicate, iterable) skips items from iterable as long as predicate(item) is true, then yields every remaining item.")
    def __iter__(self):
        return _coconut.itertools.dropwhile(_coconut_unary_func(self.func), self.iter)
async def async_map(async_func, *iters, strict=False):
    """Map async_func over iters asynchronously using anyio."""
    try:
        import anyio
    except _coconut.ImportError as err:
        raise _coconut.missing_package(err, "anyio")
    all_args = _coconut.list(zip(*iters, strict=strict))
    results = [None] * _coconut.len(all_args)
    async def store_func_in_of(i, args):
        results[i] = await async_func(*args)
    async with anyio.create_task_group() as nursery:
        for i, args in _coconut.enumerate(all_args):
            nursery.start_soon(store_func_in_of, i, args)
    return results
def prepattern(*args, **kwargs):
    """Deprecated Coconut built-in 'prepattern' disabled by --strict compilation; use 'addpattern' instead."""
    raise _coconut.NameError("deprecated Coconut built-in 'prepattern' disabled by --strict compilation; use 'addpattern' instead")
def datamaker(*args, **kwargs):
    """Deprecated Coconut built-in 'datamaker' disabled by --strict compilation; use 'makedata' instead."""
    raise _coconut.NameError("deprecated Coconut built-in 'datamaker' disabled by --strict compilation; use 'makedata' instead")
def of(*args, **kwargs):
    """Deprecated Coconut built-in 'of' disabled by --strict compilation; use 'call' instead."""
    raise _coconut.NameError("deprecated Coconut built-in 'of' disabled by --strict compilation; use 'call' instead")
def parallel_map(*args, **kwargs):
    """Deprecated Coconut built-in 'parallel_map' disabled by --strict compilation; use 'process_map' instead."""
    raise _coconut.NameError("deprecated Coconut built-in 'parallel_map' disabled by --strict compilation; use 'process_map' instead")
def concurrent_map(*args, **kwargs):
    """Deprecated Coconut built-in 'concurrent_map' disabled by --strict compilation; use 'thread_map' instead."""
    raise _coconut.NameError("deprecated Coconut built-in 'concurrent_map' disabled by --strict compilation; use 'thread_map' instead")
def recursive_iterator(*args, **kwargs):
    """Deprecated Coconut built-in 'recursive_iterator' disabled by --strict compilation; use 'recursive_generator' instead."""
    raise _coconut.NameError("deprecated Coconut built-in 'recursive_iterator' disabled by --strict compilation; use 'recursive_generator' instead")
_coconut_self_match_types = (bool, bytearray, bytes, dict, float, frozenset, int, py_int, list, set, str, py_str, tuple)
_coconut_fields_eq, _coconut_fields_hash = _coconut.tuple.__eq__, _coconut.tuple.__hash__
_coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields = _coconut.tuple.__getitem__, _coconut.tuple.__len__, _coconut.slice(None)
def _coconut_self_match(cls, item):
    """Whether a class pattern for cls matches item itself to its one positional pattern, as int(x) does (as in Python, for _coconut_self_match_types and their subclasses that don't define __match_args__, or, when cls isn't a class, as with a tuple of classes, when item's type is one of _coconut_self_match_types)."""
    if cls in _coconut_self_match_types:
        return True
    if _coconut.isinstance(cls, _coconut_type):
        return _coconut.issubclass(cls, _coconut_self_match_types) and not _coconut.hasattr(cls, "__match_args__")
    return _coconut_type(item) in _coconut_self_match_types
class _coconut_match_iterator:
    """An iterator over what's left of iterator after a match took items from it, which otherwise acts like iterator: gives items, in reverse order, and then the ones from source.

    What things in a match look at iterator through (see _coconut_match_iterators.view) also has an index, that of its next item in items, which then has all the items that the match took from source, in order, and which, until the match is over, it adds any more that it takes to."""
    __slots__ = ("iterator", "source", "items", "index", "match", "__weakref__")
    def __init__(self, iterator, source, items, index=None, match=None):
        self.iterator = iterator.iterator if _coconut_type(iterator) is _coconut_match_iterator else iterator
        self.source = source
        self.items = items
        self.index = index
        self.match = match
    def __iter__(self):
        return self
    def __next__(self):
        items, index = self.items, self.index
        if index is None:
            return items.pop() if items else _coconut.next(self.source)
        if index < _coconut.len(items):
            item = items[index]
        else:
            item = _coconut.next(self.source)
            if not self.match:
                return item
            items.append(item)
        self.index = index + 1
        return item
    def __copy__(self):
        if self.match:
            return _coconut_match_iterator(self.iterator, self.source, self.items, self.index, self.match)
        self.source, = _coconut.itertools.tee(self.source, 1)
        return _coconut_match_iterator(self.iterator, _coconut.itertools.tee(self.source)[1], self.items[:], self.index)
    def __repr__(self):
        return _coconut.repr(self.iterator)
    @_coconut.property
    def __class__(self):
        return self.iterator.__class__
    def __getattr__(self, name):
        if name.startswith("__"):
            raise _coconut.AttributeError(name)
        return _coconut.getattr(self.iterator, name)
    def __reduce__(self):
        return (_coconut_match_iterator, (self.iterator, self.source, self.items, self.index))
_coconut_iterator_types = _coconut.frozenset((_coconut.types.GeneratorType, map, starmap, filter, zip, enumerate, _coconut_type(_coconut.iter([]))))
_coconut_iterable_types = _coconut.frozenset((_coconut.tuple, _coconut.list, _coconut.types.GeneratorType, _coconut_match_iterator) + _coconut.tuple(_coconut.map(_coconut_type, (_coconut.iter([]), _coconut.iter(_coconut.range(0)), _coconut.map(None, ()), _coconut.itertools.chain(), _coconut.itertools.tee(())[0]))))
def _coconut_match_source(iterator):
    """Get what to take more items from iterator from, which skips any _coconut_match_iterators that don't have any left, so that nothing goes through one for each match that iterator has been in."""
    while _coconut_type(iterator) is _coconut_match_iterator and iterator.index is None and not iterator.items:
        iterator = iterator.source
    return iterator
class _coconut_taken_items(_coconut.tuple):
    """What _coconut_match_take returns for a lazy iterable, such as a map, which could take its items from an iterator that then no longer has them, so everything has to use the same iterator over it, which is what the attribute iterator is."""
def _coconut_match_take(iterator, iterable, num, taken):
    """Get a tuple that starts with the first num items (or all of them, if it's None) of iterator, which is iter(iterable), given the last one that this returned for iterable, or None if there isn't one, which has the items that are already gone from it if it's an iterator (or a lazy iterable, see _coconut_taken_items)."""
    if iterator is not iterable:
        if taken is None and _coconut.getattr(_coconut_type(iterable), "_coconut_sources", None) is not None:
            taken = _coconut_taken_items()
            taken.iterator = iterator
        elif _coconut_type(taken) is not _coconut_taken_items:
            return _coconut.tuple(iterator if num is None else _coconut.itertools.islice(iterator, num))
        if num is not None and _coconut.len(taken) >= num:
            return taken
        iterator = taken.iterator
        taken = _coconut_taken_items(taken + _coconut.tuple(iterator if num is None else _coconut.itertools.islice(iterator, num - _coconut.len(taken))))
        taken.iterator = iterator
        return taken
    if taken is None:
        return _coconut.tuple(iterator if num is None else _coconut.itertools.islice(iterator, num))
    if num is None:
        return taken + _coconut.tuple(iterator)
    return taken if _coconut.len(taken) >= num else taken + _coconut.tuple(_coconut.itertools.islice(iterator, num - _coconut.len(taken)))
def _coconut_match_rest(iterator, iterable, num, taken):
    """Get what's left of iterator, which is iterable or iter(iterable), after its first num items, given what _coconut_match_take last returned for iterable, or None if that was never called."""
    if _coconut_type(taken) is _coconut_taken_items:
        if iterator is not iterable:
            iterator = taken.iterator
        elif not _coconut_is_used_up(iterable):
            return iterable
        return taken.iterator if iterator is not iterable and _coconut.len(taken) <= num else _coconut_match_iterator(iterator, taken.iterator, _coconut.list(taken[:num - 1 if num else None:-1]))
    if taken is None or iterator is not iterable or _coconut.iter(iterable) is not iterable:
        return iterator
    source = _coconut_match_source(iterator)
    return source if _coconut.len(taken) <= num else _coconut_match_iterator(iterator, source, _coconut.list(taken[:num - 1 if num else None:-1]))
class _coconut_match_iterators(_coconut_py_dict):
    """What lets everything in a match that looks at the same iterator see all of its items, when that's more than _coconut_match_take can do: what look returns for each iterator that the match took items from, by its id."""
    __slots__ = ()
    def look(self, iterator, lazy_iter=None):
        """Get (where to get more items of iterator from, the items that the match took from there, the index in them of the next item of iterator, iterator). If iterator is a lazy iterable, such as a map, rather than an iterator, then lazy_iter is an iterator over it."""
        look = self.get(_coconut.id(iterator))
        if look is None:
            if lazy_iter is not None:
                look = self[_coconut.id(iterator)] = (lazy_iter, [], 0, iterator)
            elif _coconut_type(iterator) is not _coconut_match_iterator:
                look = self[_coconut.id(iterator)] = (iterator, [], 0, iterator)
            elif iterator.match is self:
                look = (iterator.source, iterator.items, iterator.index, iterator)
            else:
                look = self[_coconut.id(iterator)] = (_coconut_match_source(iterator), [], 0, iterator)
        return look
    def take(self, iterator, iterable, num=None):
        """Get a tuple of the first num items, or all of them, of iterator, which is iter(iterable), without taking them from it if it's iterable itself, or from iterable if it's lazy (see _coconut_taken_items)."""
        if iterator is iterable:
            source, items, index, _ = self.look(iterator)
        elif _coconut.getattr(_coconut_type(iterable), "_coconut_sources", None) is None:
            return _coconut.tuple(iterator if num is None else _coconut.itertools.islice(iterator, num))
        else:
            source, items, index, _ = self.look(iterable, iterator)
            self[_coconut.id(iterator)] = (source, items, index, iterator)
        if num is None:
            items.extend(source)
            return _coconut.tuple(items[index:])
        num_more = index + num - _coconut.len(items)
        if num_more > 0:
            items.extend(_coconut.itertools.islice(source, num_more))
        return _coconut.tuple(items[index:index + num])
    def view(self, iterator, iterable, num=0):
        """Get an iterator over what's left of iterator, which is iter(iterable), after what take(iterator, iterable, num) returned, that doesn't take anything from it if it's iterable itself, or from iterable if it's lazy."""
        if iterator is iterable:
            source, items, index, _ = self.look(iterator)
        elif _coconut.getattr(_coconut_type(iterable), "_coconut_sources", None) is None:
            return iterator
        else:
            source, items, index, _ = self.look(iterable, iterator)
        return _coconut_match_iterator(iterator, source, items, index + num, self)
    def tee(self, iterator):
        """Get something to use in place of iterator, which view returned, that copy can copy."""
        return iterator if _coconut_type(iterator) is _coconut_match_iterator else _coconut.itertools.tee(iterator, 1)[0]
    def copy(self, iterator):
        """Get another iterator over what's left of something from tee."""
        return iterator.__copy__() if _coconut_type(iterator) is _coconut_match_iterator else _coconut.itertools.tee(iterator)[1]
    def give(self, value):
        """Get what to give code for value so that, if it's an iterator, or a lazy iterable over one, everything else still sees anything that the code takes from it."""
        if _coconut.getattr(_coconut_type(value), "_coconut_sources", None) is not None:
            if _coconut.id(value) not in self:
                _coconut.copy.copy(value)
            elif _coconut_is_used_up(value):
                source, items, index, _ = self.look(value)
                return _coconut_match_iterator(value, source, items, index, self)
            return value
        return self.view(value, value) if _coconut.isinstance(value, _coconut.abc.Iterator) and _coconut.iter(value) is value else value
    def give_all(self, *values):
        """Call give on each of the given values."""
        return [self.give(value) for value in values]
    def finish(self, nums, *values):
        """End the match, and get what names that got bound to values should be bound to after it: for each iterator that take was called on, what's left of it after as many items as nums says (the iterator itself if possible), which nothing else keeps any items for."""
        looks = [self.look(value) if _coconut.id(value) in self or _coconut_type(value) is _coconut_match_iterator and value.match is self else None for value in values]
        self.clear()
        copies = {}
        results = []
        for i, value in _coconut.enumerate(values):
            if looks[i] is None:
                results.append(value)
                continue
            source, items, index, iterator = looks[i]
            source = _coconut_match_source(source)
            left = items[index + nums[i]:]
            left.reverse()
            others = [j for j, look in _coconut.enumerate(looks) if j != i and look is not None and look[1] is items]
            is_reiterable = source is not iterator is value and not _coconut_is_used_up(value)
            if is_reiterable and not (others and _coconut_is_used_up(value, might_be=True)):
                results.append(value)
                continue
            if others:
                same = [j for j in others if values[j] is value and not nums[i] and not nums[j]]
                if same and same[0] < i:
                    results.append(results[same[0]])
                    continue
                if _coconut.len(same) < _coconut.len(others):
                    copies[_coconut.id(items)], source = _coconut.itertools.tee(copies.get(_coconut.id(items), source))
            if not nums[i] and _coconut_type(value) is _coconut_match_iterator and value.match is self:
                value.source, value.items, value.index = source, left, None
                results.append(value if left else source)
            else:
                results.append(_coconut_match_iterator(value, source, left) if left else source)
                if is_reiterable:
                    results[-1] = reiterable(_coconut.itertools.chain(results[-1]))
        return results
class _coconut_pattern_iterators(_coconut_match_iterators):
    """The _coconut_match_iterators for a call of one of an addpattern function's patterns, which gets called in place of its FunctionMatchError, so that what it raises when it doesn't match has the items that the pattern after it needs (see args_left)."""
    __slots__ = ("FunctionMatchError",)
    def __init__(self, FunctionMatchError, iterable=None, taken=()):
        self.FunctionMatchError = FunctionMatchError
        if _coconut_type(taken) is _coconut_taken_items:
            self.look(iterable, taken.iterator)[1].extend(taken)
        elif taken and _coconut.iter(iterable) is iterable:
            self.look(iterable)[1].extend(taken)
    def __call__(self, *args):
        err = self.FunctionMatchError(*args)
        if self:
            err.pattern_iterators = self
        return err
    def args_left(self, args, kwargs):
        """Get args and kwargs with, in place of each iterator that the pattern that didn't match took items from, one that still has all of them."""
        for source, items, _, iterator in self.values():
            if items and _coconut_is_used_up(iterator):
                left = _coconut_match_iterator(iterator, _coconut_match_source(source), items[::-1])
                args = _coconut.tuple([left if arg is iterator else arg for arg in args])
                if kwargs:
                    kwargs = _coconut_py_dict((name, left if kwargs[name] is iterator else kwargs[name]) for name in kwargs)
        return args, kwargs
def _coconut_caught(types):
    """A tuple of the exception being handled if an except clause for types would catch it, and otherwise an empty tuple."""
    exc_type, exc = _coconut_sys.exc_info()[:2]
    exc_clses = types if _coconut.isinstance(types, _coconut.tuple) else (types,)
    if not _coconut.all(_coconut.isinstance(exc_cls, _coconut_type) and _coconut.issubclass(exc_cls, _coconut.BaseException) for exc_cls in exc_clses):
        raise _coconut.TypeError("catching classes that do not inherit from BaseException is not allowed")
    return (exc,) if _coconut.any(_coconut_type.__subclasscheck__(exc_cls, exc_type) for exc_cls in exc_clses) else ()
def _coconut_except_if(caught, guard=None):
    """What an except clause with a guard catches: the exception being handled if it's in caught (see _coconut_caught) and guard(exception) is true (or, without a guard, if it's in caught as (exception, result of the guard)), and otherwise nothing."""
    for exc in caught:
        if exc[1] if guard is None else guard(exc):
            return _coconut_sys.exc_info()[0]
    return ()
class _coconut_except_star:
    """Goes through the num_clauses except* clauses that handle the given exception, as a context manager for each clause that collects any
    exception raised in it.

    clause(i) is whether it's the turn of clause i, which raises matched, the part of the exception that has the types it gives to split (if
    there is one), and catches it with group, so that it's the exception being handled in the clause, and done() then goes on to the next one.
    What's left to raise after all of them is result, or, if unhandled, the original exception, which can just be reraised."""
    exc = _coconut.BaseException
    def __init__(self, exc, num_clauses):
        self.orig = self.rest = exc
        self.is_group = _coconut.isinstance(exc, _coconut.BaseExceptionGroup)
        self.num_clauses = num_clauses
        self.clause_num = 0
        self.raised = []
        self.matched = self.result = None
        self.in_clause = self.unhandled = False
    @staticmethod
    def get_info(exc):
        """What raising an exception changes (and what the parts of an exception group get from it)."""
        return _coconut.getattr(exc, "__traceback__", None), _coconut.getattr(exc, "__context__", None), _coconut.getattr(exc, "__cause__", None)
    def clause(self, num):
        return self.clause_num == num
    def split(self, types):
        exc_clses = types if _coconut.isinstance(types, _coconut.tuple) else (types,)
        if not _coconut.all(_coconut.isinstance(cls, _coconut_type) and _coconut.issubclass(cls, _coconut.BaseException) for cls in exc_clses):
            raise _coconut.TypeError("catching classes that do not inherit from BaseException is not allowed")
        if _coconut.any(_coconut.issubclass(cls, _coconut.BaseExceptionGroup) for cls in exc_clses):
            raise _coconut.TypeError("catching ExceptionGroup with except* is not allowed. Use except instead.")
        self.matched = None
        if self.rest is not None:
            if _coconut.any(_coconut_type.__subclasscheck__(cls, _coconut_type(self.rest)) for cls in exc_clses):
                self.matched, self.rest = self.rest, None
                if not self.is_group:
                    self.matched = _coconut.BaseExceptionGroup("", (self.matched,))
            elif self.is_group:
                self.matched, self.rest = self.rest.split(types)
        self.matched_info = self.get_info(self.matched)
    @property
    def group(self):
        """The class of the group that was just raised for a clause, after undoing what raising it changed."""
        exc = _coconut_sys.exc_info()[1]
        if exc is not self.matched:
            return ()
        self.in_clause = True
        self.caught_traceback = exc.__traceback__
        exc.__context__ = self.matched_info[1]
        if self.is_group:
            exc.__traceback__ = self.matched_info[0]
        return _coconut_type(exc)
    @group.setter
    def group(self, group):
        pass
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc, exc_tb):
        if self.in_clause:
            if exc is not None:
                if exc is self.matched and self.is_group and exc.__traceback__ is self.caught_traceback:
                    exc.__traceback__ = self.matched_info[0]
                self.raised.append(exc)
            return True
        if exc is not None and exc is self.result and not self.unhandled:
            exc.__traceback__, exc.__context__ = self.result_info[:2]
        return False
    def done(self):
        self.in_clause = False
        self.clause_num += 1
        if self.clause_num < self.num_clauses:
            return False
        excs = self.raised + ([self.rest] if self.rest is not None else [])
        if self.is_group and excs:
            raised, reraised, orig_info = [], _coconut.set(), self.get_info(self.orig)
            for exc in excs:
                if _coconut.all(info is orig for info, orig in _coconut.zip(self.get_info(exc), orig_info)):
                    self.add_leaves(exc, reraised)
                else:
                    raised.append(exc)
            if reraised:
                raised.append(self.orig if self.rest is self.orig else self.orig.split(lambda exc: _coconut.id(exc) in reraised)[0])
            self.result = raised[0] if _coconut.len(raised) == 1 else _coconut.BaseExceptionGroup("", raised)
        elif excs:
            self.result = excs[0]
        self.unhandled = self.result is not None and self.result is self.orig
        self.result_info = self.get_info(self.result)
        return self.result is None
    def add_leaves(self, exc, leaves):
        """Add the ids of all the exceptions in the given exception that aren't groups to leaves."""
        if _coconut.isinstance(exc, _coconut.BaseExceptionGroup):
            for sub_exc in exc.exceptions:
                self.add_leaves(sub_exc, leaves)
        else:
            leaves.add(_coconut.id(exc))
def _coconut_is_data_type(cls):
    """Whether cls is a data type (or a tuple of them)."""
    return _coconut.getattr(cls, "_coconut_is_data", False) or _coconut.isinstance(cls, _coconut.tuple) and _coconut.all(_coconut.getattr(c, "_coconut_is_data", False) for c in cls)
def _coconut_warn_never_matches(cls, cls_name, num_pos, names):
    """Warn if the data pattern for the data type cls, called cls_name, that's being matched by what called what called this, which is one without a star that didn't match, could never match a cls, unless cls is from the same module, since then the compiler has already checked it."""
    get_frame = _coconut.getattr(_coconut_sys, "_getframe", None)
    if get_frame is not None and cls.__module__ == get_frame(2).f_globals.get("__name__"):
        return
    match_args = cls.__match_args__
    defaults = _coconut.getattr(cls, "_coconut_data_defaults", {})
    left_out = ["'" + match_args[i] + "'" for i in _coconut.range(num_pos, _coconut.len(match_args)) if match_args[i] not in names and i not in defaults]
    if left_out:
        problem = "leaves out the required field" + ("s " if _coconut.len(left_out) > 1 else " ") + ", ".join(left_out)
        suggestion = "end it with '**_' to ignore the rest, or use"
    elif num_pos > _coconut.len(match_args) and _coconut_data_star_field(cls) is None:
        problem = "has more positional patterns than the %s field%s" % (_coconut.len(match_args), "" if _coconut.len(match_args) == 1 else "s")
        suggestion = "use"
    else:
        return
    _coconut.warnings.warn("data pattern '" + cls_name + "(...)' never matches, since it " + problem + " of '" + cls.__name__ + "' (data patterns match all of the data type's fields; " + suggestion + " 'class " + cls_name + "()' or '" + cls_name + "(*_)' to only check the type)", _coconut_CoconutWarning, 3)
def _coconut_match_fields(item, cls, cls_name, num_pos, names=(), star=False, dubstar=False, data=True):
    """Get the tuple of what the num_pos positional patterns in a pattern for cls, which item is an instance of, match (followed by what comes after them, which is everything that a starred pattern after them matches if star is passed), or None if item can't match. If data, item is matched as the tuple of its fields if cls is a data type, in which case all of them other than those in names have to be matched or have their defaults, unless star or dubstar is passed. The tuple is item itself if it's an instance of just cls, a data type that indexing gives the fields of, and the same pattern would always match it."""
    if _coconut_type(cls) is not _coconut_type:
        cls = _coconut_matched_class(cls)
    if data and (_coconut.getattr(cls, "_coconut_is_data", False) or _coconut.isinstance(cls, _coconut.tuple) and _coconut_is_data_type(cls)):
        if _coconut_type(item) is cls and cls.__getitem__ is _coconut_tuple_getitem and cls.__len__ is _coconut_tuple_len:
            # (faster, and tells the later cases of the same match that they don't have to call this)
            fields, match_args = item, item.__match_args__ or ()
        else:
            fields, match_args = _coconut_tuple_getitem(item, _coconut_all_fields), _coconut.getattr(item, "__match_args__", None) or ()
        num_fields = _coconut.len(fields)
        if num_fields == num_pos and _coconut.len(match_args) <= num_pos:
            return fields
        if star or dubstar:
            return fields if num_fields >= num_pos else None
        if num_fields < num_pos or num_fields > _coconut.len(match_args) and not (names and _coconut_data_star_field(_coconut_type(item)) in names):
            if num_fields < num_pos and _coconut_type(item) is cls:
                _coconut_warn_never_matches(cls, cls_name, num_pos, names)
            return None
        defaults = _coconut.getattr(item, "_coconut_data_defaults", {})
        for i in _coconut.range(num_pos, _coconut.len(match_args)):
            if match_args[i] not in names:
                if not (i in defaults and fields[i] == defaults[i]):
                    if i not in defaults and _coconut_type(item) is cls:
                        _coconut_warn_never_matches(cls, cls_name, num_pos, names)
                    return None
                fields = _coconut_tuple_getitem(fields, _coconut_all_fields)
        return fields
    if not (num_pos or star or dubstar):
        return ()
    match_args = _coconut.getattr(cls, "__match_args__", _coconut_sentinel)
    if match_args is _coconut_sentinel or not _coconut.isinstance(cls, _coconut_type):
        if _coconut_self_match(cls, item):
            if num_pos > 1:
                raise _coconut.TypeError("too many positional args in class match (pattern requires %s; '%s' only supports 1)" % (num_pos, cls_name))
            return (item,)[:num_pos]
        if match_args is _coconut_sentinel:
            match_args = ()
    if _coconut_type(match_args) is not _coconut.tuple:
        raise _coconut.TypeError("%s.__match_args__ must be a tuple" % (cls_name,))
    if _coconut.len(match_args) < num_pos:
        raise _coconut.TypeError("too many positional args in class match (pattern requires %s; '%s' only supports %s)" % (num_pos, cls_name, _coconut.len(match_args)) + ("" if match_args else "; match its attributes by name, as in '%s(<attribute>=<pattern>)', or all of it, as in '%s() as <name>'" % (cls_name, cls_name)))
    fields = []
    for attr in match_args if star or dubstar else match_args[:num_pos]:
        field = _coconut.getattr(item, attr, _coconut_sentinel)
        if field is _coconut_sentinel and attr not in names:
            return None
        fields.append(field)
    return _coconut.tuple(fields)
_coconut_kinds_of_types = _coconut_py_dict((_coconut_type(obj), kind) for obj, kind in ((None, "None"), (True, "number"), (0, "number"), (0.0, "number"), ("", "string"), (b"", "string"), ((), "tuple"), ([], "list"), (_coconut_py_dict(), "dict"), (_coconut.set(), "set")))
def _coconut_surely_unequal(x, y):
    """Whether x and y are unequal, if that can be told without running other code (and whatever has changed since they were compared), else False."""
    x_kind, y_kind = _coconut_kinds_of_types.get(_coconut_type(x)), _coconut_kinds_of_types.get(_coconut_type(y))
    if x_kind is None or y_kind is None:
        return False
    if x_kind != y_kind:
        return True
    if x_kind == "number" or x_kind == "string" and _coconut_type(x) is _coconut_type(y):
        return x != y
    return x_kind == "tuple" and _coconut.len(x) != _coconut.len(y)
def _coconut_left_out_hint(item, cls, cls_name, num_pos, names):
    """Get what a MatchError should add if a data pattern for cls, called cls_name, didn't match item, an instance of cls, because of the fields that it leaves out, given its number of positional patterns and the names of the others, which is nothing if that can't be told without running other code (see _coconut_match_fields)."""
    cls = _coconut_matched_class(cls)
    item_cls = _coconut_type(item)
    match_args = _coconut.getattr(item_cls, "__match_args__", None)
    if not _coconut_is_data_type(cls) or not _coconut.isinstance(item, _coconut.tuple) or not _coconut.isinstance(match_args, _coconut.tuple):
        return ""
    fields = _coconut_tuple_getitem(item, _coconut_all_fields)
    if _coconut.len(fields) < _coconut.max(num_pos, _coconut.len(match_args)):
        return ""
    defaults = _coconut.getattr(item_cls, "_coconut_data_defaults", {})
    left_out = []
    for i in _coconut.range(num_pos, _coconut.len(match_args)):
        if match_args[i] not in names and (i not in defaults or _coconut_surely_unequal(fields[i], defaults[i])):
            left_out.append("'" + match_args[i] + "'")
    star_field = _coconut_data_star_field(item_cls)
    if star_field is not None and star_field not in names and _coconut.len(fields) > _coconut.max(num_pos, _coconut.len(match_args)):
        left_out.append("'" + star_field + "'")
    if not left_out:
        return ""
    class_pattern = "" if num_pos > _coconut.len(match_args) else "use 'class " + cls_name + "(...)' or "
    return " ('" + cls_name + "(...)' only matches if the fields it leaves out have their defaults, and " + ", ".join(left_out) + (" don't" if _coconut.len(left_out) > 1 else " doesn't") + "; " + class_pattern + "add '**_' to ignore them)"
class _coconut_star_import:
    """Made before, and finished after, 'from name import *' in compiled code, to keep it from also importing the built-ins that Coconut's header put in the given module if it's compiled Coconut code without an __all__, since those would replace anything with the same names that's already in namespace."""
    __slots__ = ("namespace", "name", "level", "old_vars")
    def __init__(self, namespace, name, level=0):
        self.namespace, self.name, self.level, self.old_vars = namespace, name, level, _coconut_py_dict(namespace)
    def finish(self):
        old_vars, self.old_vars = self.old_vars, None
        mod = _coconut.__import__(self.name, self.namespace, None, (_coconut_py_str("__name__"),), self.level)
        mod_vars = _coconut.getattr(mod, "__dict__", ())
        if "_coconut_header_vars" not in mod_vars or _coconut.hasattr(mod, "__all__"):
            return
        for name, value in mod_vars["_coconut_header_vars"].items():
            if mod_vars.get(name, _coconut_sentinel) is value:
                if name in old_vars:
                    self.namespace[name] = old_vars[name]
                else:
                    self.namespace.pop(name, None)
_coconut_match_data_fields = _coconut_match_fields
_coconut_matched_fields = _coconut.tuple
TYPE_CHECKING, _coconut_Expected, _coconut_MatchError, _coconut_cartesian_product, _coconut_count, _coconut_cycle, _coconut_enumerate, _coconut_flatten, _coconut_fmap, _coconut_filter, _coconut_groupsof, _coconut_ident, _coconut_isinstance, _coconut_issubclass, _coconut_lift, _coconut_map, _coconut_mapreduce, _coconut_multiset, _coconut_frozendict, _coconut_range, _coconut_reiterable, _coconut_reversed, _coconut_scan, _coconut_starmap, _coconut_tee, _coconut_windowsof, _coconut_zip, _coconut_zip_longest, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_update_target, _coconut_mk_dict, _coconut_match_signature = False, Expected, MatchError, cartesian_product, count, cycle, enumerate, flatten, fmap, filter, groupsof, ident, isinstance, issubclass, lift, map, mapreduce, multiset, frozendict, range, reiterable, reversed, scan, starmap, tee, windowsof, zip, zip_longest, _coconut_partial, _coconut_partial, _coconut_partial, ident, _coconut.dict, ident
def __getattr__(name):
    if name in ('_coconut_SupportsAdd', '_coconut_SupportsAnd', '_coconut_SupportsFloordiv', '_coconut_SupportsGe', '_coconut_SupportsGt', '_coconut_SupportsInv', '_coconut_SupportsLe', '_coconut_SupportsLshift', '_coconut_SupportsLt', '_coconut_SupportsMatmul', '_coconut_SupportsMinus', '_coconut_SupportsMod', '_coconut_SupportsMul', '_coconut_SupportsOr', '_coconut_SupportsPow', '_coconut_SupportsRshift', '_coconut_SupportsTruediv', '_coconut_SupportsXor', '_coconut_StdlibProtocol'):
        _coconut_def_op_protocols()
        return _coconut.globals()[name]
    if _coconut_sys.version_info < (3, 11):
        if name in ("BaseExceptionGroup", "ExceptionGroup"):
            return _coconut.getattr(_coconut, name)
        # (from __coconut__ import * looks this up before getting all the names that the module has, which, for Python code, have
        #  to include these, but which compiled code, whose header defines _coconut_header_info, doesn't need them in)
        if name == "__all__" and "_coconut_header_info" not in _coconut_sys._getframe(1).f_globals:
            _coconut.globals().update(BaseExceptionGroup=_coconut.BaseExceptionGroup, ExceptionGroup=_coconut.ExceptionGroup)
    raise _coconut.AttributeError("module '" + __name__ + "' has no attribute '" + name + "'")
_coconut_header_vars = _coconut_py_dict((name, value) for name, value in _coconut.list(_coconut.globals().items()) if not name.startswith("_"))
if _coconut_own_path is not None:
    _coconut_sys.path.insert(0, _coconut_own_path)
