#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9959e766

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/FRP/Yampa/InternalCore.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
FRP.Yampa.InternalCore: signal functions, and how they're run.

A signal function starts with its first input, which gives its first output
and a step: a function from the time since the last input, and the next one,
to the next output and the next step. Nothing is ever changed in place, so a
signal function (or a step) can be run again, or in several places at once.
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
from functools import lru_cache as _lru_cache  #11 (line in Coconut source)

from prelude.base.classes import Monadic  #13 (line in Coconut source)
from prelude.base.types import _Knot  #14 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)

#: type Time = Double
#: -- in seconds
if TYPE_CHECKING:  #18 (line in Coconut source)
    Time = _coconut.TypeAliasType("Time", 'float')  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    Time = _coconut_type_alias('Time', 'float', _coconut.globals())  #18 (line in Coconut source)

#: type DTime = Double
#: -- the time since the last sample, which is more than 0
if TYPE_CHECKING:  #21 (line in Coconut source)
    DTime = _coconut.TypeAliasType("DTime", 'float')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    DTime = _coconut_type_alias('DTime', 'float', _coconut.globals())  #21 (line in Coconut source)


# (the step is a function (DTime, A) -> (B; Step), but a type can't be in itself in a way that every checker reads)
if TYPE_CHECKING:  #24 (line in Coconut source)
    Step = _coconut.TypeAliasType("Step", '_coconut.typing.Callable[[float, T.Any], T.Any]')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    Step = _coconut_type_alias('Step', '_coconut.typing.Callable[[float, T.Any], T.Any]', _coconut.globals())  #24 (line in Coconut source)



_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #27 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_data_fields__Applied(_coconut.typing.Tuple['SF[T.Any, _coconut_typevar_B_0]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_0]):  #27 (line in Coconut source)
        __match_args__ = ('sf', 'x')  #27 (line in Coconut source)
        def __new__(cls, sf: 'SF[T.Any, _coconut_typevar_B_0]', x: 'T.Any'):  #27 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def sf(self) -> 'SF[T.Any, _coconut_typevar_B_0]':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def x(self) -> 'T.Any':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    class _coconut_data_fields__Applied(_coconut.NamedTuple("_Applied", [("sf", 'SF[T.Any, _coconut_typevar_B_0]'), ("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_B_0]):  #27 (line in Coconut source)
        __slots__ = ()  #27 (line in Coconut source)
class _Applied(_coconut_data_fields__Applied[_coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_B_0]):  #27 (line in Coconut source)
    """A signal function and its input, to be awaited in a proc."""  #28 (line in Coconut source)

    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('sf', 'x')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        sf: SF[T.Any, _coconut_typevar_B_0]  #27 (line in Coconut source)
        x: T.Any  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sf, x,) = _coconut.data_field_getters(2)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

    def __await__(self) -> T.Generator[T.Any, T.Any, _coconut_typevar_B_0]:  #30 (line in Coconut source)
        return (yield self)  #31 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sf', 'x'))  #31 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #68 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #80 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields_SF(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_1]):  #34 (line in Coconut source)
        __match_args__ = ('sfTF', 'sfFun')  #34 (line in Coconut source)
        def __new__(cls, sfTF: '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]', sfFun: 'T.Any') -> 'SF[_coconut_typevar_A_0, _coconut.typing.Any]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def sfTF(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def sfFun(self) -> 'T.Any':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields_SF(_coconut.NamedTuple("SF", [("sfTF", '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]'), ("sfFun", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_1]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class SF(_coconut_data_fields_SF[_coconut_typevar_A_0, _coconut_typevar_B_1], Monadic[_coconut_typevar_B_1], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_1]):  #34 (line in Coconut source)
    """
    data SF a b
    -- a signal function: from an input that changes over time to an output
    --  that does. It's an Arrow (andThen, first, &&&, ...), an ArrowChoice,
    --  an ArrowLoop, and an Applicative. A function can be used wherever a
    --  signal function is wanted (it's arr of it). Its fields are what it
    --  starts with, and the function that it's arr of, if any.
    """  #42 (line in Coconut source)

    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('sfTF', 'sfFun')  #34 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        sfTF: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]  #34 (line in Coconut source)
        sfFun: T.Any  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sfTF, sfFun,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #34 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #34 (line in Coconut source)
        __iter_getitem__ = None  #34 (line in Coconut source)
    def __new__(cls, sfTF: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any], sfFun: T.Any=None) -> 'SF[_coconut_typevar_A_0, _coconut.typing.Any]':  #34 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (sfTF, sfFun))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #34 (line in Coconut source)
        _field_defaults = {"sfFun": __new__.__defaults__[0]}  #34 (line in Coconut source)

    @staticmethod  #44 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> SF[T.Any, T.Any]:  #45 (line in Coconut source)
        def step(_: float, x: T.Any) -> T.Any:  #46 (line in Coconut source)
            return (func(x), step)  #46 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"float": lambda: float, "T": lambda: T})  #46 (line in Coconut source)


        return SF(lambda x: (func(x), step), func)  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __andThen__(  #49 (line in Coconut source)
        self, other: AnySF[_coconut_typevar_B_1, _coconut_typevar_C_0]) -> SF[_coconut_typevar_A_0, _coconut_typevar_C_0]:  #50 (line in Coconut source)
        return _coconut_tail_call_of(_composed)(  #49 (line in Coconut source)
            self, asSF(other))  #50 (line in Coconut source)


    def __first__(self) -> SF[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any]), (_coconut.typing.Tuple[_coconut_typevar_B_1, T.Any])]:  #53 (line in Coconut source)
        if TYPE_CHECKING:  #53 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_with_other(self.sfTF(x), z)) for [x, z] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #54 (line in Coconut source)
        else:  #53 (line in Coconut source)
            @_coconut_tco  #53 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #53 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
                if TYPE_CHECKING:  #53 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #53 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut.unmatched  #53 (line in Coconut source)
                    x = _coconut.unmatched  #54 (line in Coconut source)
                    z = _coconut.unmatched  #54 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #53 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #53 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #53 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #53 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #53 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #53 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_0[1]  #53 (line in Coconut source)
                if _coconut_match_kwargs:  #53 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)
                x = _coconut_match_set_name_x  #53 (line in Coconut source)
                z = _coconut_match_set_name_z  #53 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #53 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, z))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #53 (line in Coconut source)
                return _coconut_tail_call_of(_with_other)(self.sfTF(x), z)  #54 (line in Coconut source)

        return SF(  #53 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(_with_other(self.sfTF(x), z)) for [x, z] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #54 (line in Coconut source)


    def __left__(self) -> SF[Either[_coconut_typevar_A_0, T.Any], Either[_coconut_typevar_B_1, T.Any]]:  #57 (line in Coconut source)
        return SF(_coconut_lambda_partial(_chosen, lambda _, x: self.sfTF(x), 0))  #58 (line in Coconut source)


    def __loop__(self) -> SF[T.Any, T.Any]:  #60 (line in Coconut source)
        """
        -- as for every ArrowLoop here, what's fed back is a thunk (loopPre and
        --  loopIntegral feed back plain values)
        """  #64 (line in Coconut source)
        return SF(_coconut_lambda_partial(_looped, lambda _, pair: self.sfTF(pair), 0))  #65 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def __pure__(x: _coconut_typevar_C_1) -> SF[T.Any, _coconut_typevar_C_1]:  #68 (line in Coconut source)
        return _coconut_tail_call_of(SF.__arr__)(const(x))  #68 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_C_2]) -> SF[_coconut_typevar_A_0, _coconut_typevar_C_2]:  #70 (line in Coconut source)
        return _coconut_tail_call_of(self.__andThen__)(SF.__arr__(func))  #70 (line in Coconut source)


    def __ap__(self, other: SF[_coconut_typevar_A_0, T.Any]) -> SF[_coconut_typevar_A_0, T.Any]:  #72 (line in Coconut source)
        return SF(_coconut_lambda_partial(_applied, lambda _, x: self.sfTF(x), lambda _, x: asSF(other).sfTF(x), 0))  #73 (line in Coconut source)


    def __call__(self, x: _coconut_typevar_A_0) -> _Applied[_coconut_typevar_B_1]:  #75 (line in Coconut source)
        """What it gives for x, to be awaited in a proc."""  #76 (line in Coconut source)
        return _Applied(self, x)  #77 (line in Coconut source)


    @staticmethod  #79 (line in Coconut source)
    def proc(func: _coconut.typing.Callable[[_coconut_typevar_X_0], T.Coroutine[T.Any, T.Any, _coconut_typevar_Y_0]]) -> SF[_coconut_typevar_X_0, _coconut_typevar_Y_0]:  #80 (line in Coconut source)
        """
        -- arrow notation: a signal function from an async function, which
        --  describes one moment. In it, y = await sf(x) is y <- sf -< x:
        --      @SF.proc
        --      async def falling(thrust: float) -> float:
        --          speed = await integral(thrust - 9.81)
        --          return await integral(speed)
        --  Each await is a signal function of its own, which goes on from
        --  one moment to the next. As in Haskell, which one it is can't
        --  depend on the input: only the first one is used (switch is for
        --  changing it). While one isn't reached, because of an if, no time
        --  passes for it.
        """  #93 (line in Coconut source)
        return SF(_coconut_partial(_sampled, func, {}, 0))  #94 (line in Coconut source)


    def __repr__(self) -> str:  #96 (line in Coconut source)
        return "<SF>"  #96 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sfTF', 'sfFun'))  #96 (line in Coconut source)

if TYPE_CHECKING:  #99 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #99 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #99 (line in Coconut source)
    @_coconut.typing.overload  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def asSF(sf: SF[_coconut_typevar_A_1, _coconut_typevar_B_2]) -> SF[_coconut_typevar_A_1, _coconut_typevar_B_2]:  #99 (line in Coconut source)
        """
    -- a signal function, or a function as one
    """  #99 (line in Coconut source)

        if _coconut.isinstance(sf, SF):  #105 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SF[_coconut_typevar_A_1, _coconut_typevar_B_2], None)), SF) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(SF, None)), _coconut.typing.cast(SF[_coconut_typevar_A_1, _coconut_typevar_B_2], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #105 (line in Coconut source)
            _coconut_case_sf_0 = sf  #105 (line in Coconut source)
            return _coconut_case_sf_0  #105 (line in Coconut source)
        raise _coconut.NotImplementedError  #106 (line in Coconut source)
    @_coconut.typing.overload  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def asSF(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_2]) -> SF[_coconut_typevar_A_1, _coconut_typevar_B_2]:  #99 (line in Coconut source)
        """
    -- a signal function, or a function as one
    """  #99 (line in Coconut source)

        if _coconut.isinstance(func, SF):  #105 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_2], None)), SF) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(SF, None)), _coconut.typing.cast(_coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_2], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #105 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SF[_coconut_typevar_A_1, _coconut_typevar_B_2], None)), SF) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SF[_coconut_typevar_A_1, _coconut_typevar_B_2], None)), _coconut.typing.cast(SF, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #105 (line in Coconut source)
            _coconut_case_sf_0 = func  #105 (line in Coconut source)
            return _coconut_case_sf_0  #105 (line in Coconut source)
        _coconut_case_func_0 = func  #106 (line in Coconut source)
        return SF.__arr__(_coconut_case_func_0)  #106 (line in Coconut source)


    # what the functions of signal functions take, since any function can be one
    @_coconut_tco  #99 (line in Coconut source)
    def asSF(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
        """
    -- a signal function, or a function as one
    """  #99 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    @_coconut_match_params(('0 sf', '0 func'))  #99 (line in Coconut source)
    def asSF(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
        """
    -- a signal function, or a function as one
    """  #99 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #99 (line in Coconut source)
        if not _coconut_match_check_0:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("sf" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("sf")  #105 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, SF):  #105 (line in Coconut source)
                    _coconut_match_set_name_sf = _coconut_match_temp_1  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                sf = _coconut_match_set_name_sf  #105 (line in Coconut source)

                return sf  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #106 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                func = _coconut_match_set_name_func  #106 (line in Coconut source)

                return _coconut_tail_call_of(SF.__arr__)(func)  #106 (line in Coconut source)




        if _coconut_match_check_0 is False:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asSF[A, B]', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #110 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #110 (line in Coconut source)
if TYPE_CHECKING:  #110 (line in Coconut source)
    AnySF = _coconut.TypeAliasType("AnySF", '_coconut.typing.Union[SF[_coconut_typevar_A_2, _coconut_typevar_B_3], (_coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_3])]', type_params=(_coconut_typevar_A_2, _coconut_typevar_B_3,))  # type: _coconut.typing.TypeAlias  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    AnySF = _coconut_type_alias('AnySF', '_coconut.typing.Union[SF[_coconut_typevar_A_2, _coconut_typevar_B_3], (_coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_3])]', _coconut.globals(), None, None, (_coconut_typevar_A_2, _coconut_typevar_B_3,))  #110 (line in Coconut source)



def frozen(step: Step, dt: float) -> SF[T.Any, T.Any]:  #113 (line in Coconut source)
    """
    freeze :: SF' a b -> DTime -> SF a b
    -- a step as a signal function of its own, whose first input comes dt
    --  after the last one that the step knows of
    """  #118 (line in Coconut source)
    return SF(lambda x: step(dt, x))  #119 (line in Coconut source)


# how steps are put together: each of these is a step, once it's given everything but its time and input


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frozen)  #113 (line in Coconut source)


if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _composed(before: SF[T.Any, T.Any], after: SF[T.Any, T.Any]) -> SF[T.Any, T.Any]:  #125 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #125 (line in Coconut source)
            if _coconut.isinstance(before, SF):  #125 (line in Coconut source)
                if _coconut.isinstance(after, SF):  #125 (line in Coconut source)
                    pass  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut.match_must_be_total(after)  #125 (line in Coconut source)
            else:  #125 (line in Coconut source)
                _coconut.match_must_be_total(before)  #125 (line in Coconut source)
        _coconut_case_item_0 = before  #127 (line in Coconut source)
        _coconut_case_item_1 = after  #127 (line in Coconut source)
        if _coconut.bool():  #130 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, SF)  #130 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, SF)  #130 (line in Coconut source)
            f = _coconut_case_item_0.sfFun  #130 (line in Coconut source)
            g = _coconut_case_item_1.sfFun  #130 (line in Coconut source)
            if f is not None and g is not None:  #130 (line in Coconut source)
                return SF.__arr__(lambda x: g(f(x)))  #131 (line in Coconut source)
        _coconut_case_item_2 = before  #132 (line in Coconut source)
        _coconut_case_item_3 = after  #132 (line in Coconut source)
        if _coconut.bool():  #132 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, SF)  #132 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, SF)  #132 (line in Coconut source)
            _coconut_case_before_0 = _coconut_case_item_2.sfTF  #132 (line in Coconut source)
            _coconut_case_after_0 = _coconut_case_item_3.sfTF  #132 (line in Coconut source)
            return SF(_coconut_lambda_partial(  #132 (line in Coconut source)
                _in_turn, lambda _, x: _coconut_case_before_0(x), lambda _, y: _coconut_case_after_0(y), 0))  #133 (line in Coconut source)


        raise _coconut.NotImplementedError  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('2 before, after', {"before": 'SF[T.Any, T.Any]', "after": 'SF[T.Any, T.Any]', "return": 'SF[T.Any, T.Any]'})  #125 (line in Coconut source)
    def _composed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        if not _coconut_match_check_1:  #127 (line in Coconut source)
            if _coconut_match_args_len == 2:  #127 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #127 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #127 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_3, SF)) and (_coconut.isinstance(_coconut_match_temp_4, SF)):  #127 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, SF, 'SF', 2)  #127 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_4, SF, 'SF', 2)  #127 (line in Coconut source)
                    if (_coconut_match_temp_5 is  #127 (line in Coconut source)
                        not None) and (_coconut_match_temp_6 is not None):  #130 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_5[1]  #127 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_6[1]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_1 = True  #127 (line in Coconut source)
            if _coconut_match_check_1:  #127 (line in Coconut source)
                f = _coconut_match_set_name_f  #127 (line in Coconut source)
                g = _coconut_match_set_name_g  #127 (line in Coconut source)
                if f is not None and g is not None:  #130 (line in Coconut source)

                    return _coconut_tail_call_of(SF.__arr__)(lambda x: g(f(x)))  #131 (line in Coconut source)
                else:  #130 (line in Coconut source)
                    _coconut_match_check_1 = False  #127 (line in Coconut source)

        if not _coconut_match_check_1:  #132 (line in Coconut source)
            if _coconut_match_args_len == 2:  #132 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #132 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #132 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_7, SF)) and (_coconut.isinstance(_coconut_match_temp_8, SF)):  #132 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_7, SF, 'SF', 2)  #132 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_8, SF, 'SF', 2)  #132 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #132 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_9[0]  #132 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_match_temp_10[0]  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_1 = True  #132 (line in Coconut source)
            if _coconut_match_check_1:  #132 (line in Coconut source)
                before = _coconut_match_set_name_before  #132 (line in Coconut source)
                after = _coconut_match_set_name_after  #132 (line in Coconut source)

                return SF(_coconut_lambda_partial(  #132 (line in Coconut source)
                    _in_turn, lambda _, x: before(x), lambda _, y: after(y), 0))  #133 (line in Coconut source)



        if _coconut_match_check_1 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _composed', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)




def _in_turn(before: Step, after: Step, dt: float, x: T.Any) -> T.Any:  #137 (line in Coconut source)
    y, before_next = before(dt, x)  #138 (line in Coconut source)
    z, after_next = after(dt, y)  #139 (line in Coconut source)
    # (steps that stay as they are, like arr's, don't need a new one)
    return (z, _coconut_partial(_in_turn, before_next, after_next))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_turn)  #137 (line in Coconut source)


@_coconut_match_params('1 _coconut_match_arg_0, z')  #144 (line in Coconut source)
def _with_other(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #144 (line in Coconut source)
    if TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_match_set_name_y = _coconut.unmatched  #144 (line in Coconut source)
        _coconut_match_set_name_step = _coconut.unmatched  #144 (line in Coconut source)
        _coconut_match_set_name_z = _coconut.unmatched  #144 (line in Coconut source)
        y = _coconut.unmatched  #145 (line in Coconut source)
        step = _coconut.unmatched  #145 (line in Coconut source)
        z = _coconut.unmatched  #145 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #144 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #144 (line in Coconut source)
    if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("z" in _coconut_match_kwargs))):  #144 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _with_other((y, step), z)', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
    _coconut_match_temp_11 = _coconut_match_args[0]  #144 (line in Coconut source)
    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("z")  #144 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2)):  #144 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _with_other((y, step), z)', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
    _coconut_match_set_name_y = _coconut_match_temp_11[0]  #144 (line in Coconut source)
    _coconut_match_set_name_step = _coconut_match_temp_11[1]  #144 (line in Coconut source)
    _coconut_match_set_name_z = _coconut_match_temp_12  #144 (line in Coconut source)
    if _coconut_match_kwargs:  #144 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _with_other((y, step), z)', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
    y = _coconut_match_set_name_y  #144 (line in Coconut source)
    step = _coconut_match_set_name_step  #144 (line in Coconut source)
    z = _coconut_match_set_name_z  #144 (line in Coconut source)
    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #144 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _with_other((y, step), z)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)

    @_coconut_tco  #144 (line in Coconut source)
    @_coconut_match_params('2 dt, _coconut_match_arg_1')  #144 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #144 (line in Coconut source)
        if TYPE_CHECKING:  #144 (line in Coconut source)
            _coconut_match_set_name_dt = _coconut.unmatched  #144 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #144 (line in Coconut source)
            _coconut_match_set_name_z = _coconut.unmatched  #144 (line in Coconut source)
            dt = _coconut.unmatched  #145 (line in Coconut source)
            x = _coconut.unmatched  #145 (line in Coconut source)
            z = _coconut.unmatched  #145 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #144 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #144 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("dt" not in _coconut_match_kwargs)):  #144 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (dt, (x, z))', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
        _coconut_match_set_name_dt = _coconut_match_args[0]  #144 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_args[1]  #144 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2)):  #144 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (dt, (x, z))', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #144 (line in Coconut source)
        _coconut_match_set_name_z = _coconut_match_temp_13[1]  #144 (line in Coconut source)
        if _coconut_match_kwargs:  #144 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (dt, (x, z))', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
        dt = _coconut_match_set_name_dt  #144 (line in Coconut source)
        x = _coconut_match_set_name_x  #144 (line in Coconut source)
        z = _coconut_match_set_name_z  #144 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #144 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (dt, (x, z))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)
        return _coconut_tail_call_of(_with_other)(step(dt, x), z)  #145 (line in Coconut source)

    return ((y, z), (_coconut_lambda_1))  #145 (line in Coconut source)


if TYPE_CHECKING:  #144 (line in Coconut source)
    @_coconut_match_signature(_with_other)  # type: ignore  #144 (line in Coconut source)
    def _with_other(_coconut_match_arg_0: _coconut.typing.Any, /, z: _coconut.typing.Any): ...  #144 (line in Coconut source)


if TYPE_CHECKING:  #149 (line in Coconut source)
    def _chosen(step: Step, dt: float, e: Either[T.Any, T.Any]) -> T.Any:  #149 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
        if _coconut.isinstance(e, Left):  #151 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Left)(e))[0]  #151 (line in Coconut source)
            _coconut_where_y_0, _coconut_where_after_0 = step(dt, x)  #153 (line in Coconut source)
            return (Left(_coconut_where_y_0), _coconut_partial(_chosen, _coconut_where_after_0))  #152 (line in Coconut source)

        return (e, _coconut_partial(_chosen, step))  #154 (line in Coconut source)


else:  #149 (line in Coconut source)
    @_coconut_match_params('0 step, dt, e', {"step": 'Step', "dt": 'float', "e": 'Either[T.Any, T.Any]', "return": 'T.Any'})  #149 (line in Coconut source)
    def _chosen(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #149 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #149 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
        if not _coconut_match_check_2:  #151 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("step" not in _coconut_match_kwargs) and ("dt" not in _coconut_match_kwargs):  #151 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #151 (line in Coconut source)
                _coconut_match_set_name_dt = _coconut_match_args[1]  #151 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #151 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #151 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Left, 'Left', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #151 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #151 (line in Coconut source)
                        if not _coconut_match_kwargs:  #151 (line in Coconut source)
                            _coconut_match_check_2 = True  #151 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #151 (line in Coconut source)
                        _coconut_match_check_2 = None  #151 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, Left, 'Left', 1, ())  #151 (line in Coconut source)
            if _coconut_match_check_2:  #151 (line in Coconut source)
                step = _coconut_match_set_name_step  #151 (line in Coconut source)
                dt = _coconut_match_set_name_dt  #151 (line in Coconut source)
                x = _coconut_match_set_name_x  #151 (line in Coconut source)

                _coconut_where_y_0, _coconut_where_after_0 = step(dt, x)  #153 (line in Coconut source)
                return (Left(_coconut_where_y_0), _coconut_partial(_chosen, _coconut_where_after_0))  #152 (line in Coconut source)


        if not _coconut_match_check_2:  #154 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("step" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("e" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #154 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("e")  #154 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_16  #154 (line in Coconut source)
                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                    _coconut_match_check_2 = True  #154 (line in Coconut source)
            if _coconut_match_check_2:  #154 (line in Coconut source)
                step = _coconut_match_set_name_step  #154 (line in Coconut source)
                e = _coconut_match_set_name_e  #154 (line in Coconut source)

                return (e, _coconut_partial(_chosen, step))  #154 (line in Coconut source)



        if not _coconut_match_check_2:  #149 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _chosen', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #149 (line in Coconut source)




def _looped(step: Step, dt: float, x: T.Any) -> T.Any:  #157 (line in Coconut source)
    knot = _Knot()  #158 (line in Coconut source)
    (y, fed_back), after = step(dt, (x, knot))  #159 (line in Coconut source)
    knot.tie(fed_back)  #160 (line in Coconut source)
    return (y, _coconut_partial(_looped, after))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_looped)  #157 (line in Coconut source)


def _applied(funcs: Step, args: Step, dt: float, x: T.Any) -> T.Any:  #164 (line in Coconut source)
    f, funcs_next = funcs(dt, x)  #165 (line in Coconut source)
    y, args_next = args(dt, x)  #166 (line in Coconut source)
    return (f(y), _coconut_partial(_applied, funcs_next, args_next))  #167 (line in Coconut source)


# proc:


# (a step for each await, by where it is, and in the order that they're reached there, for loops)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applied)  #164 (line in Coconut source)


if TYPE_CHECKING:  #174 (line in Coconut source)
    _Steps = _coconut.TypeAliasType("_Steps", 'T.Dict[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #174 (line in Coconut source)
else:  #174 (line in Coconut source)
    _Steps = _coconut_type_alias('_Steps', 'T.Dict[T.Any, T.Any]', _coconut.globals())  #174 (line in Coconut source)



def _sampled(func: _coconut.typing.Callable[[T.Any], T.Any], steps: _Steps, dt: float, x: T.Any) -> T.Any:  #177 (line in Coconut source)
    result, reached = _run_proc(func(x), None, steps, dt, {})  #178 (line in Coconut source)
    # (what wasn't reached stays as it was)
    kept = {  #180 (line in Coconut source)
        place: (*reached.get(place, ()), *_coconut_iter_getitem(old, _coconut.slice(len(reached.get(place, ())), None)))  #181 (line in Coconut source)
        for place, old in steps.items()}  #182 (line in Coconut source)
    return (result, _coconut_partial(_sampled, func, {**reached, **kept}))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sampled)  #177 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def _run_proc(  #187 (line in Coconut source)
    body: T.Any,  #188 (line in Coconut source)
    value: T.Any,  #189 (line in Coconut source)
    steps: _Steps,  #190 (line in Coconut source)
    dt: float,  #191 (line in Coconut source)
    reached: _Steps) -> (  #192 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, _Steps]):  #193 (line in Coconut source)
    while True:  #187 (line in Coconut source)
        running, found = _send(body, value)  #194 (line in Coconut source)
        if not running:  #195 (line in Coconut source)
            return (found, reached)  #196 (line in Coconut source)
        if not (_coconut.isinstance)(found, _Applied):  #197 (line in Coconut source)
            raise TypeError(  #198 (line in Coconut source)
                f"only signal functions that are given their input can be awaited in a proc, not {found!r}")  #199 (line in Coconut source)
        place = tuple(_awaiting(body))  #201 (line in Coconut source)
        before = reached.get(place, ())  #202 (line in Coconut source)
        olds = steps.get(place, ())  #203 (line in Coconut source)
        y, after = (  #204 (line in Coconut source)
            olds[len(before)](dt, found.x)  #205 (line in Coconut source)
            if len(before) < len(olds)  #206 (line in Coconut source)
            else asSF(found.sf).sfTF(found.x))  #207 (line in Coconut source)
        try:  #209 (line in Coconut source)
            _coconut_tre_check_0 = _run_proc is _coconut_recursive_func_0  #209 (line in Coconut source)
        except _coconut.NameError:  #209 (line in Coconut source)
            _coconut_tre_check_0 = False  #209 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #209 (line in Coconut source)
            (body, value, steps, dt, reached,) = (body, y, steps, dt, {**reached, place: (*before, after)},)  #209 (line in Coconut source)
            continue  #209 (line in Coconut source)
        else:  #209 (line in Coconut source)
            return _coconut_tail_call_of(_run_proc)(body, y, steps, dt, {**reached, place: (*before, after)})  #209 (line in Coconut source)
        return None  #187 (line in Coconut source)


_coconut_recursive_func_0 = _run_proc  #187 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_proc)  #187 (line in Coconut source)


def _send(body: T.Any, value: T.Any) -> (_coconut.typing.Tuple[bool, T.Any]):  #212 (line in Coconut source)
    try:  #213 (line in Coconut source)
        return (True, body.send(value))  #214 (line in Coconut source)
    except StopIteration as err:  #215 (line in Coconut source)
        return (False, err.value)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def _awaiting(body: T.Any) -> _coconut.typing.Iterable[int]:  #219 (line in Coconut source)
    """Where a coroutine is, and then where the one that it's awaiting is, and so on."""  #220 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(  #221 (line in Coconut source)
        lambda c: (c.cr_frame.f_lasti, c.cr_await) if (hasattr)(c, "cr_await") else None, body)  #222 (line in Coconut source)


# inputs and events that there can be infinitely many of:


#: -- an iterator as a function to its first element and the same for the rest,
#: --  or to None at the end
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_awaiting)  #219 (line in Coconut source)


if TYPE_CHECKING:  #231 (line in Coconut source)
    Lazy = _coconut.TypeAliasType("Lazy", '_coconut.typing.Callable[[], T.Any]')  # type: _coconut.typing.TypeAlias  #231 (line in Coconut source)
else:  #231 (line in Coconut source)
    Lazy = _coconut_type_alias('Lazy', '_coconut.typing.Callable[[], T.Any]', _coconut.globals())  #231 (line in Coconut source)



def lazily(xs: T.Iterator[T.Any]) -> Lazy:  #234 (line in Coconut source)
    """What's been read from an iterator is remembered, so that a step can be run again."""  #235 (line in Coconut source)
    @_lru_cache(maxsize=None)  #236 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #237 (line in Coconut source)
    def cell() -> T.Any:  #237 (line in Coconut source)
        return next(((x, lazily(xs)) for x in xs), None)  #237 (line in Coconut source)

    return cell  #238 (line in Coconut source)


#: proc :: (a -> ...) -> SF a b
#: -- SF.proc: arrow notation, from an async function
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazily)  #234 (line in Coconut source)


proc = SF.proc  #243 (line in Coconut source)


__all__ = ["Time", "DTime", "SF", "asSF", "AnySF", "proc"]  #246 (line in Coconut source)
