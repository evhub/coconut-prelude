#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x937aecfd

# Compiled with Coconut version 3.4.0-post_dev121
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
    _coconut_header_info = ('3.4.0-post_dev121', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.instances import defines  #19 (line in Coconut source)
from prelude.base.instances import method  #19 (line in Coconut source)
from prelude.base.classes import mappend  #20 (line in Coconut source)
from prelude.base.show import show  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.io import unIO  #22 (line in Coconut source)
from prelude.Control.Exception import SomeException  #23 (line in Coconut source)
from prelude.Control.Exception import throwIO  #23 (line in Coconut source)
from prelude.Control.Exception import displayException  #23 (line in Coconut source)
from prelude.Control.Exception import _attempt  #23 (line in Coconut source)
from prelude.Data.Either import fromExpected  #24 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def displayExceptionAnnotation(ann: T.Any) -> str:  #27 (line in Coconut source)
    """
    class Typeable a => ExceptionAnnotation a where
        displayExceptionAnnotation :: a -> String
    -- anything can be an annotation; a __displayExceptionAnnotation__ method
    --  overrides how it's displayed (by default, a str as it is and other
    --  values with show)
    """  #34 (line in Coconut source)
    if (defines)(ann, "__displayExceptionAnnotation__"):  #37 (line in Coconut source)
        return _coconut_tail_call_of(method(ann, "__displayExceptionAnnotation__"))()  #36 (line in Coconut source)
    if (isinstance)(ann, str):  #38 (line in Coconut source)
        return ann  #38 (line in Coconut source)
    return _coconut_tail_call_of(show)(ann)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayExceptionAnnotation)  #27 (line in Coconut source)


class ErrorAnnotation(_coconut.NamedTuple("ErrorAnnotation", [("message", 'str')])):  #43 (line in Coconut source)
    """An annotation that's a message."""  #44 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('message',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        message: str  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

    def __displayExceptionAnnotation__(self) -> str:  #45 (line in Coconut source)
        return self.message  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #45 (line in Coconut source)

class ExceptionContext(_coconut.NamedTuple("ExceptionContext", [("annotations", 'T.Tuple[T.Any, ...]')])):  #48 (line in Coconut source)
    """
    data ExceptionContext
    -- the annotations on an exception, newest first; a Monoid
    """  #52 (line in Coconut source)

    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('annotations',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        annotations: T.Tuple[T.Any, ...]  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (annotations,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    def __new__(cls, annotations: T.Tuple[T.Any, ...]=()):  #48 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (annotations,))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #48 (line in Coconut source)
        _field_defaults = {"annotations": __new__.__defaults__[0]}  #48 (line in Coconut source)

    def __mappend__(self, other: ExceptionContext) -> ExceptionContext:  #54 (line in Coconut source)
        return ExceptionContext(self.annotations + other.annotations)  #55 (line in Coconut source)


    @staticmethod  #57 (line in Coconut source)
    def __mempty__() -> ExceptionContext:  #58 (line in Coconut source)
        return ExceptionContext()  #58 (line in Coconut source)


    #: emptyExceptionContext :: ExceptionContext

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('annotations',))  #58 (line in Coconut source)

emptyExceptionContext = ExceptionContext()  #62 (line in Coconut source)


def addExceptionAnnotation(ann: T.Any, context: ExceptionContext) -> ExceptionContext:  #65 (line in Coconut source)
    """
    addExceptionAnnotation :: ExceptionAnnotation a => a -> ExceptionContext -> ExceptionContext
    """  #68 (line in Coconut source)
    return ExceptionContext((ann,) + context.annotations)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addExceptionAnnotation)  #65 (line in Coconut source)


def getExceptionAnnotations(tp: type, context: ExceptionContext) -> T.List[T.Any]:  #72 (line in Coconut source)
    """
    getExceptionAnnotations :: ExceptionAnnotation a => ExceptionContext -> [a]
    -- the annotations of type tp
    """  #76 (line in Coconut source)
    return [ann for ann in context.annotations if (isinstance)(ann, tp)]  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getExceptionAnnotations)  #72 (line in Coconut source)


def getAllExceptionAnnotations(context: ExceptionContext) -> T.List[T.Any]:  #80 (line in Coconut source)
    """
    getAllExceptionAnnotations :: ExceptionContext -> [SomeExceptionAnnotation]
    """  #83 (line in Coconut source)
    return list(context.annotations)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAllExceptionAnnotations)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def mergeExceptionContext(x: ExceptionContext, y: ExceptionContext) -> ExceptionContext:  #87 (line in Coconut source)
    """
    mergeExceptionContext :: ExceptionContext -> ExceptionContext -> ExceptionContext
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(x.__mappend__)(y)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeExceptionContext)  #87 (line in Coconut source)


def displayExceptionContext(context: ExceptionContext) -> str:  #94 (line in Coconut source)
    """
    displayExceptionContext :: ExceptionContext -> String
    """  #97 (line in Coconut source)
    return "\n".join([displayExceptionAnnotation(ann) for ann in context.annotations])  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayExceptionContext)  #94 (line in Coconut source)


def someExceptionContext(exc: BaseException) -> ExceptionContext:  #101 (line in Coconut source)
    """
    someExceptionContext :: SomeException -> ExceptionContext
    -- notes that were added with Python's add_note count as annotations
    """  #105 (line in Coconut source)
    return (lambda attrs: ExceptionContext(  #106 (line in Coconut source)
        attrs.get("_annotations", ()) + tuple(  #107 (line in Coconut source)
            (note  #108 (line in Coconut source)
            for note in reversed(attrs.get("__notes__", ()))  #109 (line in Coconut source)
            if note not in attrs.get("_annotation_notes", ())))))(  #110 (line in Coconut source)
        vars(exc))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someExceptionContext)  #101 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", bound='BaseException', infer_variance=True)  #115 (line in Coconut source)

def addExceptionContext(ann: T.Any, exc: _coconut_typevar_E_0) -> _coconut_typevar_E_0:  #115 (line in Coconut source)
    """
    addExceptionContext :: ExceptionAnnotation a => a -> SomeException -> SomeException
    -- adds ann to exc itself, and returns it
    """  #119 (line in Coconut source)
    attrs = vars(exc)  #120 (line in Coconut source)
    note = displayExceptionAnnotation(ann)  #121 (line in Coconut source)
    attrs.update(_annotations=(ann,) + attrs.get("_annotations", ()), _annotation_notes=(note,) + attrs.get("_annotation_notes", ()), __notes__=attrs.get("__notes__", []) + [note,])  # NOQA (an exception's context is part of the exception)  #122 (line in Coconut source)
    return exc  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addExceptionContext)  #115 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def annotateIO(ann: T.Any, io: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #130 (line in Coconut source)
    """
    annotateIO :: ExceptionAnnotation e => e -> IO a -> IO a
    -- adds ann to any exception that io raises
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #135 (line in Coconut source)
            lambda: (((lambda r: r if r else Expected(error=addExceptionContext(ann, r.error))))(  #137 (line in Coconut source)
        _attempt(io)))  #136 (line in Coconut source)
        .unwrap())  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotateIO)  #130 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #142 (line in Coconut source)
if TYPE_CHECKING:  #142 (line in Coconut source)
    class _coconut_data_fields_ExceptionWithContext(_coconut.typing.Tuple['ExceptionContext', '_coconut_typevar_E_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_1]):  #142 (line in Coconut source)
        __match_args__ = ('context', 'exception')  #142 (line in Coconut source)
        def __new__(cls, context: 'ExceptionContext', exception: '_coconut_typevar_E_1'):  #142 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #142 (line in Coconut source)
        @_coconut.property  #142 (line in Coconut source)
        def context(self) -> 'ExceptionContext':  #142 (line in Coconut source)
            raise _coconut.NotImplementedError()  #142 (line in Coconut source)
        @_coconut.property  #142 (line in Coconut source)
        def exception(self) -> '_coconut_typevar_E_1':  #142 (line in Coconut source)
            raise _coconut.NotImplementedError()  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    class _coconut_data_fields_ExceptionWithContext(_coconut.NamedTuple("ExceptionWithContext", [("context", 'ExceptionContext'), ("exception", '_coconut_typevar_E_1')]), _coconut.typing.Generic[_coconut_typevar_E_1]):  #142 (line in Coconut source)
        __slots__ = ()  #142 (line in Coconut source)
class ExceptionWithContext(_coconut_data_fields_ExceptionWithContext[_coconut_typevar_E_1], _coconut.typing.Generic[_coconut_typevar_E_1]):  #142 (line in Coconut source)
    """
    data ExceptionWithContext a = ExceptionWithContext ExceptionContext a
    """  #145 (line in Coconut source)


    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('context', 'exception')  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        context: ExceptionContext  #142 (line in Coconut source)
        exception: _coconut_typevar_E_1  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (context, exception,) = _coconut.data_field_getters(2)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('context', 'exception'))  #142 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def tryWithContext(  #148 (line in Coconut source)
    action: IO[_coconut_typevar_A_1],  #149 (line in Coconut source)
    exc_type: T.Any=SomeException  #150 (line in Coconut source)
    ) -> IO[Either[ExceptionWithContext[T.Any], _coconut_typevar_A_1]]:  #151 (line in Coconut source)
    """
    tryWithContext :: Exception e => IO a -> IO (Either (ExceptionWithContext e) a)
    -- try, which also returns the context of the exception
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (_add_context)((fromExpected)(_attempt(action).expect_error(exc_type))))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryWithContext)  #148 (line in Coconut source)


if TYPE_CHECKING:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    def _add_context(result: Either[T.Any, T.Any]) -> Either[T.Any, T.Any]:  #159 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #161 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #161 (line in Coconut source)
            return Left(ExceptionWithContext(someExceptionContext(e), e))  #161 (line in Coconut source)
        return result  #162 (line in Coconut source)


else:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    @_coconut_match_params('0 result', {"result": 'Either[T.Any, T.Any]', "return": 'Either[T.Any, T.Any]'})  #159 (line in Coconut source)
    def _add_context(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #159 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #159 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
        if not _coconut_match_check_0:  #161 (line in Coconut source)
            if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left):  #161 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #161 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_1[0]  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_0 = True  #161 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #161 (line in Coconut source)
                        _coconut_match_check_0 = None  #161 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Left, 'Left', 1, ())  #161 (line in Coconut source)
            if _coconut_match_check_0:  #161 (line in Coconut source)
                e = _coconut_match_set_name_e  #161 (line in Coconut source)

                return _coconut_tail_call_of(Left)(ExceptionWithContext(someExceptionContext(e), e))  #161 (line in Coconut source)

        if not _coconut_match_check_0:  #162 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #162 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_2  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_0 = True  #162 (line in Coconut source)
            if _coconut_match_check_0:  #162 (line in Coconut source)
                result = _coconut_match_set_name_result  #162 (line in Coconut source)

                return result  #162 (line in Coconut source)



        if not _coconut_match_check_0:  #159 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _add_context', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #159 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #165 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #174 (line in Coconut source)
def catchNoPropagate(  #165 (line in Coconut source)
    action: IO[_coconut_typevar_A_2],  #166 (line in Coconut source)
    handler: _coconut.typing.Callable[[ExceptionWithContext[T.Any]], IO[_coconut_typevar_B_0]],  #167 (line in Coconut source)
    exc_type: T.Any=SomeException  #168 (line in Coconut source)
    ) -> IO[_coconut.typing.Union[_coconut_typevar_A_2, _coconut_typevar_B_0]]:  #169 (line in Coconut source)
    """
    catchNoPropagate :: Exception e => IO a -> (ExceptionWithContext e -> IO a) -> IO a
    -- catch, which also gives handler the context, and doesn't chain an
    --  exception that handler raises to the one that it's handling
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _attempt(action).handle(  #175 (line in Coconut source)
        exc_type, lambda e: unIO(handler(ExceptionWithContext(someExceptionContext(e), e)))  #176 (line in Coconut source)
        ).unwrap())  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchNoPropagate)  #165 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #180 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def handleNoPropagate(  #180 (line in Coconut source)
    handler: _coconut.typing.Callable[[ExceptionWithContext[T.Any]], IO[_coconut_typevar_B_1]],  #181 (line in Coconut source)
    action: IO[_coconut_typevar_A_3],  #182 (line in Coconut source)
    exc_type: T.Any=SomeException  #183 (line in Coconut source)
    ) -> IO[_coconut.typing.Union[_coconut_typevar_A_3, _coconut_typevar_B_1]]:  #184 (line in Coconut source)
    """
    handleNoPropagate :: Exception e => (ExceptionWithContext e -> IO a) -> IO a -> IO a
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(catchNoPropagate)(action, handler, exc_type)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleNoPropagate)  #180 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def rethrowIO(exc: ExceptionWithContext[T.Any]) -> IO[T.Any]:  #191 (line in Coconut source)
    """
    rethrowIO :: Exception e => ExceptionWithContext e -> IO a
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(exc.exception)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rethrowIO)  #191 (line in Coconut source)


class WhileHandling(_coconut.NamedTuple("WhileHandling", [("exception", 'BaseException')])):  #198 (line in Coconut source)
    """
    data WhileHandling = WhileHandling SomeException
    -- the exception that was being handled when another was raised
    """  #202 (line in Coconut source)

    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ('exception',)  #198 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        exception: BaseException  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exception,) = _coconut.data_field_getters(1)  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)

    def __displayExceptionAnnotation__(self) -> str:  #204 (line in Coconut source)
        return "While handling " + displayException(self.exception).replace("\n", "\n  | ")  #205 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exception',))  #205 (line in Coconut source)

_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #208 (line in Coconut source)
if TYPE_CHECKING:  #208 (line in Coconut source)
    class _coconut_data_fields_NoBacktrace(_coconut.typing.Tuple['_coconut_typevar_E_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_2]):  #208 (line in Coconut source)
        __match_args__ = ('exception',)  #208 (line in Coconut source)
        def __new__(cls, exception: '_coconut_typevar_E_2'):  #208 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #208 (line in Coconut source)
        @_coconut.property  #208 (line in Coconut source)
        def exception(self) -> '_coconut_typevar_E_2':  #208 (line in Coconut source)
            raise _coconut.NotImplementedError()  #208 (line in Coconut source)
else:  #208 (line in Coconut source)
    class _coconut_data_fields_NoBacktrace(_coconut.NamedTuple("NoBacktrace", [("exception", '_coconut_typevar_E_2')]), _coconut.typing.Generic[_coconut_typevar_E_2]):  #208 (line in Coconut source)
        __slots__ = ()  #208 (line in Coconut source)
class NoBacktrace(_coconut_data_fields_NoBacktrace[_coconut_typevar_E_2], _coconut.typing.Generic[_coconut_typevar_E_2]):  #208 (line in Coconut source)
    """
    newtype NoBacktrace e = NoBacktrace e
    """  #211 (line in Coconut source)


    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ('exception',)  #208 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        exception: _coconut_typevar_E_2  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #208 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #208 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exception,) = _coconut.data_field_getters(1)  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exception',))  #208 (line in Coconut source)

def whileHandling(exc: BaseException) -> T.List[WhileHandling]:  #214 (line in Coconut source)
    """
    the exceptions that were being handled when exc was raised, the latest
    first (GHC has these in exc's context; Python records them itself)
    """  #218 (line in Coconut source)
    return [WhileHandling(e) for e in unfold(_handled_while, exc)]  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileHandling)  #214 (line in Coconut source)


def _handled_while(exc: BaseException) -> _coconut.typing.Optional[(_coconut.typing.Tuple[BaseException, BaseException])]:  #222 (line in Coconut source)
    """The exception that was being handled when exc was raised, twice, for unfold."""  #223 (line in Coconut source)
    return (exc.__context__, exc.__context__) if exc.__context__ is not None else None  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handled_while)  #222 (line in Coconut source)


def displayExceptionWithInfo(exc: BaseException) -> str:  #227 (line in Coconut source)
    """
    displayExceptionWithInfo :: SomeException -> String
    -- the exception's type, its message, and its context
    """  #231 (line in Coconut source)
    _coconut_where_shown_0 = displayExceptionContext(  #240 (line in Coconut source)
        (mappend)(  #242 (line in Coconut source)
        ExceptionContext(tuple(whileHandling(exc))),  #241 (line in Coconut source)
        someExceptionContext(exc)))  #242 (line in Coconut source)
    _coconut_where_context_0 = ["", _coconut_where_shown_0] if _coconut_where_shown_0 else []  #244 (line in Coconut source)


    return "\n".join([  #232 (line in Coconut source)
            f"{type(exc).__module__}.{type(exc).__qualname__}:",  #234 (line in Coconut source)
            "",  #235 (line in Coconut source)
            displayException(exc),  #236 (line in Coconut source)
            *_coconut_where_context_0])  #237 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayExceptionWithInfo)  #227 (line in Coconut source)


__all__ = [  #247 (line in Coconut source)
    "displayExceptionAnnotation",  #248 (line in Coconut source)
    "ErrorAnnotation",  #249 (line in Coconut source)
    "ExceptionContext",  #250 (line in Coconut source)
    "emptyExceptionContext",  #251 (line in Coconut source)
    "addExceptionAnnotation",  #252 (line in Coconut source)
    "getExceptionAnnotations",  #253 (line in Coconut source)
    "getAllExceptionAnnotations",  #254 (line in Coconut source)
    "mergeExceptionContext",  #255 (line in Coconut source)
    "displayExceptionContext",  #256 (line in Coconut source)
    "someExceptionContext",  #257 (line in Coconut source)
    "addExceptionContext",  #258 (line in Coconut source)
    "annotateIO",  #259 (line in Coconut source)
    "ExceptionWithContext",  #260 (line in Coconut source)
    "tryWithContext",  #261 (line in Coconut source)
    "catchNoPropagate",  #262 (line in Coconut source)
    "handleNoPropagate",  #263 (line in Coconut source)
    "rethrowIO",  #264 (line in Coconut source)
    "WhileHandling",  #265 (line in Coconut source)
    "NoBacktrace",  #266 (line in Coconut source)
    "whileHandling",  #267 (line in Coconut source)
    "displayExceptionWithInfo"]  #268 (line in Coconut source)
