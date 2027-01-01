#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdef7cd25

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

class _Run(_coconut.NamedTuple("_Run", [("func", '_coconut.typing.Callable[[T.Any], IO[T.Any]]')])):  #23 (line in Coconut source)
    """Runs an IO action, given the environment."""  #24 (line in Coconut source)


    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('func',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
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

class _Within(_coconut.NamedTuple("_Within", [("change", '_coconut.typing.Callable[[T.Any], T.Any]'), ("m", 'T.Any')])):  #27 (line in Coconut source)
    """Runs m in a changed environment."""  #28 (line in Coconut source)


    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('change', 'm')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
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

class _Catch(_coconut.NamedTuple("_Catch", [("m", 'T.Any'), ("handler", '_coconut.typing.Callable[[BaseException], T.Any]')])):  #31 (line in Coconut source)
    """Runs m, and then what handler gives for an exception in it."""  #32 (line in Coconut source)


    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('m', 'handler')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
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

class _Capture(_coconut.NamedTuple("_Capture", [("register", '_coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]], IO[T.Any]]')])):  #35 (line in Coconut source)
    """Stops here, and goes on once what register got has been called."""  #36 (line in Coconut source)


    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('register',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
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
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #67 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_Action(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __match_args__ = ('step',)  #39 (line in Coconut source)
        def __new__(cls, step: 'T.Any') -> 'Action[_coconut.typing.Any]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def step(self) -> 'T.Any':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_Action(_coconut.NamedTuple("Action", [("step", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        step: T.Any  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #39 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #39 (line in Coconut source)
        __iter_getitem__ = None  #39 (line in Coconut source)

    @staticmethod  #45 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Action[_coconut_typevar_B_0]:  #46 (line in Coconut source)
        return Action(_Pure(x))  #46 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Action[_coconut_typevar_B_1]]) -> Action[_coconut_typevar_B_1]:  #48 (line in Coconut source)
        return Action(Bind(self, func))  #48 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_2]) -> Action[_coconut_typevar_B_2]:  #50 (line in Coconut source)
        return Action(  #50 (line in Coconut source)
            Bind(self, _coconut_base_compose(func, (Action.__pure__, 0, False))))  #51 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def __fail__(msg: str) -> Action[T.Any]:  #55 (line in Coconut source)
        return _coconut_tail_call_of(throwAction)(userError(msg))  #56 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def __throwM__(exc: BaseException) -> Action[T.Any]:  #59 (line in Coconut source)
        return _coconut_tail_call_of(throwAction)(exc)  #59 (line in Coconut source)


    @staticmethod  #61 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def __liftIO__(io: IO[_coconut_typevar_B_3]) -> Action[_coconut_typevar_B_3]:  #62 (line in Coconut source)
        return _coconut_tail_call_of(liftAction)(io)  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    def __mempty__() -> Action[T.Any]:  #65 (line in Coconut source)
        return Action(_Pure(mempty))  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __mappend__(  #67 (line in Coconut source)
        self, other: Action[_coconut_typevar_B_4]) -> Action[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_4]]:  #68 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #67 (line in Coconut source)
            mappend, self, other)  #68 (line in Coconut source)


    def __repr__(self) -> str:  #71 (line in Coconut source)
        return "<Action>"  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step',))  #71 (line in Coconut source)

_nullAction: Action[None] = Action(_Pure(None))  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def asAction(m: Action[_coconut_typevar_A_1]) -> Action[_coconut_typevar_A_1]:  #77 (line in Coconut source)
    """
    asAction :: Action a -> Action a
    -- resolves placeholders like pure(x) and liftIO(io)
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, T.cast(T.Any, _nullAction))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asAction)  #77 (line in Coconut source)


def _raise(exc: BaseException) -> T.NoReturn:  #85 (line in Coconut source)
    raise exc  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #85 (line in Coconut source)


def throwAction(exc: BaseException) -> Action[T.Any]:  #89 (line in Coconut source)
    return Action(  #89 (line in Coconut source)
        _Run(lambda _: IO(lambda: _raise(exc))))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwAction)  #89 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #94 (line in Coconut source)

def liftAction(io: IO[_coconut_typevar_A_2]) -> Action[_coconut_typevar_A_2]:  #94 (line in Coconut source)
    """
    liftIO, for when the type of the action isn't known otherwise
    """  #97 (line in Coconut source)
    return Action(_Run(lambda _: io))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftAction)  #94 (line in Coconut source)


def withEnv(func: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> Action[T.Any]:  #101 (line in Coconut source)
    """An IO action that gets the environment."""  #102 (line in Coconut source)
    return Action(_Run(func))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withEnv)  #101 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #106 (line in Coconut source)

def within(change:  #106 (line in Coconut source)
    _coconut.typing.Callable[[T.Any], T.Any],  #107 (line in Coconut source)
    m: Action[_coconut_typevar_A_3]) -> Action[_coconut_typevar_A_3]:  #108 (line in Coconut source)
    return Action(_Within(change, m))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #106 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #112 (line in Coconut source)

def catchAction(  #112 (line in Coconut source)
    m: Action[_coconut_typevar_A_4],  #113 (line in Coconut source)
    handler: _coconut.typing.Callable[[BaseException], Action[_coconut_typevar_A_4]]) -> Action[_coconut_typevar_A_4]:  #114 (line in Coconut source)
    return Action(_Catch(m, handler))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchAction)  #112 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def tryAction(m: Action[_coconut_typevar_A_5]) -> Action[Either[BaseException, _coconut_typevar_A_5]]:  #118 (line in Coconut source)
    return _coconut_tail_call_of(catchAction)((fmap)(Right, m), _coconut_base_compose(Left, (Action.__pure__, 0, False)))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryAction)  #118 (line in Coconut source)


def capture(  #122 (line in Coconut source)
    register: _coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]], IO[T.Any]]  #123 (line in Coconut source)
    ) -> Action[T.Any]:  #124 (line in Coconut source)
    """
    captureRAW :: Capture (Either SomeException a) -> RAW k v ro rw a
    -- register gets the environment and an action that goes on (from where
    --  it's run) with a result, which has to run exactly once
    """  #129 (line in Coconut source)
    return Action(_Capture(register))  #130 (line in Coconut source)


# The interpreter's frames, on a cons list, are functions to call with a
#  result, and these:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capture)  #122 (line in Coconut source)


class _Restore(_coconut.NamedTuple("_Restore", [("env", 'T.Any'), ("handler", '_coconut.typing.Optional[(_coconut.typing.Callable[[BaseException], T.Any])]')])):  #137 (line in Coconut source)
    """The end of a _Within or a _Catch, with the environment outside of it."""  #138 (line in Coconut source)


    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('env', 'handler')  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        env: T.Any  #137 (line in Coconut source)
        handler: _coconut.typing.Optional[(_coconut.typing.Callable[[BaseException], T.Any])]  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (env, handler,) = _coconut.data_field_getters(2)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('env', 'handler'))  #137 (line in Coconut source)

class _Finish(_coconut.NamedTuple("_Finish", [("func", '_coconut.typing.Callable[[Either[BaseException, T.Any]], IO[T.Any]]')])):  #141 (line in Coconut source)
    """The end."""  #142 (line in Coconut source)


    __slots__ = ()  #141 (line in Coconut source)
    _coconut_is_data = True  #141 (line in Coconut source)
    __match_args__ = ('func',)  #141 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #141 (line in Coconut source)
    def __eq__(self, other):  #141 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #141 (line in Coconut source)
    def __hash__(self):  #141 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        func: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[T.Any]]  #141 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #141 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #141 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #141 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #141 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #141 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #141 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #141 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #141 (line in Coconut source)

class _Finished(_coconut.NamedTuple("_Finished", [("func", '_coconut.typing.Callable[[Either[BaseException, T.Any]], IO[T.Any]]'), ("result", 'Either[BaseException, T.Any]')])):  #145 (line in Coconut source)
    """What's left when an action has ended."""  #149 (line in Coconut source)


    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ('func', 'result')  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        func: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[T.Any]]  #145 (line in Coconut source)
        result: Either[BaseException, T.Any]  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, result,) = _coconut.data_field_getters(2)  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'result'))  #145 (line in Coconut source)

if TYPE_CHECKING:  #152 (line in Coconut source)
    _Next = _coconut.TypeAliasType("_Next", '(_coconut.typing.Tuple[T.Any, T.Any, T.Any])')  # type: _coconut.typing.TypeAlias  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    _Next = _coconut_type_alias('_Next', '(_coconut.typing.Tuple[T.Any, T.Any, T.Any])', _coconut.globals())  #152 (line in Coconut source)



@_coconut_tco  #155 (line in Coconut source)
def _go_on(x: T.Any, frames: T.Any, env: T.Any) -> _coconut.typing.Union[_Next, _Finished]:  #155 (line in Coconut source)
    while True:  #155 (line in Coconut source)
        frame, rest = frames  #156 (line in Coconut source)
        _coconut_case_match_to_0 = frame  #157 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #158 (line in Coconut source)
        if TYPE_CHECKING:  #158 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #158 (line in Coconut source)
            _coconut_match_set_name_outer = _coconut.unmatched  #158 (line in Coconut source)
            outer = _coconut.unmatched  #158 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Restore):  #158 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Restore and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Restore, '_Restore', 2)  #158 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #158 (line in Coconut source)
                _coconut_match_set_name_outer = _coconut_match_temp_0[0]  #158 (line in Coconut source)
                _coconut_case_match_check_0 = True  #158 (line in Coconut source)
        if _coconut_case_match_check_0:  #158 (line in Coconut source)
            outer = _coconut_match_set_name_outer  #158 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #158 (line in Coconut source)
            try:  #159 (line in Coconut source)
                _coconut_tre_check_0 = _go_on is _coconut_recursive_func_0  #159 (line in Coconut source)
            except _coconut.NameError:  #159 (line in Coconut source)
                _coconut_tre_check_0 = False  #159 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #159 (line in Coconut source)
                (x, frames, env,) = (x, rest, outer,)  #159 (line in Coconut source)
                continue  #159 (line in Coconut source)
            else:  #159 (line in Coconut source)
                return _coconut_tail_call_of(_go_on)(x, rest, outer)  #159 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #160 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #160 (line in Coconut source)
                func = _coconut.unmatched  #160 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Finish):  #160 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Finish and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Finish, '_Finish', 1)  #160 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #160 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_1[0]  #160 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_case_match_check_0:  #160 (line in Coconut source)
                func = _coconut_match_set_name_func  #160 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
                return _Finished(func, Right(x))  #161 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_Restore, _Finish))  #162 (line in Coconut source)
            return (asAction(frame(x)), rest, env)  #163 (line in Coconut source)
        return None  #155 (line in Coconut source)

_coconut_recursive_func_0 = _go_on  #155 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go_on)  #155 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _unwind(exc: BaseException, frames: T.Any) -> _coconut.typing.Union[_Next, _Finished]:  #166 (line in Coconut source)
    frame, rest = frames  #167 (line in Coconut source)
    _coconut_case_match_to_1 = frame  #168 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #169 (line in Coconut source)
    if TYPE_CHECKING:  #169 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #169 (line in Coconut source)
        _coconut_match_set_name_outer = _coconut.unmatched  #169 (line in Coconut source)
        _coconut_match_set_name_handler = _coconut.unmatched  #169 (line in Coconut source)
        outer = _coconut.unmatched  #169 (line in Coconut source)
        handler = _coconut.unmatched  #169 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _Restore):  #169 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Restore and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _Restore, '_Restore', 2)  #169 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #169 (line in Coconut source)
            _coconut_match_set_name_outer = _coconut_match_temp_2[0]  #169 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_match_temp_2[1]  #169 (line in Coconut source)
            _coconut_case_match_check_1 = True  #169 (line in Coconut source)
    if _coconut_case_match_check_1:  #169 (line in Coconut source)
        outer = _coconut_match_set_name_outer  #169 (line in Coconut source)
        handler = _coconut_match_set_name_handler  #169 (line in Coconut source)
    if _coconut_case_match_check_1 and not (handler is not None):  #169 (line in Coconut source)
        _coconut_case_match_check_1 = False  #169 (line in Coconut source)

    if _coconut_case_match_check_1 is True:  #169 (line in Coconut source)
        if TYPE_CHECKING:  #169 (line in Coconut source)
            assert handler is not None  #169 (line in Coconut source)
        return (_failed, ((lambda _: handler(exc)), rest), outer)  #170 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #171 (line in Coconut source)
        if TYPE_CHECKING:  #171 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #171 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #171 (line in Coconut source)
            func = _coconut.unmatched  #171 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Finish):  #171 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Finish and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Finish, '_Finish', 1)  #171 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #171 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3[0]  #171 (line in Coconut source)
                _coconut_case_match_check_1 = True  #171 (line in Coconut source)
        if _coconut_case_match_check_1:  #171 (line in Coconut source)
            func = _coconut_match_set_name_func  #171 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #171 (line in Coconut source)
            return _Finished(func, Left(exc))  #172 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #173 (line in Coconut source)
        return _coconut_tail_call_of(_unwind)(exc, rest)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwind)  #166 (line in Coconut source)


_failed: Action[T.Any] = Action(_Pure(None))  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #177 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def _step(m: Action, frames: T.Any, env: T.Any) -> _coconut.typing.Union[_Next, _Finished, None]:  #180 (line in Coconut source)
    # (a hot loop: a case def would check everything again for every case)
    _coconut_case_match_to_2 = m.step  #182 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #183 (line in Coconut source)
    if TYPE_CHECKING:  #183 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #183 (line in Coconut source)
        _coconut_match_set_name_inner = _coconut.unmatched  #183 (line in Coconut source)
        _coconut_match_set_name_func = _coconut.unmatched  #183 (line in Coconut source)
        inner = _coconut.unmatched  #183 (line in Coconut source)
        func = _coconut.unmatched  #183 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Bind if TYPE_CHECKING or _coconut_type(Bind) is _coconut_type else _coconut_checkable(Bind)):  #183 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #183 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #183 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_match_temp_4[0]  #183 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_4[1]  #183 (line in Coconut source)
            _coconut_case_match_check_2 = True  #183 (line in Coconut source)
    if _coconut_case_match_check_2:  #183 (line in Coconut source)
        inner = _coconut_match_set_name_inner  #183 (line in Coconut source)
        func = _coconut_match_set_name_func  #183 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #183 (line in Coconut source)
        return (asAction(inner), (func, frames), env)  #184 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #185 (line in Coconut source)
        if TYPE_CHECKING:  #185 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #185 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #185 (line in Coconut source)
            x = _coconut.unmatched  #185 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Pure):  #185 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Pure and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Pure, '_Pure', 1)  #185 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #185 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5[0]  #185 (line in Coconut source)
                _coconut_case_match_check_2 = True  #185 (line in Coconut source)
        if _coconut_case_match_check_2:  #185 (line in Coconut source)
            x = _coconut_match_set_name_x  #185 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #185 (line in Coconut source)
            return _coconut_tail_call_of(_go_on)(x, frames, env)  #186 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #187 (line in Coconut source)
        if TYPE_CHECKING:  #187 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #187 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #187 (line in Coconut source)
            func = _coconut.unmatched  #187 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Run):  #187 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Run and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Run, '_Run', 1)  #187 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #187 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_6[0]  #187 (line in Coconut source)
                _coconut_case_match_check_2 = True  #187 (line in Coconut source)
        if _coconut_case_match_check_2:  #187 (line in Coconut source)
            func = _coconut_match_set_name_func  #187 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #187 (line in Coconut source)
            return _coconut_tail_call_of(_go_on)(unIO(func(env)), frames, env)  #188 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #189 (line in Coconut source)
        if TYPE_CHECKING:  #189 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #189 (line in Coconut source)
            _coconut_match_set_name_change = _coconut.unmatched  #189 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut.unmatched  #189 (line in Coconut source)
            change = _coconut.unmatched  #189 (line in Coconut source)
            inner = _coconut.unmatched  #189 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Within):  #189 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Within and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Within, '_Within', 2)  #189 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #189 (line in Coconut source)
                _coconut_match_set_name_change = _coconut_match_temp_7[0]  #189 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_7[1]  #189 (line in Coconut source)
                _coconut_case_match_check_2 = True  #189 (line in Coconut source)
        if _coconut_case_match_check_2:  #189 (line in Coconut source)
            change = _coconut_match_set_name_change  #189 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #189 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #189 (line in Coconut source)
            return (asAction(inner), (_Restore(env, None), frames), change(env))  #190 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #191 (line in Coconut source)
        if TYPE_CHECKING:  #191 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #191 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut.unmatched  #191 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut.unmatched  #191 (line in Coconut source)
            inner = _coconut.unmatched  #191 (line in Coconut source)
            handler = _coconut.unmatched  #191 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Catch):  #191 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Catch and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Catch, '_Catch', 2)  #191 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #191 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_8[0]  #191 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_8[1]  #191 (line in Coconut source)
                _coconut_case_match_check_2 = True  #191 (line in Coconut source)
        if _coconut_case_match_check_2:  #191 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #191 (line in Coconut source)
            handler = _coconut_match_set_name_handler  #191 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #191 (line in Coconut source)
            return (asAction(inner), (_Restore(env, handler), frames), env)  #192 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #193 (line in Coconut source)
        if TYPE_CHECKING:  #193 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #193 (line in Coconut source)
            _coconut_match_set_name_register = _coconut.unmatched  #193 (line in Coconut source)
            register = _coconut.unmatched  #193 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Capture):  #193 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Capture and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Capture, '_Capture', 1)  #193 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #193 (line in Coconut source)
                _coconut_match_set_name_register = _coconut_match_temp_9[0]  #193 (line in Coconut source)
                _coconut_case_match_check_2 = True  #193 (line in Coconut source)
        if _coconut_case_match_check_2:  #193 (line in Coconut source)
            register = _coconut_match_set_name_register  #193 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #193 (line in Coconut source)
            unIO(register(env, _coconut_lambda_partial(either, lambda exc: IO(lambda: _run(throwAction(exc), frames, env)), lambda x: IO(  #194 (line in Coconut source)
                lambda: _run(Action(_Pure(x)), frames, env)))))  #195 (line in Coconut source)
            return None  #197 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #182 (line in Coconut source)
        if TYPE_CHECKING:  #182 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #182 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Bind, 2)[0] or Bind) or _coconut.isinstance(_coconut_case_match_to_2, _Pure) or _coconut.isinstance(_coconut_case_match_to_2, _Run) or _coconut.isinstance(_coconut_case_match_to_2, _Within) or _coconut.isinstance(_coconut_case_match_to_2, _Catch) or _coconut.isinstance(_coconut_case_match_to_2, _Capture):  #182 (line in Coconut source)
                _coconut.match_already_handled()  #182 (line in Coconut source)
            else:  #182 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #182 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #182 (line in Coconut source)
            assert not _coconut.isinstance(m.step, (_coconut.unhandled_data_type(Bind, 2)[0] or Bind, _Pure, _Run, _Within, _Catch, _Capture))  #182 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #180 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def _attempt(m: Action, frames: T.Any, env: T.Any) -> _coconut.typing.Union[_Next, _Finished, None]:  #200 (line in Coconut source)
    try:  #201 (line in Coconut source)
        return _step(m, frames, env)  #202 (line in Coconut source)
    except Exception as exc:  #203 (line in Coconut source)
        return _coconut_tail_call_of(_unwind)(exc, frames)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempt)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def _run(m: Action, frames: T.Any, env: T.Any) -> None:  #207 (line in Coconut source)
    while True:  #207 (line in Coconut source)
        _coconut_case_match_to_3 = _attempt(m, frames, env)  #208 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #209 (line in Coconut source)
        if TYPE_CHECKING:  #209 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #209 (line in Coconut source)
        if _coconut_case_match_to_3 is None:  #209 (line in Coconut source)
            _coconut_case_match_check_3 = True  #209 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #209 (line in Coconut source)
            return None  #210 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #211 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #211 (line in Coconut source)
                _coconut_match_set_name_result = _coconut.unmatched  #211 (line in Coconut source)
                func = _coconut.unmatched  #211 (line in Coconut source)
                result = _coconut.unmatched  #211 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Finished):  #211 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Finished and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Finished, '_Finished', 2)  #211 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #211 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_10[0]  #211 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_10[1]  #211 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #211 (line in Coconut source)
            if _coconut_case_match_check_3:  #211 (line in Coconut source)
                func = _coconut_match_set_name_func  #211 (line in Coconut source)
                result = _coconut_match_set_name_result  #211 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #211 (line in Coconut source)
                unIO(func(result))  #212 (line in Coconut source)
                return None  #213 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #214 (line in Coconut source)
            if TYPE_CHECKING:  #214 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #214 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_3, _Finished) and _coconut_case_match_to_3 is not None  #214 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #214 (line in Coconut source)
                _coconut_match_set_name_next_m = _coconut.unmatched  #214 (line in Coconut source)
                _coconut_match_set_name_next_frames = _coconut.unmatched  #214 (line in Coconut source)
                _coconut_match_set_name_next_env = _coconut.unmatched  #214 (line in Coconut source)
                next_m = _coconut.unmatched  #214 (line in Coconut source)
                next_frames = _coconut.unmatched  #214 (line in Coconut source)
                next_env = _coconut.unmatched  #214 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 3):  #214 (line in Coconut source)
                _coconut_match_set_name_next_m = _coconut_case_match_to_3[0]  #214 (line in Coconut source)
                _coconut_match_set_name_next_frames = _coconut_case_match_to_3[1]  #214 (line in Coconut source)
                _coconut_match_set_name_next_env = _coconut_case_match_to_3[2]  #214 (line in Coconut source)
                _coconut_case_match_check_3 = True  #214 (line in Coconut source)
            if _coconut_case_match_check_3:  #214 (line in Coconut source)
                next_m = _coconut_match_set_name_next_m  #214 (line in Coconut source)
                next_frames = _coconut_match_set_name_next_frames  #214 (line in Coconut source)
                next_env = _coconut_match_set_name_next_env  #214 (line in Coconut source)
            if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #214 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (next_m, next_frames, next_env)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #214 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #214 (line in Coconut source)
                try:  #215 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_1  #215 (line in Coconut source)
                except _coconut.NameError:  #215 (line in Coconut source)
                    _coconut_tre_check_0 = False  #215 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #215 (line in Coconut source)
                    (m, frames, env,) = (next_m, next_frames, next_env,)  #215 (line in Coconut source)
                    continue  #215 (line in Coconut source)
                else:  #215 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(next_m, next_frames, next_env)  #215 (line in Coconut source)

        return None  #207 (line in Coconut source)

_coconut_recursive_func_1 = _run  #207 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #207 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #218 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def runAction(  #218 (line in Coconut source)
    env: T.Any,  #219 (line in Coconut source)
    m: Action[_coconut_typevar_A_6],  #220 (line in Coconut source)
    done: _coconut.typing.Callable[[Either[BaseException, _coconut_typevar_A_6]], IO[T.Any]]  #221 (line in Coconut source)
    ) -> IO[Unit]:  #222 (line in Coconut source)
    """
    runAction :: Global -> Local -> Action a -> Capture (Either SomeException a)
    -- runs m until it ends, and then done with its result, or until it has
    --  to wait for something, which runs the rest
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run(asAction(m), (_Finish(done), ()), env) or ())  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAction)  #218 (line in Coconut source)


__all__ = [  #231 (line in Coconut source)
    "Action",  #232 (line in Coconut source)
    "asAction",  #233 (line in Coconut source)
    "throwAction",  #234 (line in Coconut source)
    "withEnv",  #235 (line in Coconut source)
    "within",  #236 (line in Coconut source)
    "catchAction",  #237 (line in Coconut source)
    "tryAction",  #238 (line in Coconut source)
    "capture",  #239 (line in Coconut source)
    "runAction"]  #240 (line in Coconut source)
