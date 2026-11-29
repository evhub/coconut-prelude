#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe5f074d0

# Compiled with Coconut version 3.2.0-post_dev26
# This file was compiled from main.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.2.0-post_dev26', '35', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
_coconut_pop_path = False
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    if _coconut_cached__coconut__ is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_cached__coconut__
        del _coconut_sys.modules['__coconut__']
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
from __coconut__ import *
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_call_set_names, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_reiterable, _coconut_self_match_types, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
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

# Helpers:

#### Operators:


#### Imports:
import sys  #18 (line in Coconut source)
import fractions as _fractions  #19 (line in Coconut source)
import math as _math  #20 (line in Coconut source)
import ast as _ast  #21 (line in Coconut source)
from math import gcd as _gcd  #22 (line in Coconut source)

from prelude.util import *  # type: ignore  #24 (line in Coconut source)

#### Untyped built-ins:
_max = max  # type: _coconut.typing.Callable[..., T.Any]  #27 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #27 (line in Coconut source)
    __annotations__ = {}  #27 (line in Coconut source)
__annotations__["_max"] = '_coconut.typing.Callable[..., T.Any]'  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)
_min = min  # type: _coconut.typing.Callable[..., T.Any]  #28 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #28 (line in Coconut source)
    __annotations__ = {}  #28 (line in Coconut source)
__annotations__["_min"] = '_coconut.typing.Callable[..., T.Any]'  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)
_zip = zip  # type: _coconut.typing.Callable[..., T.Any]  #29 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #29 (line in Coconut source)
    __annotations__ = {}  #29 (line in Coconut source)
__annotations__["_zip"] = '_coconut.typing.Callable[..., T.Any]'  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)
_abs = abs  # type: _coconut.typing.Callable[..., T.Any]  #30 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #30 (line in Coconut source)
    __annotations__ = {}  #30 (line in Coconut source)
__annotations__["_abs"] = '_coconut.typing.Callable[..., T.Any]'  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)
_round = round  # type: _coconut.typing.Callable[..., T.Any]  #31 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #31 (line in Coconut source)
    __annotations__ = {}  #31 (line in Coconut source)
__annotations__["_round"] = '_coconut.typing.Callable[..., T.Any]'  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)
_fmap = fmap  # type: _coconut.typing.Callable[..., T.Any]  # type: ignore  #32 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  # type: ignore  #32 (line in Coconut source)
    __annotations__ = {}  # type: ignore  #32 (line in Coconut source)
__annotations__["_fmap"] = '_coconut.typing.Callable[..., T.Any]'  # type: ignore  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  # type: ignore  #32 (line in Coconut source)
_reduce = reduce  # type: _coconut.typing.Callable[..., T.Any]  #33 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #33 (line in Coconut source)
    __annotations__ = {}  #33 (line in Coconut source)
__annotations__["_reduce"] = '_coconut.typing.Callable[..., T.Any]'  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)
_all = all  # type: _coconut.typing.Callable[..., T.Any]  #34 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #34 (line in Coconut source)
    __annotations__ = {}  #34 (line in Coconut source)
__annotations__["_all"] = '_coconut.typing.Callable[..., T.Any]'  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)
_any = any  # type: _coconut.typing.Callable[..., T.Any]  #35 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #35 (line in Coconut source)
    __annotations__ = {}  #35 (line in Coconut source)
__annotations__["_any"] = '_coconut.typing.Callable[..., T.Any]'  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
_map = map  # type: _coconut.typing.Callable[..., T.Any]  #36 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #36 (line in Coconut source)
    __annotations__ = {}  #36 (line in Coconut source)
__annotations__["_map"] = '_coconut.typing.Callable[..., T.Any]'  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)
_filter = filter  # type: _coconut.typing.Callable[..., T.Any]  #37 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #37 (line in Coconut source)
    __annotations__ = {}  #37 (line in Coconut source)
__annotations__["_filter"] = '_coconut.typing.Callable[..., T.Any]'  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
_int = int  # type: _coconut.typing.Callable[..., T.Any]  #38 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #38 (line in Coconut source)
    __annotations__ = {}  #38 (line in Coconut source)
__annotations__["_int"] = '_coconut.typing.Callable[..., T.Any]'  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)
_sum = sum  # type: _coconut.typing.Callable[..., T.Any]  #39 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #39 (line in Coconut source)
    __annotations__ = {}  #39 (line in Coconut source)
__annotations__["_sum"] = '_coconut.typing.Callable[..., T.Any]'  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)
_reversed = reversed  # type: _coconut.typing.Callable[..., T.Any]  #40 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #40 (line in Coconut source)
    __annotations__ = {}  #40 (line in Coconut source)
__annotations__["_reversed"] = '_coconut.typing.Callable[..., T.Any]'  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)
_print = print  # type: _coconut.typing.Callable[..., T.Any]  #41 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #41 (line in Coconut source)
    __annotations__ = {}  #41 (line in Coconut source)
__annotations__["_print"] = '_coconut.typing.Callable[..., T.Any]'  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)
_cycle = cycle  # type: _coconut.typing.Callable[..., T.Any]  # type: ignore  #42 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  # type: ignore  #42 (line in Coconut source)
    __annotations__ = {}  # type: ignore  #42 (line in Coconut source)
__annotations__["_cycle"] = '_coconut.typing.Callable[..., T.Any]'  # type: ignore  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  # type: ignore  #42 (line in Coconut source)
_ceil = _math.ceil  # type: _coconut.typing.Callable[..., T.Any]  #43 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #43 (line in Coconut source)
    __annotations__ = {}  #43 (line in Coconut source)
__annotations__["_ceil"] = '_coconut.typing.Callable[..., T.Any]'  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)
_floor = _math.floor  # type: _coconut.typing.Callable[..., T.Any]  #44 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #44 (line in Coconut source)
    __annotations__ = {}  #44 (line in Coconut source)
__annotations__["_floor"] = '_coconut.typing.Callable[..., T.Any]'  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)
_iterate = iterate  # type: _coconut.typing.Callable[..., T.Any]  #45 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #45 (line in Coconut source)
    __annotations__ = {}  #45 (line in Coconut source)
__annotations__["_iterate"] = '_coconut.typing.Callable[..., T.Any]'  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)




# Standard types, classes, and related functions:

## Basic data types:

#### Bool:
Bool = bool  #55 (line in Coconut source)

not_ = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[bool], bool]  #57 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #57 (line in Coconut source)
    __annotations__ = {}  #57 (line in Coconut source)
__annotations__["not_"] = '_coconut.typing.Callable[[bool], bool]'  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
not_ = (_coconut.operator.not_)  #58 (line in Coconut source)

otherwise = True  # type: bool  #60 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #60 (line in Coconut source)
    __annotations__ = {}  #60 (line in Coconut source)
__annotations__["otherwise"] = 'bool'  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)

#### Maybe:
class Maybe():  #63 (line in Coconut source)
    @staticmethod  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def __pure__(x: 'Ta') -> 'Maybe':  #65 (line in Coconut source)
        return _coconut_tail_call(Just, x)  #65 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    def __fail__(msg: 'str') -> 'Maybe':  #68 (line in Coconut source)
        return (nothing)  #68 (line in Coconut source)


    @staticmethod  #70 (line in Coconut source)
    def __mempty__() -> 'Maybe':  #71 (line in Coconut source)
        return (nothing)  #71 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #63 (line in Coconut source)
_coconut_call_set_names(Maybe)  #64 (line in Coconut source)
class Nothing(_coconut.collections.namedtuple("Nothing", ()), Maybe):  #64 (line in Coconut source)
    """
    -- Nothing is the data type; use nothing for the canonical instance
    """  #76 (line in Coconut source)

    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
_coconut_call_set_names(Nothing)  #78 (line in Coconut source)
nothing = Nothing()  # type: Maybe  #78 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #78 (line in Coconut source)
    __annotations__ = {}  #78 (line in Coconut source)
__annotations__["nothing"] = 'Maybe'  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)

class Just(_coconut.collections.namedtuple("Just", ('x',)), Maybe):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('x',)  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)


_coconut_call_set_names(Just)  #82 (line in Coconut source)
derivingOrd(Nothing, Just)  #82 (line in Coconut source)

if TYPE_CHECKING:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    @_coconut_mark_as_match  #84 (line in Coconut source)
    def maybe(default: 'Tb', func: '_coconut.typing.Callable[[Ta], Tb]', x: 'Maybe') -> 'Tb':  #84 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #84 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(default: 'Tb', func: '_coconut.typing.Callable[[Ta], Tb]', x: 'Maybe') -> 'None':  #84 (line in Coconut source)
        if _coconut.isinstance(x, Nothing):  #84 (line in Coconut source)
            pass  #84 (line in Coconut source)
        elif _coconut.isinstance(x, Just):  #84 (line in Coconut source)
            pass  #84 (line in Coconut source)
        else:  #84 (line in Coconut source)
            _coconut.match_must_be_total(x)  #84 (line in Coconut source)

else:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    @_coconut_mark_as_match  #85 (line in Coconut source)
    def maybe(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  #85 (line in Coconut source)

        _coconut_match_check_0 = False  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #85 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #85 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #85 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #85 (line in Coconut source)
        if not _coconut_match_check_0:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #85 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_sentinel  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                default = _coconut_sentinel  #85 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 3) and ("default" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("default")  #85 (line in Coconut source)
                _coconut_match_temp_2 = Nothing  #85 (line in Coconut source)
                _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_2, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_2)  #85 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_temp_0  #85 (line in Coconut source)
                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                    _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                _coconut_match_check_0 = False  #85 (line in Coconut source)
                if not _coconut_match_check_0:  #85 (line in Coconut source)
                    if (_coconut_match_temp_1) and (_coconut.isinstance(_coconut_match_args[2], Nothing)):  #85 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut.len(_coconut_match_args[2]) <= _coconut.max(0, _coconut.len(_coconut.getattr(_coconut_match_args[2], "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_args[2], "_coconut_data_defaults", {}) and _coconut_match_args[2][i] == _coconut.getattr(_coconut_match_args[2], "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_args[2], "__match_args__")))) if _coconut.hasattr(_coconut_match_args[2], "__match_args__") else _coconut.len(_coconut_match_args[2]) == 0  #85 (line in Coconut source)
                        if _coconut_match_temp_3:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)

                if not _coconut_match_check_0 and not TYPE_CHECKING:  #85 (line in Coconut source)
                    if (not _coconut_match_temp_1) and (_coconut.isinstance(_coconut_match_args[2], Nothing)):  #85 (line in Coconut source)
                        _coconut_match_check_0 = True  #85 (line in Coconut source)
                    if _coconut_match_check_0:  #85 (line in Coconut source)
                        _coconut_match_check_0 = False  #85 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #85 (line in Coconut source)
                            if _coconut_type(_coconut_match_args[2]) in _coconut_self_match_types:  #85 (line in Coconut source)
                                _coconut_match_check_0 = True  #85 (line in Coconut source)

                        if not _coconut_match_check_0:  #85 (line in Coconut source)
                            if not _coconut_type(_coconut_match_args[2]) in _coconut_self_match_types:  #85 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut.getattr(Nothing, '__match_args__', ())  # type: _coconut.typing.Any  #85 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_4, _coconut.tuple):  #85 (line in Coconut source)
                                    raise _coconut.TypeError("Nothing.__match_args__ must be a tuple")  #85 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_4) < 0:  #85 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Nothing' only supports %s)" % (_coconut.len(_coconut_match_temp_4),))  #85 (line in Coconut source)
                                _coconut_match_check_0 = True  #85 (line in Coconut source)




            if _coconut_match_check_0:  #85 (line in Coconut source)
                if _coconut_match_set_name_default is not _coconut_sentinel:  #85 (line in Coconut source)
                    default = _coconut_match_set_name_default  #85 (line in Coconut source)

            if _coconut_match_check_0:  #85 (line in Coconut source)

                    return (default)  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #88 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                func = _coconut_sentinel  #88 (line in Coconut source)
                x = _coconut_sentinel  #88 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 3) and ("func" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #88 (line in Coconut source)
                _coconut_match_temp_7 = Just  #88 (line in Coconut source)
                _coconut_match_temp_6 = _coconut.getattr(_coconut_match_temp_7, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_7)  #88 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5  #88 (line in Coconut source)
                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                    _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                _coconut_match_check_0 = False  #88 (line in Coconut source)
                if not _coconut_match_check_0:  #88 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #88 (line in Coconut source)
                    if (_coconut_match_temp_6) and (_coconut.isinstance(_coconut_match_args[2], Just)) and (_coconut.len(_coconut_match_args[2]) >= 1):  #88 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[2][0]  #88 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut.len(_coconut_match_args[2]) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_args[2], "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_args[2], "_coconut_data_defaults", {}) and _coconut_match_args[2][i] == _coconut.getattr(_coconut_match_args[2], "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_args[2], "__match_args__")))) if _coconut.hasattr(_coconut_match_args[2], "__match_args__") else _coconut.len(_coconut_match_args[2]) == 1  #88 (line in Coconut source)
                        if _coconut_match_temp_8:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
                    if _coconut_match_check_0:  #88 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #88 (line in Coconut source)
                            x = _coconut_match_set_name_x  #88 (line in Coconut source)

                if not _coconut_match_check_0 and not TYPE_CHECKING:  #88 (line in Coconut source)
                    if (not _coconut_match_temp_6) and (_coconut.isinstance(_coconut_match_args[2], Just)):  #88 (line in Coconut source)
                        _coconut_match_check_0 = True  #88 (line in Coconut source)
                    if _coconut_match_check_0:  #88 (line in Coconut source)
                        _coconut_match_check_0 = False  #88 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #88 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #88 (line in Coconut source)
                            if _coconut_type(_coconut_match_args[2]) in _coconut_self_match_types:  #88 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_args[2]  #88 (line in Coconut source)
                                _coconut_match_check_0 = True  #88 (line in Coconut source)
                            if _coconut_match_check_0:  #88 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #88 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #88 (line in Coconut source)

                        if not _coconut_match_check_0:  #88 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #88 (line in Coconut source)
                            if not _coconut_type(_coconut_match_args[2]) in _coconut_self_match_types:  #88 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #88 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_9, _coconut.tuple):  #88 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #88 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_9) < 1:  #88 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_9),))  #88 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut.getattr(_coconut_match_args[2], _coconut_match_temp_9[0], _coconut_sentinel)  #88 (line in Coconut source)
                                if _coconut_match_temp_10 is not _coconut_sentinel:  #88 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_10  #88 (line in Coconut source)
                                    _coconut_match_check_0 = True  #88 (line in Coconut source)
                            if _coconut_match_check_0:  #88 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #88 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #88 (line in Coconut source)




            if _coconut_match_check_0:  #88 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #88 (line in Coconut source)
                    func = _coconut_match_set_name_func  #88 (line in Coconut source)

            if _coconut_match_check_0:  #88 (line in Coconut source)

                    return _coconut_tail_call(_coconut_call_or_coefficient, func, x)  #88 (line in Coconut source)

#### Either:

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maybe:', _coconut_match_args)  #91 (line in Coconut source)


class Either():  #91 (line in Coconut source)
    @staticmethod  #92 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def __pure__(x: 'Ta') -> 'Either':  #93 (line in Coconut source)
        return _coconut_tail_call(Right, x)  #93 (line in Coconut source)


    @staticmethod  #95 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def __fail__(msg: 'str') -> 'Either':  #96 (line in Coconut source)
        return _coconut_tail_call(Left, msg)  #96 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #91 (line in Coconut source)
_coconut_call_set_names(Either)  #92 (line in Coconut source)
class Left(_coconut.collections.namedtuple("Left", ('x',)), Either):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('x',)  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #92 (line in Coconut source)
    @staticmethod  #99 (line in Coconut source)
    def __bool__() -> 'bool':  #100 (line in Coconut source)
        return (False)  #100 (line in Coconut source)


    def __fmap__(self, func: '_coconut.typing.Callable[[Ta], Tb]') -> 'Either':  #102 (line in Coconut source)
        return (self)  #102 (line in Coconut source)


_coconut_call_set_names(Left)  #104 (line in Coconut source)
class Right(_coconut.collections.namedtuple("Right", ('x',)), Either):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('x',)  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #104 (line in Coconut source)


_coconut_call_set_names(Right)  #106 (line in Coconut source)
derivingOrd(Left, Right)  #106 (line in Coconut source)

if TYPE_CHECKING:  #108 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    @_coconut_mark_as_match  #108 (line in Coconut source)
    def either(left_func: '_coconut.typing.Callable[[Ta], Tc]', right_func: '_coconut.typing.Callable[[Tb], Tc]', x: 'Either') -> 'Tc':  #108 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #108 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(left_func: '_coconut.typing.Callable[[Ta], Tc]', right_func: '_coconut.typing.Callable[[Tb], Tc]', x: 'Either') -> 'None':  #108 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #108 (line in Coconut source)
            pass  #108 (line in Coconut source)
        elif _coconut.isinstance(x, Right):  #108 (line in Coconut source)
            pass  #108 (line in Coconut source)
        else:  #108 (line in Coconut source)
            _coconut.match_must_be_total(x)  #108 (line in Coconut source)

else:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    @_coconut_mark_as_match  #109 (line in Coconut source)
    def either(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  #109 (line in Coconut source)

        _coconut_match_check_1 = False  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #109 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #109 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #109 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #109 (line in Coconut source)
        if not _coconut_match_check_1:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #109 (line in Coconut source)
            _coconut_match_set_name_left_func = _coconut_sentinel  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                left_func = _coconut_sentinel  #109 (line in Coconut source)
                x = _coconut_sentinel  #109 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 3) and ("left_func" not in _coconut_match_kwargs):  #109 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("left_func")  #109 (line in Coconut source)
                _coconut_match_temp_13 = Left  #109 (line in Coconut source)
                _coconut_match_temp_12 = _coconut.getattr(_coconut_match_temp_13, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_13)  #109 (line in Coconut source)
                _coconut_match_set_name_left_func = _coconut_match_temp_11  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)
                _coconut_match_check_1 = False  #109 (line in Coconut source)
                if not _coconut_match_check_1:  #109 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
                    if (_coconut_match_temp_12) and (_coconut.isinstance(_coconut_match_args[2], Left)) and (_coconut.len(_coconut_match_args[2]) >= 1):  #109 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[2][0]  #109 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.len(_coconut_match_args[2]) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_args[2], "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_args[2], "_coconut_data_defaults", {}) and _coconut_match_args[2][i] == _coconut.getattr(_coconut_match_args[2], "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_args[2], "__match_args__")))) if _coconut.hasattr(_coconut_match_args[2], "__match_args__") else _coconut.len(_coconut_match_args[2]) == 1  #109 (line in Coconut source)
                        if _coconut_match_temp_14:  #109 (line in Coconut source)
                            _coconut_match_check_1 = True  #109 (line in Coconut source)
                    if _coconut_match_check_1:  #109 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #109 (line in Coconut source)
                            x = _coconut_match_set_name_x  #109 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #109 (line in Coconut source)
                    if (not _coconut_match_temp_12) and (_coconut.isinstance(_coconut_match_args[2], Left)):  #109 (line in Coconut source)
                        _coconut_match_check_1 = True  #109 (line in Coconut source)
                    if _coconut_match_check_1:  #109 (line in Coconut source)
                        _coconut_match_check_1 = False  #109 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #109 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
                            if _coconut_type(_coconut_match_args[2]) in _coconut_self_match_types:  #109 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_args[2]  #109 (line in Coconut source)
                                _coconut_match_check_1 = True  #109 (line in Coconut source)
                            if _coconut_match_check_1:  #109 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #109 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #109 (line in Coconut source)

                        if not _coconut_match_check_1:  #109 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
                            if not _coconut_type(_coconut_match_args[2]) in _coconut_self_match_types:  #109 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #109 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple):  #109 (line in Coconut source)
                                    raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #109 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_15) < 1:  #109 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_15),))  #109 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut.getattr(_coconut_match_args[2], _coconut_match_temp_15[0], _coconut_sentinel)  #109 (line in Coconut source)
                                if _coconut_match_temp_16 is not _coconut_sentinel:  #109 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_16  #109 (line in Coconut source)
                                    _coconut_match_check_1 = True  #109 (line in Coconut source)
                            if _coconut_match_check_1:  #109 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #109 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #109 (line in Coconut source)




            if _coconut_match_check_1:  #109 (line in Coconut source)
                if _coconut_match_set_name_left_func is not _coconut_sentinel:  #109 (line in Coconut source)
                    left_func = _coconut_match_set_name_left_func  #109 (line in Coconut source)

            if _coconut_match_check_1:  #109 (line in Coconut source)

                    return _coconut_tail_call(_coconut_call_or_coefficient, left_func, x)  #111 (line in Coconut source)

        if not _coconut_match_check_1:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #112 (line in Coconut source)
            _coconut_match_set_name_right_func = _coconut_sentinel  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                right_func = _coconut_sentinel  #112 (line in Coconut source)
                x = _coconut_sentinel  #112 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 3) and ("right_func" not in _coconut_match_kwargs):  #112 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("right_func")  #112 (line in Coconut source)
                _coconut_match_temp_19 = Right  #112 (line in Coconut source)
                _coconut_match_temp_18 = _coconut.getattr(_coconut_match_temp_19, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_19)  #112 (line in Coconut source)
                _coconut_match_set_name_right_func = _coconut_match_temp_17  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_match_check_1:  #112 (line in Coconut source)
                _coconut_match_check_1 = False  #112 (line in Coconut source)
                if not _coconut_match_check_1:  #112 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #112 (line in Coconut source)
                    if (_coconut_match_temp_18) and (_coconut.isinstance(_coconut_match_args[2], Right)) and (_coconut.len(_coconut_match_args[2]) >= 1):  #112 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[2][0]  #112 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut.len(_coconut_match_args[2]) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_args[2], "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_args[2], "_coconut_data_defaults", {}) and _coconut_match_args[2][i] == _coconut.getattr(_coconut_match_args[2], "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_args[2], "__match_args__")))) if _coconut.hasattr(_coconut_match_args[2], "__match_args__") else _coconut.len(_coconut_match_args[2]) == 1  #112 (line in Coconut source)
                        if _coconut_match_temp_20:  #112 (line in Coconut source)
                            _coconut_match_check_1 = True  #112 (line in Coconut source)
                    if _coconut_match_check_1:  #112 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #112 (line in Coconut source)
                            x = _coconut_match_set_name_x  #112 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #112 (line in Coconut source)
                    if (not _coconut_match_temp_18) and (_coconut.isinstance(_coconut_match_args[2], Right)):  #112 (line in Coconut source)
                        _coconut_match_check_1 = True  #112 (line in Coconut source)
                    if _coconut_match_check_1:  #112 (line in Coconut source)
                        _coconut_match_check_1 = False  #112 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #112 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #112 (line in Coconut source)
                            if _coconut_type(_coconut_match_args[2]) in _coconut_self_match_types:  #112 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_args[2]  #112 (line in Coconut source)
                                _coconut_match_check_1 = True  #112 (line in Coconut source)
                            if _coconut_match_check_1:  #112 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #112 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #112 (line in Coconut source)

                        if not _coconut_match_check_1:  #112 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #112 (line in Coconut source)
                            if not _coconut_type(_coconut_match_args[2]) in _coconut_self_match_types:  #112 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #112 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_21, _coconut.tuple):  #112 (line in Coconut source)
                                    raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #112 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_21) < 1:  #112 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_21),))  #112 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut.getattr(_coconut_match_args[2], _coconut_match_temp_21[0], _coconut_sentinel)  #112 (line in Coconut source)
                                if _coconut_match_temp_22 is not _coconut_sentinel:  #112 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_22  #112 (line in Coconut source)
                                    _coconut_match_check_1 = True  #112 (line in Coconut source)
                            if _coconut_match_check_1:  #112 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #112 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #112 (line in Coconut source)




            if _coconut_match_check_1:  #112 (line in Coconut source)
                if _coconut_match_set_name_right_func is not _coconut_sentinel:  #112 (line in Coconut source)
                    right_func = _coconut_match_set_name_right_func  #112 (line in Coconut source)

            if _coconut_match_check_1:  #112 (line in Coconut source)

                    return _coconut_tail_call(_coconut_call_or_coefficient, right_func, x)  #112 (line in Coconut source)

#### Ordering:

        if not _coconut_match_check_1:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def either:', _coconut_match_args)  #115 (line in Coconut source)


class Ordering():  #115 (line in Coconut source)
    @staticmethod  #116 (line in Coconut source)
    def __mempty__() -> 'Ordering':  #117 (line in Coconut source)
        return (eq)  #117 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #115 (line in Coconut source)
_coconut_call_set_names(Ordering)  #116 (line in Coconut source)
class LT(_coconut.collections.namedtuple("LT", ()), Ordering):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ()  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #116 (line in Coconut source)
    @staticmethod  #120 (line in Coconut source)
    def __bool__() -> 'bool':  #121 (line in Coconut source)
        return (True)  #121 (line in Coconut source)


_coconut_call_set_names(LT)  #123 (line in Coconut source)
class EQ(_coconut.collections.namedtuple("EQ", ()), Ordering):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ()  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #123 (line in Coconut source)


_coconut_call_set_names(EQ)  #125 (line in Coconut source)
class GT(_coconut.collections.namedtuple("GT", ()), Ordering):  #125 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ()  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #125 (line in Coconut source)
    @staticmethod  #126 (line in Coconut source)
    def __bool__() -> 'bool':  #127 (line in Coconut source)
        return (True)  #127 (line in Coconut source)


_coconut_call_set_names(GT)  #129 (line in Coconut source)
derivingOrd(LT, EQ, GT)  #129 (line in Coconut source)
derivingBoundedEnum(LT, EQ, GT)  #130 (line in Coconut source)

lt = LT()  # type: Ordering  #132 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #132 (line in Coconut source)
    __annotations__ = {}  #132 (line in Coconut source)
__annotations__["lt"] = 'Ordering'  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)
eq = EQ()  # type: Ordering  #133 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #133 (line in Coconut source)
    __annotations__ = {}  #133 (line in Coconut source)
__annotations__["eq"] = 'Ordering'  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)
gt = GT()  # type: Ordering  #134 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #134 (line in Coconut source)
    __annotations__ = {}  #134 (line in Coconut source)
__annotations__["gt"] = 'Ordering'  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)

#### Char:
Char = T.NewType("Char", str)  #137 (line in Coconut source)

#### String:
String = str  #140 (line in Coconut source)


### Tuples:
fst = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[(_coconut.typing.Tuple[Ta, Tb])], Ta]  #144 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #144 (line in Coconut source)
    __annotations__ = {}  #144 (line in Coconut source)
__annotations__["fst"] = '_coconut.typing.Callable[[(_coconut.typing.Tuple[Ta, Tb])], Ta]'  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)
fst = _coconut.operator.itemgetter((0))  #145 (line in Coconut source)

snd = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[(_coconut.typing.Tuple[Ta, Tb])], Tb]  #147 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #147 (line in Coconut source)
    __annotations__ = {}  #147 (line in Coconut source)
__annotations__["snd"] = '_coconut.typing.Callable[[(_coconut.typing.Tuple[Ta, Tb])], Tb]'  #147 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)
snd = _coconut.operator.itemgetter((1))  #148 (line in Coconut source)

def curry_tuple(func: '_coconut.typing.Callable[[(_coconut.typing.Tuple[Ta, Tb])], Tc]') -> '_coconut.typing.Callable[[Ta, Tb], Tc]':  #150 (line in Coconut source)
    """
    -- curry a function of a tuple into a Python-style multi-place function
    """  #153 (line in Coconut source)
    return (lambda *args: func(args))  # type: ignore  #154 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(curry_tuple)  #155 (line in Coconut source)

def uncurry_tuple(func: '_coconut.typing.Callable[[Ta, Tb], Tc]') -> '_coconut.typing.Callable[[(_coconut.typing.Tuple[Ta, Tb])], Tc]':  #156 (line in Coconut source)
    """
    -- uncurry a Python-style multi-place function into a function of a tuple
    """  #159 (line in Coconut source)
    return (lambda args: func(*args))  #160 (line in Coconut source)



## Basic type classes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncurry_tuple)  #### Eq:  #166 (line in Coconut source)

class Eq(T.Protocol):  #167 (line in Coconut source)
    def __eq__(self, other: 'object') -> 'bool':  #168 (line in Coconut source)
        return (bot)  #168 (line in Coconut source)

#### Ord:

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #167 (line in Coconut source)
_coconut_call_set_names(Eq)  #168 (line in Coconut source)
class Ord(Eq, T.Protocol, T.Generic[Tcontra]):  #171 (line in Coconut source)
    def __lt__(self: 'Tcontra', other: 'Tcontra') -> 'bool':  #172 (line in Coconut source)
        return (bot)  #172 (line in Coconut source)

    def __gt__(self: 'Tcontra', other: 'Tcontra') -> 'bool':  #173 (line in Coconut source)
        return (bot)  #173 (line in Coconut source)

    def __le__(self: 'Tcontra', other: 'Tcontra') -> 'bool':  #174 (line in Coconut source)
        return (bot)  #174 (line in Coconut source)

    def __ge__(self: 'Tcontra', other: 'Tcontra') -> 'bool':  #175 (line in Coconut source)
        return (bot)  #175 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #171 (line in Coconut source)
_coconut_call_set_names(Ord)  #172 (line in Coconut source)
TOrd = T.TypeVar("TOrd", bound=Ord)  #178 (line in Coconut source)

if TYPE_CHECKING:  #180 (line in Coconut source)
    @_coconut_mark_as_match  #180 (line in Coconut source)
    def compare(x: 'Ord', y: 'Ord') -> 'Ordering':  #180 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #180 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(x: 'Ord', y: 'Ord') -> 'None':  #180 (line in Coconut source)
        _coconut.match_must_be_total(x)  #180 (line in Coconut source)

else:  #181 (line in Coconut source)
    @_coconut_mark_as_match  #181 (line in Coconut source)
    def compare(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  #181 (line in Coconut source)

        _coconut_match_check_2 = False  #181 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #181 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #181 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #181 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #181 (line in Coconut source)
        if not _coconut_match_check_2:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #181 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #181 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #181 (line in Coconut source)
            if TYPE_CHECKING:  #181 (line in Coconut source)
                x = _coconut_sentinel  #181 (line in Coconut source)
                y = _coconut_sentinel  #181 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and (_coconut.sum((_coconut.len(_coconut_match_args) > 0, "x" in _coconut_match_kwargs)) == 1) and (_coconut.sum((_coconut.len(_coconut_match_args) > 1, "y" in _coconut_match_kwargs)) == 1):  #181 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #181 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #181 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #181 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_24  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_2 = True  #181 (line in Coconut source)
            if _coconut_match_check_2:  #181 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #181 (line in Coconut source)
                    x = _coconut_match_set_name_x  #181 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #181 (line in Coconut source)
                    y = _coconut_match_set_name_y  #181 (line in Coconut source)
            if _coconut_match_check_2 and not (x == y):  #181 (line in Coconut source)
                _coconut_match_check_2 = False  #181 (line in Coconut source)

            if _coconut_match_check_2:  #181 (line in Coconut source)

                    return (eq)  #182 (line in Coconut source)

        if not _coconut_match_check_2:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #183 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #183 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                x = _coconut_sentinel  #183 (line in Coconut source)
                y = _coconut_sentinel  #183 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and (_coconut.sum((_coconut.len(_coconut_match_args) > 0, "x" in _coconut_match_kwargs)) == 1) and (_coconut.sum((_coconut.len(_coconut_match_args) > 1, "y" in _coconut_match_kwargs)) == 1):  #183 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #183 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #183 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_25  #183 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_26  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_2 = True  #183 (line in Coconut source)
            if _coconut_match_check_2:  #183 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #183 (line in Coconut source)
                    x = _coconut_match_set_name_x  #183 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #183 (line in Coconut source)
                    y = _coconut_match_set_name_y  #183 (line in Coconut source)
            if _coconut_match_check_2 and not (x < y):  #183 (line in Coconut source)
                _coconut_match_check_2 = False  #183 (line in Coconut source)

            if _coconut_match_check_2:  #183 (line in Coconut source)

                    return (lt)  #183 (line in Coconut source)

        if not _coconut_match_check_2:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #184 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #184 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #184 (line in Coconut source)
            if TYPE_CHECKING:  #184 (line in Coconut source)
                x = _coconut_sentinel  #184 (line in Coconut source)
                y = _coconut_sentinel  #184 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and (_coconut.sum((_coconut.len(_coconut_match_args) > 0, "x" in _coconut_match_kwargs)) == 1) and (_coconut.sum((_coconut.len(_coconut_match_args) > 1, "y" in _coconut_match_kwargs)) == 1):  #184 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #184 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #184 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_27  #184 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_28  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_2 = True  #184 (line in Coconut source)
            if _coconut_match_check_2:  #184 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #184 (line in Coconut source)
                    x = _coconut_match_set_name_x  #184 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #184 (line in Coconut source)
                    y = _coconut_match_set_name_y  #184 (line in Coconut source)
            if _coconut_match_check_2 and not (x > y):  #184 (line in Coconut source)
                _coconut_match_check_2 = False  #184 (line in Coconut source)

            if _coconut_match_check_2:  #184 (line in Coconut source)

                    return (gt)  #184 (line in Coconut source)


        if not _coconut_match_check_2:  # type: ignore  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def compare:', _coconut_match_args)  # type: ignore  #186 (line in Coconut source)


max = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[TOrd, TOrd], TOrd]  # type: ignore  #186 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  # type: ignore  #186 (line in Coconut source)
    __annotations__ = {}  # type: ignore  #186 (line in Coconut source)
__annotations__["max"] = '_coconut.typing.Callable[[TOrd, TOrd], TOrd]'  # type: ignore  #186 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  # type: ignore  #186 (line in Coconut source)
max = _max  #187 (line in Coconut source)

min = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[TOrd, TOrd], TOrd]  # type: ignore  #189 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  # type: ignore  #189 (line in Coconut source)
    __annotations__ = {}  # type: ignore  #189 (line in Coconut source)
__annotations__["min"] = '_coconut.typing.Callable[[TOrd, TOrd], TOrd]'  # type: ignore  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  # type: ignore  #189 (line in Coconut source)
min = _min  #190 (line in Coconut source)

#### Enum:
if TYPE_CHECKING:  #193 (line in Coconut source)
    class _coconut_protocol_intersection_0(Ord, (_coconut_SupportsAdd), (_coconut_SupportsMinus), _coconut.typing.Protocol): pass  #193 (line in Coconut source)
Enum = '_coconut_protocol_intersection_0'  # type: _coconut.typing.TypeAlias  #193 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #193 (line in Coconut source)
    __annotations__ = {}  #193 (line in Coconut source)
__annotations__["Enum"] = '_coconut.typing.TypeAlias'  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)
TEnum = T.TypeVar("TEnum", bound=Enum)  #194 (line in Coconut source)

succ = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[TEnum], TEnum]  #196 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #196 (line in Coconut source)
    __annotations__ = {}  #196 (line in Coconut source)
__annotations__["succ"] = '_coconut.typing.Callable[[TEnum], TEnum]'  #196 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #196 (line in Coconut source)
succ = (_coconut_partial(_coconut.operator.add, 1))  #197 (line in Coconut source)

pred = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[TEnum], TEnum]  #199 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #199 (line in Coconut source)
    __annotations__ = {}  #199 (line in Coconut source)
__annotations__["pred"] = '_coconut.typing.Callable[[TEnum], TEnum]'  #199 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #199 (line in Coconut source)
pred = (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ()))  #200 (line in Coconut source)

toEnum = NotImplemented  #202 (line in Coconut source)

fromEnum = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[Enum], int]  #204 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #204 (line in Coconut source)
    __annotations__ = {}  #204 (line in Coconut source)
__annotations__["fromEnum"] = '_coconut.typing.Callable[[Enum], int]'  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)
fromEnum = _int  #205 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def enumFrom(first: 'TEnum') -> '_coconut.typing.Iterable[TEnum]':  #207 (line in Coconut source)
    return _coconut_tail_call(iterate, succ, first)  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFrom)  #209 (line in Coconut source)

def enumFromThen(first: 'TEnum', second: 'TEnum') -> '_coconut.typing.Iterable[TEnum]':  #210 (line in Coconut source)
    step = fromEnum(second) - fromEnum(first)  #211 (line in Coconut source)
    return (iterate((_coconut_complex_partial(_coconut.operator.add, {1: step}, 2, ())), first) if step >= 0 else ())  # type: ignore  #212 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromThen)  #213 (line in Coconut source)

def enumFromTo(first: 'TEnum', last: 'TEnum') -> '_coconut.typing.Iterable[TEnum]':  #214 (line in Coconut source)
    dist = fromEnum(last) - fromEnum(first)  #215 (line in Coconut source)
    return (_coconut_iter_getitem(iterate(succ, first), _coconut.slice(None, dist + 1)) if dist >= 0 else ())  # type: ignore  #216 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromTo)  #217 (line in Coconut source)

def enumFromThenTo(first: 'TEnum', second: 'TEnum', last: 'TEnum') -> '_coconut.typing.Iterable[TEnum]':  #218 (line in Coconut source)
    step = fromEnum(second) - fromEnum(first)  #219 (line in Coconut source)
    dist = fromEnum(last) - fromEnum(first)  #220 (line in Coconut source)
    steps = dist / step if step != 0 else 0  #221 (line in Coconut source)
    if steps < 0:  #222 (line in Coconut source)
        return (())  #223 (line in Coconut source)
    counter = iterate((_coconut_complex_partial(_coconut.operator.add, {1: step}, 2, ())), first)  #224 (line in Coconut source)
    return (_coconut_iter_getitem(counter, _coconut.slice(None, int(steps) + 1)) if steps != 0 else counter)  #225 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromThenTo)  #### Bounded:  #228 (line in Coconut source)

class _HasBounds(T.Protocol):  #229 (line in Coconut source)
    def __maxBound__(self) -> 'T.Any':  #230 (line in Coconut source)
        return (bot)  #230 (line in Coconut source)

    def __minBound__(self) -> 'T.Any':  #231 (line in Coconut source)
        return (bot)  #231 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #229 (line in Coconut source)
_coconut_call_set_names(_HasBounds)  #230 (line in Coconut source)
Bounded = '_coconut.typing.Union[bool, _HasBounds, T.Iterable[Bounded]]'  # type: _coconut.typing.TypeAlias  #230 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #230 (line in Coconut source)
    __annotations__ = {}  #230 (line in Coconut source)
__annotations__["Bounded"] = '_coconut.typing.TypeAlias'  #230 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #233 (line in Coconut source)
TBounded = T.TypeVar("TBounded", bound=Bounded)  #234 (line in Coconut source)

@_coconut_tco  #236 (line in Coconut source)
def minBound(b: 'TBounded') -> 'TBounded':  #236 (line in Coconut source)
    """
    -- minBound is overridden by the __minBound__ method
    -- the default implementation recursively calls fmap (__fmap__) with minBound
    """  #240 (line in Coconut source)
# Check if bool
    if (isinstance)(b, bool):  #242 (line in Coconut source)
        return (False)  # type: ignore  #243 (line in Coconut source)

# Check if overridden
    if (hasattr)(b, "__minBound__"):  #246 (line in Coconut source)
        return _coconut_tail_call(b.__minBound__)  # type: ignore  #247 (line in Coconut source)

# Default implementation
    return _coconut_tail_call(fmap, minBound, b)  # type: ignore  #250 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(minBound)  #251 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def maxBound(b: 'TBounded') -> 'TBounded':  #252 (line in Coconut source)
    """
    -- maxBound is overridden by the __maxBound__ method
    -- the default implementation recursively calls fmap (__fmap__) with maxBound
    """  #256 (line in Coconut source)
# Check if bool
    if (isinstance)(b, bool):  #258 (line in Coconut source)
        return (True)  # type: ignore  #259 (line in Coconut source)

# Check if overridden
    if (hasattr)(b, "__maxBound__"):  #262 (line in Coconut source)
        return _coconut_tail_call(b.__maxBound__)  # type: ignore  #263 (line in Coconut source)

# Default implementation
    return _coconut_tail_call(fmap, maxBound, b)  # type: ignore  #266 (line in Coconut source)



## Numbers:

### Numeric types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxBound)  #### Int:  #274 (line in Coconut source)

Int = int  #275 (line in Coconut source)

#### Integer:
Integer = int  #278 (line in Coconut source)

#### Float:
Float = float  #281 (line in Coconut source)

#### Double:
Double = float  #284 (line in Coconut source)

#### Rational:
Rational = _fractions.Fraction  #287 (line in Coconut source)

@_coconut_tco  #289 (line in Coconut source)
def over(x, y):  #289 (line in Coconut source)
    """
    import Data.Ratio
    over :: Integer -> Integer -> Rational
    over = (%)
    """  #294 (line in Coconut source)
    return _coconut_tail_call(_coconut_call_or_coefficient, Rational, x, y)  #295 (line in Coconut source)

_coconut_op_U25_U25 = over  #296 (line in Coconut source)

#### Word:
Word = Int  #299 (line in Coconut source)


### Numeric type classes:

#### Num:
Num = '_coconut.typing.Union[int, float, Rational]'  # type: _coconut.typing.TypeAlias  #305 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #305 (line in Coconut source)
    __annotations__ = {}  #305 (line in Coconut source)
__annotations__["Num"] = '_coconut.typing.TypeAlias'  #305 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #305 (line in Coconut source)
TNum = T.TypeVar("TNum", bound=Num)  #306 (line in Coconut source)

negate = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[TNum], TNum]  #308 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #308 (line in Coconut source)
    __annotations__ = {}  #308 (line in Coconut source)
__annotations__["negate"] = '_coconut.typing.Callable[[TNum], TNum]'  #308 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #308 (line in Coconut source)
negate = (_coconut_minus)  #309 (line in Coconut source)

abs = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[TNum], TNum]  #311 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #311 (line in Coconut source)
    __annotations__ = {}  #311 (line in Coconut source)
__annotations__["abs"] = '_coconut.typing.Callable[[TNum], TNum]'  #311 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #311 (line in Coconut source)
abs = _abs  #312 (line in Coconut source)

if TYPE_CHECKING:  #314 (line in Coconut source)
    @_coconut_mark_as_match  #314 (line in Coconut source)
    def signum(x: 'Num') -> 'int':  #314 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #314 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(x: 'Num') -> 'None':  #314 (line in Coconut source)
        if x == 0:  #314 (line in Coconut source)
            pass  #314 (line in Coconut source)
        else:  #314 (line in Coconut source)
            _coconut.match_must_be_total(x)  #314 (line in Coconut source)

else:  #315 (line in Coconut source)
    @_coconut_mark_as_match  #315 (line in Coconut source)
    def signum(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  #315 (line in Coconut source)

        _coconut_match_check_3 = False  #315 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #315 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #315 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #315 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #315 (line in Coconut source)
        if not _coconut_match_check_3:  #315 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #315 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #315 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #315 (line in Coconut source)
                    if not _coconut_match_kwargs:  #315 (line in Coconut source)
                        _coconut_match_check_3 = True  #315 (line in Coconut source)

            if _coconut_match_check_3:  #315 (line in Coconut source)

                    return (0)  #316 (line in Coconut source)

        if not _coconut_match_check_3:  #317 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #317 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #317 (line in Coconut source)
            if TYPE_CHECKING:  #317 (line in Coconut source)
                x = _coconut_sentinel  #317 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and (_coconut.sum((_coconut.len(_coconut_match_args) > 0, "x" in _coconut_match_kwargs)) == 1):  #317 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #317 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_29  #317 (line in Coconut source)
                if not _coconut_match_kwargs:  #317 (line in Coconut source)
                    _coconut_match_check_3 = True  #317 (line in Coconut source)
            if _coconut_match_check_3:  #317 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #317 (line in Coconut source)
                    x = _coconut_match_set_name_x  #317 (line in Coconut source)
            if _coconut_match_check_3 and not (x > 0):  #317 (line in Coconut source)
                _coconut_match_check_3 = False  #317 (line in Coconut source)

            if _coconut_match_check_3:  #317 (line in Coconut source)

                    return (1)  #317 (line in Coconut source)

        if not _coconut_match_check_3:  #318 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #318 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #318 (line in Coconut source)
            if TYPE_CHECKING:  #318 (line in Coconut source)
                x = _coconut_sentinel  #318 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and (_coconut.sum((_coconut.len(_coconut_match_args) > 0, "x" in _coconut_match_kwargs)) == 1):  #318 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #318 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_30  #318 (line in Coconut source)
                if not _coconut_match_kwargs:  #318 (line in Coconut source)
                    _coconut_match_check_3 = True  #318 (line in Coconut source)
            if _coconut_match_check_3:  #318 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #318 (line in Coconut source)
                    x = _coconut_match_set_name_x  #318 (line in Coconut source)
            if _coconut_match_check_3 and not (x < 0):  #318 (line in Coconut source)
                _coconut_match_check_3 = False  #318 (line in Coconut source)

            if _coconut_match_check_3:  #318 (line in Coconut source)

                    return (-1)  #318 (line in Coconut source)


        if not _coconut_match_check_3:  #320 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def signum:', _coconut_match_args)  #320 (line in Coconut source)


def fromInteger(x: 'Integer') -> 'Num':  #320 (line in Coconut source)
    return (x)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromInteger)  #### Real:  #322 (line in Coconut source)

Real = Num  #323 (line in Coconut source)

if TYPE_CHECKING:  #325 (line in Coconut source)
    @_coconut_tco  #325 (line in Coconut source)
    @_coconut_mark_as_match  #325 (line in Coconut source)
    def toRational(real: 'Real') -> 'Rational':  #325 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #325 (line in Coconut source)
else:  #325 (line in Coconut source)
    @_coconut_tco  #325 (line in Coconut source)
    @_coconut_mark_as_match  #325 (line in Coconut source)
    def toRational(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  #325 (line in Coconut source)

        _coconut_match_check_4 = False  #325 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #325 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #325 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #325 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #325 (line in Coconut source)
        if not _coconut_match_check_4:  #325 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #325 (line in Coconut source)
            _coconut_match_set_name_real = _coconut_sentinel  #325 (line in Coconut source)
            if TYPE_CHECKING:  #325 (line in Coconut source)
                real = _coconut_sentinel  #325 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and (_coconut.sum((_coconut.len(_coconut_match_args) > 0, "real" in _coconut_match_kwargs)) == 1):  #325 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("real")  #325 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_31, float):  #325 (line in Coconut source)
                    _coconut_match_set_name_real = _coconut_match_temp_31  #325 (line in Coconut source)
                    if not _coconut_match_kwargs:  #325 (line in Coconut source)
                        _coconut_match_check_4 = True  #325 (line in Coconut source)
            if _coconut_match_check_4:  #325 (line in Coconut source)
                if _coconut_match_set_name_real is not _coconut_sentinel:  #325 (line in Coconut source)
                    real = _coconut_match_set_name_real  #325 (line in Coconut source)

            if _coconut_match_check_4:  #325 (line in Coconut source)

                    return _coconut_tail_call(Rational.from_float, real)  #328 (line in Coconut source)

        if not _coconut_match_check_4:  #329 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #329 (line in Coconut source)
            _coconut_match_set_name_real = _coconut_sentinel  #329 (line in Coconut source)
            if TYPE_CHECKING:  #329 (line in Coconut source)
                real = _coconut_sentinel  #329 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and (_coconut.sum((_coconut.len(_coconut_match_args) > 0, "real" in _coconut_match_kwargs)) == 1):  #329 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("real")  #329 (line in Coconut source)
                _coconut_match_set_name_real = _coconut_match_temp_32  #329 (line in Coconut source)
                if not _coconut_match_kwargs:  #329 (line in Coconut source)
                    _coconut_match_check_4 = True  #329 (line in Coconut source)
            if _coconut_match_check_4:  #329 (line in Coconut source)
                if _coconut_match_set_name_real is not _coconut_sentinel:  #329 (line in Coconut source)
                    real = _coconut_match_set_name_real  #329 (line in Coconut source)

            if _coconut_match_check_4:  #329 (line in Coconut source)

                    return _coconut_tail_call(Rational, real)  #330 (line in Coconut source)

#### Integral:

        if not _coconut_match_check_4:  #333 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toRational:', _coconut_match_args)  #333 (line in Coconut source)


Integral = int  #333 (line in Coconut source)

def quot(x: 'int', y: 'int') -> 'int':  #335 (line in Coconut source)
    divxy = x // y  #336 (line in Coconut source)
    return (divxy + (1 if divxy < 0 and x % y != 0 else 0))  #337 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(quot)  #338 (line in Coconut source)

def rem(x: 'int', y: 'int') -> 'int':  #339 (line in Coconut source)
    modxy = x % y  #340 (line in Coconut source)
    return (modxy - (y if modxy != 0 and x // y < 0 else 0))  #341 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rem)  #342 (line in Coconut source)

div = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[int, int], int]  #343 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #343 (line in Coconut source)
    __annotations__ = {}  #343 (line in Coconut source)
__annotations__["div"] = '_coconut.typing.Callable[[int, int], int]'  #343 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #343 (line in Coconut source)
div = (_coconut.operator.floordiv)  #344 (line in Coconut source)

mod = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[int, int], int]  #346 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #346 (line in Coconut source)
    __annotations__ = {}  #346 (line in Coconut source)
__annotations__["mod"] = '_coconut.typing.Callable[[int, int], int]'  #346 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #346 (line in Coconut source)
mod = (_coconut.operator.mod)  #347 (line in Coconut source)

def quotRem(x: 'int', y: 'int') -> '(_coconut.typing.Tuple[int, int])':  #349 (line in Coconut source)
    divxy, modxy = divmod(x, y)  #350 (line in Coconut source)
    adj = 1 if divxy < 0 and modxy != 0 else 0  #351 (line in Coconut source)
    return (divxy + adj, modxy - y * adj)  #352 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(quotRem)  #353 (line in Coconut source)

divMod = divmod  #354 (line in Coconut source)

toInteger = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[Integral], Integer]  #356 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #356 (line in Coconut source)
    __annotations__ = {}  #356 (line in Coconut source)
__annotations__["toInteger"] = '_coconut.typing.Callable[[Integral], Integer]'  #356 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #356 (line in Coconut source)
toInteger = _int  #357 (line in Coconut source)

#### Fractional:
Fractional = Rational  #360 (line in Coconut source)

recip = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[Fractional], Fractional]  #362 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #362 (line in Coconut source)
    __annotations__ = {}  #362 (line in Coconut source)
__annotations__["recip"] = '_coconut.typing.Callable[[Fractional], Fractional]'  #362 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #362 (line in Coconut source)
recip = (_coconut_partial(_coconut.operator.truediv, 1))  #363 (line in Coconut source)

def fromRational(x: 'Rational') -> 'Fractional':  #365 (line in Coconut source)
    return (x)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRational)  #### Floating:  #367 (line in Coconut source)

Floating = float  #368 (line in Coconut source)

from math import pi  # NOQA  #370 (line in Coconut source)
from math import exp  # NOQA  #370 (line in Coconut source)
from math import log  # NOQA  #370 (line in Coconut source)
from math import sqrt  # NOQA  #370 (line in Coconut source)
from math import sin  # NOQA  #370 (line in Coconut source)
from math import cos  # NOQA  #370 (line in Coconut source)
from math import tan  # NOQA  #370 (line in Coconut source)
from math import asin  # NOQA  #370 (line in Coconut source)
from math import acos  # NOQA  #370 (line in Coconut source)
from math import atan  # NOQA  #370 (line in Coconut source)
from math import sinh  # NOQA  #370 (line in Coconut source)
from math import cosh  # NOQA  #370 (line in Coconut source)
from math import tanh  # NOQA  #370 (line in Coconut source)
from math import asinh  # NOQA  #370 (line in Coconut source)
from math import acosh  # NOQA  #370 (line in Coconut source)
from math import atanh  # NOQA  #370 (line in Coconut source)

@_coconut_tco  #389 (line in Coconut source)
def logBase(base: 'float', x: 'float') -> 'float':  #389 (line in Coconut source)
    return _coconut_tail_call(log, x, base)  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logBase)  #### RealFrac:  #392 (line in Coconut source)

RealFrac = Rational  #393 (line in Coconut source)

def properFraction(x: 'RealFrac') -> '(_coconut.typing.Tuple[int, RealFrac])':  #395 (line in Coconut source)
    floor_x = floor(x)  #396 (line in Coconut source)
    return (floor_x, x - floor_x)  #397 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(properFraction)  #398 (line in Coconut source)

truncate = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[RealFrac], int]  #399 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #399 (line in Coconut source)
    __annotations__ = {}  #399 (line in Coconut source)
__annotations__["truncate"] = '_coconut.typing.Callable[[RealFrac], int]'  #399 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #399 (line in Coconut source)
truncate = _int  #400 (line in Coconut source)

round = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[RealFrac], int]  #402 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #402 (line in Coconut source)
    __annotations__ = {}  #402 (line in Coconut source)
__annotations__["round"] = '_coconut.typing.Callable[[RealFrac], int]'  #402 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #402 (line in Coconut source)
round = _round  #403 (line in Coconut source)

ceiling = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[RealFrac], int]  #405 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #405 (line in Coconut source)
    __annotations__ = {}  #405 (line in Coconut source)
__annotations__["ceiling"] = '_coconut.typing.Callable[[RealFrac], int]'  #405 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #405 (line in Coconut source)
ceiling = _ceil  #406 (line in Coconut source)

floor = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[RealFrac], int]  #408 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #408 (line in Coconut source)
    __annotations__ = {}  #408 (line in Coconut source)
__annotations__["floor"] = '_coconut.typing.Callable[[RealFrac], int]'  #408 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #408 (line in Coconut source)
floor = _floor  #409 (line in Coconut source)

#### RealFloat:
RealFloat = float  #412 (line in Coconut source)

def floatRadix(x: 'float') -> 'int':  #414 (line in Coconut source)
    return (2)  #414 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatRadix)  #415 (line in Coconut source)

def floatDigits(x: 'float') -> 'int':  #416 (line in Coconut source)
    return (53)  #416 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatDigits)  #417 (line in Coconut source)

def floatRange(x: 'float') -> '(_coconut.typing.Tuple[int, int])':  #418 (line in Coconut source)
    return ((-1021, 1024))  #418 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatRange)  #419 (line in Coconut source)

decodeFloat = NotImplemented  #420 (line in Coconut source)

encodeFloat = NotImplemented  #422 (line in Coconut source)

exponent = NotImplemented  #424 (line in Coconut source)

significand = NotImplemented  #426 (line in Coconut source)

def scaleFloat(power: 'int', x: 'float') -> 'float':  #428 (line in Coconut source)
    return (x * 2**power)  #429 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleFloat)  #430 (line in Coconut source)

from math import isnan as isNaN  # NOQA  #431 (line in Coconut source)
from math import isinf as isInfinite  # NOQA  #431 (line in Coconut source)
from math import atan2  # NOQA  #431 (line in Coconut source)

isDenormalized = NotImplemented  #437 (line in Coconut source)

def isNegativeZero(x: 'float') -> 'bool':  #439 (line in Coconut source)
    return (x == 0 and str(x).startswith("-"))  #440 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNegativeZero)  #441 (line in Coconut source)

def isIEEE(x: 'float') -> 'bool':  #442 (line in Coconut source)
    return (True)  #442 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIEEE)  ### Numeric functions:  #445 (line in Coconut source)

def subtract(x, y):  #446 (line in Coconut source)
    return (y - x)  #447 (line in Coconut source)


def even(x: 'int') -> 'bool':  #449 (line in Coconut source)
    return (x % 2 == 0)  #450 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(even)  #451 (line in Coconut source)

def odd(x: 'int') -> 'bool':  #452 (line in Coconut source)
    return (x % 2 == 1)  #453 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(odd)  #454 (line in Coconut source)

gcd = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[int, int], int]  #455 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #455 (line in Coconut source)
    __annotations__ = {}  #455 (line in Coconut source)
__annotations__["gcd"] = '_coconut.typing.Callable[[int, int], int]'  #455 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #455 (line in Coconut source)
gcd = _coconut_forward_compose(_gcd, abs)  #456 (line in Coconut source)

if TYPE_CHECKING:  #458 (line in Coconut source)
    @_coconut_mark_as_match  #458 (line in Coconut source)
    def lcm(x: 'int', y: 'int') -> 'int':  #458 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #458 (line in Coconut source)
else:  #458 (line in Coconut source)
    @_coconut_mark_as_match  #458 (line in Coconut source)
    def lcm(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  #458 (line in Coconut source)

        _coconut_match_check_5 = False  #458 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #458 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #458 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #458 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #458 (line in Coconut source)
        if not _coconut_match_check_5:  #458 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #458 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 2:  #458 (line in Coconut source)
                if _coconut_match_args[1] == 0:  #458 (line in Coconut source)
                    if not _coconut_match_kwargs:  #458 (line in Coconut source)
                        _coconut_match_check_5 = True  #458 (line in Coconut source)

            if _coconut_match_check_5:  #458 (line in Coconut source)

                    return (0)  #460 (line in Coconut source)

        if not _coconut_match_check_5:  #461 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #461 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 2:  #461 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #461 (line in Coconut source)
                    if not _coconut_match_kwargs:  #461 (line in Coconut source)
                        _coconut_match_check_5 = True  #461 (line in Coconut source)

            if _coconut_match_check_5:  #461 (line in Coconut source)

                    return (0)  #461 (line in Coconut source)

        if not _coconut_match_check_5:  #462 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #462 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #462 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #462 (line in Coconut source)
            if TYPE_CHECKING:  #462 (line in Coconut source)
                x = _coconut_sentinel  #462 (line in Coconut source)
                y = _coconut_sentinel  #462 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and (_coconut.sum((_coconut.len(_coconut_match_args) > 0, "x" in _coconut_match_kwargs)) == 1) and (_coconut.sum((_coconut.len(_coconut_match_args) > 1, "y" in _coconut_match_kwargs)) == 1):  #462 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #462 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #462 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_33  #462 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_34  #462 (line in Coconut source)
                if not _coconut_match_kwargs:  #462 (line in Coconut source)
                    _coconut_match_check_5 = True  #462 (line in Coconut source)
            if _coconut_match_check_5:  #462 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #462 (line in Coconut source)
                    x = _coconut_match_set_name_x  #462 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #462 (line in Coconut source)
                    y = _coconut_match_set_name_y  #462 (line in Coconut source)

            if _coconut_match_check_5:  #462 (line in Coconut source)

                    return (abs(y) * (abs(x) // gcd(x, y)))  #463 (line in Coconut source)


        if not _coconut_match_check_5:  #465 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lcm:', _coconut_match_args)  #465 (line in Coconut source)


fromIntegral = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[Integral], Num]  #465 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #465 (line in Coconut source)
    __annotations__ = {}  #465 (line in Coconut source)
__annotations__["fromIntegral"] = '_coconut.typing.Callable[[Integral], Num]'  #465 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #465 (line in Coconut source)
fromIntegral = fromInteger  #466 (line in Coconut source)

realToFrac = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[Real], Fractional]  #468 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #468 (line in Coconut source)
    __annotations__ = {}  #468 (line in Coconut source)
__annotations__["realToFrac"] = '_coconut.typing.Callable[[Real], Fractional]'  #468 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #468 (line in Coconut source)
realToFrac = toRational  #469 (line in Coconut source)



## Monoids:
Monoid = T.Iterable  #474 (line in Coconut source)
TMonoid = T.TypeVar("TMonoid", bound=Monoid)  #475 (line in Coconut source)

class Mempty(_coconut.collections.namedtuple("Mempty", ())):  #477 (line in Coconut source)
    """
    -- mempty is overridden by the __mempty__ method
    """  #480 (line in Coconut source)
    __slots__ = ()  #481 (line in Coconut source)
    _coconut_is_data = True  #481 (line in Coconut source)
    __match_args__ = ()  #481 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #481 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #481 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #481 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #481 (line in Coconut source)
    def __eq__(self, other):  #481 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #481 (line in Coconut source)
    def __hash__(self):  #481 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #481 (line in Coconut source)
    @staticmethod  #481 (line in Coconut source)
    @_coconut_tco  #482 (line in Coconut source)
    def mempty_as(M: 'TMonoid') -> 'TMonoid':  #482 (line in Coconut source)
        if (hasattr)(M, "__mempty__"):  #483 (line in Coconut source)
            return _coconut_tail_call(M.__mempty__)  # type: ignore  #484 (line in Coconut source)
        return _coconut_tail_call(makedata, type(M))  #485 (line in Coconut source)


_coconut_call_set_names(Mempty)  #487 (line in Coconut source)
mempty = Mempty()  # type: T.Any  #487 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #487 (line in Coconut source)
    __annotations__ = {}  #487 (line in Coconut source)
__annotations__["mempty"] = 'T.Any'  #487 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #487 (line in Coconut source)

@_coconut_tco  #489 (line in Coconut source)
def mappend(x: 'TMonoid', y: 'TMonoid') -> 'TMonoid':  #489 (line in Coconut source)
    """
    -- mappend is overridden by the __mappend__ method
    -- you may also want to define a __mempty__ method
    -- the default implementation identifies non-identities using __bool__
    """  #494 (line in Coconut source)
# Resolve memptys
    x = (asTypeOf)(x, y)  #496 (line in Coconut source)
    y = (asTypeOf)(y, x)  #497 (line in Coconut source)

# Check if overridden
    if (hasattr)(x, "__mappend__"):  #500 (line in Coconut source)
        return _coconut_tail_call(x.__mappend__, y)  # type: ignore  #501 (line in Coconut source)

# Default implementation
    if not x:  #504 (line in Coconut source)
        return (y)  #505 (line in Coconut source)
    if not y:  #506 (line in Coconut source)
        return (x)  #507 (line in Coconut source)
    if (isinstance)(x, tuple) and (isinstance)(y, tuple):  #508 (line in Coconut source)
        return _coconut_tail_call((makedata), type(x), *zipWith(mappend, x, y))  #509 (line in Coconut source)
    return _coconut_tail_call((makedata), type(x), *(_coconut.itertools.chain)(x, y))  #510 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mappend)  #511 (line in Coconut source)

@_coconut_tco  #512 (line in Coconut source)
def mconcat(ms: '_coconut.typing.Sequence[TMonoid]') -> 'TMonoid':  #512 (line in Coconut source)
    return _coconut_tail_call(foldr, mappend, mempty, ms)  # type: ignore  #513 (line in Coconut source)



## Monads and functors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #### Functor:  #519 (line in Coconut source)

class _HasFMap(T.Protocol, T.Generic[Tco]):  #520 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0")  #521 (line in Coconut source)

    def __fmap__(self: 'Functor[Tco]', func: '_coconut.typing.Callable[[Tco], _coconut_typevar_B_0]') -> 'Functor[_coconut_typevar_B_0]':  #521 (line in Coconut source)
        return (bot)  #521 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #520 (line in Coconut source)
_coconut_call_set_names(_HasFMap)  #521 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0")  #521 (line in Coconut source)
Functor = '_coconut.typing.Union[Applicative[_coconut_typevar_A_0], _HasFMap[_coconut_typevar_A_0]]'  # type: _coconut.typing.TypeAlias  #521 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #521 (line in Coconut source)
    __annotations__ = {}  #521 (line in Coconut source)
__annotations__["Functor"] = '_coconut.typing.TypeAlias'  #521 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #523 (line in Coconut source)
TFunctor = T.TypeVar("TFunctor", bound=Functor)  #524 (line in Coconut source)

@_coconut_tco  # type: ignore  #526 (line in Coconut source)
def fmap(f: '_coconut.typing.Callable[[Ta], Tb]', xs: 'Functor[Ta]') -> 'Functor[Tb]':  # type: ignore  #526 (line in Coconut source)
    """
    -- fmap is overridden by the __fmap__ method
    """  #529 (line in Coconut source)
    try:  #530 (line in Coconut source)
# Default implementation
        return (_fmap(f, xs))  #532 (line in Coconut source)

    except TypeError:  #534 (line in Coconut source)
# Function instance
        if callable(xs):  #536 (line in Coconut source)
            return _coconut_tail_call(_coconut_forward_compose, xs, f)  # type: ignore  #537 (line in Coconut source)

        raise  #539 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmap)  #540 (line in Coconut source)

@_coconut_tco  #541 (line in Coconut source)
def fmapConst(x: 'Ta', xs: 'Functor') -> 'Functor[Ta]':  #541 (line in Coconut source)
    """
    fmapConst :: Functor f => (a -> b) -> f a -> f b
    fmapConst = (<$)
    """  #545 (line in Coconut source)
    return _coconut_tail_call(fmap, lambda _: x, xs)  #546 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #546 (line in Coconut source)

_coconut_op_U3c_U24 = fmapConst  #547 (line in Coconut source)

#### Applicative:
class _DefinesApp(T.Protocol, T.Generic[Tco]):  #550 (line in Coconut source)
    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1")  #551 (line in Coconut source)

    def __fmap__(self: 'Functor[Tco]', func: '_coconut.typing.Callable[[Tco], _coconut_typevar_B_1]') -> 'Functor[_coconut_typevar_B_1]':  #551 (line in Coconut source)
        return (bot)  #551 (line in Coconut source)

    def __pure__(self: 'Functor[Tco]') -> 'Tco':  #552 (line in Coconut source)
        return (bot)  #552 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #550 (line in Coconut source)
_coconut_call_set_names(_DefinesApp)  #551 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1")  #551 (line in Coconut source)
Applicative = '_coconut.typing.Union[Monad[_coconut_typevar_A_1], T.Iterable[_coconut_typevar_A_1], _DefinesApp[_coconut_typevar_A_1]]'  # type: _coconut.typing.TypeAlias  #551 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #551 (line in Coconut source)
    __annotations__ = {}  #551 (line in Coconut source)
__annotations__["Applicative"] = '_coconut.typing.TypeAlias'  #551 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #554 (line in Coconut source)
TApp = T.TypeVar("TApp", bound=Applicative)  #555 (line in Coconut source)

if TYPE_CHECKING:  #557 (line in Coconut source)
    def pure(x: 'Ta') -> 'T.Any':  #558 (line in Coconut source)
        ...  #559 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #559 (line in Coconut source)

else:  #560 (line in Coconut source)
    class pure(_coconut.collections.namedtuple("pure", ('val',))):  #561 (line in Coconut source)
        """
        return_ = return
        -- pure/return is overridden by the __pure__ method
        """  #565 (line in Coconut source)

        __slots__ = ()  #567 (line in Coconut source)
        _coconut_is_data = True  #567 (line in Coconut source)
        __match_args__ = ('val',)  #567 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #567 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #567 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #567 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #567 (line in Coconut source)
        def __eq__(self, other):  #567 (line in Coconut source)
            return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #567 (line in Coconut source)
        def __hash__(self):  #567 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #567 (line in Coconut source)
        def __join__(self) -> 'T.Any':  #567 (line in Coconut source)
            return (self.val)  #567 (line in Coconut source)


        def __call__(self, arg: 'T.Any') -> 'T.Any':  #569 (line in Coconut source)
            """Implicitly casts pure to the Applicative function instance."""  #570 (line in Coconut source)
            return (self.val)  #571 (line in Coconut source)


        @_coconut_tco  #573 (line in Coconut source)
        def pure_as(self, M: 'TApp') -> 'TApp':  #573 (line in Coconut source)
# Check if overridden
            if (hasattr)(M, "__pure__"):  #575 (line in Coconut source)
                return _coconut_tail_call(M.__pure__, self.val)  # type: ignore  #576 (line in Coconut source)

            try:  #578 (line in Coconut source)
# Default implementation
                return (makedata(type(M), self.val))  #580 (line in Coconut source)

            except TypeError:  #582 (line in Coconut source)
# Check for functions
                if callable(M):  #584 (line in Coconut source)
                    return _coconut_tail_call(const, self.val)  # type: ignore  #585 (line in Coconut source)

# Fallback
                raise  #588 (line in Coconut source)


    _coconut_call_set_names(pure)  #590 (line in Coconut source)
@_coconut_tco  #590 (line in Coconut source)
def ap(fs: 'Applicative[_coconut.typing.Callable[[Ta], Tb]]', xs: 'Applicative[Ta]') -> 'Applicative[Tb]':  #590 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method
    -- you may also want to define a __pure__ method
    -- the default implementation uses join (__join__) and fmap (__fmap__)
    """  #597 (line in Coconut source)
# Resolve pures
    fs = (asTypeOf)(fs, xs)  # type: ignore  #599 (line in Coconut source)
    xs = (asTypeOf)(xs, fs)  # type: ignore  #600 (line in Coconut source)

# Check if overridden
    if (hasattr)(fs, "__ap__"):  #603 (line in Coconut source)
        return _coconut_tail_call(fs.__ap__, xs)  # type: ignore  #604 (line in Coconut source)

# Default implementation
    return _coconut_tail_call((bind), fs, lambda f: fmap(f, xs))  # type: ignore  #607 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  # type: ignore  #607 (line in Coconut source)

_coconut_op_U3c_U2a_U3e = ap  #608 (line in Coconut source)

@_coconut_tco  #610 (line in Coconut source)
def seqAr(f1: 'Applicative', f2: 'TApp') -> 'TApp':  #610 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #614 (line in Coconut source)
    return _coconut_tail_call((ap), fmap(lambda x1: lambda x2: x2, f1), f2)  # type: ignore  #615 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  # type: ignore  #615 (line in Coconut source)

_coconut_op_U2a_U3e = seqAr  #616 (line in Coconut source)

@_coconut_tco  #618 (line in Coconut source)
def seqAl(f1: 'TApp', f2: 'Applicative') -> 'TApp':  #618 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #622 (line in Coconut source)
    return _coconut_tail_call((ap), fmap(lambda x1: lambda x2: x1, f1), f2)  # type: ignore  #623 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  # type: ignore  #623 (line in Coconut source)

_coconut_op_U3c_U2a = seqAl  #624 (line in Coconut source)

def liftA2(func: '_coconut.typing.Callable[[Ta, Tb], Tc]') -> '_coconut.typing.Callable[[Applicative[Ta], Applicative[Tb]], Applicative[Tc]]':  #626 (line in Coconut source)
    """
    import Control.Applicative
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    """  #630 (line in Coconut source)
    return (lambda f1, f2: (ap)(fmap(_coconut_partial(_coconut_partial, func), f1), f2))  # type: ignore  #631 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #### Monad:  #633 (line in Coconut source)

class _DefinesMonad(T.Protocol, T.Generic[Tco]):  #634 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2")  #635 (line in Coconut source)

    def __fmap__(self: 'Functor[Tco]', func: '_coconut.typing.Callable[[Tco], _coconut_typevar_B_2]') -> 'Functor[_coconut_typevar_B_2]':  #635 (line in Coconut source)
        return (bot)  #635 (line in Coconut source)

    def __pure__(self: 'Functor[Tco]') -> 'Tco':  #636 (line in Coconut source)
        return (bot)  #636 (line in Coconut source)

    def __join__(self: 'Functor') -> 'Functor[Tco]':  #637 (line in Coconut source)
        return (bot)  #637 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #634 (line in Coconut source)
_coconut_call_set_names(_DefinesMonad)  #635 (line in Coconut source)
class _DefaultMonad(T.Protocol, T.Generic[Tco]):  #639 (line in Coconut source)
    def __iter__(self) -> 'T.Iterator[Tco]':  #640 (line in Coconut source)
        return (bot)  #640 (line in Coconut source)

    def __bool__(self) -> 'bool':  #641 (line in Coconut source)
        return (bot)  #641 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #639 (line in Coconut source)
_coconut_call_set_names(_DefaultMonad)  #640 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2")  #640 (line in Coconut source)
Monad = '_coconut.typing.Union[_DefaultMonad[_coconut_typevar_A_2], (_coconut.typing.Callable[..., _coconut_typevar_A_2]), _DefinesMonad[_coconut_typevar_A_2]]'  # type: _coconut.typing.TypeAlias  #640 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #640 (line in Coconut source)
    __annotations__ = {}  #640 (line in Coconut source)
__annotations__["Monad"] = '_coconut.typing.TypeAlias'  #640 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #643 (line in Coconut source)
TMonad = T.TypeVar("TMonad", bound=Monad)  #644 (line in Coconut source)

@_coconut_tco  #646 (line in Coconut source)
def bind(m: 'Monad[Ta]', func: '_coconut.typing.Callable[[Ta], TMonad]') -> 'TMonad':  #646 (line in Coconut source)
    """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by overriding fmap (__fmap__) and join (__join__)
    """  #651 (line in Coconut source)
    return _coconut_tail_call(join, fmap(func, m))  # type: ignore  #652 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bind)  # type: ignore  #652 (line in Coconut source)

_coconut_op_U3e_U3e_U3e_U3d = bind  #653 (line in Coconut source)

@_coconut_tco  #655 (line in Coconut source)
def seqM(m1: 'Monad', m2: 'TMonad') -> 'TMonad':  #655 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #659 (line in Coconut source)
    return _coconut_tail_call((bind), m1, lambda x: m2)  # type: ignore  #660 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  # type: ignore  #660 (line in Coconut source)

_coconut_op_U3e_U3e_U3e = seqM  #661 (line in Coconut source)

return_ = pure  #663 (line in Coconut source)

if TYPE_CHECKING:  #665 (line in Coconut source)
    def fail(msg: 'str') -> 'T.Any':  #666 (line in Coconut source)
        ...  #667 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #667 (line in Coconut source)

else:  #668 (line in Coconut source)
    class fail(_coconut.typing.NamedTuple("fail", [("msg", 'str')])):  #669 (line in Coconut source)
        """
        -- fail is overridden by the __fail__ method
        """  #672 (line in Coconut source)

        __slots__ = ()  #674 (line in Coconut source)
        _coconut_is_data = True  #674 (line in Coconut source)
        __match_args__ = ('msg',)  #674 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #674 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #674 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #674 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #674 (line in Coconut source)
        def __eq__(self, other):  #674 (line in Coconut source)
            return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #674 (line in Coconut source)
        def __hash__(self):  #674 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #674 (line in Coconut source)
        @staticmethod  #674 (line in Coconut source)
        def __bool__() -> 'bool':  #675 (line in Coconut source)
            return (False)  #675 (line in Coconut source)


        def __fmap__(self, func: '_coconut.typing.Callable[[Ta], Tb]') -> 'T.Any':  #677 (line in Coconut source)
            return (self)  #677 (line in Coconut source)


        @_coconut_tco  #679 (line in Coconut source)
        def fail_as(self, M: 'TMonad') -> 'TMonad':  #679 (line in Coconut source)
            if (hasattr)(M, "__fail__"):  #680 (line in Coconut source)
                return _coconut_tail_call(M.__fail__, self.msg)  # type: ignore  #681 (line in Coconut source)
            return _coconut_tail_call(makedata, type(M))  #682 (line in Coconut source)

# sequence_ and mapM_ defined in Foldable


    _coconut_call_set_names(fail)  #686 (line in Coconut source)
@_coconut_tco  #686 (line in Coconut source)
def bindFrom(func: '_coconut.typing.Callable[[Ta], TMonad]', m: 'Monad[Ta]') -> 'TMonad':  #686 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #690 (line in Coconut source)
    return _coconut_tail_call((bind), m, func)  #691 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #691 (line in Coconut source)

_coconut_op_U3d_U3c_U3c_U3c = bindFrom  #692 (line in Coconut source)

@_coconut_tco  #694 (line in Coconut source)
def join(ms: 'Monad[TMonad]') -> 'TMonad':  #694 (line in Coconut source)
    """
    import Control.Monad
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method
    -- you may also want to define __pure__ and __fail__ methods (pure = return)
    -- the default implementation uses __bool__ and __iter__
    """  #701 (line in Coconut source)
# Resolve ms being pure or fail
    _coconut_match_to_0 = ms  #703 (line in Coconut source)
    _coconut_match_check_6 = False  #703 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable):  #703 (line in Coconut source)
        _coconut_match_check_6 = True  #703 (line in Coconut source)
    if _coconut_match_check_6:  #703 (line in Coconut source)
        ms = reduce(lambda ms, m: (asTypeOf)(ms, m), ms, ms)  # type: ignore  #704 (line in Coconut source)

# Resolve pures and fails inside of ms
    ms = (fmap)(lambda m: (asTypeOf)(m, ms), ms)  # type: ignore  #707 (line in Coconut source)

# Check if overridden
    if (hasattr)(ms, "__join__"):  #710 (line in Coconut source)
        return _coconut_tail_call(ms.__join__)  # type: ignore  #711 (line in Coconut source)

# Default implementation
    _coconut_case_match_to_0 = ms  # type: ignore  #714 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: ignore  #714 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable):  # type: ignore  #714 (line in Coconut source)
        _coconut_case_match_check_0 = True  # type: ignore  #714 (line in Coconut source)
    if _coconut_case_match_check_0:  # type: ignore  #714 (line in Coconut source)
        if not ms:  #718 (line in Coconut source)
            return (ms)  # type: ignore  #719 (line in Coconut source)
        ms_items = tuple(ms)  # type: ignore  #720 (line in Coconut source)
        vals = [x for m in ms_items if m for x in m]  # type: ignore  #721 (line in Coconut source)
        if not vals:  #722 (line in Coconut source)
# fall back to the last empty value, or ms itself if there are none
            return _coconut_tail_call(reduce, lambda fallback, m: fallback if m else m, ms_items, ms)  # type: ignore  #724 (line in Coconut source)
        return _coconut_tail_call(makedata, type(ms), *vals)  # type: ignore  #725 (line in Coconut source)

# Function instance
    if not _coconut_case_match_check_0:  #728 (line in Coconut source)
        _coconut_case_match_check_0 = True  #728 (line in Coconut source)
        if _coconut_case_match_check_0 and not (callable(ms)):  #728 (line in Coconut source)
            _coconut_case_match_check_0 = False  #728 (line in Coconut source)
        if _coconut_case_match_check_0:  #728 (line in Coconut source)
            return (lambda r: ms(r)(r))  # type: ignore  #729 (line in Coconut source)

    if not _coconut_case_match_check_0:  #731 (line in Coconut source)
        raise TypeError("cannot join non-monad type " + str(type(ms)))  #732 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #733 (line in Coconut source)

if TYPE_CHECKING:  #734 (line in Coconut source)
    @_coconut_tco  #734 (line in Coconut source)
    @_coconut_mark_as_match  #734 (line in Coconut source)
    def do(monads: '_coconut.typing.Sequence[TMonad]', func: '_coconut.typing.Callable[..., TMonad]',) -> 'TMonad':  #734 (line in Coconut source)
        """
    The call
        do([m1, m2, ...], func)
    is equivalent to the sequence of binds
        m1 `bind` x1 ->
            m2 `bind` x2 ->
                ...
                    func(x1, x2, ...)
    which is meant to mimic the do notation
        x1 <- m1
        x2 <- m2
        ...
        func(x1, x2, ...)
    or do can also be used as a decorator such that
        @do$([m1, m2, ...])
        def func(x1, x2, ...) =
            ...
    also does the same thing.
    """  #753 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #754 (line in Coconut source)
else:  #754 (line in Coconut source)
    @_coconut_tco  #754 (line in Coconut source)
    @_coconut_mark_as_match  #754 (line in Coconut source)
    def do(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  #754 (line in Coconut source)
        """
    The call
        do([m1, m2, ...], func)
    is equivalent to the sequence of binds
        m1 `bind` x1 ->
            m2 `bind` x2 ->
                ...
                    func(x1, x2, ...)
    which is meant to mimic the do notation
        x1 <- m1
        x2 <- m2
        ...
        func(x1, x2, ...)
    or do can also be used as a decorator such that
        @do$([m1, m2, ...])
        def func(x1, x2, ...) =
            ...
    also does the same thing.
    """  #753 (line in Coconut source)

        _coconut_match_check_7 = False  #754 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #754 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #754 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #754 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #754 (line in Coconut source)
        if not _coconut_match_check_7:  #754 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #754 (line in Coconut source)
            _coconut_match_temp_35 = False  #754 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #754 (line in Coconut source)
            if TYPE_CHECKING:  #754 (line in Coconut source)
                func = _coconut_sentinel  #754 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and (_coconut.sum((_coconut.len(_coconut_match_args) > 1, "func" in _coconut_match_kwargs)) == 1):  #754 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 0):  #754 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #754 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #754 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_36  #754 (line in Coconut source)
                    if not _coconut_match_kwargs:  #754 (line in Coconut source)
                        _coconut_match_check_7 = True  #754 (line in Coconut source)
            if _coconut_match_check_7:  #754 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #754 (line in Coconut source)
                    func = _coconut_match_set_name_func  #754 (line in Coconut source)
            if _coconut_match_check_7 and (_coconut_match_temp_35):  #754 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def do:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #754 (line in Coconut source)

            if _coconut_match_check_7:  #754 (line in Coconut source)

                    return _coconut_tail_call(func)  #758 (line in Coconut source)

        if not _coconut_match_check_7:  #759 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #759 (line in Coconut source)
            _coconut_match_temp_37 = False  #759 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #759 (line in Coconut source)
            _coconut_match_set_name_ms = _coconut_sentinel  #759 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #759 (line in Coconut source)
            if TYPE_CHECKING:  #759 (line in Coconut source)
                m = _coconut_sentinel  #759 (line in Coconut source)
                ms = _coconut_sentinel  #759 (line in Coconut source)
                func = _coconut_sentinel  #759 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and (_coconut.sum((_coconut.len(_coconut_match_args) > 1, "func" in _coconut_match_kwargs)) == 1):  #759 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) >= 1):  #759 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #759 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0][0]  #759 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #759 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut.list(_coconut_match_args[0][1:])  #759 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_39  #759 (line in Coconut source)
                    _coconut_match_set_name_ms = _coconut_match_temp_38  #759 (line in Coconut source)
                    if not _coconut_match_kwargs:  #759 (line in Coconut source)
                        _coconut_match_check_7 = True  #759 (line in Coconut source)
            if _coconut_match_check_7:  #759 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #759 (line in Coconut source)
                    m = _coconut_match_set_name_m  #759 (line in Coconut source)
                if _coconut_match_set_name_ms is not _coconut_sentinel:  #759 (line in Coconut source)
                    ms = _coconut_match_set_name_ms  #759 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #759 (line in Coconut source)
                    func = _coconut_match_set_name_func  #759 (line in Coconut source)
            if _coconut_match_check_7 and (_coconut_match_temp_37):  #759 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def do:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #759 (line in Coconut source)

            if _coconut_match_check_7:  #759 (line in Coconut source)

                    return _coconut_tail_call((bind), m, lambda x: do(ms, _coconut_partial(func, x)))  #760 (line in Coconut source)



## Folds and traversals:

#### Foldable:

        if not _coconut_match_check_7:  #767 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def do:', _coconut_match_args)  #767 (line in Coconut source)


Foldable = T.Sequence  #767 (line in Coconut source)

@_coconut_tco  #769 (line in Coconut source)
def sequence_(ms: 'Foldable[Monad]') -> 'Monad':  #769 (line in Coconut source)
    return _coconut_tail_call(do, ms, lambda *xs: pure(()))  #770 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequence_)  #771 (line in Coconut source)

mapM_ = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Callable[[Ta], Monad], Foldable[Ta]], Monad]  #772 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #772 (line in Coconut source)
    __annotations__ = {}  #772 (line in Coconut source)
__annotations__["mapM_"] = '_coconut.typing.Callable[[_coconut.typing.Callable[[Ta], Monad], Foldable[Ta]], Monad]'  #772 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #772 (line in Coconut source)
mapM_ = _coconut_forward_compose(fmap, sequence_)  #773 (line in Coconut source)

@_coconut_tco  #775 (line in Coconut source)
def foldMap(func: '_coconut.typing.Callable[[Ta], TMonoid]', xs: 'Foldable[Ta]') -> 'TMonoid':  #775 (line in Coconut source)
    return _coconut_tail_call(mconcat, _map(func, xs))  # type: ignore  #776 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #777 (line in Coconut source)

@_coconut_tco  #778 (line in Coconut source)
def foldl(func: '_coconut.typing.Callable[[Tb, Ta], Tb]', init: 'Tb', xs: 'Foldable[Ta]') -> 'Tb':  #778 (line in Coconut source)
    return _coconut_tail_call(_reduce, func, xs, init)  #779 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #780 (line in Coconut source)

@_coconut_tco  #781 (line in Coconut source)
def foldr(func: '_coconut.typing.Callable[[Ta, Tb], Tb]', init: 'Tb', xs: 'Foldable[Ta]') -> 'Tb':  #781 (line in Coconut source)
    return _coconut_tail_call(_reduce, lambda x, y: func(y, x), reversed(xs), init)  #782 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #783 (line in Coconut source)

foldl1 = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Callable[[Ta, Ta], Ta], Foldable[Ta]], Ta]  #784 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #784 (line in Coconut source)
    __annotations__ = {}  #784 (line in Coconut source)
__annotations__["foldl1"] = '_coconut.typing.Callable[[_coconut.typing.Callable[[Ta, Ta], Ta], Foldable[Ta]], Ta]'  #784 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #784 (line in Coconut source)
foldl1 = reduce  #785 (line in Coconut source)

@_coconut_tco  #787 (line in Coconut source)
def foldr1(func: '_coconut.typing.Callable[[Ta, Ta], Ta]', xs: 'Foldable[Ta]') -> 'Ta':  #787 (line in Coconut source)
    return _coconut_tail_call(reduce, lambda x, y: func(y, x), reversed(xs))  #788 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #789 (line in Coconut source)

def null(xs: 'Foldable[Ta]') -> 'bool':  #790 (line in Coconut source)
    return (len(xs) == 0)  #791 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #792 (line in Coconut source)

length = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[Foldable], int]  #793 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #793 (line in Coconut source)
    __annotations__ = {}  #793 (line in Coconut source)
__annotations__["length"] = '_coconut.typing.Callable[[Foldable], int]'  #793 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #793 (line in Coconut source)
length = len  #794 (line in Coconut source)

def elem(e: 'Ta', xs: 'Foldable[Ta]') -> 'bool':  #796 (line in Coconut source)
    return (e in xs)  #797 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #798 (line in Coconut source)

maximum = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[Foldable[TOrd]], TOrd]  #799 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #799 (line in Coconut source)
    __annotations__ = {}  #799 (line in Coconut source)
__annotations__["maximum"] = '_coconut.typing.Callable[[Foldable[TOrd]], TOrd]'  #799 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #799 (line in Coconut source)
maximum = _max  #800 (line in Coconut source)

minimum = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[Foldable[TOrd]], TOrd]  #802 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #802 (line in Coconut source)
    __annotations__ = {}  #802 (line in Coconut source)
__annotations__["minimum"] = '_coconut.typing.Callable[[Foldable[TOrd]], TOrd]'  #802 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #802 (line in Coconut source)
minimum = _min  #803 (line in Coconut source)

sum = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[Foldable[TNum]], TNum]  #805 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #805 (line in Coconut source)
    __annotations__ = {}  #805 (line in Coconut source)
__annotations__["sum"] = '_coconut.typing.Callable[[Foldable[TNum]], TNum]'  #805 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #805 (line in Coconut source)
sum = _sum  #806 (line in Coconut source)

product = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[Foldable[TNum]], TNum]  #808 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #808 (line in Coconut source)
    __annotations__ = {}  #808 (line in Coconut source)
__annotations__["product"] = '_coconut.typing.Callable[[Foldable[TNum]], TNum]'  #808 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #808 (line in Coconut source)
product = _coconut_partial(reduce, _coconut.operator.mul)  #809 (line in Coconut source)

#### Traversable:
Traversable = T.Iterable  #812 (line in Coconut source)

@_coconut_tco  #814 (line in Coconut source)
def _snoc(xs: '_coconut.typing.Iterable[Ta]', x: 'Ta') -> '_coconut.typing.Iterable[Ta]':  #814 (line in Coconut source)
    return _coconut_tail_call((_coconut.itertools.chain), xs, (x,))  #815 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_snoc)  #816 (line in Coconut source)

@_coconut_tco  #817 (line in Coconut source)
def sequence(fs: 'Traversable[Monad[Ta]]') -> 'Monad[Traversable[Ta]]':  #817 (line in Coconut source)
    return _coconut_tail_call((fmap), lambda xs: makedata(type(fs), *xs), reduce(liftA2(_snoc), fs, pure(())))  #818 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequence)  #819 (line in Coconut source)

sequenceA = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[Traversable[Applicative[Ta]]], Applicative[Traversable[Ta]]]  #820 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #820 (line in Coconut source)
    __annotations__ = {}  #820 (line in Coconut source)
__annotations__["sequenceA"] = '_coconut.typing.Callable[[Traversable[Applicative[Ta]]], Applicative[Traversable[Ta]]]'  #820 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #820 (line in Coconut source)
sequenceA = sequence  # type: ignore  #821 (line in Coconut source)

mapM = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Callable[[Ta], Monad[Tb]], Traversable[Ta]], Monad[Traversable[Tb]]]  #823 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #823 (line in Coconut source)
    __annotations__ = {}  #823 (line in Coconut source)
__annotations__["mapM"] = '_coconut.typing.Callable[[_coconut.typing.Callable[[Ta], Monad[Tb]], Traversable[Ta]], Monad[Traversable[Tb]]]'  #823 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #823 (line in Coconut source)
mapM = _coconut_forward_compose(fmap, sequence)  # type: ignore  #824 (line in Coconut source)

traverse = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Callable[[Ta], Applicative[Tb]], Traversable[Ta]], Applicative[Traversable[Tb]]]  #826 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #826 (line in Coconut source)
    __annotations__ = {}  #826 (line in Coconut source)
__annotations__["traverse"] = '_coconut.typing.Callable[[_coconut.typing.Callable[[Ta], Applicative[Tb]], Traversable[Ta]], Applicative[Traversable[Tb]]]'  #826 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #826 (line in Coconut source)
traverse = mapM  # type: ignore  #827 (line in Coconut source)



## Miscellaneous functions:
id = ident  # type: _coconut.typing.Callable[[Ta], Ta]  #832 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #832 (line in Coconut source)
    __annotations__ = {}  #832 (line in Coconut source)
__annotations__["id"] = '_coconut.typing.Callable[[Ta], Ta]'  #832 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #832 (line in Coconut source)

@_coconut_tco  #834 (line in Coconut source)
def dot(f: '_coconut.typing.Callable[[Tb], Tc]', g: '_coconut.typing.Callable[[Ta], Tb]') -> '_coconut.typing.Callable[[Ta], Tc]':  #834 (line in Coconut source)
    """
    dot :: (b -> c) -> (a -> b) -> a -> c
    dot = (.)
    """  #838 (line in Coconut source)
    return _coconut_tail_call(_coconut_forward_compose, g, f)  # type: ignore  #839 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dot)  #840 (line in Coconut source)

if TYPE_CHECKING:  #841 (line in Coconut source)
    @_coconut.typing.overload  #841 (line in Coconut source)
    @_coconut_tco  #841 (line in Coconut source)
    @_coconut_mark_as_match  #841 (line in Coconut source)
    def apply(func: '_coconut.typing.Callable[[Ta], Tb]', arg: 'Ta',) -> 'Tb':  #841 (line in Coconut source)
        """
    apply :: (a -> b) -> a -> b
    apply = ($)
    -- apply will automatically curry functions as in Haskell function
    --  application (see also `of` for the more general version)
    """  #847 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #848 (line in Coconut source)
    @_coconut.typing.overload  #848 (line in Coconut source)
    @_coconut_tco  #848 (line in Coconut source)
    @_coconut_mark_as_match  #848 (line in Coconut source)
    def apply(func: '_coconut.typing.Callable[[Ta, Tb], Tc]', arg: 'Ta',) -> '_coconut.typing.Callable[[Tb], Tc]':  #848 (line in Coconut source)
        """
    apply :: (a -> b) -> a -> b
    apply = ($)
    -- apply will automatically curry functions as in Haskell function
    --  application (see also `of` for the more general version)
    """  #847 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #848 (line in Coconut source)
    @_coconut.typing.overload  #848 (line in Coconut source)
    @_coconut_tco  #848 (line in Coconut source)
    @_coconut_mark_as_match  #848 (line in Coconut source)
    def apply(func: '_coconut.typing.Callable[[Ta, Tb, Tc], Td]', arg: 'Ta',) -> '_coconut.typing.Callable[[Tb, Tc], Td]':  #848 (line in Coconut source)
        """
    apply :: (a -> b) -> a -> b
    apply = ($)
    -- apply will automatically curry functions as in Haskell function
    --  application (see also `of` for the more general version)
    """  #847 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #848 (line in Coconut source)
    @_coconut.typing.overload  #848 (line in Coconut source)
    @_coconut_tco  #848 (line in Coconut source)
    @_coconut_mark_as_match  #848 (line in Coconut source)
    def apply(func: '_coconut.typing.Callable[..., Tb]', arg: 'Ta',) -> 'T.Any':  #848 (line in Coconut source)
        """
    apply :: (a -> b) -> a -> b
    apply = ($)
    -- apply will automatically curry functions as in Haskell function
    --  application (see also `of` for the more general version)
    """  #847 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #848 (line in Coconut source)
    @_coconut_tco  #848 (line in Coconut source)
    @_coconut_mark_as_match  #848 (line in Coconut source)
    def apply(*_coconut_args, **_coconut_kwargs):  #848 (line in Coconut source)
        """
    apply :: (a -> b) -> a -> b
    apply = ($)
    -- apply will automatically curry functions as in Haskell function
    --  application (see also `of` for the more general version)
    """  #847 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #848 (line in Coconut source)
else:  #848 (line in Coconut source)
    @_coconut_tco  #848 (line in Coconut source)
    @_coconut_mark_as_match  #848 (line in Coconut source)
    def apply(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  #848 (line in Coconut source)
        """
    apply :: (a -> b) -> a -> b
    apply = ($)
    -- apply will automatically curry functions as in Haskell function
    --  application (see also `of` for the more general version)
    """  #847 (line in Coconut source)

        _coconut_match_check_8 = False  #848 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #848 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #848 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #848 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #848 (line in Coconut source)
        if not _coconut_match_check_8:  #848 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #848 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #848 (line in Coconut source)
            _coconut_match_set_name_arg = _coconut_sentinel  #848 (line in Coconut source)
            if TYPE_CHECKING:  #848 (line in Coconut source)
                func = _coconut_sentinel  #848 (line in Coconut source)
                arg = _coconut_sentinel  #848 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and (_coconut.sum((_coconut.len(_coconut_match_args) > 0, "func" in _coconut_match_kwargs)) == 1) and (_coconut.sum((_coconut.len(_coconut_match_args) > 1, "arg" in _coconut_match_kwargs)) == 1):  #848 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("func")  #848 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("arg")  #848 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_40  #848 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_41  #848 (line in Coconut source)
                if not _coconut_match_kwargs:  #848 (line in Coconut source)
                    _coconut_match_check_8 = True  #848 (line in Coconut source)
            if _coconut_match_check_8:  #848 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #848 (line in Coconut source)
                    func = _coconut_match_set_name_func  #848 (line in Coconut source)
                if _coconut_match_set_name_arg is not _coconut_sentinel:  #848 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #848 (line in Coconut source)

            if _coconut_match_check_8:  #848 (line in Coconut source)

                    return _coconut_tail_call((of), func, arg)  #865 (line in Coconut source)

        if not _coconut_match_check_8:  #866 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def apply:', _coconut_match_args)  #866 (line in Coconut source)


_coconut_op_U24_U24 = apply  #866 (line in Coconut source)

@_coconut_tco  #868 (line in Coconut source)
def until(cond: '_coconut.typing.Callable[[Ta], bool]', func: '_coconut.typing.Callable[[Ta], Ta]', x: 'Ta') -> 'Ta':  #868 (line in Coconut source)
    while True:  #869 (line in Coconut source)
        if cond(x):  #869 (line in Coconut source)
            return (x)  #870 (line in Coconut source)
        try:  # tail recursive  #871 (line in Coconut source)
            _coconut_tre_check_0 = until is _coconut_recursive_func_57  # tail recursive  #871 (line in Coconut source)
        except _coconut.NameError:  # tail recursive  #871 (line in Coconut source)
            _coconut_tre_check_0 = False  # tail recursive  #871 (line in Coconut source)
        if _coconut_tre_check_0:  # tail recursive  #871 (line in Coconut source)
            (cond, func, x,) = (cond, func, func(x),)  # tail recursive  #871 (line in Coconut source)
            continue  # tail recursive  #871 (line in Coconut source)
        else:  # tail recursive  #871 (line in Coconut source)
            return _coconut_tail_call(until, cond, func, func(x))  #872 (line in Coconut source)
        return None  #873 (line in Coconut source)

_coconut_recursive_func_57 = until  #873 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(until)  #872 (line in Coconut source)

def asTypeOf(x: 'Ta', y: 'Ta') -> 'Ta':  #873 (line in Coconut source)
    """
    -- use asTypeOf to resolve pure, fail, and mempty to the correct type
    -- set asTypeOf.RECURSION_LIMIT to control recursive resolution
    """  #877 (line in Coconut source)
    if TYPE_CHECKING:  #878 (line in Coconut source)
        return (x)  #878 (line in Coconut source)

    if not (isinstance)(y, (pure, fail, Mempty)):  #880 (line in Coconut source)
        for i in ((takewhile)(lambda _=None: _ < asTypeOf.RECURSION_LIMIT, count())):  #881 (line in Coconut source)
            if (isinstance)(x, pure):  #882 (line in Coconut source)
                x = x.pure_as(y)  #883 (line in Coconut source)
            elif (isinstance)(x, fail):  #884 (line in Coconut source)
                x = x.fail_as(y)  #885 (line in Coconut source)
            elif (isinstance)(x, Mempty):  #886 (line in Coconut source)
                x = x.mempty_as(y)  #887 (line in Coconut source)
            else:  #888 (line in Coconut source)
                break  #889 (line in Coconut source)
    return (x)  #890 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #891 (line in Coconut source)

asTypeOf.RECURSION_LIMIT = 3  # type: ignore  # NOQA (a public setting users can change)  #892 (line in Coconut source)

def error(msg: 'str') -> 'None':  #894 (line in Coconut source)
    raise Exception(msg)  #895 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(error)  #896 (line in Coconut source)

def errorWithoutStackTrace(msg: 'str') -> 'None':  #897 (line in Coconut source)
    raise Exception(msg) from None  #898 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorWithoutStackTrace)  #899 (line in Coconut source)

undefined = None  # type: T.Any  #900 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #900 (line in Coconut source)
    __annotations__ = {}  #900 (line in Coconut source)
__annotations__["undefined"] = 'T.Any'  #900 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #900 (line in Coconut source)

def seq(x: 'Ta', y: 'Tb') -> 'Tb':  #902 (line in Coconut source)
    """
    -- seq doesn't actually do anything here, since Python isn't lazy
    """  #905 (line in Coconut source)
    return (y)  #906 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(seq)  #907 (line in Coconut source)

@_coconut_tco  #908 (line in Coconut source)
def cbv(func: '_coconut.typing.Callable[[Ta], Tb]', arg: 'Ta') -> 'Tb':  #908 (line in Coconut source)
    """
    cbv :: (a -> b) -> a -> b
    cbv = ($!)
    -- cbv is just an apply that doesn't curry the provided function
    """  #913 (line in Coconut source)
    return _coconut_tail_call((seq), arg, func(arg))  #914 (line in Coconut source)





if not TYPE_CHECKING: _coconut_lazy_annotate_def(cbv)  # List operations:  #919 (line in Coconut source)

@_coconut_tco  #920 (line in Coconut source)
def cons(x: 'Ta', xs: '_coconut.typing.Iterable[Ta]') -> '_coconut.typing.Iterable[Ta]':  #920 (line in Coconut source)
    """
    cons :: a -> [a] -> [a]
    cons = (:)
    """  #924 (line in Coconut source)
    return _coconut_tail_call((_coconut.itertools.chain), [x,], xs)  #925 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #926 (line in Coconut source)

map = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Callable[[Ta], Tb], _coconut.typing.Iterable[Ta]], _coconut.typing.Iterable[Tb]]  # type: ignore  #927 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  # type: ignore  #927 (line in Coconut source)
    __annotations__ = {}  # type: ignore  #927 (line in Coconut source)
__annotations__["map"] = '_coconut.typing.Callable[[_coconut.typing.Callable[[Ta], Tb], _coconut.typing.Iterable[Ta]], _coconut.typing.Iterable[Tb]]'  # type: ignore  #927 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  # type: ignore  #927 (line in Coconut source)
map = _map  # type: ignore  #928 (line in Coconut source)

@_coconut_tco  #930 (line in Coconut source)
def chain(xs: '_coconut.typing.Iterable[Ta]', ys: '_coconut.typing.Iterable[Ta]') -> '_coconut.typing.Iterable[Ta]':  #930 (line in Coconut source)
    """
    chain :: [a] -> [a] -> [a]
    chain = (++)
    """  #934 (line in Coconut source)
    return _coconut_tail_call((_coconut.itertools.chain), xs, ys)  #935 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(chain)  #935 (line in Coconut source)

_coconut_op_U2b_U2b = chain  #936 (line in Coconut source)

filter = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Callable[[Ta], bool], _coconut.typing.Iterable[Ta]], _coconut.typing.Iterable[Ta]]  # type: ignore  #938 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  # type: ignore  #938 (line in Coconut source)
    __annotations__ = {}  # type: ignore  #938 (line in Coconut source)
__annotations__["filter"] = '_coconut.typing.Callable[[_coconut.typing.Callable[[Ta], bool], _coconut.typing.Iterable[Ta]], _coconut.typing.Iterable[Ta]]'  # type: ignore  #938 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  # type: ignore  #938 (line in Coconut source)
filter = _filter  # type: ignore  #939 (line in Coconut source)

head = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Iterable[Ta]], Ta]  #941 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #941 (line in Coconut source)
    __annotations__ = {}  #941 (line in Coconut source)
__annotations__["head"] = '_coconut.typing.Callable[[_coconut.typing.Iterable[Ta]], Ta]'  #941 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #941 (line in Coconut source)
head = _coconut_partial(_coconut_iter_getitem, index=(0))  #942 (line in Coconut source)

last = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Iterable[Ta]], Ta]  #944 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #944 (line in Coconut source)
    __annotations__ = {}  #944 (line in Coconut source)
__annotations__["last"] = '_coconut.typing.Callable[[_coconut.typing.Iterable[Ta]], Ta]'  #944 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #944 (line in Coconut source)
last = _coconut_partial(_coconut_iter_getitem, index=(-1))  #945 (line in Coconut source)

tail = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Iterable[Ta]], _coconut.typing.Iterable[Ta]]  #947 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #947 (line in Coconut source)
    __annotations__ = {}  #947 (line in Coconut source)
__annotations__["tail"] = '_coconut.typing.Callable[[_coconut.typing.Iterable[Ta]], _coconut.typing.Iterable[Ta]]'  #947 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #947 (line in Coconut source)
tail = _coconut_partial(_coconut_iter_getitem, index=(_coconut.slice(1, None)))  # type: ignore  #948 (line in Coconut source)

init = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Iterable[Ta]], _coconut.typing.Iterable[Ta]]  #950 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #950 (line in Coconut source)
    __annotations__ = {}  #950 (line in Coconut source)
__annotations__["init"] = '_coconut.typing.Callable[[_coconut.typing.Iterable[Ta]], _coconut.typing.Iterable[Ta]]'  #950 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #950 (line in Coconut source)
init = _coconut_partial(_coconut_iter_getitem, index=(_coconut.slice(None, -1)))  # type: ignore  #951 (line in Coconut source)

@_coconut_tco  #953 (line in Coconut source)
def at(xs: '_coconut.typing.Iterable[Ta]', i: 'int') -> 'Ta':  #953 (line in Coconut source)
    """
    at :: [a] -> Int -> a
    at = (!!)
    """  #957 (line in Coconut source)
    return _coconut_tail_call(_coconut_iter_getitem, xs, i)  #958 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #958 (line in Coconut source)

_coconut_op_U21_U21 = at  #959 (line in Coconut source)

reverse = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Sequence[Ta]], _coconut.typing.Sequence[Ta]]  #961 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #961 (line in Coconut source)
    __annotations__ = {}  #961 (line in Coconut source)
__annotations__["reverse"] = '_coconut.typing.Callable[[_coconut.typing.Sequence[Ta]], _coconut.typing.Sequence[Ta]]'  #961 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #961 (line in Coconut source)
reverse = _reversed  #962 (line in Coconut source)



## Special folds:
and_ = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[Foldable[bool]], bool]  #967 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #967 (line in Coconut source)
    __annotations__ = {}  #967 (line in Coconut source)
__annotations__["and_"] = '_coconut.typing.Callable[[Foldable[bool]], bool]'  #967 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #967 (line in Coconut source)
and_ = _all  #968 (line in Coconut source)

or_ = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[Foldable[bool]], bool]  #970 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #970 (line in Coconut source)
    __annotations__ = {}  #970 (line in Coconut source)
__annotations__["or_"] = '_coconut.typing.Callable[[Foldable[bool]], bool]'  #970 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #970 (line in Coconut source)
or_ = _any  #971 (line in Coconut source)

any = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[(_coconut.typing.Callable[[Ta], bool]), Foldable[Ta]], bool]  #973 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #973 (line in Coconut source)
    __annotations__ = {}  #973 (line in Coconut source)
__annotations__["any"] = '_coconut.typing.Callable[[(_coconut.typing.Callable[[Ta], bool]), Foldable[Ta]], bool]'  #973 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #973 (line in Coconut source)
any = _coconut_forward_compose(map, or_)  #974 (line in Coconut source)

all = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[(_coconut.typing.Callable[[Ta], bool]), Foldable[Ta]], bool]  #976 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #976 (line in Coconut source)
    __annotations__ = {}  #976 (line in Coconut source)
__annotations__["all"] = '_coconut.typing.Callable[[(_coconut.typing.Callable[[Ta], bool]), Foldable[Ta]], bool]'  #976 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #976 (line in Coconut source)
all = _coconut_forward_compose(map, and_)  #977 (line in Coconut source)

@_coconut_tco  #979 (line in Coconut source)
def concat(xs: 'Foldable[_coconut.typing.Iterable[Ta]]') -> '_coconut.typing.Iterable[Ta]':  #979 (line in Coconut source)
    return _coconut_tail_call(_reduce, (_coconut.itertools.chain), xs, ())  #980 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #981 (line in Coconut source)

concatMap = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Callable[[Ta], _coconut.typing.Iterable[Tb]], Foldable[Ta]], _coconut.typing.Iterable[Tb]]  #982 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #982 (line in Coconut source)
    __annotations__ = {}  #982 (line in Coconut source)
__annotations__["concatMap"] = '_coconut.typing.Callable[[_coconut.typing.Callable[[Ta], _coconut.typing.Iterable[Tb]], Foldable[Ta]], _coconut.typing.Iterable[Tb]]'  #982 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #982 (line in Coconut source)
concatMap = _coconut_forward_compose(map, concat)  #983 (line in Coconut source)



## Building lists:

### Scans:
@_coconut_tco  #990 (line in Coconut source)
def scanl(func: '_coconut.typing.Callable[[Ta, Tb], Ta]', init: 'Ta', xs: '_coconut.typing.Iterable[Tb]') -> '_coconut.typing.Iterable[Ta]':  #990 (line in Coconut source)
    return _coconut_tail_call(scan, func, xs, init)  #991 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #992 (line in Coconut source)

scanl1 = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Callable[[Ta, Ta], Ta], _coconut.typing.Iterable[Ta]], _coconut.typing.Iterable[Ta]]  #993 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #993 (line in Coconut source)
    __annotations__ = {}  #993 (line in Coconut source)
__annotations__["scanl1"] = '_coconut.typing.Callable[[_coconut.typing.Callable[[Ta, Ta], Ta], _coconut.typing.Iterable[Ta]], _coconut.typing.Iterable[Ta]]'  #993 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #993 (line in Coconut source)
scanl1 = scan  #994 (line in Coconut source)

@_coconut_tco  #996 (line in Coconut source)
def scanr(func: '_coconut.typing.Callable[[Ta, Tb], Ta]', init: 'Ta', xs: '_coconut.typing.Sequence[Tb]') -> '_coconut.typing.Iterable[Ta]':  #996 (line in Coconut source)
    return _coconut_tail_call(_coconut_iter_getitem, scan(func, reversed(xs), init), _coconut.slice(None, None, -1))  #997 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #998 (line in Coconut source)

@_coconut_tco  #999 (line in Coconut source)
def scanr1(func: '_coconut.typing.Callable[[Ta, Ta], Ta]', xs: '_coconut.typing.Sequence[Ta]') -> '_coconut.typing.Iterable[Ta]':  #999 (line in Coconut source)
    return _coconut_tail_call(_coconut_iter_getitem, scan(func, reversed(xs)), _coconut.slice(None, None, -1))  #1000 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  ### Infinite lists:  #1002 (line in Coconut source)

iterate = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[(_coconut.typing.Callable[[Ta], Ta]), Ta], _coconut.typing.Iterable[Ta]]  #1003 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #1003 (line in Coconut source)
    __annotations__ = {}  #1003 (line in Coconut source)
__annotations__["iterate"] = '_coconut.typing.Callable[[(_coconut.typing.Callable[[Ta], Ta]), Ta], _coconut.typing.Iterable[Ta]]'  #1003 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1003 (line in Coconut source)
iterate = _iterate  #1004 (line in Coconut source)

@recursive_generator  #1006 (line in Coconut source)
@_coconut_tco  #1007 (line in Coconut source)
def repeat(x: 'Ta') -> '_coconut.typing.Iterable[Ta]':  #1007 (line in Coconut source)
    return _coconut_tail_call(_coconut_flatten, _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [x,], lambda: repeat(x))))  #1008 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeat)  #1009 (line in Coconut source)

@_coconut_tco  #1010 (line in Coconut source)
def replicate(n: 'int', x: 'Ta') -> '_coconut.typing.Iterable[Ta]':  #1010 (line in Coconut source)
    return _coconut_tail_call(_coconut_iter_getitem, repeat(x), _coconut.slice(None, n))  #1011 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #1012 (line in Coconut source)

if TYPE_CHECKING:  #1013 (line in Coconut source)
    def cycle(xs: '_coconut.typing.Sequence[Ta]') -> '_coconut.typing.Iterable[Ta]':  # type: ignore  #1014 (line in Coconut source)
        ...  #1015 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycle)  #1015 (line in Coconut source)

else:  #1016 (line in Coconut source)
    @recursive_generator  #1017 (line in Coconut source)
    @_coconut_tco  #1018 (line in Coconut source)
    @_coconut_mark_as_match  #1018 (line in Coconut source)
    def cycle(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  #1018 (line in Coconut source)
        _coconut_match_check_9 = False  #1018 (line in Coconut source)
        _coconut_match_set_name_xs = _coconut_sentinel  #1018 (line in Coconut source)
        if TYPE_CHECKING:  #1018 (line in Coconut source)
            xs = _coconut_sentinel  #1018 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #1018 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #1018 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #1018 (line in Coconut source)
        if (_coconut.len(_coconut_match_args) <= 1) and (_coconut.sum((_coconut.len(_coconut_match_args) > 0, "xs" in _coconut_match_kwargs)) == 1):  #1018 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("xs")  #1018 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_match_temp_42  #1018 (line in Coconut source)
            if not _coconut_match_kwargs:  #1018 (line in Coconut source)
                _coconut_match_check_9 = True  #1018 (line in Coconut source)
        if _coconut_match_check_9:  #1018 (line in Coconut source)
            if _coconut_match_set_name_xs is not _coconut_sentinel:  #1018 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1018 (line in Coconut source)
        if _coconut_match_check_9 and not (len(xs) > 0):  #1018 (line in Coconut source)
            _coconut_match_check_9 = False  #1018 (line in Coconut source)
        if not _coconut_match_check_9:  #1018 (line in Coconut source)
            raise _coconut_FunctionMatchError('def \\cycle(xs if len(xs) > 0) =', _coconut_match_args)  #1018 (line in Coconut source)

        return _coconut_tail_call(_cycle, xs)  #1019 (line in Coconut source)



## Sublists:

@_coconut_tco  #1024 (line in Coconut source)
def take(n: 'int', xs: '_coconut.typing.Iterable[Ta]') -> '_coconut.typing.Iterable[Ta]':  #1024 (line in Coconut source)
    return _coconut_tail_call(_coconut_iter_getitem, xs, _coconut.slice(None, n))  #1025 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #1026 (line in Coconut source)

@_coconut_tco  #1027 (line in Coconut source)
def drop(n: 'int', xs: '_coconut.typing.Iterable[Ta]') -> '_coconut.typing.Iterable[Ta]':  #1027 (line in Coconut source)
    return _coconut_tail_call(_coconut_iter_getitem, xs, _coconut.slice(n, None))  #1028 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #1029 (line in Coconut source)

def splitAt(n: 'int', xs: '_coconut.typing.Iterable[Ta]') -> '(_coconut.typing.Tuple[_coconut.typing.Iterable[Ta], _coconut.typing.Iterable[Ta]])':  #1030 (line in Coconut source)
    reit = reiterable(xs)  #1031 (line in Coconut source)
    return (_coconut_iter_getitem(reit, _coconut.slice(None, n)), _coconut_iter_getitem(reit, _coconut.slice(n, None)))  #1032 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #1033 (line in Coconut source)

takeWhile = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Callable[[Ta], bool], _coconut.typing.Iterable[Ta]], _coconut.typing.Iterable[Ta]]  #1034 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #1034 (line in Coconut source)
    __annotations__ = {}  #1034 (line in Coconut source)
__annotations__["takeWhile"] = '_coconut.typing.Callable[[_coconut.typing.Callable[[Ta], bool], _coconut.typing.Iterable[Ta]], _coconut.typing.Iterable[Ta]]'  #1034 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1034 (line in Coconut source)
takeWhile = takewhile  #1035 (line in Coconut source)

dropWhile = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Callable[[Ta], bool], _coconut.typing.Iterable[Ta]], _coconut.typing.Iterable[Ta]]  #1037 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #1037 (line in Coconut source)
    __annotations__ = {}  #1037 (line in Coconut source)
__annotations__["dropWhile"] = '_coconut.typing.Callable[[_coconut.typing.Callable[[Ta], bool], _coconut.typing.Iterable[Ta]], _coconut.typing.Iterable[Ta]]'  #1037 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1037 (line in Coconut source)
dropWhile = dropwhile  #1038 (line in Coconut source)

if TYPE_CHECKING:  #1040 (line in Coconut source)
    @_coconut_mark_as_match  #1040 (line in Coconut source)
    def span(cond: '_coconut.typing.Callable[[Ta], bool]', xs: '_coconut.typing.Sequence[Ta]') -> '(_coconut.typing.Tuple[_coconut.typing.Sequence[Ta], _coconut.typing.Sequence[Ta]])':  #1040 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1040 (line in Coconut source)
else:  #1040 (line in Coconut source)
    @_coconut_mark_as_match  #1040 (line in Coconut source)
    def span(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  #1040 (line in Coconut source)

        _coconut_match_check_10 = False  #1040 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #1040 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #1040 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #1040 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1040 (line in Coconut source)
        if not _coconut_match_check_10:  #1040 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #1040 (line in Coconut source)
            _coconut_match_temp_43 = False  #1040 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 2:  #1040 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[1]) == 0):  #1040 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types)  #1040 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1040 (line in Coconut source)
                        _coconut_match_check_10 = True  #1040 (line in Coconut source)
            if _coconut_match_check_10 and (_coconut_match_temp_43):  #1040 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def span:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1040 (line in Coconut source)

            if _coconut_match_check_10:  #1040 (line in Coconut source)

                    return (([], []))  #1043 (line in Coconut source)

        if not _coconut_match_check_10:  #1044 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #1044 (line in Coconut source)
            _coconut_match_temp_45 = False  #1044 (line in Coconut source)
            _coconut_match_set_name_cond = _coconut_sentinel  #1044 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #1044 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #1044 (line in Coconut source)
            if TYPE_CHECKING:  #1044 (line in Coconut source)
                cond = _coconut_sentinel  #1044 (line in Coconut source)
                x = _coconut_sentinel  #1044 (line in Coconut source)
                xs = _coconut_sentinel  #1044 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 2) and ("cond" not in _coconut_match_kwargs):  #1044 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[1]) >= 1):  #1044 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("cond")  #1044 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types)  #1044 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[1][0]  #1044 (line in Coconut source)
                    _coconut_match_set_name_cond = _coconut_match_temp_44  #1044 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut.list(_coconut_match_args[1][1:])  #1044 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_46  #1044 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1044 (line in Coconut source)
                        _coconut_match_check_10 = True  #1044 (line in Coconut source)
            if _coconut_match_check_10:  #1044 (line in Coconut source)
                if _coconut_match_set_name_cond is not _coconut_sentinel:  #1044 (line in Coconut source)
                    cond = _coconut_match_set_name_cond  #1044 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #1044 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1044 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #1044 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #1044 (line in Coconut source)
            if _coconut_match_check_10 and not (cond(x)):  #1044 (line in Coconut source)
                _coconut_match_check_10 = False  #1044 (line in Coconut source)
            if _coconut_match_check_10 and (_coconut_match_temp_45):  #1044 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def span:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1044 (line in Coconut source)

            if _coconut_match_check_10:  #1044 (line in Coconut source)

                    ys, zs = span(cond, xs)  #1045 (line in Coconut source)
                    return (([x,] + ys, zs))  #1046 (line in Coconut source)

        if not _coconut_match_check_10:  #1047 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #1047 (line in Coconut source)
            _coconut_match_set_name_cond = _coconut_sentinel  #1047 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #1047 (line in Coconut source)
            if TYPE_CHECKING:  #1047 (line in Coconut source)
                cond = _coconut_sentinel  #1047 (line in Coconut source)
                xs = _coconut_sentinel  #1047 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and (_coconut.sum((_coconut.len(_coconut_match_args) > 0, "cond" in _coconut_match_kwargs)) == 1) and (_coconut.sum((_coconut.len(_coconut_match_args) > 1, "xs" in _coconut_match_kwargs)) == 1):  #1047 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("cond")  #1047 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("xs")  #1047 (line in Coconut source)
                _coconut_match_set_name_cond = _coconut_match_temp_47  #1047 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_48  #1047 (line in Coconut source)
                if not _coconut_match_kwargs:  #1047 (line in Coconut source)
                    _coconut_match_check_10 = True  #1047 (line in Coconut source)
            if _coconut_match_check_10:  #1047 (line in Coconut source)
                if _coconut_match_set_name_cond is not _coconut_sentinel:  #1047 (line in Coconut source)
                    cond = _coconut_match_set_name_cond  #1047 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #1047 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #1047 (line in Coconut source)

            if _coconut_match_check_10:  #1047 (line in Coconut source)

                    return (([], xs))  #1048 (line in Coconut source)


        if not _coconut_match_check_10:  #1050 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def span:', _coconut_match_args)  #1050 (line in Coconut source)


@_coconut_tco  #1050 (line in Coconut source)
def break_(cond: '_coconut.typing.Callable[[Ta], bool]', xs: '_coconut.typing.Sequence[Ta]') -> '_coconut.typing.Sequence[Ta]':  #1050 (line in Coconut source)
    """
    break_ = break
    """  #1053 (line in Coconut source)
    return _coconut_tail_call(span, _coconut_forward_compose(cond, (_coconut.operator.not_)), xs)  # type: ignore  #1054 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  ## Searching lists:  #1058 (line in Coconut source)

def notElem(e: 'Ta', xs: '_coconut.typing.Sequence[Ta]') -> 'bool':  #1059 (line in Coconut source)
    return (e not in xs)  #1060 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #1061 (line in Coconut source)

def lookup(key: 'Ta', assocs: '_coconut.typing.Iterable[(_coconut.typing.Tuple[Ta, Tb])]') -> 'Maybe':  #1062 (line in Coconut source)
    try:  #1063 (line in Coconut source)
        return (((Just)((_coconut_iter_getitem(((dropwhile)(lambda pair: pair[0] != key, assocs)), (0)))[1])))  #1064 (line in Coconut source)
    except IndexError:  #1071 (line in Coconut source)
        return (nothing)  #1072 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  ## Zipping and unzipping lists:  #1076 (line in Coconut source)

zip = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Iterable[Ta], _coconut.typing.Iterable[Tb]], _coconut.typing.Iterable[(_coconut.typing.Tuple[Ta, Tb])]]  # type: ignore  #1077 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  # type: ignore  #1077 (line in Coconut source)
    __annotations__ = {}  # type: ignore  #1077 (line in Coconut source)
__annotations__["zip"] = '_coconut.typing.Callable[[_coconut.typing.Iterable[Ta], _coconut.typing.Iterable[Tb]], _coconut.typing.Iterable[(_coconut.typing.Tuple[Ta, Tb])]]'  # type: ignore  #1077 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  # type: ignore  #1077 (line in Coconut source)
zip = _zip  # type: ignore  #1078 (line in Coconut source)

zip3 = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Iterable[Ta], _coconut.typing.Iterable[Tb], _coconut.typing.Iterable[Tc]], _coconut.typing.Iterable[(_coconut.typing.Tuple[Ta, Tb, Tc])]]  #1080 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #1080 (line in Coconut source)
    __annotations__ = {}  #1080 (line in Coconut source)
__annotations__["zip3"] = '_coconut.typing.Callable[[_coconut.typing.Iterable[Ta], _coconut.typing.Iterable[Tb], _coconut.typing.Iterable[Tc]], _coconut.typing.Iterable[(_coconut.typing.Tuple[Ta, Tb, Tc])]]'  #1080 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1080 (line in Coconut source)
zip3 = _zip  #1081 (line in Coconut source)

@_coconut_tco  #1083 (line in Coconut source)
def zipWith(func: '_coconut.typing.Callable[[Ta, Tb], Tc]', xs1: '_coconut.typing.Iterable[Ta]', xs2: '_coconut.typing.Iterable[Tb]') -> '_coconut.typing.Iterable[Tc]':  #1083 (line in Coconut source)
    return _coconut_tail_call(_map, func, xs1, xs2)  #1084 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #1085 (line in Coconut source)

@_coconut_tco  #1086 (line in Coconut source)
def zipWith3(func: '_coconut.typing.Callable[[Ta, Tb, Tc], Td]', xs1: '_coconut.typing.Iterable[Ta]', xs2: '_coconut.typing.Iterable[Tb]', xs3: '_coconut.typing.Iterable[Tc]') -> '_coconut.typing.Iterable[Td]':  #1086 (line in Coconut source)
    return _coconut_tail_call(_map, func, xs1, xs2, xs3)  #1087 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #1088 (line in Coconut source)

@_coconut_tco  #1089 (line in Coconut source)
def unzip(xs: '_coconut.typing.Iterable[(_coconut.typing.Tuple[Ta, Tb])]') -> '(_coconut.typing.Tuple[_coconut.typing.Sequence[Ta], _coconut.typing.Sequence[Tb]])':  #1089 (line in Coconut source)
    return _coconut_tail_call((tuple), (_map)(list, _zip(*xs)))  # type: ignore  #1090 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #1091 (line in Coconut source)

unzip3 = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Iterable[(_coconut.typing.Tuple[Ta, Tb, Tc])]], (_coconut.typing.Tuple[_coconut.typing.Sequence[Ta], _coconut.typing.Sequence[Tb], _coconut.typing.Sequence[Tc]])]  #1092 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #1092 (line in Coconut source)
    __annotations__ = {}  #1092 (line in Coconut source)
__annotations__["unzip3"] = '_coconut.typing.Callable[[_coconut.typing.Iterable[(_coconut.typing.Tuple[Ta, Tb, Tc])]], (_coconut.typing.Tuple[_coconut.typing.Sequence[Ta], _coconut.typing.Sequence[Tb], _coconut.typing.Sequence[Tc]])]'  #1092 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1092 (line in Coconut source)
unzip3 = unzip  # type: ignore  #1093 (line in Coconut source)



## Functions on strings:
lines = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[str], _coconut.typing.Sequence[str]]  #1098 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #1098 (line in Coconut source)
    __annotations__ = {}  #1098 (line in Coconut source)
__annotations__["lines"] = '_coconut.typing.Callable[[str], _coconut.typing.Sequence[str]]'  #1098 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1098 (line in Coconut source)
lines = _coconut.operator.methodcaller("splitlines")  #1099 (line in Coconut source)

words = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[str], _coconut.typing.Sequence[str]]  #1101 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #1101 (line in Coconut source)
    __annotations__ = {}  #1101 (line in Coconut source)
__annotations__["words"] = '_coconut.typing.Callable[[str], _coconut.typing.Sequence[str]]'  #1101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1101 (line in Coconut source)
words = _coconut.operator.methodcaller("split")  #1102 (line in Coconut source)

@_coconut_tco  #1104 (line in Coconut source)
def unlines(strs: '_coconut.typing.Iterable[str]') -> 'str':  #1104 (line in Coconut source)
    return _coconut_tail_call("".join, (s + "\n" for s in strs))  #1105 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlines)  #1106 (line in Coconut source)

unwords = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[_coconut.typing.Iterable[str]], str]  #1107 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #1107 (line in Coconut source)
    __annotations__ = {}  #1107 (line in Coconut source)
__annotations__["unwords"] = '_coconut.typing.Callable[[_coconut.typing.Iterable[str]], str]'  #1107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1107 (line in Coconut source)
unwords = " ".join  #1108 (line in Coconut source)




# Converting to and from String:

## Converting to String:
ShowS = T.Callable[[str,], str]  #1116 (line in Coconut source)

Show = T.Any  #1118 (line in Coconut source)

showsPrec = NotImplemented  #1120 (line in Coconut source)

show = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[Ta], str]  #1122 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #1122 (line in Coconut source)
    __annotations__ = {}  #1122 (line in Coconut source)
__annotations__["show"] = '_coconut.typing.Callable[[Ta], str]'  #1122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1122 (line in Coconut source)
show = repr  #1123 (line in Coconut source)

def shows(x: 'Show') -> 'ShowS':  #1125 (line in Coconut source)
    return (lambda s: repr(x) + s)  #1126 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shows)  #1127 (line in Coconut source)

def showList(xs: '_coconut.typing.Iterable[Show]') -> 'ShowS':  #1128 (line in Coconut source)
    return (lambda s: repr(list(xs)) + s)  #1129 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showList)  #1130 (line in Coconut source)

def showString(x: 'str') -> 'ShowS':  #1131 (line in Coconut source)
    return (lambda s: x + s)  #1132 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showString)  #1133 (line in Coconut source)

showChar = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[Char], ShowS]  #1134 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #1134 (line in Coconut source)
    __annotations__ = {}  #1134 (line in Coconut source)
__annotations__["showChar"] = '_coconut.typing.Callable[[Char], ShowS]'  #1134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1134 (line in Coconut source)
showChar = showString  #1135 (line in Coconut source)

def showParen(parens: 'bool', showFunc: 'ShowS') -> 'ShowS':  #1137 (line in Coconut source)
    return (lambda s: ("(" + showFunc("") + ")" + s if parens else showFunc("") + s))  #1138 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(showParen)  ## Converting from String:  #1145 (line in Coconut source)

ReadS = NotImplemented  #1146 (line in Coconut source)

Read = T.Union[str, int, float, bool, None, tuple, list, dict,]  #1148 (line in Coconut source)

readsPrec = NotImplemented  #1159 (line in Coconut source)

readList = NotImplemented  #1161 (line in Coconut source)

reads = NotImplemented  #1163 (line in Coconut source)

readParen = NotImplemented  #1165 (line in Coconut source)

@_coconut_tco  #1167 (line in Coconut source)
def read(s: 'str') -> 'Read':  #1167 (line in Coconut source)
    return _coconut_tail_call(_ast.literal_eval, s)  #1168 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #1169 (line in Coconut source)

lex = NotImplemented  #1170 (line in Coconut source)




# Basic input and output:

#### IO:
class IO(_coconut.collections.namedtuple("IO", ('io_func',))):  #1178 (line in Coconut source)
    __slots__ = ()  #1178 (line in Coconut source)
    _coconut_is_data = True  #1178 (line in Coconut source)
    __match_args__ = ('io_func',)  #1178 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1178 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1178 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1178 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1178 (line in Coconut source)
    def __eq__(self, other):  #1178 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #1178 (line in Coconut source)
    def __hash__(self):  #1178 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1178 (line in Coconut source)
    @staticmethod  #1179 (line in Coconut source)
    @_coconut_tco  #1180 (line in Coconut source)
    def __pure__(x: 'Ta') -> 'IO':  #1180 (line in Coconut source)
        return _coconut_tail_call(IO, lambda: x)  #1181 (line in Coconut source)


    @staticmethod  #1183 (line in Coconut source)
    @_coconut_tco  #1184 (line in Coconut source)
    def __fail__(msg: 'str') -> 'IO':  #1184 (line in Coconut source)
        def _coconut_lambda_0():  #1185 (line in Coconut source)
            raise IOError(msg)  #1185 (line in Coconut source)

        return _coconut_tail_call(IO, _coconut_lambda_0)  #1185 (line in Coconut source)


    @_coconut_tco  #1187 (line in Coconut source)
    def __fmap__(self, func: '_coconut.typing.Callable[[Ta], Tb]') -> 'IO':  #1187 (line in Coconut source)
        return _coconut_tail_call(IO, _coconut_forward_compose(self.io_func, func))  #1188 (line in Coconut source)


    @_coconut_tco  #1190 (line in Coconut source)
    def __join__(self) -> 'IO':  #1190 (line in Coconut source)
        return _coconut_tail_call(fmap, unIO, self)  # type: ignore  #1191 (line in Coconut source)


    @staticmethod  #1193 (line in Coconut source)
    @_coconut_tco  #1194 (line in Coconut source)
    def __mempty__() -> 'IO':  #1194 (line in Coconut source)
        return _coconut_tail_call(IO, lambda: mempty)  #1195 (line in Coconut source)


    @_coconut_tco  #1197 (line in Coconut source)
    def __mappend__(self, other: 'IO') -> 'IO':  #1197 (line in Coconut source)
        return _coconut_tail_call(IO, lambda: mappend(self.io_func(), other.io_func()))  #1198 (line in Coconut source)


_coconut_call_set_names(IO)  #1200 (line in Coconut source)
_nullIO = IO(lambda: None)  # type: IO  #1200 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #1200 (line in Coconut source)
    __annotations__ = {}  #1200 (line in Coconut source)
__annotations__["_nullIO"] = 'IO'  #1200 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1200 (line in Coconut source)

@_coconut_tco  #1202 (line in Coconut source)
def asIO(io: 'IO') -> 'IO':  #1202 (line in Coconut source)
    """
    asIO :: IO a -> IO a
    asIO = id
    -- asIO(x) is equivalent to x `asTypeOf` IO(...)
    """  #1207 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), io, _nullIO)  # type: ignore  #1208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(asIO)  #1209 (line in Coconut source)

@_coconut_tco  #1210 (line in Coconut source)
def unIO(io: 'IO') -> 'T.Any':  #1210 (line in Coconut source)
    """
    The unIO function is an impure function which performs the
    I/O contained in the given IO object and returns the result.
    In particular, the recommendation is to write
        @unIO
        @do$([io1, io2, ...])
        def main(r1, r2, ...) =
            ...
    which is equivalent to the Haskell code
        main = do
            r1 <- io1
            r2 <- io2
            ...
    """  #1224 (line in Coconut source)
    return _coconut_tail_call(asIO(io).io_func)  #1225 (line in Coconut source)




## Simple I/O operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unIO)  ### Output functions:  #1232 (line in Coconut source)

@_coconut_tco  #1233 (line in Coconut source)
def putStr(s: 'str') -> 'IO':  #1233 (line in Coconut source)
    return _coconut_tail_call(IO, _coconut_partial(_print, s, end=""))  #1234 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStr)  #1235 (line in Coconut source)

putChar = _coconut.typing.cast(_coconut.typing.Any, ...)  # type: _coconut.typing.Callable[[Char], IO]  #1236 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #1236 (line in Coconut source)
    __annotations__ = {}  #1236 (line in Coconut source)
__annotations__["putChar"] = '_coconut.typing.Callable[[Char], IO]'  #1236 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1236 (line in Coconut source)
putChar = putStr  #1237 (line in Coconut source)

@_coconut_tco  #1239 (line in Coconut source)
def putStrLn(s: 'str') -> 'IO':  #1239 (line in Coconut source)
    return _coconut_tail_call(IO, _coconut_partial(_print, s))  #1240 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStrLn)  #1241 (line in Coconut source)

@_coconut_tco  # type: ignore  #1242 (line in Coconut source)
def print(x: 'Ta') -> 'IO':  # type: ignore  #1242 (line in Coconut source)
    return _coconut_tail_call(IO, _coconut_partial(_print, show(x)))  #1243 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(print)  ### Input functions:  #1246 (line in Coconut source)

getChar = IO(_coconut_partial(sys.stdin.read, 1))  # type: IO  #1247 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #1247 (line in Coconut source)
    __annotations__ = {}  #1247 (line in Coconut source)
__annotations__["getChar"] = 'IO'  #1247 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1247 (line in Coconut source)

getLine = IO(input)  # type: IO  #1249 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #1249 (line in Coconut source)
    __annotations__ = {}  #1249 (line in Coconut source)
__annotations__["getLine"] = 'IO'  #1249 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1249 (line in Coconut source)

getContents = IO(sys.stdin.read)  # type: IO  #1251 (line in Coconut source)
if "__annotations__" not in _coconut.locals():  #1251 (line in Coconut source)
    __annotations__ = {}  #1251 (line in Coconut source)
__annotations__["getContents"] = 'IO'  #1251 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1251 (line in Coconut source)

@_coconut_tco  #1253 (line in Coconut source)
def interact(func: '_coconut.typing.Callable[[str], str]') -> 'IO':  #1253 (line in Coconut source)
    def do_interact():  #1254 (line in Coconut source)
        while True:  #1255 (line in Coconut source)
            (_print)((func)(input()))  #1256 (line in Coconut source)

    return _coconut_tail_call(IO, do_interact)  #1257 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(interact)  ### Files:  #1260 (line in Coconut source)

FilePath = str  #1261 (line in Coconut source)

@_coconut_tco  #1263 (line in Coconut source)
def readFile(fpath: 'FilePath') -> 'IO':  #1263 (line in Coconut source)
    def do_readFile() -> 'str':  #1264 (line in Coconut source)
        with open(fpath, "r+") as f:  #1265 (line in Coconut source)
            return (f.read())  #1266 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(do_readFile, None, {"str": lambda: str})  #1266 (line in Coconut source)

    return _coconut_tail_call(IO, do_readFile)  #1267 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #1268 (line in Coconut source)

@_coconut_tco  #1269 (line in Coconut source)
def writeFile(fpath: 'FilePath', text: 'str') -> 'IO':  #1269 (line in Coconut source)
    def do_writeFile() -> 'None':  #1270 (line in Coconut source)
        with open(fpath, "w+") as f:  #1271 (line in Coconut source)
            f.write(text)  #1272 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(do_writeFile)  #1272 (line in Coconut source)

    return _coconut_tail_call(IO, do_writeFile)  #1273 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #1274 (line in Coconut source)

@_coconut_tco  #1275 (line in Coconut source)
def appendFile(fpath: 'FilePath', text: 'str') -> 'IO':  #1275 (line in Coconut source)
    def do_appendFile() -> 'None':  #1276 (line in Coconut source)
        with open(fpath, "a+") as f:  #1277 (line in Coconut source)
            f.write(text)  #1278 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(do_appendFile)  #1278 (line in Coconut source)

    return _coconut_tail_call(IO, do_appendFile)  #1279 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendFile)  #1280 (line in Coconut source)

@_coconut_tco  #1281 (line in Coconut source)
def readIO(s: 'str') -> 'IO':  #1281 (line in Coconut source)
    return _coconut_tail_call(IO, _coconut_partial(read, s))  #1282 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(readIO)  #1283 (line in Coconut source)

@_coconut_tco  #1284 (line in Coconut source)
def readLn() -> 'IO':  #1284 (line in Coconut source)
    return _coconut_tail_call((bind), getLine(), readIO)  # type: ignore  #1285 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(readLn)  ## Exception handling:  #1289 (line in Coconut source)

@_coconut_tco  #1290 (line in Coconut source)
def ioError(err: 'IOError') -> 'IO':  #1290 (line in Coconut source)
    def _coconut_lambda_1():  #1291 (line in Coconut source)
        raise err  #1291 (line in Coconut source)

    return _coconut_tail_call(IO, _coconut_lambda_1)  #1291 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioError)  #1292 (line in Coconut source)

@_coconut_tco  #1293 (line in Coconut source)
def userError(msg: 'str') -> 'IOError':  #1293 (line in Coconut source)
    return _coconut_tail_call(IOError, msg)  #1294 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(userError)  #1295 (line in Coconut source)
