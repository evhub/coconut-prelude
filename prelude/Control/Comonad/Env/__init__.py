#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x880d4769

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Control/Comonad/Env/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Comonad.Env: the environment comonad, a value together with an
environment it can read (the dual of Reader); Haskell's pairs (e, a).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.Control.Comonad import extract  #9 (line in Coconut source)
from prelude.Control.Comonad import extend  #9 (line in Coconut source)
from prelude.Control.Comonad import capply  #9 (line in Coconut source)
from prelude.Control.Comonad.Trans.Class import _inside  #10 (line in Coconut source)

E = T.TypeVar("E")  #12 (line in Coconut source)
A = T.TypeVar("A")  #13 (line in Coconut source)
B = T.TypeVar("B")  #14 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #17 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #22 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    class _coconut_data_fields_Env(_coconut.typing.Tuple['_coconut_typevar_E_0', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #17 (line in Coconut source)
        __match_args__ = ('environment', 'value')  #17 (line in Coconut source)
        def __new__(cls, environment: '_coconut_typevar_E_0', value: '_coconut_typevar_A_0'):  #17 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def environment(self) -> '_coconut_typevar_E_0':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    class _coconut_data_fields_Env(_coconut.NamedTuple("Env", [("environment", '_coconut_typevar_E_0'), ("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #17 (line in Coconut source)
        __slots__ = ()  #17 (line in Coconut source)
class Env(_coconut_data_fields_Env[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #17 (line in Coconut source)
    """
    data Env e a = Env e a
    """  #20 (line in Coconut source)

    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('environment', 'value')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        environment: _coconut_typevar_E_0  #17 (line in Coconut source)
        value: _coconut_typevar_A_0  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (environment, value,) = _coconut.data_field_getters(2)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)

    def __fmap__(  #22 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Env[_coconut_typevar_E_0, _coconut_typevar_B_0]:  #23 (line in Coconut source)
        return Env(  #22 (line in Coconut source)
            self.environment, func(self.value))  #23 (line in Coconut source)


    def __extract__(self) -> _coconut_typevar_A_0:  #26 (line in Coconut source)
        return self.value  #26 (line in Coconut source)


    def __duplicate__(self) -> Env[_coconut_typevar_E_0, Env[_coconut_typevar_E_0, _coconut_typevar_A_0]]:  #28 (line in Coconut source)
        return Env(self.environment, self)  #28 (line in Coconut source)


    def __capply__(self, other: Env[_coconut_typevar_E_0, T.Any]) -> Env[_coconut_typevar_E_0, T.Any]:  #30 (line in Coconut source)
        return Env(  #31 (line in Coconut source)
            mappend(self.environment, other.environment),  #32 (line in Coconut source)
            T.cast(T.Any, self.value)(other.value))  #33 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('environment', 'value'))  #31 (line in Coconut source)

class EnvT(_coconut.collections.namedtuple("EnvT", ('environment', 'lower'))):  #37 (line in Coconut source)
    """
    data EnvT e w a = EnvT e (w a)
    -- the environment comonad transformer: another comonad (lower)
    --  together with an environment (ask, asks, and local work on it too)
    """  #42 (line in Coconut source)

    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('environment', 'lower')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (environment, lower,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> EnvT:  #44 (line in Coconut source)
        return EnvT(  #44 (line in Coconut source)
            self.environment, fmap(func, self.lower))  #45 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __extract__(self) -> T.Any:  #48 (line in Coconut source)
        return _coconut_tail_call_of(extract)(self.lower)  #48 (line in Coconut source)


    def __extend__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> EnvT:  #50 (line in Coconut source)
        return EnvT(self.environment, extend(lambda w: func(EnvT(self.environment, w)), self.lower))  #51 (line in Coconut source)


    def __capply__(self, other: EnvT) -> EnvT:  #53 (line in Coconut source)
        return EnvT(  #54 (line in Coconut source)
            mappend(self.environment, other.environment), capply(self.lower, other.lower))  #55 (line in Coconut source)


    def __lower__(self) -> T.Any:  #58 (line in Coconut source)
        return self.lower  #58 (line in Coconut source)


    def __cohoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> EnvT:  #60 (line in Coconut source)
        return EnvT(  #60 (line in Coconut source)
            self.environment, nat(self.lower))  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('environment', 'lower'))  #60 (line in Coconut source)

_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #65 (line in Coconut source)

def env(e: _coconut_typevar_E_1, value: _coconut_typevar_A_1) -> Env[_coconut_typevar_E_1, _coconut_typevar_A_1]:  #65 (line in Coconut source)
    """
    env :: e -> a -> Env e a
    """  #68 (line in Coconut source)
    return Env(e, value)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(env)  #65 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #72 (line in Coconut source)

def runEnv(w: Env[_coconut_typevar_E_2, _coconut_typevar_A_2]) -> (_coconut.typing.Tuple[_coconut_typevar_E_2, _coconut_typevar_A_2]):  #72 (line in Coconut source)
    """
    runEnv :: Env e a -> (e, a)
    """  #75 (line in Coconut source)
    return (w.environment, w.value)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runEnv)  #72 (line in Coconut source)


def runEnvT(w: EnvT) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #79 (line in Coconut source)
    """
    runEnvT :: EnvT e w a -> (e, w a)
    """  #82 (line in Coconut source)
    return (w.environment, w.lower)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runEnvT)  #79 (line in Coconut source)


def lowerEnvT(w: EnvT) -> T.Any:  #86 (line in Coconut source)
    """
    lowerEnvT :: EnvT e w a -> w a
    """  #89 (line in Coconut source)
    return w.lower  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerEnvT)  #86 (line in Coconut source)


if TYPE_CHECKING:  #93 (line in Coconut source)
    _coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #93 (line in Coconut source)
    @_coconut.typing.overload  #93 (line in Coconut source)
    def ask(w: Env[_coconut_typevar_E_3, T.Any]) -> _coconut_typevar_E_3:  #93 (line in Coconut source)
        """
    ask :: ComonadEnv e w => w a -> e
    -- the environment of an Env, or of one inside other comonad transformers
    """  #93 (line in Coconut source)

        return _inside("environment", w).environment  #100 (line in Coconut source)


    @_coconut.typing.overload  #93 (line in Coconut source)
    def ask(w: T.Any) -> T.Any:  #93 (line in Coconut source)
        """
    ask :: ComonadEnv e w => w a -> e
    -- the environment of an Env, or of one inside other comonad transformers
    """  #93 (line in Coconut source)

        return _inside("environment", w).environment  #100 (line in Coconut source)


    def ask(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """
    ask :: ComonadEnv e w => w a -> e
    -- the environment of an Env, or of one inside other comonad transformers
    """  #93 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    @_coconut_match_params('0 w')  #93 (line in Coconut source)
    def ask(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """
    ask :: ComonadEnv e w => w a -> e
    -- the environment of an Env, or of one inside other comonad transformers
    """  #93 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #100 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_0  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                w = _coconut_match_set_name_w  #100 (line in Coconut source)

                return _inside("environment", w).environment  #100 (line in Coconut source)



        if _coconut_match_check_0 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ask[E]', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)




@_coconut_tco  #103 (line in Coconut source)
def asks(func: _coconut.typing.Callable[[T.Any], T.Any], w: T.Any) -> T.Any:  #103 (line in Coconut source)
    """
    asks :: ComonadEnv e w => (e -> f) -> w a -> f
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(func)(ask(w))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asks)  #103 (line in Coconut source)


_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", bound='_coconut.typing.Union[Env[T.Any, T.Any], EnvT]', infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def local(func: _coconut.typing.Callable[[T.Any], T.Any], w: _coconut_typevar_W_0) -> _coconut_typevar_W_0:  #110 (line in Coconut source)
    """
    local :: (e -> e') -> Env e a -> Env e' a
    -- changes the environment
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(w._replace)(environment=func(w.environment))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(local)  #110 (line in Coconut source)


__all__ = [  #118 (line in Coconut source)
    "Env",  #119 (line in Coconut source)
    "env",  #120 (line in Coconut source)
    "runEnv",  #121 (line in Coconut source)
    "ask",  #122 (line in Coconut source)
    "asks",  #123 (line in Coconut source)
    "local",  #124 (line in Coconut source)
    "EnvT",  #125 (line in Coconut source)
    "runEnvT",  #126 (line in Coconut source)
    "lowerEnvT"]  #127 (line in Coconut source)
