#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe4679dff

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Development/Shake/Internal/Monad.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Monad: the Action monad's interpreter. An action's
continuation is a stack of frames rather than Python's own stack, so chains of
files that need each other can be of any length, and an action that has to wait
for something (with capture) is only data until it can go on.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

from prelude.base.classes import Monadic  #10 (line in Coconut source)
from prelude.base.classes import asActionOf  #10 (line in Coconut source)
from prelude.base.classes import liftA2  #10 (line in Coconut source)
from prelude.base.classes import mappend  #10 (line in Coconut source)
from prelude.base.classes import mempty  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.io import userError  #11 (line in Coconut source)
from prelude.base.trampoline import Bind  #12 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import either  #13 (line in Coconut source)


# What an action that isn't a bind does:


class _Pure(_coconut.collections.namedtuple("_Pure", ('x',))):  #19 (line in Coconut source)
    """Gives x."""  #20 (line in Coconut source)


    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('x',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

class _Run(_coconut.typing.NamedTuple("_Run", [("func", '_coconut.typing.Callable[[T.Any], IO[T.Any]]')])):  #23 (line in Coconut source)
    """Runs an IO action, given the environment."""  #24 (line in Coconut source)


    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('func',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], IO[T.Any]]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #23 (line in Coconut source)

class _Within(_coconut.typing.NamedTuple("_Within", [("change", '_coconut.typing.Callable[[T.Any], T.Any]'), ("m", 'T.Any')])):  #27 (line in Coconut source)
    """Runs m in a changed environment."""  #28 (line in Coconut source)


    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('change', 'm')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        change: _coconut.typing.Callable[[T.Any], T.Any]  #27 (line in Coconut source)
        m: T.Any  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (change, m,) = _coconut.data_field_getters(2)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('change', 'm'))  #27 (line in Coconut source)

class _Catch(_coconut.typing.NamedTuple("_Catch", [("m", 'T.Any'), ("handler", '_coconut.typing.Callable[[BaseException], T.Any]')])):  #31 (line in Coconut source)
    """Runs m, and then what handler gives for an exception in it."""  #32 (line in Coconut source)


    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('m', 'handler')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        m: T.Any  #31 (line in Coconut source)
        handler: _coconut.typing.Callable[[BaseException], T.Any]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m, handler,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m', 'handler'))  #31 (line in Coconut source)

class _Capture(_coconut.typing.NamedTuple("_Capture", [("register", '_coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]], IO[T.Any]]')])):  #35 (line in Coconut source)
    """Stops here, and goes on once what register got has been called."""  #36 (line in Coconut source)


    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('register',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        register: _coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]], IO[T.Any]]  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (register,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('register',))  #35 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #60 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #65 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_Action(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __match_args__ = ('step',)  #39 (line in Coconut source)
        def __new__(cls, step: 'T.Any') -> 'Action[_coconut.typing.Any]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def step(self) -> 'T.Any':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_Action(_coconut.typing.NamedTuple("Action", [("step", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class Action(_coconut_data_fields_Action[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
    """
    newtype Action a
    -- something that a rule does, which can need the results of other rules.
    --  liftIO brings an IO action into it.
    """  #44 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('step',)  #39 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        step: T.Any  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

    @staticmethod  #45 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Action[_coconut_typevar_B_0]:  #46 (line in Coconut source)
        return Action(_Pure(x))  #46 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Action[_coconut_typevar_B_1]]) -> Action[_coconut_typevar_B_1]:  #48 (line in Coconut source)
        return Action(Bind(self, func))  #48 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_2]) -> Action[_coconut_typevar_B_2]:  #50 (line in Coconut source)
        return Action(Bind(self, _coconut_base_compose(func, (Action.__pure__, 0, False))))  #50 (line in Coconut source)


    @staticmethod  #52 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def __fail__(msg: str) -> Action[T.Any]:  #53 (line in Coconut source)
        return _coconut_tail_call_of(throwAction)(userError(msg))  #54 (line in Coconut source)


    @staticmethod  #56 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def __throwM__(exc: BaseException) -> Action[T.Any]:  #57 (line in Coconut source)
        return _coconut_tail_call_of(throwAction)(exc)  #57 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def __liftIO__(io: IO[_coconut_typevar_B_3]) -> Action[_coconut_typevar_B_3]:  #60 (line in Coconut source)
        return _coconut_tail_call_of(liftAction)(io)  #60 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    def __mempty__() -> Action[T.Any]:  #63 (line in Coconut source)
        return Action(_Pure(mempty))  #63 (line in Coconut source)


    @_coconut_tco  #65 (line in Coconut source)
    def __mappend__(self, other: Action[_coconut_typevar_B_4]) -> Action[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_4]]:  #65 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #65 (line in Coconut source)


    def __repr__(self) -> str:  #67 (line in Coconut source)
        return "<Action>"  #67 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step',))  #67 (line in Coconut source)

_nullAction: Action[None] = Action(_Pure(None))  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def asAction(m: Action[_coconut_typevar_A_1]) -> Action[_coconut_typevar_A_1]:  #73 (line in Coconut source)
    """
    asAction :: Action a -> Action a
    -- resolves placeholders like pure(x) and liftIO(io)
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, T.cast(T.Any, _nullAction))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asAction)  #73 (line in Coconut source)


def _raise(exc: BaseException) -> T.NoReturn:  #81 (line in Coconut source)
    raise exc  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #81 (line in Coconut source)


def throwAction(exc: BaseException) -> Action[T.Any]:  #85 (line in Coconut source)
    return Action(_Run(lambda _: IO(lambda: _raise(exc))))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwAction)  #85 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #88 (line in Coconut source)

def liftAction(io: IO[_coconut_typevar_A_2]) -> Action[_coconut_typevar_A_2]:  #88 (line in Coconut source)
    """
    liftIO, for when the type of the action isn't known otherwise
    """  #91 (line in Coconut source)
    return Action(_Run(lambda _: io))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftAction)  #88 (line in Coconut source)


def withEnv(func: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> Action[T.Any]:  #95 (line in Coconut source)
    """An IO action that gets the environment."""  #96 (line in Coconut source)
    return Action(_Run(func))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withEnv)  #95 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #100 (line in Coconut source)

def within(change: _coconut.typing.Callable[[T.Any], T.Any], m: Action[_coconut_typevar_A_3]) -> Action[_coconut_typevar_A_3]:  #100 (line in Coconut source)
    return Action(_Within(change, m))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #100 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #103 (line in Coconut source)

def catchAction(m: Action[_coconut_typevar_A_4], handler: _coconut.typing.Callable[[BaseException], Action[_coconut_typevar_A_4]]) -> Action[_coconut_typevar_A_4]:  #103 (line in Coconut source)
    return Action(_Catch(m, handler))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchAction)  #103 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def tryAction(m: Action[_coconut_typevar_A_5]) -> Action[Either[BaseException, _coconut_typevar_A_5]]:  #106 (line in Coconut source)
    return _coconut_tail_call_of(catchAction)((fmap)(Right, m), _coconut_base_compose(Left, (Action.__pure__, 0, False)))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryAction)  #106 (line in Coconut source)


def capture(register: _coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]], IO[T.Any]]) -> Action[T.Any]:  #110 (line in Coconut source)
    """
    captureRAW :: Capture (Either SomeException a) -> RAW k v ro rw a
    -- register gets the environment and an action that goes on (from where
    --  it's run) with a result, which has to run exactly once
    """  #115 (line in Coconut source)
    return Action(_Capture(register))  #116 (line in Coconut source)


# The interpreter's frames, on a cons list, are functions to call with a
#  result, and these:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capture)  #110 (line in Coconut source)


class _Restore(_coconut.typing.NamedTuple("_Restore", [("env", 'T.Any'), ("handler", '_coconut.typing.Optional[(_coconut.typing.Callable[[BaseException], T.Any])]')])):  #123 (line in Coconut source)
    """The end of a _Within or a _Catch, with the environment outside of it."""  #124 (line in Coconut source)


    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('env', 'handler')  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        env: T.Any  #123 (line in Coconut source)
        handler: _coconut.typing.Optional[(_coconut.typing.Callable[[BaseException], T.Any])]  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (env, handler,) = _coconut.data_field_getters(2)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('env', 'handler'))  #123 (line in Coconut source)

class _Finish(_coconut.typing.NamedTuple("_Finish", [("func", '_coconut.typing.Callable[[Either[BaseException, T.Any]], IO[T.Any]]')])):  #127 (line in Coconut source)
    """The end."""  #128 (line in Coconut source)


    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('func',)  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        func: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[T.Any]]  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #127 (line in Coconut source)

class _Finished(_coconut.typing.NamedTuple("_Finished", [("func", '_coconut.typing.Callable[[Either[BaseException, T.Any]], IO[T.Any]]'), ("result", 'Either[BaseException, T.Any]')])):  #131 (line in Coconut source)
    """What's left when an action has ended."""  #132 (line in Coconut source)


    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('func', 'result')  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        func: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[T.Any]]  #131 (line in Coconut source)
        result: Either[BaseException, T.Any]  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, result,) = _coconut.data_field_getters(2)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'result'))  #131 (line in Coconut source)

if TYPE_CHECKING:  #135 (line in Coconut source)
    _Next = _coconut.TypeAliasType("_Next", '(_coconut.typing.Tuple[T.Any, T.Any, T.Any])')  # type: _coconut.typing.TypeAlias  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    _Next = _coconut_type_alias('_Next', '(_coconut.typing.Tuple[T.Any, T.Any, T.Any])', _coconut.globals())  #135 (line in Coconut source)



@_coconut_tco  #138 (line in Coconut source)
def _go_on(x: T.Any, frames: T.Any, env: T.Any) -> _coconut.typing.Union[_Next, _Finished]:  #138 (line in Coconut source)
    while True:  #138 (line in Coconut source)
        frame, rest = frames  #139 (line in Coconut source)
        _coconut_case_match_to_0 = frame  #140 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #141 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #141 (line in Coconut source)
            _coconut_match_set_name_outer = _coconut_sentinel  #141 (line in Coconut source)
            outer = _coconut_sentinel  #141 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Restore):  #141 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Restore and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Restore, '_Restore', 2)  #141 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #141 (line in Coconut source)
                _coconut_match_set_name_outer = _coconut_match_temp_0[0]  #141 (line in Coconut source)
                _coconut_case_match_check_0 = True  #141 (line in Coconut source)
        if _coconut_case_match_check_0:  #141 (line in Coconut source)
            outer = _coconut_match_set_name_outer  #141 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
            try:  #142 (line in Coconut source)
                _coconut_tre_check_0 = _go_on is _coconut_recursive_func_0  #142 (line in Coconut source)
            except _coconut.NameError:  #142 (line in Coconut source)
                _coconut_tre_check_0 = False  #142 (line in Coconut source)
            if _coconut_tre_check_0:  #142 (line in Coconut source)
                (x, frames, env,) = (x, rest, outer,)  #142 (line in Coconut source)
                continue  #142 (line in Coconut source)
            else:  #142 (line in Coconut source)
                return _coconut_tail_call_of(_go_on)(x, rest, outer)  #142 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #143 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #143 (line in Coconut source)
                func = _coconut_sentinel  #143 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Finish):  #143 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Finish and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Finish, '_Finish', 1)  #143 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #143 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_1[0]  #143 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #143 (line in Coconut source)
            if _coconut_case_match_check_0:  #143 (line in Coconut source)
                func = _coconut_match_set_name_func  #143 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #143 (line in Coconut source)
                return _Finished(func, Right(x))  #144 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_Restore, _Finish))  #145 (line in Coconut source)
                finally: pass  #145 (line in Coconut source)
            return (asAction(frame(x)), rest, env)  #146 (line in Coconut source)
        return None  #138 (line in Coconut source)

_coconut_recursive_func_0 = _go_on  #138 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go_on)  #138 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _unwind(exc: BaseException, frames: T.Any) -> _coconut.typing.Union[_Next, _Finished]:  #149 (line in Coconut source)
    frame, rest = frames  #150 (line in Coconut source)
    _coconut_case_match_to_1 = frame  #151 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #152 (line in Coconut source)
    if TYPE_CHECKING:  #152 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #152 (line in Coconut source)
        _coconut_match_set_name_outer = _coconut_sentinel  #152 (line in Coconut source)
        _coconut_match_set_name_handler = _coconut_sentinel  #152 (line in Coconut source)
        outer = _coconut_sentinel  #152 (line in Coconut source)
        handler = _coconut_sentinel  #152 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _Restore):  #152 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Restore and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _Restore, '_Restore', 2)  #152 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #152 (line in Coconut source)
            _coconut_match_set_name_outer = _coconut_match_temp_2[0]  #152 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_match_temp_2[1]  #152 (line in Coconut source)
            _coconut_case_match_check_1 = True  #152 (line in Coconut source)
    if _coconut_case_match_check_1:  #152 (line in Coconut source)
        outer = _coconut_match_set_name_outer  #152 (line in Coconut source)
        handler = _coconut_match_set_name_handler  #152 (line in Coconut source)
    if _coconut_case_match_check_1 and not (handler is not None):  #152 (line in Coconut source)
        _coconut_case_match_check_1 = False  #152 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            assert handler is not None  #152 (line in Coconut source)
        return (_failed, ((lambda _: handler(exc)), rest), outer)  #153 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #154 (line in Coconut source)
        if TYPE_CHECKING:  #154 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #154 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #154 (line in Coconut source)
            func = _coconut_sentinel  #154 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Finish):  #154 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Finish and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Finish, '_Finish', 1)  #154 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #154 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3[0]  #154 (line in Coconut source)
                _coconut_case_match_check_1 = True  #154 (line in Coconut source)
        if _coconut_case_match_check_1:  #154 (line in Coconut source)
            func = _coconut_match_set_name_func  #154 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #154 (line in Coconut source)
            return _Finished(func, Left(exc))  #155 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #156 (line in Coconut source)
        return _coconut_tail_call_of(_unwind)(exc, rest)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwind)  #149 (line in Coconut source)


_failed: Action[T.Any] = Action(_Pure(None))  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _step(m: Action, frames: T.Any, env: T.Any) -> _coconut.typing.Union[_Next, _Finished, None]:  #163 (line in Coconut source)
# (a hot loop: a case def would check everything again for every case)
    _coconut_case_match_to_2 = m.step  #165 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #166 (line in Coconut source)
    if TYPE_CHECKING:  #166 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #166 (line in Coconut source)
        _coconut_match_set_name_inner = _coconut_sentinel  #166 (line in Coconut source)
        _coconut_match_set_name_func = _coconut_sentinel  #166 (line in Coconut source)
        inner = _coconut_sentinel  #166 (line in Coconut source)
        func = _coconut_sentinel  #166 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Bind):  #166 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #166 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_match_temp_4[0]  #166 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_4[1]  #166 (line in Coconut source)
            _coconut_case_match_check_2 = True  #166 (line in Coconut source)
    if _coconut_case_match_check_2:  #166 (line in Coconut source)
        inner = _coconut_match_set_name_inner  #166 (line in Coconut source)
        func = _coconut_match_set_name_func  #166 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #166 (line in Coconut source)
        return (asAction(inner), (func, frames), env)  #167 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #168 (line in Coconut source)
        if TYPE_CHECKING:  #168 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #168 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #168 (line in Coconut source)
            x = _coconut_sentinel  #168 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Pure):  #168 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Pure and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Pure, '_Pure', 1)  #168 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #168 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5[0]  #168 (line in Coconut source)
                _coconut_case_match_check_2 = True  #168 (line in Coconut source)
        if _coconut_case_match_check_2:  #168 (line in Coconut source)
            x = _coconut_match_set_name_x  #168 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #168 (line in Coconut source)
            return _coconut_tail_call_of(_go_on)(x, frames, env)  #169 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #170 (line in Coconut source)
        if TYPE_CHECKING:  #170 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #170 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #170 (line in Coconut source)
            func = _coconut_sentinel  #170 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Run):  #170 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Run and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Run, '_Run', 1)  #170 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #170 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_6[0]  #170 (line in Coconut source)
                _coconut_case_match_check_2 = True  #170 (line in Coconut source)
        if _coconut_case_match_check_2:  #170 (line in Coconut source)
            func = _coconut_match_set_name_func  #170 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #170 (line in Coconut source)
            return _coconut_tail_call_of(_go_on)(unIO(func(env)), frames, env)  #171 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #172 (line in Coconut source)
        if TYPE_CHECKING:  #172 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #172 (line in Coconut source)
            _coconut_match_set_name_change = _coconut_sentinel  #172 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #172 (line in Coconut source)
            change = _coconut_sentinel  #172 (line in Coconut source)
            inner = _coconut_sentinel  #172 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Within):  #172 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Within and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Within, '_Within', 2)  #172 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #172 (line in Coconut source)
                _coconut_match_set_name_change = _coconut_match_temp_7[0]  #172 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_7[1]  #172 (line in Coconut source)
                _coconut_case_match_check_2 = True  #172 (line in Coconut source)
        if _coconut_case_match_check_2:  #172 (line in Coconut source)
            change = _coconut_match_set_name_change  #172 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #172 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #172 (line in Coconut source)
            return (asAction(inner), (_Restore(env, None), frames), change(env))  #173 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #174 (line in Coconut source)
        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #174 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #174 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #174 (line in Coconut source)
            inner = _coconut_sentinel  #174 (line in Coconut source)
            handler = _coconut_sentinel  #174 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Catch):  #174 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Catch and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Catch, '_Catch', 2)  #174 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #174 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_8[0]  #174 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_8[1]  #174 (line in Coconut source)
                _coconut_case_match_check_2 = True  #174 (line in Coconut source)
        if _coconut_case_match_check_2:  #174 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #174 (line in Coconut source)
            handler = _coconut_match_set_name_handler  #174 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #174 (line in Coconut source)
            return (asAction(inner), (_Restore(env, handler), frames), env)  #175 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #176 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #176 (line in Coconut source)
            _coconut_match_set_name_register = _coconut_sentinel  #176 (line in Coconut source)
            register = _coconut_sentinel  #176 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Capture):  #176 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Capture and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Capture, '_Capture', 1)  #176 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #176 (line in Coconut source)
                _coconut_match_set_name_register = _coconut_match_temp_9[0]  #176 (line in Coconut source)
                _coconut_case_match_check_2 = True  #176 (line in Coconut source)
        if _coconut_case_match_check_2:  #176 (line in Coconut source)
            register = _coconut_match_set_name_register  #176 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #176 (line in Coconut source)
            unIO(register(env, _coconut_lambda_partial(either, lambda exc: IO(lambda: _run(throwAction(exc), frames, env)), lambda x: IO(  #177 (line in Coconut source)
                lambda: _run(Action(_Pure(x)), frames, env)))))  #178 (line in Coconut source)
            return None  #180 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #165 (line in Coconut source)
        if TYPE_CHECKING:  #165 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #165 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Bind, 2)[0] or Bind) or _coconut.isinstance(_coconut_case_match_to_2, _Pure) or _coconut.isinstance(_coconut_case_match_to_2, _Run) or _coconut.isinstance(_coconut_case_match_to_2, _Within) or _coconut.isinstance(_coconut_case_match_to_2, _Catch) or _coconut.isinstance(_coconut_case_match_to_2, _Capture):  #165 (line in Coconut source)
                _coconut.match_already_handled()  #165 (line in Coconut source)
            else:  #165 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #165 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #165 (line in Coconut source)
            try: assert not _coconut.isinstance(m.step, (_coconut.unhandled_data_type(Bind, 2)[0] or Bind, _Pure, _Run, _Within, _Catch, _Capture))  #165 (line in Coconut source)
            finally: pass  #165 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #163 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _attempt(m: Action, frames: T.Any, env: T.Any) -> _coconut.typing.Union[_Next, _Finished, None]:  #183 (line in Coconut source)
    try:  #184 (line in Coconut source)
        return _step(m, frames, env)  #185 (line in Coconut source)
    except Exception as exc:  #186 (line in Coconut source)
        return _coconut_tail_call_of(_unwind)(exc, frames)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempt)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _run(m: Action, frames: T.Any, env: T.Any) -> None:  #190 (line in Coconut source)
    while True:  #190 (line in Coconut source)
        _coconut_case_match_to_3 = _attempt(m, frames, env)  #191 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #192 (line in Coconut source)
        if TYPE_CHECKING:  #192 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #192 (line in Coconut source)
        if _coconut_case_match_to_3 is None:  #192 (line in Coconut source)
            _coconut_case_match_check_3 = True  #192 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #192 (line in Coconut source)
            return None  #193 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #194 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #194 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #194 (line in Coconut source)
                func = _coconut_sentinel  #194 (line in Coconut source)
                result = _coconut_sentinel  #194 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Finished):  #194 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Finished and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Finished, '_Finished', 2)  #194 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #194 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_10[0]  #194 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_10[1]  #194 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #194 (line in Coconut source)
            if _coconut_case_match_check_3:  #194 (line in Coconut source)
                func = _coconut_match_set_name_func  #194 (line in Coconut source)
                result = _coconut_match_set_name_result  #194 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #194 (line in Coconut source)
                unIO(func(result))  #195 (line in Coconut source)
                return None  #196 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #197 (line in Coconut source)
            if TYPE_CHECKING:  #197 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #197 (line in Coconut source)
                try: assert not _coconut.isinstance(_coconut_case_match_to_3, _Finished) and _coconut_case_match_to_3 is not None  #197 (line in Coconut source)
                finally: pass  #197 (line in Coconut source)
                _coconut_match_set_name_next_m = _coconut_sentinel  #197 (line in Coconut source)
                _coconut_match_set_name_next_frames = _coconut_sentinel  #197 (line in Coconut source)
                _coconut_match_set_name_next_env = _coconut_sentinel  #197 (line in Coconut source)
                next_m = _coconut_sentinel  #197 (line in Coconut source)
                next_frames = _coconut_sentinel  #197 (line in Coconut source)
                next_env = _coconut_sentinel  #197 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 3):  #197 (line in Coconut source)
                _coconut_match_set_name_next_m = _coconut_case_match_to_3[0]  #197 (line in Coconut source)
                _coconut_match_set_name_next_frames = _coconut_case_match_to_3[1]  #197 (line in Coconut source)
                _coconut_match_set_name_next_env = _coconut_case_match_to_3[2]  #197 (line in Coconut source)
                _coconut_case_match_check_3 = True  #197 (line in Coconut source)
            if _coconut_case_match_check_3:  #197 (line in Coconut source)
                next_m = _coconut_match_set_name_next_m  #197 (line in Coconut source)
                next_frames = _coconut_match_set_name_next_frames  #197 (line in Coconut source)
                next_env = _coconut_match_set_name_next_env  #197 (line in Coconut source)
            if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #197 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (next_m, next_frames, next_env):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #197 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #197 (line in Coconut source)
                try:  #198 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_1  #198 (line in Coconut source)
                except _coconut.NameError:  #198 (line in Coconut source)
                    _coconut_tre_check_0 = False  #198 (line in Coconut source)
                if _coconut_tre_check_0:  #198 (line in Coconut source)
                    (m, frames, env,) = (next_m, next_frames, next_env,)  #198 (line in Coconut source)
                    continue  #198 (line in Coconut source)
                else:  #198 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(next_m, next_frames, next_env)  #198 (line in Coconut source)

        return None  #190 (line in Coconut source)

_coconut_recursive_func_1 = _run  #190 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #190 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #201 (line in Coconut source)

@_coconut_tco  #201 (line in Coconut source)
def runAction(env: T.Any, m: Action[_coconut_typevar_A_6], done: _coconut.typing.Callable[[Either[BaseException, _coconut_typevar_A_6]], IO[T.Any]]) -> IO[Unit]:  #201 (line in Coconut source)
    """
    runAction :: Global -> Local -> Action a -> Capture (Either SomeException a)
    -- runs m until it ends, and then done with its result, or until it has
    --  to wait for something, which runs the rest
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run(asAction(m), (_Finish(done), ()), env) or ())  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAction)  #201 (line in Coconut source)


__all__ = [  #210 (line in Coconut source)
    "Action",  #211 (line in Coconut source)
    "asAction",  #212 (line in Coconut source)
    "throwAction",  #213 (line in Coconut source)
    "withEnv",  #214 (line in Coconut source)
    "within",  #215 (line in Coconut source)
    "catchAction",  #216 (line in Coconut source)
    "tryAction",  #217 (line in Coconut source)
    "capture",  #218 (line in Coconut source)
    "runAction"]  #219 (line in Coconut source)
