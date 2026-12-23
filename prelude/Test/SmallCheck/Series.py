#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x294dd849

# Compiled with Coconut version 3.4.0-post_dev31
# This file was compiled from ../../../prelude-source/Test/SmallCheck/Series.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.SmallCheck.Series: every value of a type, up to a depth.

    listSeries(2, T.List[bool]) == [[], [True], [False]]
    listSeries(2, int) == [0, 1, -1, 2, -2]

The depth of a value is how many constructors are nested in it, a number's
is its distance from 0, and a letter's its distance from "a". series(tp)
works for numbers, strs, bools, lists, tuples, functions, and any data type
or union with annotated fields, from which cons and alts build the series.
To choose the values of a type yourself, give it a __series__ method (and
__coseries__, if functions should take it):

    data Even(n: int):
        @staticmethod
        def __series__() -> Series[Even] = series(int) |> fmap$(n => Even(2 * n))

A Series is a Monad and a MonadLogic: s | t (Haskell's s \\\\/ t) takes
turns with the values of two of them, and >>- and <~> are fair to all of
their values where bind and ap go through the first ones first.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev31', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #23 (line in Coconut source)
import builtins as _builtins  #24 (line in Coconut source)
import collections.abc as _abc  #25 (line in Coconut source)
import math as _math  #26 (line in Coconut source)
from fractions import Fraction as _Fraction  #27 (line in Coconut source)

from prelude.base.classes import fmap  #29 (line in Coconut source)
from prelude.base.classes import Monadic  #29 (line in Coconut source)
from prelude.base.classes import asTypeOf  #29 (line in Coconut source)
from prelude.base.classes import bind  #29 (line in Coconut source)
from prelude.base.instances import defines  #30 (line in Coconut source)
from prelude.base.instances import instance  #30 (line in Coconut source)
from prelude.base.instances import method  #30 (line in Coconut source)
from prelude.base.newtype import Newtype  #31 (line in Coconut source)
from prelude.base.show import show  #32 (line in Coconut source)
from prelude.Control.Monad.Logic import Logic  #33 (line in Coconut source)
from prelude.Control.Monad.Logic import choose  #33 (line in Coconut source)
from prelude.Control.Monad.Logic import delay  #33 (line in Coconut source)
from prelude.Control.Monad.Logic import fairBind  #33 (line in Coconut source)
from prelude.Control.Monad.Logic import interleave  #33 (line in Coconut source)
from prelude.Control.Monad.Logic import msplit  #33 (line in Coconut source)
from prelude.Control.Monad.Logic import observeAll  #33 (line in Coconut source)
from prelude.Control.Monad.Logic import observeAllT  #33 (line in Coconut source)
from prelude.Control.Monad.Logic import observeMany  #33 (line in Coconut source)
from prelude.Control.Monad.Logic import _coconut_op_U3e_U3e_U2d  #33 (line in Coconut source)
from prelude.Data.Int import FixedInt  #37 (line in Coconut source)
from prelude.Data.Void import Void  #38 (line in Coconut source)
from prelude.Data.Void import absurd  #38 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #39 (line in Coconut source)
from prelude.Test.QuickCheck import NonEmptyList  #40 (line in Coconut source)
from prelude.Test.QuickCheck import NonNegative  #40 (line in Coconut source)
from prelude.Test.QuickCheck import NonZero  #40 (line in Coconut source)
from prelude.Test.QuickCheck import Positive  #40 (line in Coconut source)
from prelude.Test.QuickCheck import _matches  #40 (line in Coconut source)
from prelude.util import _union_variants  #43 (line in Coconut source)
from prelude.util import field_types  #43 (line in Coconut source)
from prelude.util import type_parts  #43 (line in Coconut source)


#: type Depth = Int
if TYPE_CHECKING:  #47 (line in Coconut source)
    Depth = _coconut.TypeAliasType("Depth", 'int')  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    Depth = _coconut_type_alias('Depth', 'int', _coconut.globals())  #47 (line in Coconut source)


_mzero: Logic[T.Any] = choose(())  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def _done(x: _coconut_typevar_A_0) -> Logic[_coconut_typevar_A_0]:  #52 (line in Coconut source)
    return _coconut_tail_call_of(_mzero.__pure__)(x)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_done)  #52 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #55 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #90 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #95 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #97 (line in Coconut source)
if TYPE_CHECKING:  #55 (line in Coconut source)
    class _coconut_data_fields_Series(_coconut.typing.Tuple['_coconut.typing.Callable[[int], Logic[_coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #55 (line in Coconut source)
        __match_args__ = ('unSeries',)  #55 (line in Coconut source)
        def __new__(cls, unSeries: '_coconut.typing.Callable[[int], Logic[_coconut_typevar_A_1]]'):  #55 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def unSeries(self) -> '_coconut.typing.Callable[[int], Logic[_coconut_typevar_A_1]]':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    class _coconut_data_fields_Series(_coconut.typing.NamedTuple("Series", [("unSeries", '_coconut.typing.Callable[[int], Logic[_coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #55 (line in Coconut source)
        __slots__ = ()  #55 (line in Coconut source)
class Series(_coconut_data_fields_Series[_coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #55 (line in Coconut source)
    """
    newtype Series m a
    -- the values for each depth, as a Logic computation, so that a lifted
    --  action can run while they're found
    """  #60 (line in Coconut source)

    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('unSeries',)  #55 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        unSeries: _coconut.typing.Callable[[int], Logic[_coconut_typevar_A_1]]  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSeries,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

    def __repr__(self) -> str:  #62 (line in Coconut source)
        return "<Series>"  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    def __pure__(x: T.Any) -> Series:  #65 (line in Coconut source)
        return Series(lambda _: _done(x))  #65 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    def __fail__(msg: str) -> Series:  #68 (line in Coconut source)
        return _none  #68 (line in Coconut source)


    @staticmethod  #70 (line in Coconut source)
    def __empty__() -> Series:  #71 (line in Coconut source)
        return _none  #71 (line in Coconut source)


    @staticmethod  #73 (line in Coconut source)
    def __mempty__() -> Series:  #74 (line in Coconut source)
        return _none  #74 (line in Coconut source)


    @staticmethod  #76 (line in Coconut source)
    def __lift__(m: T.Any) -> Series:  #77 (line in Coconut source)
        return Series(lambda _: _mzero.__lift__(m))  #77 (line in Coconut source)


    @staticmethod  #79 (line in Coconut source)
    def __liftIO__(io: T.Any) -> Series:  #80 (line in Coconut source)
        return Series(lambda _: _mzero.__liftIO__(io))  #80 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> Series[_coconut_typevar_B_0]:  #82 (line in Coconut source)
        return Series(lambda d: (fmap)(func, self.unSeries(d)))  #82 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], Series[_coconut_typevar_B_1]]) -> Series[_coconut_typevar_B_1]:  #84 (line in Coconut source)
        return Series(lambda d: (bind)(self.unSeries(d), (lambda x: runSeries(d, func(x)))))  #85 (line in Coconut source)


    def __alt__(self, other: Series[_coconut_typevar_B_2]) -> Series[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_2]]:  #87 (line in Coconut source)
        return Series(lambda d: self.unSeries(d).__alt__(runSeries(d, other)))  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __mappend__(self, other: Series[_coconut_typevar_B_3]) -> Series[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_3]]:  #90 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #90 (line in Coconut source)


    def __interleave__(self, other: Series[_coconut_typevar_B_4]) -> Series[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_4]]:  #92 (line in Coconut source)
        return Series(lambda d: interleave(self.unSeries(d), runSeries(d, other)))  #93 (line in Coconut source)


    @_coconut_tco  #95 (line in Coconut source)
    def __or__(self, other: Series[_coconut_typevar_B_5]) -> Series[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_5]]:  #95 (line in Coconut source)
        return _coconut_tail_call_of(self.__interleave__)(other)  #95 (line in Coconut source)


    def __fairBind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], Series[_coconut_typevar_B_6]]) -> Series[_coconut_typevar_B_6]:  #97 (line in Coconut source)
        return Series(lambda d: fairBind(self.unSeries(d), lambda x: runSeries(d, func(x))))  #98 (line in Coconut source)


    def __msplit__(self) -> Series:  #100 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                d = _coconut.typing.cast(_coconut.typing.Any, None)  #102 (line in Coconut source)
            else:  #100 (line in Coconut source)
                try: d = _coconut_lambda_locals_0['d'] if 'd' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #100 (line in Coconut source)
                except _coconut.NameError: pass  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((x, Series(lambda _: rest))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #102 (line in Coconut source)
            else:  #100 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #100 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)
                    _coconut_match_check_0 = False  #100 (line in Coconut source)
                    if TYPE_CHECKING:  #100 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #100 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_sentinel  #100 (line in Coconut source)
                        x = _coconut_sentinel  #100 (line in Coconut source)
                        rest = _coconut_sentinel  #100 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #100 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #100 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #100 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #100 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #100 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #100 (line in Coconut source)
                            if not _coconut_match_kwargs:  #100 (line in Coconut source)
                                _coconut_match_check_0 = True  #100 (line in Coconut source)
                    if _coconut_match_check_0:  #100 (line in Coconut source)
                        x = _coconut_match_set_name_x  #100 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #100 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #100 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'d => msplit(self.unSeries(d)) |> fmap$(fmap$(def ((x, rest)) => (x, Series(_ => rest))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)
                    if _coconut_match_check_0 is False:  #100 (line in Coconut source)
                        raise _coconut_FunctionMatchError('d => msplit(self.unSeries(d)) |> fmap$(fmap$(def ((x, rest)) => (x, Series(_ => rest))))', _coconut_match_args)  #100 (line in Coconut source)
                    return (x, Series(lambda _: rest))  #102 (line in Coconut source)

            return _coconut_lambda_0  #100 (line in Coconut source)
        return Series(  #100 (line in Coconut source)
            lambda d: (fmap)(_coconut_lambda_partial(fmap, ((lambda _coconut_lambda_arg_0: ([((x, Series(lambda _: rest))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: d, ))))), msplit(self.unSeries(d))))  #102 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSeries',))  #100 (line in Coconut source)

_none: Series[T.Any] = Series(lambda _: _mzero)  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def asSeries(s: T.Any) -> Series:  #109 (line in Coconut source)
    """
    asSeries resolves placeholders, like pure(x) and empty, to a Series.
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(s, _none)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asSeries)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def runSeries(depth: Depth, s: T.Any) -> Logic:  #116 (line in Coconut source)
    """
    runSeries :: Depth -> Series m a -> LogicT m a
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(asSeries(s).unSeries)(depth)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSeries)  #116 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def list(depth: Depth, s: Series[_coconut_typevar_A_2]) -> T.List[_coconut_typevar_A_2]:  #123 (line in Coconut source)
    """
    list :: Depth -> Series Identity a -> [a]
    -- the values of a series, up to a depth
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(observeAll)(runSeries(depth, s))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list)  #123 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def listM(depth: Depth, s: Series[T.Any]) -> T.Any:  #131 (line in Coconut source)
    """
    listM :: Applicative m => Depth -> Series m a -> m [a]
    -- list, for a series with actions in it
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(observeAllT)(runSeries(depth, s))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listM)  #131 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def listSeries(depth: Depth, tp: T.Any) -> T.List[T.Any]:  #139 (line in Coconut source)
    """
    listSeries :: Serial Identity a => Depth -> [a]
    -- the values of a type, up to a depth
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(list)(depth, series(tp))  #144 (line in Coconut source)


# Making series:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listSeries)  #139 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #150 (line in Coconut source)

def generate(func: _coconut.typing.Callable[[Depth], _coconut.typing.Iterable[_coconut_typevar_A_3]]) -> Series[_coconut_typevar_A_3]:  #150 (line in Coconut source)
    """
    generate :: (Depth -> [a]) -> Series m a
    -- the values for each depth, as a list
    """  #154 (line in Coconut source)
    return Series(lambda d: choose(func(d)))  #155 (line in Coconut source)


#: getDepth :: Series m Depth
if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #150 (line in Coconut source)


getDepth: Series[int] = Series(lambda d: _done(d))  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #162 (line in Coconut source)

def localDepth(func: _coconut.typing.Callable[[Depth], Depth], s: Series[_coconut_typevar_A_4]) -> Series[_coconut_typevar_A_4]:  #162 (line in Coconut source)
    """
    localDepth :: (Depth -> Depth) -> Series m a -> Series m a
    -- s, at another depth
    """  #166 (line in Coconut source)
    return Series(lambda d: runSeries(func(d), s))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localDepth)  #162 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #170 (line in Coconut source)

def decDepth(s: Series[_coconut_typevar_A_5]) -> Series[_coconut_typevar_A_5]:  #170 (line in Coconut source)
    """
    decDepth :: Series m a -> Series m a
    -- s at one less than the depth, or nothing at depth 0
    """  #174 (line in Coconut source)
    return Series(lambda d: runSeries(d - 1, s) if d > 0 else _mzero)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decDepth)  #170 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #178 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #178 (line in Coconut source)

def decDepthChecked(base: Series[_coconut_typevar_A_6], s: Series[_coconut_typevar_B_7]) -> Series[_coconut.typing.Union[_coconut_typevar_A_6, _coconut_typevar_B_7]]:  #178 (line in Coconut source)
    """
    decDepthChecked :: Series m a -> Series m a -> Series m a
    -- s at one less than the depth, or base at depth 0
    """  #182 (line in Coconut source)
    return Series(lambda d: runSeries(d - 1, s) if d > 0 else runSeries(d, base))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decDepthChecked)  #178 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #186 (line in Coconut source)

def fixDepth(s: Series[_coconut_typevar_A_7]) -> Series[Series[_coconut_typevar_A_7]]:  #186 (line in Coconut source)
    """
    fixDepth :: Series m a -> Series m (Series m a)
    -- s at the current depth, whatever depth it's used at
    """  #190 (line in Coconut source)
    return Series(lambda d: _done(localDepth(const(d), s)))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixDepth)  #186 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #194 (line in Coconut source)

def limit(n: int, s: Series[_coconut_typevar_A_8]) -> Series[_coconut_typevar_A_8]:  #194 (line in Coconut source)
    """
    limit :: forall m a . Monad m => Int -> Series m a -> Series m a
    -- the first n values
    """  #198 (line in Coconut source)
    return Series(lambda d: _limit(n, runSeries(d, s)))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limit)  #194 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def _limit(n: int, m: Logic) -> Logic:  #202 (line in Coconut source)
    if n <= 0:  #203 (line in Coconut source)
        return _mzero  #203 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(m), _coconut_partial(_limited, n))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #202 (line in Coconut source)


if TYPE_CHECKING:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    def _limited(n: int, split: T.Any) -> Logic:  #206 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #206 (line in Coconut source)
else:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    @_coconut_match_params('0 n, split', {"n": 'int', "split": 'T.Any', "return": 'Logic'})  #207 (line in Coconut source)
    def _limited(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        if TYPE_CHECKING:  #206 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #206 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #206 (line in Coconut source)
        if not _coconut_match_check_1:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if TYPE_CHECKING:  #208 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #208 (line in Coconut source)
                _coconut_match_set_name_split = _coconut_sentinel  #208 (line in Coconut source)
                n = _coconut_sentinel  #208 (line in Coconut source)
                split = _coconut_sentinel  #208 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("split" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #208 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("split")  #208 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_1  #208 (line in Coconut source)
                _coconut_match_set_name_split = _coconut_match_temp_2  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_1 = True  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)
                n = _coconut_match_set_name_n  #208 (line in Coconut source)
                split = _coconut_match_set_name_split  #208 (line in Coconut source)
                if split:  #208 (line in Coconut source)

                    return _coconut_tail_call_of(_done(split.x[0]).__alt__)(delay(lambda: _limit(n - 1, split.x[1])))  #208 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut_match_check_1 = False  #208 (line in Coconut source)

        if not _coconut_match_check_1:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #209 (line in Coconut source)
            if _coconut_match_args_len == 2:  #209 (line in Coconut source)
                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                    _coconut_match_check_1 = True  #209 (line in Coconut source)
            if _coconut_match_check_1:  #209 (line in Coconut source)

                return _mzero  #209 (line in Coconut source)



        if _coconut_match_check_1 is False:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _limited:', _coconut_match_args)  #206 (line in Coconut source)




_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #212 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def suchThat(s: Series[_coconut_typevar_A_9], pred: _coconut.typing.Callable[[_coconut_typevar_A_9], bool]) -> Series[_coconut_typevar_A_9]:  #212 (line in Coconut source)
    """
    suchThat :: Series m a -> (a -> Bool) -> Series m a
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of((bind))(asSeries(s), (lambda x: pure_(x) if pred(x) else _none))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThat)  #212 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #219 (line in Coconut source)

@_coconut_tco  #219 (line in Coconut source)
def pure_(x: _coconut_typevar_A_10) -> Series[_coconut_typevar_A_10]:  #219 (line in Coconut source)
    return _coconut_tail_call_of(Series.__pure__)(x)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure_)  #219 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def constM(m: T.Any) -> T.Any:  #222 (line in Coconut source)
    """
    constM :: Monad m => m b -> m (a -> b)
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const, m)  #226 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(constM)  #222 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _coconut_op_U3c_U7e_U3e(funcs: T.Any, s: T.Any) -> Series:  #233 (line in Coconut source)
    """
    (<~>) :: Monad m => Series m (a -> b) -> Series m a -> Series m b
    -- a fair ap
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3e_U2d))(asSeries(funcs), (lambda func: (fmap)(func, asSeries(s))))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7e_U3e)  #233 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def _coconut_op_U3e_U3c(s: Series, t: Series) -> Series:  #241 (line in Coconut source)
    """
    (><) :: Monad m => Series m a -> Series m b -> Series m (a,b)
    -- pairs, fairly
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3e_U2d))(s, (lambda x: (fmap)(lambda y: (x, y), asSeries(t))))  #246 (line in Coconut source)


# Constructors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3c)  #241 (line in Coconut source)


def _values(types: _coconut.typing.Iterable[T.Any]) -> Series[T.Tuple[T.Any, ...]]:  #252 (line in Coconut source)
    """A value for each of the types."""  #253 (line in Coconut source)
    return reduce(  #254 (line in Coconut source)
        lambda found, tp: (_coconut_op_U3e_U3e_U2d)(found, (lambda xs: (fmap)(lambda x: (*xs, x), series(tp)))),  #255 (line in Coconut source)
        types,  #256 (line in Coconut source)
        pure_(()))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #252 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def newtypeCons(func: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any) -> Series:  #261 (line in Coconut source)
    """
    newtypeCons :: Serial m a => (a->b) -> Series m b
    -- a constructor that doesn't count towards the depth
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(func, series(tp))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newtypeCons)  #261 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def cons(func: _coconut.typing.Callable[..., T.Any], *types: T.Any) -> Series:  #269 (line in Coconut source)
    """
    cons(func, *types) is what func makes from values of the types, whose
    depth is one more than theirs: Haskell's cons1, cons2, …, which are the
    same function here, and need to be told the types.
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(decDepth)((fmap)(lambda xs: func(*xs), _values(types)))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #269 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #278 (line in Coconut source)

@_coconut_tco  #278 (line in Coconut source)
def cons0(x: _coconut_typevar_A_11) -> Series[_coconut_typevar_A_11]:  #278 (line in Coconut source)
    """
    cons0 :: a -> Series m a
    -- one value, at depth 1
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(decDepth)(pure_(x))  #283 (line in Coconut source)


#: cons1 :: Serial m a => (a->b) -> Series m b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons0)  #278 (line in Coconut source)


cons1 = cons  #287 (line in Coconut source)
#: cons2 :: (Serial m a, Serial m b) => (a->b->c) -> Series m c
cons2 = cons  #289 (line in Coconut source)
#: cons3 :: (Serial m a, Serial m b, Serial m c) => (a->b->c->d) -> Series m d
cons3 = cons  #291 (line in Coconut source)
#: cons4 :: (Serial m a, …) => (a->b->c->d->e) -> Series m e
cons4 = cons  #293 (line in Coconut source)
#: cons5 :: (Serial m a, …) => (a->b->c->d->e->f) -> Series m f
cons5 = cons  #295 (line in Coconut source)
#: cons6 :: (Serial m a, …) => (a->b->c->d->e->f->g) -> Series m g
cons6 = cons  #297 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def newtypeAlts(rs: Series, tp: T.Any) -> Series:  #300 (line in Coconut source)
    """
    newtypeAlts :: CoSerial m a => Series m b -> Series m (a->b)
    -- alts for a constructor that doesn't count towards the depth
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(coseries)(tp, rs)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newtypeAlts)  #300 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def alts(rs: Series, *types: T.Any) -> Series:  #308 (line in Coconut source)
    """
    alts(rs, *types) is the functions of a constructor's fields, which have
    the given types, whose results are from rs. They take one argument at a
    time, and at depth 0 they're constants. It's Haskell's alts1, alts2, …
    """  #313 (line in Coconut source)
    if not types:  #314 (line in Coconut source)
        return _coconut_tail_call_of(asSeries)(rs)  #314 (line in Coconut source)
    return _coconut_tail_call_of((bind))(fixDepth(rs), (lambda fixed: decDepthChecked(  #314 (line in Coconut source)
        (fmap)(lambda x: reduce(lambda y, _: const(y), types, x), fixed),  #315 (line in Coconut source)
        _functions(types, fixed))))  #316 (line in Coconut source)


#: alts0 :: Series m a -> Series m a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(alts)  #308 (line in Coconut source)


alts0 = alts  #321 (line in Coconut source)
#: alts1 :: CoSerial m a => Series m b -> Series m (a->b)
alts1 = alts  #323 (line in Coconut source)
#: alts2 :: (CoSerial m a, CoSerial m b) => Series m c -> Series m (a->b->c)
alts2 = alts  #325 (line in Coconut source)
#: alts3 :: (CoSerial m a, …) => Series m d -> Series m (a->b->c->d)
alts3 = alts  #327 (line in Coconut source)
#: alts4 :: (CoSerial m a, …) => Series m e -> Series m (a->b->c->d->e)
alts4 = alts  #329 (line in Coconut source)
#: alts5 :: (CoSerial m a, …) => Series m f -> Series m (a->b->c->d->e->f)
alts5 = alts  #331 (line in Coconut source)
#: alts6 :: (CoSerial m a, …) => Series m g -> Series m (a->b->c->d->e->f->g)
alts6 = alts  #333 (line in Coconut source)


# Types:


class Char(str):  #339 (line in Coconut source)
    """
    type Char
    -- a str of one letter: series(Char) is "a", "b", …, while series(str)
    --  is strs of any length (the values are ordinary strs)
    """  #344 (line in Coconut source)

    @staticmethod  #346 (line in Coconut source)
    @_coconut_tco  #347 (line in Coconut source)
    def __series__() -> Series[str]:  #347 (line in Coconut source)
        return _coconut_tail_call_of(generate)(lambda d: (chr(97 + i) for i in range(min(d + 1, 26))))  #347 (line in Coconut source)


    @staticmethod  #349 (line in Coconut source)
    @_coconut_tco  #350 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #350 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda func: lambda c: func(ord(c) - 97), coseries(Natural, rs))  #350 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #350 (line in Coconut source)

if TYPE_CHECKING:  #353 (line in Coconut source)
    _Ratio = _coconut.TypeAliasType("_Ratio", '(_coconut.typing.Tuple[int, Positive[int]])')  #353 (line in Coconut source)
else:  #353 (line in Coconut source)
    _Ratio = _coconut_type_alias('_Ratio', '(_coconut.typing.Tuple[int, Positive[int]])', _coconut.globals())  #353 (line in Coconut source)

if TYPE_CHECKING:  #354 (line in Coconut source)
    _FloatParts = _coconut.TypeAliasType("_FloatParts", '(_coconut.typing.Tuple[int, int])')  #354 (line in Coconut source)
else:  #354 (line in Coconut source)
    _FloatParts = _coconut_type_alias('_FloatParts', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #354 (line in Coconut source)

if TYPE_CHECKING:  #355 (line in Coconut source)
    _ComplexParts = _coconut.TypeAliasType("_ComplexParts", '(_coconut.typing.Tuple[float, float])')  #355 (line in Coconut source)
else:  #355 (line in Coconut source)
    _ComplexParts = _coconut_type_alias('_ComplexParts', '(_coconut.typing.Tuple[float, float])', _coconut.globals())  #355 (line in Coconut source)



def _float_parts(x: float) -> (_coconut.typing.Tuple[int, int]):  #358 (line in Coconut source)
    """x as an odd number times a power of 2."""  #359 (line in Coconut source)
    _coconut_where_mantissa_0, _coconut_where_exp_0 = _math.frexp(x)  #361 (line in Coconut source)
    _coconut_where_n_0 = int(_coconut_where_mantissa_0 * 2**53)  #362 (line in Coconut source)
    _coconut_where_two_0 = ((_coconut_where_n_0 & -_coconut_where_n_0).bit_length() - 1)  #363 (line in Coconut source)


    return (0, 0) if x == 0 or not _math.isfinite(x) else (_coconut_where_n_0 if _coconut_where_two_0 == 0 else _coconut_where_n_0 >> _coconut_where_two_0, _coconut_where_exp_0 - 53 + _coconut_where_two_0)  #360 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_parts)  #358 (line in Coconut source)


def _shown_ascending(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #366 (line in Coconut source)
    """Whether each of xs comes after the ones before it, so that each set is found in only one order."""  #367 (line in Coconut source)
    _coconut_where_shown_0 = _builtins.list(_builtins.map(show, xs))  #369 (line in Coconut source)


    if TYPE_CHECKING:  #372 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(a < b) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #372 (line in Coconut source)
    else:  #372 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #372 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #372 (line in Coconut source)
            _coconut_match_check_2 = False  #372 (line in Coconut source)
            if TYPE_CHECKING:  #372 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #372 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #372 (line in Coconut source)
                a = _coconut_sentinel  #372 (line in Coconut source)
                b = _coconut_sentinel  #372 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #372 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #372 (line in Coconut source)
            if _coconut_match_args_len == 1:  #372 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #372 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #372 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_3[0]  #372 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_3[1]  #372 (line in Coconut source)
                    if not _coconut_match_kwargs:  #372 (line in Coconut source)
                        _coconut_match_check_2 = True  #372 (line in Coconut source)
            if _coconut_match_check_2:  #372 (line in Coconut source)
                a = _coconut_match_set_name_a  #372 (line in Coconut source)
                b = _coconut_match_set_name_b  #372 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #372 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'shown |> windowsof$(2) |> _builtins.map$(def ((a, b)) => a < b) |> all where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #372 (line in Coconut source)
            if _coconut_match_check_2 is False:  #372 (line in Coconut source)
                raise _coconut_FunctionMatchError('shown |> windowsof$(2) |> _builtins.map$(def ((a, b)) => a < b) |> all where:', _coconut_match_args)  #372 (line in Coconut source)
            return a < b  #372 (line in Coconut source)

    return (all)((_builtins.map)(((lambda _coconut_lambda_arg_0: ([(a < b) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), (windowsof)(2, _coconut_where_shown_0)))  #368 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_ascending)  #366 (line in Coconut source)


def series(tp: T.Any=int) -> Series[T.Any]:  #372 (line in Coconut source)
    """
    series :: Serial m a => Series m a
    -- the values of a type: int, float, bool, str, Char, None, list[a],
    --  tuple[a, b], tuple[a, ...], dict[k, v], frozenset[a], A -> B,
    --  Optional and union types, any class with __series__, or a data type
    --  or union with annotated fields (T.Any gives ints)
    """  #379 (line in Coconut source)
# (a delay keeps a recursive type from unfolding before it has to)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #382 (line in Coconut source)


#: genericSeries :: (Monad m, Generic a, GSerial m (Rep a)) => Series m a
    return Series(lambda d: delay(lambda: runSeries(d, _series_as(_coconut_where_origin_0, _coconut_where_args_0, tp))))  #381 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(series)  #372 (line in Coconut source)


genericSeries = series  #386 (line in Coconut source)


def _either_of(all_series: _coconut.typing.Iterable[Series]) -> Series:  #389 (line in Coconut source)
    """Taking turns, as xs | (ys | (zs | …))."""  #390 (line in Coconut source)
    return reduce(lambda found, s: s | found, reversed(tuple(all_series)))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either_of)  #389 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def _constructor(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> Series:  #394 (line in Coconut source)
    return _coconut_tail_call_of(cons)(cls, *field_types(cls, args, owner).values())  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor)  #394 (line in Coconut source)


if TYPE_CHECKING:  #398 (line in Coconut source)
    @_coconut_tco  #398 (line in Coconut source)
    def _series_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Series:  #398 (line in Coconut source)
        """series, given tp's origin and args."""  #398 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #398 (line in Coconut source)
else:  #398 (line in Coconut source)
    @_coconut_tco  #398 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Series'})  #399 (line in Coconut source)
    def _series_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #398 (line in Coconut source)
        """series, given tp's origin and args."""  #398 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #398 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #398 (line in Coconut source)

        if TYPE_CHECKING:  #398 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #398 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #398 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #398 (line in Coconut source)
        if not _coconut_match_check_3:  #401 (line in Coconut source)
            if TYPE_CHECKING:  #401 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #401 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #401 (line in Coconut source)
                origin = _coconut_sentinel  #401 (line in Coconut source)
                args = _coconut_sentinel  #401 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #401 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #401 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #401 (line in Coconut source)
                if not _coconut_match_kwargs:  #401 (line in Coconut source)
                    _coconut_match_check_3 = True  #401 (line in Coconut source)
            if _coconut_match_check_3:  #401 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #401 (line in Coconut source)
                args = _coconut_match_set_name_args  #401 (line in Coconut source)
                if (defines)(origin, "__series__"):  #401 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__series__"))(*args)  #401 (line in Coconut source)
                else:  #401 (line in Coconut source)
                    _coconut_match_check_3 = False  #401 (line in Coconut source)

        if not _coconut_match_check_3:  #402 (line in Coconut source)
            if TYPE_CHECKING:  #402 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #402 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #402 (line in Coconut source)
                origin = _coconut_sentinel  #402 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #402 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #402 (line in Coconut source)
                if not _coconut_match_kwargs:  #402 (line in Coconut source)
                    _coconut_match_check_3 = True  #402 (line in Coconut source)
            if _coconut_match_check_3:  #402 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #402 (line in Coconut source)
                if origin is T.Any or origin is int:  #402 (line in Coconut source)

                    return generate(lambda d: range(0, -d - 1, -1)) | generate(lambda d: range(1, d + 1))  #403 (line in Coconut source)
                else:  #402 (line in Coconut source)
                    _coconut_match_check_3 = False  #402 (line in Coconut source)

        if not _coconut_match_check_3:  #404 (line in Coconut source)
            if TYPE_CHECKING:  #404 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #404 (line in Coconut source)
            if _coconut_match_args_len == 3:  #404 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #404 (line in Coconut source)
                    if not _coconut_match_kwargs:  #404 (line in Coconut source)
                        _coconut_match_check_3 = True  #404 (line in Coconut source)
            if _coconut_match_check_3:  #404 (line in Coconut source)

                return cons0(True) | cons0(False)  #404 (line in Coconut source)

        if not _coconut_match_check_3:  #405 (line in Coconut source)
            if TYPE_CHECKING:  #405 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #405 (line in Coconut source)
            if _coconut_match_args_len == 3:  #405 (line in Coconut source)
                if _coconut_match_args[0] == float:  #405 (line in Coconut source)
                    if not _coconut_match_kwargs:  #405 (line in Coconut source)
                        _coconut_match_check_3 = True  #405 (line in Coconut source)
            if _coconut_match_check_3:  #405 (line in Coconut source)

                if TYPE_CHECKING:  #408 (line in Coconut source)
                    _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #408 (line in Coconut source)
                else:  #408 (line in Coconut source)
                    @_coconut_tco  #408 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #408 (line in Coconut source)
                    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #408 (line in Coconut source)
                        _coconut_match_check_4 = False  #408 (line in Coconut source)
                        if TYPE_CHECKING:  #408 (line in Coconut source)
                            _coconut_match_set_name_sig = _coconut_sentinel  #408 (line in Coconut source)
                            _coconut_match_set_name_exp = _coconut_sentinel  #408 (line in Coconut source)
                            sig = _coconut_sentinel  #408 (line in Coconut source)
                            exp = _coconut_sentinel  #408 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #408 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #408 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #408 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_args[0]  #408 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #408 (line in Coconut source)
                                _coconut_match_set_name_sig = _coconut_match_temp_4[0]  #408 (line in Coconut source)
                                _coconut_match_set_name_exp = _coconut_match_temp_4[1]  #408 (line in Coconut source)
                                if not _coconut_match_kwargs:  #408 (line in Coconut source)
                                    _coconut_match_check_4 = True  #408 (line in Coconut source)
                        if _coconut_match_check_4:  #408 (line in Coconut source)
                            sig = _coconut_match_set_name_sig  #408 (line in Coconut source)
                            exp = _coconut_match_set_name_exp  #408 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #408 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \') |> fmap$(def ((sig, exp)) => _math.ldexp(sig, exp))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #408 (line in Coconut source)
                        if _coconut_match_check_4 is False:  #408 (line in Coconut source)
                            raise _coconut_FunctionMatchError(') |> fmap$(def ((sig, exp)) => _math.ldexp(sig, exp))', _coconut_match_args)  #408 (line in Coconut source)
                        return _coconut_tail_call_of(_math.ldexp)(sig, exp)  #408 (line in Coconut source)

                if TYPE_CHECKING:  #408 (line in Coconut source)
                    _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #408 (line in Coconut source)
                else:  #408 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #408 (line in Coconut source)
                    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #408 (line in Coconut source)
                        _coconut_match_check_5 = False  #408 (line in Coconut source)
                        if TYPE_CHECKING:  #408 (line in Coconut source)
                            _coconut_match_set_name_sig = _coconut_sentinel  #408 (line in Coconut source)
                            _coconut_match_set_name_exp = _coconut_sentinel  #408 (line in Coconut source)
                            sig = _coconut_sentinel  #408 (line in Coconut source)
                            exp = _coconut_sentinel  #408 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #408 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #408 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #408 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_args[0]  #408 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #408 (line in Coconut source)
                                _coconut_match_set_name_sig = _coconut_match_temp_5[0]  #408 (line in Coconut source)
                                _coconut_match_set_name_exp = _coconut_match_temp_5[1]  #408 (line in Coconut source)
                                if not _coconut_match_kwargs:  #408 (line in Coconut source)
                                    _coconut_match_check_5 = True  #408 (line in Coconut source)
                        if _coconut_match_check_5:  #408 (line in Coconut source)
                            sig = _coconut_match_set_name_sig  #408 (line in Coconut source)
                            exp = _coconut_match_set_name_exp  #408 (line in Coconut source)
                        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #408 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'series(_FloatParts), (def ((sig, exp)) => sig % 2 == 1 or sig == exp == 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #408 (line in Coconut source)
                        if _coconut_match_check_5 is False:  #408 (line in Coconut source)
                            raise _coconut_FunctionMatchError('series(_FloatParts), (def ((sig, exp)) => sig % 2 == 1 or sig == exp == 0)', _coconut_match_args)  #408 (line in Coconut source)
                        return sig % 2 == 1 or sig == exp == 0  #408 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2),  #407 (line in Coconut source)
                    suchThat(  #405 (line in Coconut source)
                    series(_FloatParts), (((lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))))  #406 (line in Coconut source)

        if not _coconut_match_check_3:  #408 (line in Coconut source)
            if TYPE_CHECKING:  #408 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #408 (line in Coconut source)
            if _coconut_match_args_len == 3:  #408 (line in Coconut source)
                if _coconut_match_args[0] == str:  #408 (line in Coconut source)
                    if not _coconut_match_kwargs:  #408 (line in Coconut source)
                        _coconut_match_check_3 = True  #408 (line in Coconut source)
            if _coconut_match_check_3:  #408 (line in Coconut source)

                return _coconut_tail_call_of((fmap))("".join, series(T.List[Char]))  #408 (line in Coconut source)

        if not _coconut_match_check_3:  #409 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #409 (line in Coconut source)
            if TYPE_CHECKING:  #409 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #409 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #409 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #409 (line in Coconut source)
                origin = _coconut_sentinel  #409 (line in Coconut source)
                tp = _coconut_sentinel  #409 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #409 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #409 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #409 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_6  #409 (line in Coconut source)
                if not _coconut_match_kwargs:  #409 (line in Coconut source)
                    _coconut_match_check_3 = True  #409 (line in Coconut source)
            if _coconut_match_check_3:  #409 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #409 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #409 (line in Coconut source)
                if origin is type(None) or tp is None:  #409 (line in Coconut source)

                    return _coconut_tail_call_of(pure_)(None)  #409 (line in Coconut source)
                else:  #409 (line in Coconut source)
                    _coconut_match_check_3 = False  #409 (line in Coconut source)

        if not _coconut_match_check_3:  #410 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #410 (line in Coconut source)
            if TYPE_CHECKING:  #410 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #410 (line in Coconut source)
            if _coconut_match_args_len == 3:  #410 (line in Coconut source)
                if _coconut_match_args[0] == Void:  #410 (line in Coconut source)
                    if not _coconut_match_kwargs:  #410 (line in Coconut source)
                        _coconut_match_check_3 = True  #410 (line in Coconut source)
            if _coconut_match_check_3:  #410 (line in Coconut source)

                return _none  #410 (line in Coconut source)

        if not _coconut_match_check_3:  #411 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #411 (line in Coconut source)
            if TYPE_CHECKING:  #411 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #411 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #411 (line in Coconut source)
                args = _coconut_sentinel  #411 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #411 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #411 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #411 (line in Coconut source)
                    if not _coconut_match_kwargs:  #411 (line in Coconut source)
                        _coconut_match_check_3 = True  #411 (line in Coconut source)
            if _coconut_match_check_3:  #411 (line in Coconut source)
                args = _coconut_match_set_name_args  #411 (line in Coconut source)

                return _coconut_tail_call_of(_either_of)((series(arg) for arg in args))  #411 (line in Coconut source)

        if not _coconut_match_check_3:  #412 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #412 (line in Coconut source)
            if TYPE_CHECKING:  #412 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #412 (line in Coconut source)
                _coconut_match_set_name_elem_tp = _coconut_sentinel  #412 (line in Coconut source)
                elem_tp = _coconut_sentinel  #412 (line in Coconut source)
            if _coconut_match_args_len == 3:  #412 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #412 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #412 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2) and (_coconut_match_temp_7[1] == Ellipsis):  #412 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_7[0]  #412 (line in Coconut source)
                        if not _coconut_match_kwargs:  #412 (line in Coconut source)
                            _coconut_match_check_3 = True  #412 (line in Coconut source)
            if _coconut_match_check_3:  #412 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #412 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #412 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _series_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #412 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, series(T.List[elem_tp]))  #412 (line in Coconut source)

        if not _coconut_match_check_3:  #413 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #413 (line in Coconut source)
            if TYPE_CHECKING:  #413 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #413 (line in Coconut source)
            if _coconut_match_args_len == 3:  #413 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #413 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #413 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 0):  #413 (line in Coconut source)
                        if not _coconut_match_kwargs:  #413 (line in Coconut source)
                            _coconut_match_check_3 = True  #413 (line in Coconut source)
            if _coconut_match_check_3:  #413 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #413 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _series_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #413 (line in Coconut source)

                return _coconut_tail_call_of(pure_)(())  #413 (line in Coconut source)

        if not _coconut_match_check_3:  #414 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #414 (line in Coconut source)
            if TYPE_CHECKING:  #414 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #414 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #414 (line in Coconut source)
                args = _coconut_sentinel  #414 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #414 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #414 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #414 (line in Coconut source)
                    if not _coconut_match_kwargs:  #414 (line in Coconut source)
                        _coconut_match_check_3 = True  #414 (line in Coconut source)
            if _coconut_match_check_3:  #414 (line in Coconut source)
                args = _coconut_match_set_name_args  #414 (line in Coconut source)

                return _coconut_tail_call_of(cons)(lambda *xs: xs, *args)  #414 (line in Coconut source)

        if not _coconut_match_check_3:  #415 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #415 (line in Coconut source)
            if TYPE_CHECKING:  #415 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #415 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #415 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #415 (line in Coconut source)
                origin = _coconut_sentinel  #415 (line in Coconut source)
                args = _coconut_sentinel  #415 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #415 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #415 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #415 (line in Coconut source)
                if not _coconut_match_kwargs:  #415 (line in Coconut source)
                    _coconut_match_check_3 = True  #415 (line in Coconut source)
            if _coconut_match_check_3:  #415 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #415 (line in Coconut source)
                args = _coconut_match_set_name_args  #415 (line in Coconut source)
                if origin in (_builtins.list, _abc.Sequence, _abc.Iterable):  #415 (line in Coconut source)

                    _coconut_where_elem_tp_0 = args[0] if args else int  #417 (line in Coconut source)
                    return cons0([]) | cons(lambda x, xs: [x, *xs], _coconut_where_elem_tp_0, T.List[_coconut_where_elem_tp_0])  #416 (line in Coconut source)

                else:  #415 (line in Coconut source)
                    _coconut_match_check_3 = False  #415 (line in Coconut source)

        if not _coconut_match_check_3:  #418 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #418 (line in Coconut source)
            if TYPE_CHECKING:  #418 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #418 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #418 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #418 (line in Coconut source)
                origin = _coconut_sentinel  #418 (line in Coconut source)
                args = _coconut_sentinel  #418 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #418 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #418 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #418 (line in Coconut source)
                if not _coconut_match_kwargs:  #418 (line in Coconut source)
                    _coconut_match_check_3 = True  #418 (line in Coconut source)
            if _coconut_match_check_3:  #418 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #418 (line in Coconut source)
                args = _coconut_match_set_name_args  #418 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #418 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(  #419 (line in Coconut source)
                        origin if origin in (frozenset, set) else frozenset,  #420 (line in Coconut source)
                        suchThat(series(T.List[args[0] if args else int]), _shown_ascending))  #419 (line in Coconut source)
                else:  #418 (line in Coconut source)
                    _coconut_match_check_3 = False  #418 (line in Coconut source)

        if not _coconut_match_check_3:  #422 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #422 (line in Coconut source)
            if TYPE_CHECKING:  #422 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #422 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #422 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #422 (line in Coconut source)
                origin = _coconut_sentinel  #422 (line in Coconut source)
                args = _coconut_sentinel  #422 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #422 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #422 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #422 (line in Coconut source)
                if not _coconut_match_kwargs:  #422 (line in Coconut source)
                    _coconut_match_check_3 = True  #422 (line in Coconut source)
            if _coconut_match_check_3:  #422 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #422 (line in Coconut source)
                args = _coconut_match_set_name_args  #422 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #422 (line in Coconut source)

                    _coconut_where_pair_0 = T.Tuple[args if args else (int, int)]  #424 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(dict, suchThat(series(T.List[_coconut_where_pair_0]), lambda pairs: _shown_ascending((k for k, _ in pairs))))  #423 (line in Coconut source)

                else:  #422 (line in Coconut source)
                    _coconut_match_check_3 = False  #422 (line in Coconut source)

        if not _coconut_match_check_3:  #425 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #425 (line in Coconut source)
            if TYPE_CHECKING:  #425 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #425 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #425 (line in Coconut source)
                args = _coconut_sentinel  #425 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #425 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #425 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #425 (line in Coconut source)
                    if not _coconut_match_kwargs:  #425 (line in Coconut source)
                        _coconut_match_check_3 = True  #425 (line in Coconut source)
            if _coconut_match_check_3:  #425 (line in Coconut source)
                args = _coconut_match_set_name_args  #425 (line in Coconut source)

                _coconut_where_params_0, _coconut_where_result_0 = _signature(args)  #427 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda func: Fn(func, _coconut_where_params_0), _functions(_coconut_where_params_0, series(_coconut_where_result_0)))  #426 (line in Coconut source)


        if not _coconut_match_check_3:  #428 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #428 (line in Coconut source)
            if TYPE_CHECKING:  #428 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #428 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #428 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #428 (line in Coconut source)
                origin = _coconut_sentinel  #428 (line in Coconut source)
                args = _coconut_sentinel  #428 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #428 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #428 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #428 (line in Coconut source)
                if not _coconut_match_kwargs:  #428 (line in Coconut source)
                    _coconut_match_check_3 = True  #428 (line in Coconut source)
            if _coconut_match_check_3:  #428 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #428 (line in Coconut source)
                args = _coconut_match_set_name_args  #428 (line in Coconut source)
                if (hasattr)(origin, "_fields") and issubclass(origin, Newtype):  #428 (line in Coconut source)

                    return _coconut_tail_call_of(newtypeCons)(origin, ((_builtins.list)(field_types(origin, args, origin).values()))[0])  #429 (line in Coconut source)
                else:  #428 (line in Coconut source)
                    _coconut_match_check_3 = False  #428 (line in Coconut source)

        if not _coconut_match_check_3:  #430 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #430 (line in Coconut source)
            if TYPE_CHECKING:  #430 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #430 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #430 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #430 (line in Coconut source)
                origin = _coconut_sentinel  #430 (line in Coconut source)
                args = _coconut_sentinel  #430 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #430 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #430 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #430 (line in Coconut source)
                if not _coconut_match_kwargs:  #430 (line in Coconut source)
                    _coconut_match_check_3 = True  #430 (line in Coconut source)
            if _coconut_match_check_3:  #430 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #430 (line in Coconut source)
                args = _coconut_match_set_name_args  #430 (line in Coconut source)
                if (isinstance)(origin, type) and _union_variants(origin):  #430 (line in Coconut source)

                    return _coconut_tail_call_of(_either_of)((_constructor(cls, args, origin) for cls in _union_variants(origin)))  #431 (line in Coconut source)
                else:  #430 (line in Coconut source)
                    _coconut_match_check_3 = False  #430 (line in Coconut source)

        if not _coconut_match_check_3:  #432 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #432 (line in Coconut source)
            if TYPE_CHECKING:  #432 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #432 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #432 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #432 (line in Coconut source)
                origin = _coconut_sentinel  #432 (line in Coconut source)
                args = _coconut_sentinel  #432 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #432 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #432 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #432 (line in Coconut source)
                if not _coconut_match_kwargs:  #432 (line in Coconut source)
                    _coconut_match_check_3 = True  #432 (line in Coconut source)
            if _coconut_match_check_3:  #432 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #432 (line in Coconut source)
                args = _coconut_match_set_name_args  #432 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #432 (line in Coconut source)

                    return _coconut_tail_call_of(_constructor)(origin, args, origin)  #432 (line in Coconut source)
                else:  #432 (line in Coconut source)
                    _coconut_match_check_3 = False  #432 (line in Coconut source)

        if not _coconut_match_check_3:  #433 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #433 (line in Coconut source)
            if TYPE_CHECKING:  #433 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #433 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #433 (line in Coconut source)
                tp = _coconut_sentinel  #433 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #433 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #433 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #433 (line in Coconut source)
                if not _coconut_match_kwargs:  #433 (line in Coconut source)
                    _coconut_match_check_3 = True  #433 (line in Coconut source)
            if _coconut_match_check_3:  #433 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #433 (line in Coconut source)

                raise TypeError("no Serial instance for " + repr(tp))  #434 (line in Coconut source)


# Functions:



        if _coconut_match_check_3 is False:  #398 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _series_as:', _coconut_match_args)  #398 (line in Coconut source)




if TYPE_CHECKING:  #440 (line in Coconut source)
    def _signature(args: T.Tuple[T.Any, ...]) -> (_coconut.typing.Tuple[T.List[T.Any], T.Any]):  #440 (line in Coconut source)
        """The types of a function's parameters, and its result."""  #440 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #440 (line in Coconut source)
else:  #440 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": 'T.Tuple[T.Any, ...]', "return": '(_coconut.typing.Tuple[T.List[T.Any], T.Any])'})  #440 (line in Coconut source)
    def _signature(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #440 (line in Coconut source)
        """The types of a function's parameters, and its result."""  #440 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #440 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #440 (line in Coconut source)

        if TYPE_CHECKING:  #440 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #440 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #440 (line in Coconut source)
        if not _coconut_match_check_6:  #443 (line in Coconut source)
            if TYPE_CHECKING:  #443 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_sentinel  #443 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #443 (line in Coconut source)
                params = _coconut_sentinel  #443 (line in Coconut source)
                result = _coconut_sentinel  #443 (line in Coconut source)
            if _coconut_match_args_len == 1:  #443 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #443 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2) and ((isinstance)(_coconut_match_temp_10[0], _builtins.list)):  #443 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_10[0]  #443 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_10[1]  #443 (line in Coconut source)
                    if not _coconut_match_kwargs:  #443 (line in Coconut source)
                        _coconut_match_check_6 = True  #443 (line in Coconut source)
            if _coconut_match_check_6:  #443 (line in Coconut source)
                params = _coconut_match_set_name_params  #443 (line in Coconut source)
                result = _coconut_match_set_name_result  #443 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #443 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _signature:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #443 (line in Coconut source)

                return (params, result)  #443 (line in Coconut source)

        if not _coconut_match_check_6:  #444 (line in Coconut source)
            if TYPE_CHECKING:  #444 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #444 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #444 (line in Coconut source)
                result = _coconut_sentinel  #444 (line in Coconut source)
            if _coconut_match_args_len == 1:  #444 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #444 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #444 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_11[1]  #444 (line in Coconut source)
                    if not _coconut_match_kwargs:  #444 (line in Coconut source)
                        _coconut_match_check_6 = True  #444 (line in Coconut source)
            if _coconut_match_check_6:  #444 (line in Coconut source)
                result = _coconut_match_set_name_result  #444 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #444 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _signature:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #444 (line in Coconut source)

                return ([], result)  #444 (line in Coconut source)

        if not _coconut_match_check_6:  #445 (line in Coconut source)
            if TYPE_CHECKING:  #445 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #445 (line in Coconut source)
            if _coconut_match_args_len == 1:  #445 (line in Coconut source)
                if not _coconut_match_kwargs:  #445 (line in Coconut source)
                    _coconut_match_check_6 = True  #445 (line in Coconut source)
            if _coconut_match_check_6:  #445 (line in Coconut source)

                return ([int,], int)  #445 (line in Coconut source)



        if _coconut_match_check_6 is False:  #440 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _signature:', _coconut_match_args)  #440 (line in Coconut source)




def _functions(params: _coconut.typing.Iterable[T.Any], results: Series) -> Series:  #448 (line in Coconut source)
    """Functions that take the params one at a time."""  #449 (line in Coconut source)
    return reduce(lambda found, tp: coseries(tp, found), reversed(tuple(params)), results)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_functions)  #448 (line in Coconut source)


def _call(func: T.Any, args: _coconut.typing.Iterable[T.Any]) -> T.Any:  #453 (line in Coconut source)
    """func's result, given its arguments one at a time."""  #454 (line in Coconut source)
    return reduce(lambda f, x: f(x), args, func)  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #453 (line in Coconut source)


class Fn():  #458 (line in Coconut source)
    """
    A function from a series: what series((A, B) -> C) gives. It's called
    like any other, and shown by what it does to the first values of its
    parameters' types: {True->False;False->True}.
    """  #463 (line in Coconut source)

    def __init__(self, func: T.Any, params: T.List[T.Any]) -> None:  #465 (line in Coconut source)
        self._func = func  # NOQA (setting a field)  #466 (line in Coconut source)
        self._params = params  # NOQA (setting a field)  #467 (line in Coconut source)


    @_coconut_tco  #469 (line in Coconut source)
    def __call__(self, *args: T.Any) -> T.Any:  #469 (line in Coconut source)
        return _coconut_tail_call_of(_call)(self._func, args[:len(self._params)])  #469 (line in Coconut source)


    @_coconut_tco  #471 (line in Coconut source)
    def __show__(self) -> str:  #471 (line in Coconut source)
        return _coconut_tail_call_of(_show_function)(self._func, self._params)  #471 (line in Coconut source)


    @_coconut_tco  #473 (line in Coconut source)
    def __repr__(self) -> str:  #473 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #473 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #473 (line in Coconut source)

if TYPE_CHECKING:  #476 (line in Coconut source)
    @_coconut_tco  #476 (line in Coconut source)
    def _show_function(func: T.Any, params: T.List[T.Any]) -> str:  #476 (line in Coconut source)
        """Up to 20 of a function's results, on one line if they fit there."""  #476 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #476 (line in Coconut source)
else:  #476 (line in Coconut source)
    @_coconut_tco  #476 (line in Coconut source)
    @_coconut_match_params('2 func, params', {"func": 'T.Any', "params": 'T.List[T.Any]', "return": 'str'})  #477 (line in Coconut source)
    def _show_function(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #476 (line in Coconut source)
        """Up to 20 of a function's results, on one line if they fit there."""  #476 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #476 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #476 (line in Coconut source)

        if TYPE_CHECKING:  #476 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #476 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #476 (line in Coconut source)
        if not _coconut_match_check_7:  #479 (line in Coconut source)
            if TYPE_CHECKING:  #479 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #479 (line in Coconut source)
                value = _coconut_sentinel  #479 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("value" not in _coconut_match_kwargs):  #479 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_args[0]  #479 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #479 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 0):  #479 (line in Coconut source)
                    if not _coconut_match_kwargs:  #479 (line in Coconut source)
                        _coconut_match_check_7 = True  #479 (line in Coconut source)
            if _coconut_match_check_7:  #479 (line in Coconut source)
                value = _coconut_match_set_name_value  #479 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #479 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_function:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #479 (line in Coconut source)

                return _coconut_tail_call_of(show)(value)  #479 (line in Coconut source)

        if not _coconut_match_check_7:  #480 (line in Coconut source)
            if TYPE_CHECKING:  #480 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #480 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #480 (line in Coconut source)
                _coconut_match_set_name_param = _coconut_sentinel  #480 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #480 (line in Coconut source)
                func = _coconut_sentinel  #480 (line in Coconut source)
                param = _coconut_sentinel  #480 (line in Coconut source)
                rest = _coconut_sentinel  #480 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #480 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #480 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #480 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) >= 1):  #480 (line in Coconut source)
                    _coconut_match_set_name_param = _coconut_match_temp_13[0]  #480 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut.list(_coconut_match_temp_13)[1:]  #480 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_14  #480 (line in Coconut source)
                    if not _coconut_match_kwargs:  #480 (line in Coconut source)
                        _coconut_match_check_7 = True  #480 (line in Coconut source)
            if _coconut_match_check_7:  #480 (line in Coconut source)
                func = _coconut_match_set_name_func  #480 (line in Coconut source)
                param = _coconut_match_set_name_param  #480 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #480 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #480 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_function:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #480 (line in Coconut source)

                _coconut_where_rows_0 = [  #484 (line in Coconut source)
                    (show(x), _show_function(func(x), rest)) for x in observeMany(20, runSeries(3, series(param)))]  #485 (line in Coconut source)
                _coconut_where_flat_0 = not any(("\n" in x + y for x, y in _coconut_where_rows_0))  #487 (line in Coconut source)
                _coconut_where_short_0 = _coconut_where_flat_0 and sum((len(x) + len(y) + 3 for x, y in _coconut_where_rows_0)) < 80  #488 (line in Coconut source)


                return ("{" + ";".join((f"{x}->{y}" for x, y in _coconut_where_rows_0)) + "}" if  #481 (line in Coconut source)
                    _coconut_where_short_0 else "".join((f"{x}->\n" + "".join((f"  {line}\n" for line in y.splitlines())) for x, y in _coconut_where_rows_0)))  #482 (line in Coconut source)


        if _coconut_match_check_7 is False:  #476 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_function:', _coconut_match_args)  #476 (line in Coconut source)




def coseries(tp: T.Any, rs: Series) -> Series[_coconut.typing.Callable[[T.Any], T.Any]]:  #491 (line in Coconut source)
    """
    coseries :: CoSerial m a => Series m b -> Series m (a->b)
    -- the functions from tp whose results are from rs
    """  #495 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #497 (line in Coconut source)


#: genericCoseries :: (Monad m, Generic a, GCoSerial m (Rep a)) => Series m b -> Series m (a->b)
    return Series(lambda d: delay(lambda: runSeries(d, _coseries_as(_coconut_where_origin_1, _coconut_where_args_1, tp, rs))))  #496 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(coseries)  #491 (line in Coconut source)


genericCoseries = coseries  #501 (line in Coconut source)


class _Case(_coconut.typing.NamedTuple("_Case", [("matches", '_coconut.typing.Callable[[T.Any], bool]'), ("fields", '_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]'), ("types", '_coconut.typing.Iterable[T.Any]')])):  #504 (line in Coconut source)
    """One kind of value: how to tell, and its fields and their types."""  #505 (line in Coconut source)


    __slots__ = ()  #504 (line in Coconut source)
    _coconut_is_data = True  #504 (line in Coconut source)
    __match_args__ = ('matches', 'fields', 'types')  #504 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #504 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #504 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #504 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #504 (line in Coconut source)
    def __eq__(self, other):  #504 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #504 (line in Coconut source)
    def __hash__(self):  #504 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #504 (line in Coconut source)
    if not TYPE_CHECKING:  #504 (line in Coconut source)
        matches: _coconut.typing.Callable[[T.Any], bool]  #504 (line in Coconut source)
        fields: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]  #504 (line in Coconut source)
        types: _coconut.typing.Iterable[T.Any]  #504 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #504 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #504 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #504 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #504 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #504 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matches, fields, types,) = _coconut.data_field_getters(3)  #504 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #504 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matches', 'fields', 'types'))  #504 (line in Coconut source)

@_coconut_tco  #508 (line in Coconut source)
def _by_case(rs: Series, *cases: _Case) -> Series:  #508 (line in Coconut source)
    """The functions that do a different thing for each kind of value."""  #509 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda funcs: lambda x: _choose(cases, funcs, x), reduce(  #510 (line in Coconut source)
        lambda found, kind: (_coconut_op_U3e_U3e_U2d)(found, (lambda funcs: (fmap)(lambda func: (*funcs, func), alts(rs, *kind.types)))),  #511 (line in Coconut source)
        cases,  #512 (line in Coconut source)
        pure_(())))  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_case)  #508 (line in Coconut source)


def _choose(cases: _coconut.typing.Iterable[_Case], funcs: _coconut.typing.Iterable[T.Any], x: T.Any) -> T.Any:  #517 (line in Coconut source)
    return next((_call(func, kind.fields(x)) for kind, func in zip(cases, funcs) if kind.matches(x)))  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  #517 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def _via(rs: Series, tp: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Series:  #521 (line in Coconut source)
    """The functions of what func gives, whose type is tp."""  #522 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda on_result: _coconut_base_compose(func, (on_result, 0, False)), coseries(tp, rs))  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_via)  #521 (line in Coconut source)


@_coconut_tco  #526 (line in Coconut source)
def _product(rs: Series, fields: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], types: _coconut.typing.Iterable[T.Any]) -> Series:  #526 (line in Coconut source)
    return _coconut_tail_call_of(_by_case)(rs, _Case(const(True), fields, types))  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_product)  #526 (line in Coconut source)


def _constructor_case(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> _Case:  #530 (line in Coconut source)
    return _Case(_coconut_complex_partial(isinstance, {1: cls}, 2, ()), _fields_of, field_types(cls, args, owner).values())  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor_case)  #530 (line in Coconut source)


def _fields_of(x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #534 (line in Coconut source)
    return (getattr(x, name) for name in x._fields)  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields_of)  #534 (line in Coconut source)


def _list_cases(elem_tp: T.Any) -> (_coconut.typing.Tuple[_Case, _Case]):  #537 (line in Coconut source)
    return (_Case((_coconut.operator.not_), lambda _: (), ()),  #538 (line in Coconut source)
        _Case(bool, lambda xs: (xs[0], xs[1:]), (elem_tp, T.List[elem_tp])))  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_cases)  #537 (line in Coconut source)


if TYPE_CHECKING:  #543 (line in Coconut source)
    @_coconut_tco  #543 (line in Coconut source)
    def _coseries_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, rs: Series) -> Series:  #543 (line in Coconut source)
        """coseries, given tp's origin and args."""  #543 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #543 (line in Coconut source)
else:  #543 (line in Coconut source)
    @_coconut_tco  #543 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, rs', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "rs": 'Series', "return": 'Series'})  #544 (line in Coconut source)
    def _coseries_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #543 (line in Coconut source)
        """coseries, given tp's origin and args."""  #543 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #543 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #543 (line in Coconut source)

        if TYPE_CHECKING:  #543 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #543 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #543 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #543 (line in Coconut source)
        if not _coconut_match_check_8:  #546 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #546 (line in Coconut source)
            if TYPE_CHECKING:  #546 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #546 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #546 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #546 (line in Coconut source)
                origin = _coconut_sentinel  #546 (line in Coconut source)
                args = _coconut_sentinel  #546 (line in Coconut source)
                rs = _coconut_sentinel  #546 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #546 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #546 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #546 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #546 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_15  #546 (line in Coconut source)
                if not _coconut_match_kwargs:  #546 (line in Coconut source)
                    _coconut_match_check_8 = True  #546 (line in Coconut source)
            if _coconut_match_check_8:  #546 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #546 (line in Coconut source)
                args = _coconut_match_set_name_args  #546 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #546 (line in Coconut source)
                if (defines)(origin, "__coseries__"):  #546 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__coseries__"))(rs, *args)  #546 (line in Coconut source)
                else:  #546 (line in Coconut source)
                    _coconut_match_check_8 = False  #546 (line in Coconut source)

        if not _coconut_match_check_8:  #547 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #547 (line in Coconut source)
            if TYPE_CHECKING:  #547 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #547 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #547 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #547 (line in Coconut source)
                origin = _coconut_sentinel  #547 (line in Coconut source)
                rs = _coconut_sentinel  #547 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #547 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #547 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #547 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_16  #547 (line in Coconut source)
                if not _coconut_match_kwargs:  #547 (line in Coconut source)
                    _coconut_match_check_8 = True  #547 (line in Coconut source)
            if _coconut_match_check_8:  #547 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #547 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #547 (line in Coconut source)
                if origin is T.Any or origin is int:  #547 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(  #547 (line in Coconut source)
                        rs,  #548 (line in Coconut source)
                        _Case((_coconut_complex_partial(_coconut.operator.eq, {1: 0}, 2, ())), lambda _: (), ()),  #549 (line in Coconut source)
                        _Case((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), lambda n: (n - 1,), (Natural,)),  #550 (line in Coconut source)
                        _Case((_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ())), lambda n: (-n - 1,), (Natural,)))  #551 (line in Coconut source)
                else:  #547 (line in Coconut source)
                    _coconut_match_check_8 = False  #547 (line in Coconut source)

        if not _coconut_match_check_8:  #553 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #553 (line in Coconut source)
            if TYPE_CHECKING:  #553 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #553 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #553 (line in Coconut source)
                rs = _coconut_sentinel  #553 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #553 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #553 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #553 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_17  #553 (line in Coconut source)
                    if not _coconut_match_kwargs:  #553 (line in Coconut source)
                        _coconut_match_check_8 = True  #553 (line in Coconut source)
            if _coconut_match_check_8:  #553 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #553 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(rs, _Case(bool, lambda _: (), ()), _Case((_coconut.operator.not_), lambda _: (), ()))  #553 (line in Coconut source)

        if not _coconut_match_check_8:  #554 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #554 (line in Coconut source)
            if TYPE_CHECKING:  #554 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #554 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #554 (line in Coconut source)
                rs = _coconut_sentinel  #554 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #554 (line in Coconut source)
                if _coconut_match_args[0] == float:  #554 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #554 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_18  #554 (line in Coconut source)
                    if not _coconut_match_kwargs:  #554 (line in Coconut source)
                        _coconut_match_check_8 = True  #554 (line in Coconut source)
            if _coconut_match_check_8:  #554 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #554 (line in Coconut source)

                return _coconut_tail_call_of(_via)(rs, _FloatParts, _float_parts)  #554 (line in Coconut source)

        if not _coconut_match_check_8:  #555 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #555 (line in Coconut source)
            if TYPE_CHECKING:  #555 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #555 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #555 (line in Coconut source)
                rs = _coconut_sentinel  #555 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #555 (line in Coconut source)
                if _coconut_match_args[0] == str:  #555 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #555 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_19  #555 (line in Coconut source)
                    if not _coconut_match_kwargs:  #555 (line in Coconut source)
                        _coconut_match_check_8 = True  #555 (line in Coconut source)
            if _coconut_match_check_8:  #555 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #555 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(rs, *_list_cases(Char))  #555 (line in Coconut source)

        if not _coconut_match_check_8:  #556 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #556 (line in Coconut source)
            if TYPE_CHECKING:  #556 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #556 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #556 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #556 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #556 (line in Coconut source)
                origin = _coconut_sentinel  #556 (line in Coconut source)
                tp = _coconut_sentinel  #556 (line in Coconut source)
                rs = _coconut_sentinel  #556 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #556 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #556 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #556 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #556 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_20  #556 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_21  #556 (line in Coconut source)
                if not _coconut_match_kwargs:  #556 (line in Coconut source)
                    _coconut_match_check_8 = True  #556 (line in Coconut source)
            if _coconut_match_check_8:  #556 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #556 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #556 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #556 (line in Coconut source)
                if origin is type(None) or tp is None:  #556 (line in Coconut source)

                    return _coconut_tail_call_of(constM)(rs)  #556 (line in Coconut source)
                else:  #556 (line in Coconut source)
                    _coconut_match_check_8 = False  #556 (line in Coconut source)

        if not _coconut_match_check_8:  #557 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #557 (line in Coconut source)
            if TYPE_CHECKING:  #557 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #557 (line in Coconut source)
            if _coconut_match_args_len == 4:  #557 (line in Coconut source)
                if _coconut_match_args[0] == Void:  #557 (line in Coconut source)
                    if not _coconut_match_kwargs:  #557 (line in Coconut source)
                        _coconut_match_check_8 = True  #557 (line in Coconut source)
            if _coconut_match_check_8:  #557 (line in Coconut source)

                return _coconut_tail_call_of(pure_)(absurd)  #557 (line in Coconut source)

        if not _coconut_match_check_8:  #558 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #558 (line in Coconut source)
            if TYPE_CHECKING:  #558 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #558 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #558 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #558 (line in Coconut source)
                args = _coconut_sentinel  #558 (line in Coconut source)
                rs = _coconut_sentinel  #558 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #558 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #558 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #558 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #558 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_22  #558 (line in Coconut source)
                    if not _coconut_match_kwargs:  #558 (line in Coconut source)
                        _coconut_match_check_8 = True  #558 (line in Coconut source)
            if _coconut_match_check_8:  #558 (line in Coconut source)
                args = _coconut_match_set_name_args  #558 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #558 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(rs, *(_Case(_coconut_partial(_matches, arg), lambda x: (x,), (arg,)) for arg in args))  #558 (line in Coconut source)

        if not _coconut_match_check_8:  #559 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #559 (line in Coconut source)
            if TYPE_CHECKING:  #559 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #559 (line in Coconut source)
                _coconut_match_set_name_elem_tp = _coconut_sentinel  #559 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #559 (line in Coconut source)
                elem_tp = _coconut_sentinel  #559 (line in Coconut source)
                rs = _coconut_sentinel  #559 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #559 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #559 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #559 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #559 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 2) and (_coconut_match_temp_23[1] == Ellipsis):  #559 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_23[0]  #559 (line in Coconut source)
                        _coconut_match_set_name_rs = _coconut_match_temp_24  #559 (line in Coconut source)
                        if not _coconut_match_kwargs:  #559 (line in Coconut source)
                            _coconut_match_check_8 = True  #559 (line in Coconut source)
            if _coconut_match_check_8:  #559 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #559 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #559 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #559 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _coseries_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #559 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(rs, *_list_cases(elem_tp))  #559 (line in Coconut source)

        if not _coconut_match_check_8:  #560 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #560 (line in Coconut source)
            if TYPE_CHECKING:  #560 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #560 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #560 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #560 (line in Coconut source)
                args = _coconut_sentinel  #560 (line in Coconut source)
                rs = _coconut_sentinel  #560 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #560 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #560 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #560 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #560 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_25  #560 (line in Coconut source)
                    if not _coconut_match_kwargs:  #560 (line in Coconut source)
                        _coconut_match_check_8 = True  #560 (line in Coconut source)
            if _coconut_match_check_8:  #560 (line in Coconut source)
                args = _coconut_match_set_name_args  #560 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #560 (line in Coconut source)

                return _coconut_tail_call_of(_product)(rs, ident, args)  #560 (line in Coconut source)

        if not _coconut_match_check_8:  #561 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #561 (line in Coconut source)
            if TYPE_CHECKING:  #561 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #561 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #561 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #561 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #561 (line in Coconut source)
                origin = _coconut_sentinel  #561 (line in Coconut source)
                args = _coconut_sentinel  #561 (line in Coconut source)
                rs = _coconut_sentinel  #561 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #561 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #561 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #561 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #561 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_26  #561 (line in Coconut source)
                if not _coconut_match_kwargs:  #561 (line in Coconut source)
                    _coconut_match_check_8 = True  #561 (line in Coconut source)
            if _coconut_match_check_8:  #561 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #561 (line in Coconut source)
                args = _coconut_match_set_name_args  #561 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #561 (line in Coconut source)
                if origin in (_builtins.list, _abc.Sequence, _abc.Iterable):  #561 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(rs, *_list_cases(args[0] if args else int))  #562 (line in Coconut source)
                else:  #561 (line in Coconut source)
                    _coconut_match_check_8 = False  #561 (line in Coconut source)

        if not _coconut_match_check_8:  #563 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #563 (line in Coconut source)
            if TYPE_CHECKING:  #563 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #563 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #563 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #563 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #563 (line in Coconut source)
                origin = _coconut_sentinel  #563 (line in Coconut source)
                args = _coconut_sentinel  #563 (line in Coconut source)
                rs = _coconut_sentinel  #563 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #563 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #563 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #563 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #563 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_27  #563 (line in Coconut source)
                if not _coconut_match_kwargs:  #563 (line in Coconut source)
                    _coconut_match_check_8 = True  #563 (line in Coconut source)
            if _coconut_match_check_8:  #563 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #563 (line in Coconut source)
                args = _coconut_match_set_name_args  #563 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #563 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #563 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(rs, T.List[args[0] if args else int], _coconut_partial(sorted, key=show))  #564 (line in Coconut source)
                else:  #563 (line in Coconut source)
                    _coconut_match_check_8 = False  #563 (line in Coconut source)

        if not _coconut_match_check_8:  #565 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #565 (line in Coconut source)
            if TYPE_CHECKING:  #565 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #565 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #565 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #565 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #565 (line in Coconut source)
                origin = _coconut_sentinel  #565 (line in Coconut source)
                args = _coconut_sentinel  #565 (line in Coconut source)
                rs = _coconut_sentinel  #565 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #565 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #565 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #565 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #565 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_28  #565 (line in Coconut source)
                if not _coconut_match_kwargs:  #565 (line in Coconut source)
                    _coconut_match_check_8 = True  #565 (line in Coconut source)
            if _coconut_match_check_8:  #565 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #565 (line in Coconut source)
                args = _coconut_match_set_name_args  #565 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #565 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #565 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(rs, T.List[T.Tuple[args if args else (int, int)]], _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items")), (_coconut_partial(sorted, key=show), 0, False)))  #566 (line in Coconut source)
                else:  #565 (line in Coconut source)
                    _coconut_match_check_8 = False  #565 (line in Coconut source)

        if not _coconut_match_check_8:  #567 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #567 (line in Coconut source)
            if TYPE_CHECKING:  #567 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #567 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #567 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #567 (line in Coconut source)
                args = _coconut_sentinel  #567 (line in Coconut source)
                rs = _coconut_sentinel  #567 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #567 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #567 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #567 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #567 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_29  #567 (line in Coconut source)
                    if not _coconut_match_kwargs:  #567 (line in Coconut source)
                        _coconut_match_check_8 = True  #567 (line in Coconut source)
            if _coconut_match_check_8:  #567 (line in Coconut source)
                args = _coconut_match_set_name_args  #567 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #567 (line in Coconut source)

                _coconut_where_params_1, _coconut_where_result_1 = _signature(args)  #571 (line in Coconut source)
                return _coconut_tail_call_of((_coconut_op_U3e_U3e_U2d))(_unwound(_values(_coconut_where_params_1)), (lambda xs: (fmap)(  #568 (line in Coconut source)
                    lambda func: lambda f: _call(func, [f(*x) for x in xs]),  #569 (line in Coconut source)
                    _of_results(rs, _coconut_where_result_1, len(xs)))))  #568 (line in Coconut source)


        if not _coconut_match_check_8:  #572 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #572 (line in Coconut source)
            if TYPE_CHECKING:  #572 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #572 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #572 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #572 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #572 (line in Coconut source)
                origin = _coconut_sentinel  #572 (line in Coconut source)
                args = _coconut_sentinel  #572 (line in Coconut source)
                rs = _coconut_sentinel  #572 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #572 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #572 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #572 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #572 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_30  #572 (line in Coconut source)
                if not _coconut_match_kwargs:  #572 (line in Coconut source)
                    _coconut_match_check_8 = True  #572 (line in Coconut source)
            if _coconut_match_check_8:  #572 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #572 (line in Coconut source)
                args = _coconut_match_set_name_args  #572 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #572 (line in Coconut source)
                if (hasattr)(origin, "_fields") and issubclass(origin, Newtype):  #572 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(rs, _builtins.list(field_types(origin, args, origin).values())[0], ((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")))  #573 (line in Coconut source)
                else:  #572 (line in Coconut source)
                    _coconut_match_check_8 = False  #572 (line in Coconut source)

        if not _coconut_match_check_8:  #574 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #574 (line in Coconut source)
            if TYPE_CHECKING:  #574 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #574 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #574 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #574 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #574 (line in Coconut source)
                origin = _coconut_sentinel  #574 (line in Coconut source)
                args = _coconut_sentinel  #574 (line in Coconut source)
                rs = _coconut_sentinel  #574 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #574 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #574 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #574 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #574 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_31  #574 (line in Coconut source)
                if not _coconut_match_kwargs:  #574 (line in Coconut source)
                    _coconut_match_check_8 = True  #574 (line in Coconut source)
            if _coconut_match_check_8:  #574 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #574 (line in Coconut source)
                args = _coconut_match_set_name_args  #574 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #574 (line in Coconut source)
                if (isinstance)(origin, type) and _union_variants(origin):  #574 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(rs, *(_constructor_case(cls, args, origin) for cls in _union_variants(origin)))  #575 (line in Coconut source)
                else:  #574 (line in Coconut source)
                    _coconut_match_check_8 = False  #574 (line in Coconut source)

        if not _coconut_match_check_8:  #576 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #576 (line in Coconut source)
            if TYPE_CHECKING:  #576 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #576 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #576 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #576 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #576 (line in Coconut source)
                origin = _coconut_sentinel  #576 (line in Coconut source)
                args = _coconut_sentinel  #576 (line in Coconut source)
                rs = _coconut_sentinel  #576 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #576 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #576 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #576 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #576 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_32  #576 (line in Coconut source)
                if not _coconut_match_kwargs:  #576 (line in Coconut source)
                    _coconut_match_check_8 = True  #576 (line in Coconut source)
            if _coconut_match_check_8:  #576 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #576 (line in Coconut source)
                args = _coconut_match_set_name_args  #576 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #576 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #576 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(rs, _constructor_case(origin, args, origin))  #576 (line in Coconut source)
                else:  #576 (line in Coconut source)
                    _coconut_match_check_8 = False  #576 (line in Coconut source)

        if not _coconut_match_check_8:  #577 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #577 (line in Coconut source)
            if TYPE_CHECKING:  #577 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #577 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #577 (line in Coconut source)
                tp = _coconut_sentinel  #577 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #577 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #577 (line in Coconut source)
                if not _coconut_match_kwargs:  #577 (line in Coconut source)
                    _coconut_match_check_8 = True  #577 (line in Coconut source)
            if _coconut_match_check_8:  #577 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #577 (line in Coconut source)

                raise TypeError("no CoSerial instance for " + repr(tp))  #578 (line in Coconut source)



        if _coconut_match_check_8 is False:  #543 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _coseries_as:', _coconut_match_args)  #543 (line in Coconut source)




@_coconut_tco  #581 (line in Coconut source)
def _unwound(s: Series) -> Series[T.List[T.Any]]:  #581 (line in Coconut source)
    """All of a series' values at once."""  #582 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(s), _unwound_split)  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwound)  #581 (line in Coconut source)


if TYPE_CHECKING:  #586 (line in Coconut source)
    @_coconut_tco  #586 (line in Coconut source)
    def _unwound_split(split: T.Any) -> Series:  #586 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #586 (line in Coconut source)
else:  #586 (line in Coconut source)
    @_coconut_tco  #586 (line in Coconut source)
    @_coconut_match_params('0 split', {"split": 'T.Any', "return": 'Series'})  #587 (line in Coconut source)
    def _unwound_split(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #586 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #586 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #586 (line in Coconut source)

        if TYPE_CHECKING:  #586 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #586 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #586 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #586 (line in Coconut source)
        if not _coconut_match_check_9:  #588 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #588 (line in Coconut source)
            if TYPE_CHECKING:  #588 (line in Coconut source)
                _coconut_match_set_name_split = _coconut_sentinel  #588 (line in Coconut source)
                split = _coconut_sentinel  #588 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("split" in _coconut_match_kwargs)):  #588 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("split")  #588 (line in Coconut source)
                _coconut_match_set_name_split = _coconut_match_temp_33  #588 (line in Coconut source)
                if not _coconut_match_kwargs:  #588 (line in Coconut source)
                    _coconut_match_check_9 = True  #588 (line in Coconut source)
            if _coconut_match_check_9:  #588 (line in Coconut source)
                split = _coconut_match_set_name_split  #588 (line in Coconut source)
                if split:  #588 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(lambda xs: [split.x[0], *xs], _unwound(split.x[1]))  #588 (line in Coconut source)
                else:  #588 (line in Coconut source)
                    _coconut_match_check_9 = False  #588 (line in Coconut source)

        if not _coconut_match_check_9:  #589 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #589 (line in Coconut source)
            if TYPE_CHECKING:  #589 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #589 (line in Coconut source)
            if _coconut_match_args_len == 1:  #589 (line in Coconut source)
                if not _coconut_match_kwargs:  #589 (line in Coconut source)
                    _coconut_match_check_9 = True  #589 (line in Coconut source)
            if _coconut_match_check_9:  #589 (line in Coconut source)

                return _coconut_tail_call_of(pure_)([])  #589 (line in Coconut source)



        if _coconut_match_check_9 is False:  #586 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unwound_split:', _coconut_match_args)  #586 (line in Coconut source)




@_coconut_tco  #592 (line in Coconut source)
def _of_results(rs: Series, tp: T.Any, n: int) -> Series:  #592 (line in Coconut source)
    """Functions of n results."""  #593 (line in Coconut source)
    if n == 0:  #594 (line in Coconut source)
        return rs  #594 (line in Coconut source)
    return _coconut_tail_call_of(coseries)(tp, _of_results(rs, tp, n - 1))  #594 (line in Coconut source)


# Instances for other modules' types, and the types that say which numbers
# and lists they hold (which are QuickCheck's):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_results)  #592 (line in Coconut source)


def _wrapping(tp: T.Any, wrap: _coconut.typing.Callable[[T.Any], T.Any], pred: _coconut.typing.Callable[[T.Any], bool], get: _coconut.typing.Callable[[T.Any], T.Any]) -> None:  #601 (line in Coconut source)
    @instance(tp)  #602 (line in Coconut source)
    class _Wrapping():  #603 (line in Coconut source)
        @staticmethod  #604 (line in Coconut source)
        @_coconut_tco  #605 (line in Coconut source)
        def __series__(inner: T.Any=int) -> Series:  #605 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(wrap, suchThat(series(inner), pred))  #605 (line in Coconut source)


        @staticmethod  #607 (line in Coconut source)
        @_coconut_tco  #608 (line in Coconut source)
        def __coseries__(rs: Series, inner: T.Any=int) -> Series:  #608 (line in Coconut source)
            return _coconut_tail_call_of(_via)(rs, inner, get)  #608 (line in Coconut source)



        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T, "Series": lambda: Series})  #608 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapping)  #601 (line in Coconut source)


_wrapping(Positive, Positive, (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), ((lambda _coconut_obj: _coconut_obj.getPositive) if TYPE_CHECKING else _coconut.operator.attrgetter("getPositive")))  #611 (line in Coconut source)
_wrapping(NonNegative, NonNegative, (_coconut_complex_partial(_coconut.operator.ge, {1: 0}, 2, ())), ((lambda _coconut_obj: _coconut_obj.getNonNegative) if TYPE_CHECKING else _coconut.operator.attrgetter("getNonNegative")))  #612 (line in Coconut source)
_wrapping(NonZero, NonZero, (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ())), ((lambda _coconut_obj: _coconut_obj.getNonZero) if TYPE_CHECKING else _coconut.operator.attrgetter("getNonZero")))  #613 (line in Coconut source)


@instance(NonEmptyList)  #616 (line in Coconut source)
class _NonEmptyListSerial():  #617 (line in Coconut source)
    @staticmethod  #618 (line in Coconut source)
    @_coconut_tco  #619 (line in Coconut source)
    def __series__(inner: T.Any=int) -> Series:  #619 (line in Coconut source)
        return _coconut_tail_call_of(cons)(lambda x, xs: NonEmptyList([x, *xs]), inner, T.List[inner])  #620 (line in Coconut source)


    @staticmethod  #622 (line in Coconut source)
    @_coconut_tco  #623 (line in Coconut source)
    def __coseries__(rs: Series, inner: T.Any=int) -> Series:  #623 (line in Coconut source)
        return _coconut_tail_call_of(_via)(rs, T.List[inner], ((lambda _coconut_obj: _coconut_obj.getNonEmpty) if TYPE_CHECKING else _coconut.operator.attrgetter("getNonEmpty")))  #623 (line in Coconut source)


#: newtype NonEmpty a = NonEmpty { getNonEmpty :: [a] }

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #623 (line in Coconut source)

NonEmpty = NonEmptyList  #627 (line in Coconut source)


@instance(Natural)  #630 (line in Coconut source)
class _NaturalSerial(Natural):  #631 (line in Coconut source)
    @staticmethod  #632 (line in Coconut source)
    @_coconut_tco  #633 (line in Coconut source)
    def __series__() -> Series:  #633 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Natural, generate(lambda d: range(d + 1)))  #633 (line in Coconut source)


    @staticmethod  #635 (line in Coconut source)
    @_coconut_tco  #636 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #636 (line in Coconut source)
        return _coconut_tail_call_of(_by_case)(rs, _Case((_coconut_complex_partial(_coconut.operator.le, {1: 0}, 2, ())), lambda _: (), ()), _Case((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), lambda n: (n - 1,), (Natural,)))  #637 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #637 (line in Coconut source)

@instance(FixedInt)  #640 (line in Coconut source)
class _FixedIntSerial(FixedInt):  #641 (line in Coconut source)
    @classmethod  #642 (line in Coconut source)
    @_coconut_tco  #643 (line in Coconut source)
    def __series__(cls) -> Series:  #643 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(cls, suchThat(  #644 (line in Coconut source)
            series(int if cls._signed else Natural), lambda n: int(cls.__minBound__()) <= n <= int(cls.__maxBound__())))  #645 (line in Coconut source)


    @classmethod  #648 (line in Coconut source)
    @_coconut_tco  #649 (line in Coconut source)
    def __coseries__(cls, rs: Series) -> Series:  #649 (line in Coconut source)
        return _coconut_tail_call_of(_via)(rs, int if cls._signed else Natural, int)  #649 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #649 (line in Coconut source)

@instance(_Fraction)  #652 (line in Coconut source)
class _FractionSerial(_Fraction):  #653 (line in Coconut source)
    @staticmethod  #654 (line in Coconut source)
    @_coconut_tco  #655 (line in Coconut source)
    def __series__() -> Series:  #655 (line in Coconut source)
        if TYPE_CHECKING:  #655 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(_Fraction(n, d.getPositive)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #655 (line in Coconut source)
        else:  #655 (line in Coconut source)
            @_coconut_tco  #655 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #655 (line in Coconut source)
            def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #655 (line in Coconut source)
                _coconut_match_check_10 = False  #655 (line in Coconut source)
                if TYPE_CHECKING:  #655 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_sentinel  #655 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_sentinel  #655 (line in Coconut source)
                    n = _coconut_sentinel  #655 (line in Coconut source)
                    d = _coconut_sentinel  #655 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #655 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #655 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #655 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #655 (line in Coconut source)
                if _coconut_match_args_len == 1:  #655 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #655 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #655 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_34[0]  #655 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_34[1]  #655 (line in Coconut source)
                        if not _coconut_match_kwargs:  #655 (line in Coconut source)
                            _coconut_match_check_10 = True  #655 (line in Coconut source)
                if _coconut_match_check_10:  #655 (line in Coconut source)
                    n = _coconut_match_set_name_n  #655 (line in Coconut source)
                    d = _coconut_match_set_name_d  #655 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #655 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __series__() -> Series = series(_Ratio) |> fmap$(def ((n, d)) => _Fraction(n, d.getPositive))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #655 (line in Coconut source)
                if _coconut_match_check_10 is False:  #655 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __series__() -> Series = series(_Ratio) |> fmap$(def ((n, d)) => _Fraction(n, d.getPositive))', _coconut_match_args)  #655 (line in Coconut source)
                return _coconut_tail_call_of(_Fraction)(n, d.getPositive)  #655 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(_Fraction(n, d.getPositive)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4), series(_Ratio))  #655 (line in Coconut source)


    @staticmethod  #657 (line in Coconut source)
    @_coconut_tco  #658 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #658 (line in Coconut source)
        return _coconut_tail_call_of(_via)(rs, _Ratio, lambda q: (q.numerator, Positive(q.denominator)))  #658 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #658 (line in Coconut source)

@instance(complex)  #661 (line in Coconut source)
class _ComplexSerial(complex):  #662 (line in Coconut source)
    @staticmethod  #663 (line in Coconut source)
    @_coconut_tco  #664 (line in Coconut source)
    def __series__() -> Series:  #664 (line in Coconut source)
        if TYPE_CHECKING:  #664 (line in Coconut source)
            _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(complex(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #664 (line in Coconut source)
        else:  #664 (line in Coconut source)
            @_coconut_tco  #664 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #664 (line in Coconut source)
            def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #664 (line in Coconut source)
                _coconut_match_check_11 = False  #664 (line in Coconut source)
                if TYPE_CHECKING:  #664 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #664 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #664 (line in Coconut source)
                    x = _coconut_sentinel  #664 (line in Coconut source)
                    y = _coconut_sentinel  #664 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #664 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #664 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #664 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #664 (line in Coconut source)
                if _coconut_match_args_len == 1:  #664 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #664 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2):  #664 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35[0]  #664 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_35[1]  #664 (line in Coconut source)
                        if not _coconut_match_kwargs:  #664 (line in Coconut source)
                            _coconut_match_check_11 = True  #664 (line in Coconut source)
                if _coconut_match_check_11:  #664 (line in Coconut source)
                    x = _coconut_match_set_name_x  #664 (line in Coconut source)
                    y = _coconut_match_set_name_y  #664 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #664 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __series__() -> Series = series(_ComplexParts) |> fmap$(def ((x, y)) => complex(x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #664 (line in Coconut source)
                if _coconut_match_check_11 is False:  #664 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __series__() -> Series = series(_ComplexParts) |> fmap$(def ((x, y)) => complex(x, y))', _coconut_match_args)  #664 (line in Coconut source)
                return _coconut_tail_call_of(complex)(x, y)  #664 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(complex(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5), series(_ComplexParts))  #664 (line in Coconut source)


    @staticmethod  #666 (line in Coconut source)
    @_coconut_tco  #667 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #667 (line in Coconut source)
        return _coconut_tail_call_of(_via)(rs, _ComplexParts, lambda z: (z.real, z.imag))  #667 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #667 (line in Coconut source)

__all__ = [  #670 (line in Coconut source)
    "Series",  #671 (line in Coconut source)
    "asSeries",  #672 (line in Coconut source)
    "runSeries",  #673 (line in Coconut source)
    "list",  #674 (line in Coconut source)
    "listM",  #675 (line in Coconut source)
    "listSeries",  #676 (line in Coconut source)
    "generate",  #677 (line in Coconut source)
    "getDepth",  #678 (line in Coconut source)
    "localDepth",  #679 (line in Coconut source)
    "decDepth",  #680 (line in Coconut source)
    "decDepthChecked",  #681 (line in Coconut source)
    "fixDepth",  #682 (line in Coconut source)
    "limit",  #683 (line in Coconut source)
    "suchThat",  #684 (line in Coconut source)
    "constM",  #685 (line in Coconut source)
    "newtypeCons",  #686 (line in Coconut source)
    "cons",  #687 (line in Coconut source)
    "cons0",  #688 (line in Coconut source)
    "cons1",  #689 (line in Coconut source)
    "cons2",  #690 (line in Coconut source)
    "cons3",  #691 (line in Coconut source)
    "cons4",  #692 (line in Coconut source)
    "cons5",  #693 (line in Coconut source)
    "cons6",  #694 (line in Coconut source)
    "newtypeAlts",  #695 (line in Coconut source)
    "alts",  #696 (line in Coconut source)
    "alts0",  #697 (line in Coconut source)
    "alts1",  #698 (line in Coconut source)
    "alts2",  #699 (line in Coconut source)
    "alts3",  #700 (line in Coconut source)
    "alts4",  #701 (line in Coconut source)
    "alts5",  #702 (line in Coconut source)
    "alts6",  #703 (line in Coconut source)
    "Char",  #704 (line in Coconut source)
    "series",  #705 (line in Coconut source)
    "genericSeries",  #706 (line in Coconut source)
    "Fn",  #707 (line in Coconut source)
    "coseries",  #708 (line in Coconut source)
    "genericCoseries",  #709 (line in Coconut source)
    "Positive",  #710 (line in Coconut source)
    "NonNegative",  #711 (line in Coconut source)
    "NonZero",  #712 (line in Coconut source)
    "NonEmpty", "_coconut_op_U3e_U3e_U2d", "_coconut_op_U3c_U7e_U3e", "_coconut_op_U3e_U3c",  #713 (line in Coconut source)
    "Depth"]  #717 (line in Coconut source)
