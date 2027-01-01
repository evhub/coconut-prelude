#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9b2187f2

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Control/Exception/Context.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Exception.Context: annotations on exceptions, and catching
exceptions along with them.

An exception carries its context as Python 3.11's notes (which Python
shows in tracebacks, and which this sets on older versions too), so a
context is never lost by catching an exception and throwing it again:

    annotateIO(ErrorAnnotation("while reading " + path), action)

Python records the exception that was being handled when another was raised
itself (see whileHandling). Since the context is part of the exception
object, throwing the same object twice adds to the same context.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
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

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.base.instances import defines  #19 (line in Coconut source)
from prelude.base.instances import method  #19 (line in Coconut source)
from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.classes import mappend  #20 (line in Coconut source)
from prelude.base.show import show  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.Control.Exception import SomeException  #23 (line in Coconut source)
from prelude.Control.Exception import throwIO  #23 (line in Coconut source)
from prelude.Control.Exception import try_  #23 (line in Coconut source)
from prelude.Control.Exception import displayException  #23 (line in Coconut source)
from prelude.Control.Exception import _catch_just  #23 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def displayExceptionAnnotation(ann: T.Any) -> str:  #32 (line in Coconut source)
    """
    class Typeable a => ExceptionAnnotation a where
        displayExceptionAnnotation :: a -> String
    -- anything can be an annotation; a __displayExceptionAnnotation__ method
    --  overrides how it's displayed (by default, a str as it is and other
    --  values with show)
    """  #39 (line in Coconut source)
    if (defines)(ann, "__displayExceptionAnnotation__"):  #42 (line in Coconut source)
        return _coconut_tail_call_of(method(ann, "__displayExceptionAnnotation__"))()  #41 (line in Coconut source)
    if (_coconut.isinstance)(ann, str):  #43 (line in Coconut source)
        return ann  #43 (line in Coconut source)
    return _coconut_tail_call_of(show)(ann)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayExceptionAnnotation)  #32 (line in Coconut source)


class ErrorAnnotation(_coconut.NamedTuple("ErrorAnnotation", [("message", 'str')])):  #48 (line in Coconut source)
    """An annotation that's a message."""  #49 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('message',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        message: str  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

    def __displayExceptionAnnotation__(self) -> str:  #50 (line in Coconut source)
        return self.message  #50 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #50 (line in Coconut source)

class ExceptionContext(_coconut.NamedTuple("ExceptionContext", [("annotations", 'T.Tuple[T.Any, ...]')])):  #53 (line in Coconut source)
    """
    data ExceptionContext
    -- the annotations on an exception, newest first; a Monoid
    """  #57 (line in Coconut source)

    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('annotations',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        annotations: T.Tuple[T.Any, ...]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (annotations,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    def __new__(cls, annotations: T.Tuple[T.Any, ...]=()):  #53 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (annotations,))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #53 (line in Coconut source)
        _field_defaults = {"annotations": __new__.__defaults__[0]}  #53 (line in Coconut source)

    def __mappend__(self, other: ExceptionContext) -> ExceptionContext:  #59 (line in Coconut source)
        return ExceptionContext(self.annotations + other.annotations)  #60 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    def __mempty__() -> ExceptionContext:  #63 (line in Coconut source)
        return ExceptionContext()  #63 (line in Coconut source)


    #: emptyExceptionContext :: ExceptionContext

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('annotations',))  #63 (line in Coconut source)

emptyExceptionContext = ExceptionContext()  #67 (line in Coconut source)


def addExceptionAnnotation(ann: T.Any, context: ExceptionContext) -> ExceptionContext:  #70 (line in Coconut source)
    """
    addExceptionAnnotation :: ExceptionAnnotation a => a -> ExceptionContext -> ExceptionContext
    """  #73 (line in Coconut source)
    return ExceptionContext((ann,) + context.annotations)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addExceptionAnnotation)  #70 (line in Coconut source)


def getExceptionAnnotations(tp: type, context: ExceptionContext) -> T.List[T.Any]:  #77 (line in Coconut source)
    """
    getExceptionAnnotations :: ExceptionAnnotation a => ExceptionContext -> [a]
    -- the annotations of type tp
    """  #81 (line in Coconut source)
    return [ann for ann in context.annotations if (isinstance)(ann, tp)]  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getExceptionAnnotations)  #77 (line in Coconut source)


def getAllExceptionAnnotations(context: ExceptionContext) -> T.List[T.Any]:  #85 (line in Coconut source)
    """
    getAllExceptionAnnotations :: ExceptionContext -> [SomeExceptionAnnotation]
    """  #88 (line in Coconut source)
    return list(context.annotations)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAllExceptionAnnotations)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def mergeExceptionContext(x: ExceptionContext, y: ExceptionContext) -> ExceptionContext:  #92 (line in Coconut source)
    """
    mergeExceptionContext :: ExceptionContext -> ExceptionContext -> ExceptionContext
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(x.__mappend__)(y)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeExceptionContext)  #92 (line in Coconut source)


def displayExceptionContext(context: ExceptionContext) -> str:  #99 (line in Coconut source)
    """
    displayExceptionContext :: ExceptionContext -> String
    """  #102 (line in Coconut source)
    return "\n".join([displayExceptionAnnotation(ann) for ann in context.annotations])  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayExceptionContext)  #99 (line in Coconut source)


def someExceptionContext(exc: BaseException) -> ExceptionContext:  #106 (line in Coconut source)
    """
    someExceptionContext :: SomeException -> ExceptionContext
    -- notes that were added with Python's add_note count as annotations
    """  #110 (line in Coconut source)
    return (lambda attrs: ExceptionContext(  #111 (line in Coconut source)
        attrs.get("_annotations", ()) + tuple(  #112 (line in Coconut source)
            (note  #113 (line in Coconut source)
            for note in reversed(attrs.get("__notes__", ()))  #114 (line in Coconut source)
            if note not in attrs.get("_annotation_notes", ())))))(  #115 (line in Coconut source)
        vars(exc))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someExceptionContext)  #106 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", bound='BaseException', infer_variance=True)  #120 (line in Coconut source)

def addExceptionContext(ann: T.Any, exc: _coconut_typevar_E_0) -> _coconut_typevar_E_0:  #120 (line in Coconut source)
    """
    addExceptionContext :: ExceptionAnnotation a => a -> SomeException -> SomeException
    -- adds ann to exc itself, and returns it
    """  #124 (line in Coconut source)
    attrs = vars(exc)  #125 (line in Coconut source)
    note = displayExceptionAnnotation(ann)  #126 (line in Coconut source)
    attrs.update(_annotations=(ann,) + attrs.get("_annotations", ()), _annotation_notes=(note,) + attrs.get("_annotation_notes", ()), __notes__=attrs.get("__notes__", []) + [note,])  # NOQA (an exception's context is part of the exception)  #127 (line in Coconut source)
    return exc  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addExceptionContext)  #120 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def annotateIO(ann: T.Any, io: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #135 (line in Coconut source)
    """
    annotateIO :: ExceptionAnnotation e => e -> IO a -> IO a
    -- adds ann to any exception that io raises
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_lambda_partial(_catch_just, Just, io, lambda e: throwIO(addExceptionContext(ann, e))))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotateIO)  #135 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #143 (line in Coconut source)
if TYPE_CHECKING:  #143 (line in Coconut source)
    class _coconut_data_fields_ExceptionWithContext(_coconut.typing.Tuple['ExceptionContext', '_coconut_typevar_E_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_1]):  #143 (line in Coconut source)
        __match_args__ = ('context', 'exception')  #143 (line in Coconut source)
        def __new__(cls, context: 'ExceptionContext', exception: '_coconut_typevar_E_1'):  #143 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #143 (line in Coconut source)
        @_coconut.property  #143 (line in Coconut source)
        def context(self) -> 'ExceptionContext':  #143 (line in Coconut source)
            raise _coconut.NotImplementedError()  #143 (line in Coconut source)
        @_coconut.property  #143 (line in Coconut source)
        def exception(self) -> '_coconut_typevar_E_1':  #143 (line in Coconut source)
            raise _coconut.NotImplementedError()  #143 (line in Coconut source)
else:  #143 (line in Coconut source)
    class _coconut_data_fields_ExceptionWithContext(_coconut.NamedTuple("ExceptionWithContext", [("context", 'ExceptionContext'), ("exception", '_coconut_typevar_E_1')]), _coconut.typing.Generic[_coconut_typevar_E_1]):  #143 (line in Coconut source)
        __slots__ = ()  #143 (line in Coconut source)
class ExceptionWithContext(_coconut_data_fields_ExceptionWithContext[_coconut_typevar_E_1], _coconut.typing.Generic[_coconut_typevar_E_1]):  #143 (line in Coconut source)
    """
    data ExceptionWithContext a = ExceptionWithContext ExceptionContext a
    """  #146 (line in Coconut source)


    __slots__ = ()  #143 (line in Coconut source)
    _coconut_is_data = True  #143 (line in Coconut source)
    __match_args__ = ('context', 'exception')  #143 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #143 (line in Coconut source)
    def __eq__(self, other):  #143 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #143 (line in Coconut source)
    def __hash__(self):  #143 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        context: ExceptionContext  #143 (line in Coconut source)
        exception: _coconut_typevar_E_1  #143 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #143 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #143 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #143 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #143 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #143 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #143 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (context, exception,) = _coconut.data_field_getters(2)  #143 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #143 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('context', 'exception'))  #143 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def tryWithContext(  #149 (line in Coconut source)
    action: IO[_coconut_typevar_A_1],  #150 (line in Coconut source)
    exc_type: T.Any=SomeException  #151 (line in Coconut source)
    ) -> IO[Either[ExceptionWithContext[T.Any], _coconut_typevar_A_1]]:  #152 (line in Coconut source)
    """
    tryWithContext :: Exception e => IO a -> IO (Either (ExceptionWithContext e) a)
    -- try, which also returns the context of the exception
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_add_context, try_(action, exc_type))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryWithContext)  #149 (line in Coconut source)


if TYPE_CHECKING:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def _add_context(result: Either[T.Any, T.Any]) -> Either[T.Any, T.Any]:  #160 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #162 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #162 (line in Coconut source)
            return Left(ExceptionWithContext(someExceptionContext(e), e))  #162 (line in Coconut source)
        return result  #163 (line in Coconut source)


else:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    @_coconut_match_params('0 result', {"result": 'Either[T.Any, T.Any]', "return": 'Either[T.Any, T.Any]'})  #160 (line in Coconut source)
    def _add_context(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #160 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
        if not _coconut_match_check_0:  #162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #162 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #162 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_1[0]  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_0 = True  #162 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #162 (line in Coconut source)
                        _coconut_match_check_0 = None  #162 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Left, 'Left', 1, ())  #162 (line in Coconut source)
            if _coconut_match_check_0:  #162 (line in Coconut source)
                e = _coconut_match_set_name_e  #162 (line in Coconut source)

                return _coconut_tail_call_of(Left)(ExceptionWithContext(someExceptionContext(e), e))  #162 (line in Coconut source)

        if not _coconut_match_check_0:  #163 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #163 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_2  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                    _coconut_match_check_0 = True  #163 (line in Coconut source)
            if _coconut_match_check_0:  #163 (line in Coconut source)
                result = _coconut_match_set_name_result  #163 (line in Coconut source)

                return result  #163 (line in Coconut source)



        if not _coconut_match_check_0:  #160 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _add_context', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #160 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #166 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def catchNoPropagate(  #166 (line in Coconut source)
    action: IO[_coconut_typevar_A_2],  #167 (line in Coconut source)
    handler: _coconut.typing.Callable[[ExceptionWithContext[T.Any]], IO[_coconut_typevar_B_0]],  #168 (line in Coconut source)
    exc_type: T.Any=SomeException  #169 (line in Coconut source)
    ) -> IO[_coconut.Union[_coconut_typevar_A_2, _coconut_typevar_B_0]]:  #170 (line in Coconut source)
    """
    catchNoPropagate :: Exception e => IO a -> (ExceptionWithContext e -> IO a) -> IO a
    -- catch, which also gives handler the context, and doesn't chain an
    --  exception that handler raises to the one that it's handling
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_lambda_partial(_catch_just,  #176 (line in Coconut source)
        lambda e: Just(ExceptionWithContext(someExceptionContext(e), e))  #177 (line in Coconut source)
        if (isinstance)(e, exc_type)  #178 (line in Coconut source)
        else nothing,  #179 (line in Coconut source)
        action,  #180 (line in Coconut source)
        handler))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchNoPropagate)  #166 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #185 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #185 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def handleNoPropagate(  #185 (line in Coconut source)
    handler: _coconut.typing.Callable[[ExceptionWithContext[T.Any]], IO[_coconut_typevar_B_1]],  #186 (line in Coconut source)
    action: IO[_coconut_typevar_A_3],  #187 (line in Coconut source)
    exc_type: T.Any=SomeException  #188 (line in Coconut source)
    ) -> IO[_coconut.Union[_coconut_typevar_A_3, _coconut_typevar_B_1]]:  #189 (line in Coconut source)
    """
    handleNoPropagate :: Exception e => (ExceptionWithContext e -> IO a) -> IO a -> IO a
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(catchNoPropagate)(action, handler, exc_type)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleNoPropagate)  #185 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def rethrowIO(exc: ExceptionWithContext[T.Any]) -> IO[T.Any]:  #196 (line in Coconut source)
    """
    rethrowIO :: Exception e => ExceptionWithContext e -> IO a
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(exc.exception)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rethrowIO)  #196 (line in Coconut source)


class WhileHandling(_coconut.NamedTuple("WhileHandling", [("exception", 'BaseException')])):  #203 (line in Coconut source)
    """
    data WhileHandling = WhileHandling SomeException
    -- the exception that was being handled when another was raised
    """  #207 (line in Coconut source)

    __slots__ = ()  #203 (line in Coconut source)
    _coconut_is_data = True  #203 (line in Coconut source)
    __match_args__ = ('exception',)  #203 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #203 (line in Coconut source)
    def __eq__(self, other):  #203 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #203 (line in Coconut source)
    def __hash__(self):  #203 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #203 (line in Coconut source)
    if not TYPE_CHECKING:  #203 (line in Coconut source)
        exception: BaseException  #203 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #203 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #203 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #203 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #203 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #203 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exception,) = _coconut.data_field_getters(1)  #203 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #203 (line in Coconut source)

    def __displayExceptionAnnotation__(self) -> str:  #209 (line in Coconut source)
        return "While handling " + displayException(self.exception).replace("\n", "\n  | ")  #210 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exception',))  #210 (line in Coconut source)

_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #213 (line in Coconut source)
if TYPE_CHECKING:  #213 (line in Coconut source)
    class _coconut_data_fields_NoBacktrace(_coconut.typing.Tuple['_coconut_typevar_E_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_2]):  #213 (line in Coconut source)
        __match_args__ = ('exception',)  #213 (line in Coconut source)
        def __new__(cls, exception: '_coconut_typevar_E_2'):  #213 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #213 (line in Coconut source)
        @_coconut.property  #213 (line in Coconut source)
        def exception(self) -> '_coconut_typevar_E_2':  #213 (line in Coconut source)
            raise _coconut.NotImplementedError()  #213 (line in Coconut source)
else:  #213 (line in Coconut source)
    class _coconut_data_fields_NoBacktrace(_coconut.NamedTuple("NoBacktrace", [("exception", '_coconut_typevar_E_2')]), _coconut.typing.Generic[_coconut_typevar_E_2]):  #213 (line in Coconut source)
        __slots__ = ()  #213 (line in Coconut source)
class NoBacktrace(_coconut_data_fields_NoBacktrace[_coconut_typevar_E_2], _coconut.typing.Generic[_coconut_typevar_E_2]):  #213 (line in Coconut source)
    """
    newtype NoBacktrace e = NoBacktrace e
    """  #216 (line in Coconut source)


    __slots__ = ()  #213 (line in Coconut source)
    _coconut_is_data = True  #213 (line in Coconut source)
    __match_args__ = ('exception',)  #213 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #213 (line in Coconut source)
    def __eq__(self, other):  #213 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #213 (line in Coconut source)
    def __hash__(self):  #213 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        exception: _coconut_typevar_E_2  #213 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #213 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #213 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #213 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #213 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #213 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #213 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exception,) = _coconut.data_field_getters(1)  #213 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #213 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exception',))  #213 (line in Coconut source)

def whileHandling(exc: BaseException) -> T.List[WhileHandling]:  #219 (line in Coconut source)
    """
    the exceptions that were being handled when exc was raised, the latest
    first (GHC has these in exc's context; Python records them itself)
    """  #223 (line in Coconut source)
    return [WhileHandling(e) for e in unfold(_handled_while, exc)]  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileHandling)  #219 (line in Coconut source)


def _handled_while(exc: BaseException) -> _coconut.typing.Optional[(_coconut.typing.Tuple[BaseException, BaseException])]:  #227 (line in Coconut source)
    """The exception that was being handled when exc was raised, twice, for unfold."""  #228 (line in Coconut source)
    return (exc.__context__, exc.__context__) if exc.__context__ is not None else None  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handled_while)  #227 (line in Coconut source)


def displayExceptionWithInfo(exc: BaseException) -> str:  #232 (line in Coconut source)
    """
    displayExceptionWithInfo :: SomeException -> String
    -- the exception's type, its message, and its context
    """  #236 (line in Coconut source)
    _coconut_where_shown_0 = displayExceptionContext(  #245 (line in Coconut source)
        (mappend)(  #247 (line in Coconut source)
        ExceptionContext(tuple(whileHandling(exc))),  #246 (line in Coconut source)
        someExceptionContext(exc)))  #247 (line in Coconut source)
    _coconut_where_context_0 = ["", _coconut_where_shown_0] if _coconut_where_shown_0 else []  #249 (line in Coconut source)


    return "\n".join([  #237 (line in Coconut source)
            f"{type(exc).__module__}.{type(exc).__qualname__}:",  #239 (line in Coconut source)
            "",  #240 (line in Coconut source)
            displayException(exc),  #241 (line in Coconut source)
            *_coconut_where_context_0])  #242 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayExceptionWithInfo)  #232 (line in Coconut source)


__all__ = [  #252 (line in Coconut source)
    "displayExceptionAnnotation",  #253 (line in Coconut source)
    "ErrorAnnotation",  #254 (line in Coconut source)
    "ExceptionContext",  #255 (line in Coconut source)
    "emptyExceptionContext",  #256 (line in Coconut source)
    "addExceptionAnnotation",  #257 (line in Coconut source)
    "getExceptionAnnotations",  #258 (line in Coconut source)
    "getAllExceptionAnnotations",  #259 (line in Coconut source)
    "mergeExceptionContext",  #260 (line in Coconut source)
    "displayExceptionContext",  #261 (line in Coconut source)
    "someExceptionContext",  #262 (line in Coconut source)
    "addExceptionContext",  #263 (line in Coconut source)
    "annotateIO",  #264 (line in Coconut source)
    "ExceptionWithContext",  #265 (line in Coconut source)
    "tryWithContext",  #266 (line in Coconut source)
    "catchNoPropagate",  #267 (line in Coconut source)
    "handleNoPropagate",  #268 (line in Coconut source)
    "rethrowIO",  #269 (line in Coconut source)
    "WhileHandling",  #270 (line in Coconut source)
    "NoBacktrace",  #271 (line in Coconut source)
    "whileHandling",  #272 (line in Coconut source)
    "displayExceptionWithInfo"]  #273 (line in Coconut source)
