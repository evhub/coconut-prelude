#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6cb5e57e

# Compiled with Coconut version 3.4.0-post_dev10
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
(GHC's WhileHandling) itself. Since the context is part of the exception
object, throwing the same object twice adds to the same context.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.instances import defines  #19 (line in Coconut source)
from prelude.base.instances import method  #19 (line in Coconut source)
from prelude.base.show import show  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.io import unIO  #21 (line in Coconut source)
from prelude.Control.Exception import SomeException  #22 (line in Coconut source)
from prelude.Control.Exception import throwIO  #22 (line in Coconut source)
from prelude.Control.Exception import _attempt  #22 (line in Coconut source)
from prelude.Data.Either import fromExpected  #23 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def displayExceptionAnnotation(ann: T.Any) -> str:  #26 (line in Coconut source)
    """
    class Typeable a => ExceptionAnnotation a where
        displayExceptionAnnotation :: a -> String
    -- anything can be an annotation; a __displayExceptionAnnotation__ method
    --  overrides how it's displayed (by default, a str as it is and other
    --  values with show)
    """  #33 (line in Coconut source)
    if (defines)(ann, "__displayExceptionAnnotation__"):  #34 (line in Coconut source)
        return _coconut_tail_call_of(method(ann, "__displayExceptionAnnotation__"))()  #34 (line in Coconut source)
    if (isinstance)(ann, str):  #34 (line in Coconut source)
        return ann  #34 (line in Coconut source)
    return _coconut_tail_call_of(show)(ann)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayExceptionAnnotation)  #26 (line in Coconut source)


class ErrorAnnotation(_coconut.typing.NamedTuple("ErrorAnnotation", [("message", 'str')])):  #41 (line in Coconut source)
    """An annotation that's a message."""  #42 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('message',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        message: str  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

    def __displayExceptionAnnotation__(self) -> str:  #43 (line in Coconut source)
        return self.message  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #43 (line in Coconut source)

class ExceptionContext(_coconut.typing.NamedTuple("ExceptionContext", [("annotations", 'T.Tuple[T.Any, ...]')])):  #46 (line in Coconut source)
    """
    data ExceptionContext
    -- the annotations on an exception, newest first; a Monoid
    """  #50 (line in Coconut source)

    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('annotations',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        annotations: T.Tuple[T.Any, ...]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (annotations,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    def __new__(cls, annotations: T.Tuple[T.Any, ...]=()):  #46 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (annotations,))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #46 (line in Coconut source)
        _field_defaults = {"annotations": __new__.__defaults__[0]}  #46 (line in Coconut source)

    @_coconut_tco  #52 (line in Coconut source)
    def __mappend__(self, other: ExceptionContext) -> ExceptionContext:  #52 (line in Coconut source)
        return _coconut_tail_call_of(ExceptionContext)(self.annotations + other.annotations)  #53 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def __mempty__() -> ExceptionContext:  #56 (line in Coconut source)
        return _coconut_tail_call_of(ExceptionContext)()  #56 (line in Coconut source)


#: emptyExceptionContext :: ExceptionContext

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('annotations',))  #56 (line in Coconut source)

emptyExceptionContext = ExceptionContext()  #60 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def addExceptionAnnotation(ann: T.Any, context: ExceptionContext) -> ExceptionContext:  #63 (line in Coconut source)
    """
    addExceptionAnnotation :: ExceptionAnnotation a => a -> ExceptionContext -> ExceptionContext
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(ExceptionContext)((ann,) + context.annotations)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addExceptionAnnotation)  #63 (line in Coconut source)


def getExceptionAnnotations(tp: type, context: ExceptionContext) -> T.List[T.Any]:  #70 (line in Coconut source)
    """
    getExceptionAnnotations :: ExceptionAnnotation a => ExceptionContext -> [a]
    -- the annotations of type tp
    """  #74 (line in Coconut source)
    return [ann for ann in context.annotations if (isinstance)(ann, tp)]  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getExceptionAnnotations)  #70 (line in Coconut source)


def getAllExceptionAnnotations(context: ExceptionContext) -> T.List[T.Any]:  #78 (line in Coconut source)
    """
    getAllExceptionAnnotations :: ExceptionContext -> [SomeExceptionAnnotation]
    """  #81 (line in Coconut source)
    return list(context.annotations)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAllExceptionAnnotations)  #78 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def mergeExceptionContext(x: ExceptionContext, y: ExceptionContext) -> ExceptionContext:  #85 (line in Coconut source)
    """
    mergeExceptionContext :: ExceptionContext -> ExceptionContext -> ExceptionContext
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(x.__mappend__)(y)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeExceptionContext)  #85 (line in Coconut source)


def displayExceptionContext(context: ExceptionContext) -> str:  #92 (line in Coconut source)
    """
    displayExceptionContext :: ExceptionContext -> String
    """  #95 (line in Coconut source)
    return "\n".join((displayExceptionAnnotation(ann) for ann in context.annotations))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayExceptionContext)  #92 (line in Coconut source)


def someExceptionContext(exc: BaseException) -> ExceptionContext:  #99 (line in Coconut source)
    """
    someExceptionContext :: SomeException -> ExceptionContext
    -- notes that were added with Python's add_note count as annotations
    """  #103 (line in Coconut source)
    return (lambda attrs: ExceptionContext(attrs.get("_annotations", ()) + tuple((note for note in reversed(attrs.get("__notes__", ())) if note not in attrs.get("_annotation_notes", ())))))(vars(exc))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someExceptionContext)  #99 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", bound='BaseException', infer_variance=True)  #111 (line in Coconut source)

def addExceptionContext(ann: T.Any, exc: _coconut_typevar_E_0) -> _coconut_typevar_E_0:  #111 (line in Coconut source)
    """
    addExceptionContext :: ExceptionAnnotation a => a -> SomeException -> SomeException
    -- adds ann to exc itself, and returns it
    """  #115 (line in Coconut source)
    attrs = vars(exc)  #116 (line in Coconut source)
    note = displayExceptionAnnotation(ann)  #117 (line in Coconut source)
    attrs.update(_annotations=(ann,) + attrs.get("_annotations", ()), _annotation_notes=(note,) + attrs.get("_annotation_notes", ()), __notes__=attrs.get("__notes__", []) + [note,])  # NOQA (an exception's context is part of the exception)  #118 (line in Coconut source)
    return exc  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addExceptionContext)  #111 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def annotateIO(ann: T.Any, io: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #126 (line in Coconut source)
    """
    annotateIO :: ExceptionAnnotation e => e -> IO a -> IO a
    -- adds ann to any exception that io raises
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (((lambda r: r if r else Expected(error=addExceptionContext(ann, r.error))))(_attempt(io))).unwrap())  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotateIO)  #126 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #134 (line in Coconut source)
if TYPE_CHECKING:  #134 (line in Coconut source)
    class _coconut_data_fields_ExceptionWithContext(_coconut.typing.Tuple['ExceptionContext', '_coconut_typevar_E_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_1]):  #134 (line in Coconut source)
        __match_args__ = ('context', 'exception')  #134 (line in Coconut source)
        def __new__(cls, context: 'ExceptionContext', exception: '_coconut_typevar_E_1'):  #134 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #134 (line in Coconut source)
        @_coconut.property  #134 (line in Coconut source)
        def context(self) -> 'ExceptionContext':  #134 (line in Coconut source)
            raise _coconut.NotImplementedError()  #134 (line in Coconut source)
        @_coconut.property  #134 (line in Coconut source)
        def exception(self) -> '_coconut_typevar_E_1':  #134 (line in Coconut source)
            raise _coconut.NotImplementedError()  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    class _coconut_data_fields_ExceptionWithContext(_coconut.typing.NamedTuple("ExceptionWithContext", [("context", 'ExceptionContext'), ("exception", '_coconut_typevar_E_1')]), _coconut.typing.Generic[_coconut_typevar_E_1]):  #134 (line in Coconut source)
        __slots__ = ()  #134 (line in Coconut source)
class ExceptionWithContext(_coconut_data_fields_ExceptionWithContext[_coconut_typevar_E_1], _coconut.typing.Generic[_coconut_typevar_E_1]):  #134 (line in Coconut source)
    """
    data ExceptionWithContext a = ExceptionWithContext ExceptionContext a
    """  #137 (line in Coconut source)


    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('context', 'exception')  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        context: ExceptionContext  #134 (line in Coconut source)
        exception: _coconut_typevar_E_1  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (context, exception,) = _coconut.data_field_getters(2)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('context', 'exception'))  #134 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def tryWithContext(action: IO[_coconut_typevar_A_1], exc_type: T.Any=SomeException) -> IO[Either[ExceptionWithContext[T.Any], _coconut_typevar_A_1]]:  #140 (line in Coconut source)
    """
    tryWithContext :: Exception e => IO a -> IO (Either (ExceptionWithContext e) a)
    -- try, which also returns the context of the exception
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (_add_context)((fromExpected)(_attempt(action).expect_error(exc_type))))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryWithContext)  #140 (line in Coconut source)


if TYPE_CHECKING:  #150 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    def _add_context(result: Either[T.Any, T.Any]) -> Either[T.Any, T.Any]:  #150 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    @_coconut_mark_as_match  #151 (line in Coconut source)
    def _add_context(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #150 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #150 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #150 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #150 (line in Coconut source)
        if TYPE_CHECKING:  #150 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #150 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #150 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #150 (line in Coconut source)
        if not _coconut_match_check_0:  #152 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Left)):  #152 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #152 (line in Coconut source)
                if TYPE_CHECKING:  #152 (line in Coconut source)
                    e = _coconut_sentinel  #152 (line in Coconut source)
                if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #152 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Left):  #152 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  #152 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #152 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_1[0]  #152 (line in Coconut source)
                            if not _coconut_match_kwargs:  #152 (line in Coconut source)
                                _coconut_match_check_0 = True  #152 (line in Coconut source)
                if _coconut_match_check_0:  #152 (line in Coconut source)
                    if _coconut_match_set_name_e is not _coconut_sentinel:  #152 (line in Coconut source)
                        e = _coconut_match_set_name_e  #152 (line in Coconut source)

            if _coconut_match_check_0:  #152 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(ExceptionWithContext(someExceptionContext(e), e))  #152 (line in Coconut source)

        if not _coconut_match_check_0:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_sentinel  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #153 (line in Coconut source)
                result = _coconut_sentinel  #153 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #153 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_2  #153 (line in Coconut source)
                if not _coconut_match_kwargs:  #153 (line in Coconut source)
                    _coconut_match_check_0 = True  #153 (line in Coconut source)
            if _coconut_match_check_0:  #153 (line in Coconut source)
                if _coconut_match_set_name_result is not _coconut_sentinel:  #153 (line in Coconut source)
                    result = _coconut_match_set_name_result  #153 (line in Coconut source)

            if _coconut_match_check_0:  #153 (line in Coconut source)

                    return result  #153 (line in Coconut source)



        if _coconut_match_check_0 is False:  #150 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _add_context:', _coconut_match_args)  #150 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #156 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def catchNoPropagate(action: IO[_coconut_typevar_A_2], handler: _coconut.typing.Callable[[ExceptionWithContext[T.Any]], IO[_coconut_typevar_B_0]], exc_type: T.Any=SomeException,) -> IO[_coconut.typing.Union[_coconut_typevar_A_2, _coconut_typevar_B_0]]:  #156 (line in Coconut source)
    """
    catchNoPropagate :: Exception e => IO a -> (ExceptionWithContext e -> IO a) -> IO a
    -- catch, which also gives handler the context, and doesn't chain an
    --  exception that handler raises to the one that it's handling
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _attempt(action).handle(exc_type, lambda e: unIO(handler(ExceptionWithContext(someExceptionContext(e), e)))).unwrap())  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchNoPropagate)  #156 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #171 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def handleNoPropagate(handler: _coconut.typing.Callable[[ExceptionWithContext[T.Any]], IO[_coconut_typevar_B_1]], action: IO[_coconut_typevar_A_3], exc_type: T.Any=SomeException,) -> IO[_coconut.typing.Union[_coconut_typevar_A_3, _coconut_typevar_B_1]]:  #171 (line in Coconut source)
    """
    handleNoPropagate :: Exception e => (ExceptionWithContext e -> IO a) -> IO a -> IO a
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(catchNoPropagate)(action, handler, exc_type)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleNoPropagate)  #171 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def rethrowIO(exc: ExceptionWithContext[T.Any]) -> IO[T.Any]:  #182 (line in Coconut source)
    """
    rethrowIO :: Exception e => ExceptionWithContext e -> IO a
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(exc.exception)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rethrowIO)  #182 (line in Coconut source)


__all__ = ["displayExceptionAnnotation", "ErrorAnnotation", "ExceptionContext", "emptyExceptionContext", "addExceptionAnnotation", "getExceptionAnnotations", "getAllExceptionAnnotations", "mergeExceptionContext", "displayExceptionContext", "someExceptionContext", "addExceptionContext", "annotateIO", "ExceptionWithContext", "tryWithContext", "catchNoPropagate", "handleNoPropagate", "rethrowIO"]  #189 (line in Coconut source)
