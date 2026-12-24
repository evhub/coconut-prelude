#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x20f56e32

# Compiled with Coconut version 3.4.0-post_dev38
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
from prelude.Data.Int import FixedInt  #45 (line in Coconut source)
from prelude.Data.Void import Void  #46 (line in Coconut source)
from prelude.Data.Void import absurd  #46 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #47 (line in Coconut source)
from prelude.Test.QuickCheck import NonEmptyList  #48 (line in Coconut source)
from prelude.Test.QuickCheck import NonNegative  #48 (line in Coconut source)
from prelude.Test.QuickCheck import NonZero  #48 (line in Coconut source)
from prelude.Test.QuickCheck import Positive  #48 (line in Coconut source)
from prelude.Test.QuickCheck import _matches  #48 (line in Coconut source)
from prelude.typevars import TypeForm  #51 (line in Coconut source)
from prelude.util import _union_variants  #52 (line in Coconut source)
from prelude.util import field_types  #52 (line in Coconut source)
from prelude.util import type_parts  #52 (line in Coconut source)


#: type Depth = Int
if TYPE_CHECKING:  #56 (line in Coconut source)
    Depth = _coconut.TypeAliasType("Depth", 'int')  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    Depth = _coconut_type_alias('Depth', 'int', _coconut.globals())  #56 (line in Coconut source)


_mzero: Logic[T.Any] = choose(())  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #61 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def _done(x: _coconut_typevar_A_0) -> Logic[_coconut_typevar_A_0]:  #61 (line in Coconut source)
    return _coconut_tail_call_of(_mzero.__pure__)(x)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_done)  #61 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #64 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #95 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #98 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #101 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #103 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #106 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #108 (line in Coconut source)
if TYPE_CHECKING:  #64 (line in Coconut source)
    class _coconut_data_fields_Series(_coconut.typing.Tuple['_coconut.typing.Callable[[int], Logic[_coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #64 (line in Coconut source)
        __match_args__ = ('unSeries',)  #64 (line in Coconut source)
        def __new__(cls, unSeries: '_coconut.typing.Callable[[int], Logic[_coconut_typevar_A_1]]'):  #64 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def unSeries(self) -> '_coconut.typing.Callable[[int], Logic[_coconut_typevar_A_1]]':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    class _coconut_data_fields_Series(_coconut.typing.NamedTuple("Series", [("unSeries", '_coconut.typing.Callable[[int], Logic[_coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #64 (line in Coconut source)
        __slots__ = ()  #64 (line in Coconut source)
class Series(_coconut_data_fields_Series[_coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #64 (line in Coconut source)
    """
    newtype Series m a
    -- the values for each depth, as a Logic computation, so that a lifted
    --  action can run while they're found
    """  #69 (line in Coconut source)

    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('unSeries',)  #64 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        unSeries: _coconut.typing.Callable[[int], Logic[_coconut_typevar_A_1]]  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSeries,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)

    def __repr__(self) -> str:  #71 (line in Coconut source)
        return "<Series>"  #71 (line in Coconut source)


    @staticmethod  #73 (line in Coconut source)
    def __pure__(x: T.Any) -> Series:  #74 (line in Coconut source)
        return Series(lambda _: _done(x))  #74 (line in Coconut source)


    @staticmethod  #76 (line in Coconut source)
    def __fail__(msg: str) -> Series:  #77 (line in Coconut source)
        return _none  #77 (line in Coconut source)


    @staticmethod  #79 (line in Coconut source)
    def __empty__() -> Series:  #80 (line in Coconut source)
        return _none  #80 (line in Coconut source)


    @staticmethod  #82 (line in Coconut source)
    def __mempty__() -> Series:  #83 (line in Coconut source)
        return _none  #83 (line in Coconut source)


    @staticmethod  #85 (line in Coconut source)
    def __lift__(m: T.Any) -> Series:  #86 (line in Coconut source)
        return Series(lambda _: _mzero.__lift__(m))  #86 (line in Coconut source)


    @staticmethod  #88 (line in Coconut source)
    def __liftIO__(io: T.Any) -> Series:  #89 (line in Coconut source)
        return Series(lambda _: _mzero.__liftIO__(io))  #89 (line in Coconut source)


    def __fmap__(  #91 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> Series[_coconut_typevar_B_0]:  #92 (line in Coconut source)
        return Series(  #91 (line in Coconut source)
            lambda d: (fmap)(func, self.unSeries(d)))  #92 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], Series[_coconut_typevar_B_1]]) -> Series[_coconut_typevar_B_1]:  #95 (line in Coconut source)
        return Series(lambda d: (bind)(self.unSeries(d), (lambda x: runSeries(d, func(x)))))  #96 (line in Coconut source)


    def __alt__(self, other: Series[_coconut_typevar_B_2]) -> Series[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_2]]:  #98 (line in Coconut source)
        return Series(lambda d: self.unSeries(d).__alt__(runSeries(d, other)))  #99 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __mappend__(self, other: Series[_coconut_typevar_B_3]) -> Series[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_3]]:  #101 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #101 (line in Coconut source)


    def __interleave__(self, other: Series[_coconut_typevar_B_4]) -> Series[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_4]]:  #103 (line in Coconut source)
        return Series(lambda d: interleave(self.unSeries(d), runSeries(d, other)))  #104 (line in Coconut source)


    @_coconut_tco  #106 (line in Coconut source)
    def __or__(self, other: Series[_coconut_typevar_B_5]) -> Series[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_5]]:  #106 (line in Coconut source)
        return _coconut_tail_call_of(self.__interleave__)(other)  #106 (line in Coconut source)


    def __fairBind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], Series[_coconut_typevar_B_6]]) -> Series[_coconut_typevar_B_6]:  #108 (line in Coconut source)
        return Series(lambda d: fairBind(self.unSeries(d), lambda x: runSeries(d, func(x))))  #109 (line in Coconut source)


    def __msplit__(self) -> Series:  #111 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                d = _coconut.typing.cast(_coconut.typing.Any, None)  #113 (line in Coconut source)
            else:  #111 (line in Coconut source)
                try: d = _coconut_lambda_locals_0['d'] if 'd' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #111 (line in Coconut source)
                except _coconut.NameError: pass  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((x, Series(lambda _: rest))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #113 (line in Coconut source)
            else:  #111 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #111 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
                    _coconut_match_check_0 = False  #111 (line in Coconut source)
                    if TYPE_CHECKING:  #111 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #111 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_sentinel  #111 (line in Coconut source)
                        x = _coconut_sentinel  #111 (line in Coconut source)
                        rest = _coconut_sentinel  #111 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #111 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #111 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #111 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #111 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #111 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #111 (line in Coconut source)
                            if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                _coconut_match_check_0 = True  #111 (line in Coconut source)
                    if _coconut_match_check_0:  #111 (line in Coconut source)
                        x = _coconut_match_set_name_x  #111 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #111 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #111 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'d => msplit(self.unSeries(d)) |> fmap$(fmap$(def ((x, rest)) => (x, Series(_ => rest))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #111 (line in Coconut source)
                    if _coconut_match_check_0 is False:  #111 (line in Coconut source)
                        raise _coconut_FunctionMatchError('d => msplit(self.unSeries(d)) |> fmap$(fmap$(def ((x, rest)) => (x, Series(_ => rest))))', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
                    return (x, Series(lambda _: rest))  #113 (line in Coconut source)

            return _coconut_lambda_0  #111 (line in Coconut source)
        return Series(  #111 (line in Coconut source)
            lambda d: (fmap)(_coconut_lambda_partial(fmap, ((lambda _coconut_lambda_arg_0: ([((x, Series(lambda _: rest))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: d, ))))), msplit(self.unSeries(d))))  #113 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSeries',))  #111 (line in Coconut source)

_none: Series[T.Any] = Series(lambda _: _mzero)  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def asSeries(s: T.Any) -> Series:  #120 (line in Coconut source)
    """
    asSeries resolves placeholders, like pure(x) and empty, to a Series.
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(s, _none)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asSeries)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def runSeries(depth: Depth, s: T.Any) -> Logic:  #127 (line in Coconut source)
    """
    runSeries :: Depth -> Series m a -> LogicT m a
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(asSeries(s).unSeries)(depth)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSeries)  #127 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def list(depth: Depth, s: Series[_coconut_typevar_A_2]) -> T.List[_coconut_typevar_A_2]:  #134 (line in Coconut source)
    """
    list :: Depth -> Series Identity a -> [a]
    -- the values of a series, up to a depth
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(observeAll)(runSeries(depth, s))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list)  #134 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def listM(depth: Depth, s: Series[T.Any]) -> T.Any:  #142 (line in Coconut source)
    """
    listM :: Applicative m => Depth -> Series m a -> m [a]
    -- list, for a series with actions in it
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(observeAllT)(runSeries(depth, s))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listM)  #142 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def listSeries(depth: Depth, tp: TypeForm[_coconut_typevar_A_3]) -> T.List[_coconut_typevar_A_3]:  #150 (line in Coconut source)
    """
    listSeries :: Serial Identity a => Depth -> [a]
    -- the values of a type, up to a depth
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(list)(depth, series(tp))  #155 (line in Coconut source)


# Making series:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listSeries)  #150 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #161 (line in Coconut source)

def generate(func: _coconut.typing.Callable[[Depth], _coconut.typing.Iterable[_coconut_typevar_A_4]]) -> Series[_coconut_typevar_A_4]:  #161 (line in Coconut source)
    """
    generate :: (Depth -> [a]) -> Series m a
    -- the values for each depth, as a list
    """  #165 (line in Coconut source)
    return Series(lambda d: choose(func(d)))  #166 (line in Coconut source)


#: getDepth :: Series m Depth
if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #161 (line in Coconut source)


getDepth: Series[int] = Series(lambda d: _done(d))  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #173 (line in Coconut source)

def localDepth(func: _coconut.typing.Callable[[Depth], Depth], s: Series[_coconut_typevar_A_5]) -> Series[_coconut_typevar_A_5]:  #173 (line in Coconut source)
    """
    localDepth :: (Depth -> Depth) -> Series m a -> Series m a
    -- s, at another depth
    """  #177 (line in Coconut source)
    return Series(lambda d: runSeries(func(d), s))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localDepth)  #173 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #181 (line in Coconut source)

def decDepth(s: Series[_coconut_typevar_A_6]) -> Series[_coconut_typevar_A_6]:  #181 (line in Coconut source)
    """
    decDepth :: Series m a -> Series m a
    -- s at one less than the depth, or nothing at depth 0
    """  #185 (line in Coconut source)
    return Series(lambda d: runSeries(d - 1, s) if d > 0 else _mzero)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decDepth)  #181 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #189 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #189 (line in Coconut source)

def decDepthChecked(base: Series[_coconut_typevar_A_7], s: Series[_coconut_typevar_B_7]) -> Series[_coconut.typing.Union[_coconut_typevar_A_7, _coconut_typevar_B_7]]:  #189 (line in Coconut source)
    """
    decDepthChecked :: Series m a -> Series m a -> Series m a
    -- s at one less than the depth, or base at depth 0
    """  #193 (line in Coconut source)
    return Series(lambda d: runSeries(d - 1, s) if d > 0 else runSeries(d, base))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decDepthChecked)  #189 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #197 (line in Coconut source)

def fixDepth(s: Series[_coconut_typevar_A_8]) -> Series[Series[_coconut_typevar_A_8]]:  #197 (line in Coconut source)
    """
    fixDepth :: Series m a -> Series m (Series m a)
    -- s at the current depth, whatever depth it's used at
    """  #201 (line in Coconut source)
    return Series(lambda d: _done(localDepth(const(d), s)))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixDepth)  #197 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #205 (line in Coconut source)

def limit(n: int, s: Series[_coconut_typevar_A_9]) -> Series[_coconut_typevar_A_9]:  #205 (line in Coconut source)
    """
    limit :: forall m a . Monad m => Int -> Series m a -> Series m a
    -- the first n values
    """  #209 (line in Coconut source)
    return Series(lambda d: _limit(n, runSeries(d, s)))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limit)  #205 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def _limit(n: int, m: Logic) -> Logic:  #213 (line in Coconut source)
    if n <= 0:  #214 (line in Coconut source)
        return _mzero  #214 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(m), _coconut_partial(_limited, n))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #213 (line in Coconut source)


if TYPE_CHECKING:  #217 (line in Coconut source)
    @_coconut_tco  #217 (line in Coconut source)
    def _limited(n: int, split: T.Any) -> Logic:  #217 (line in Coconut source)

        _coconut_case_split_0 = split  #219 (line in Coconut source)
        if _coconut_case_split_0:  #219 (line in Coconut source)
            return _done(_coconut_case_split_0.x[0]).__alt__(  #219 (line in Coconut source)
                delay(lambda: _limit(n - 1, _coconut_case_split_0.x[1])))  #220 (line in Coconut source)
        return _mzero  #222 (line in Coconut source)


else:  #217 (line in Coconut source)
    @_coconut_tco  #217 (line in Coconut source)
    @_coconut_match_params('0 n, split', {"n": 'int', "split": 'T.Any', "return": 'Logic'})  #218 (line in Coconut source)
    def _limited(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #217 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #217 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #217 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #217 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #217 (line in Coconut source)
        if not _coconut_match_check_1:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("split" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #219 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("split")  #219 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_1  #219 (line in Coconut source)
                _coconut_match_set_name_split = _coconut_match_temp_2  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_1 = True  #219 (line in Coconut source)
            if _coconut_match_check_1:  #219 (line in Coconut source)
                n = _coconut_match_set_name_n  #219 (line in Coconut source)
                split = _coconut_match_set_name_split  #219 (line in Coconut source)
                if split:  #219 (line in Coconut source)

                    return _coconut_tail_call_of(_done(split.x[0]).__alt__)(  #219 (line in Coconut source)
                        delay(lambda: _limit(n - 1, split.x[1])))  #220 (line in Coconut source)
                else:  #219 (line in Coconut source)
                    _coconut_match_check_1 = False  #219 (line in Coconut source)

        if not _coconut_match_check_1:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #222 (line in Coconut source)
            if _coconut_match_args_len == 2:  #222 (line in Coconut source)
                if not _coconut_match_kwargs:  #222 (line in Coconut source)
                    _coconut_match_check_1 = True  #222 (line in Coconut source)
            if _coconut_match_check_1:  #222 (line in Coconut source)

                return _mzero  #222 (line in Coconut source)



        if _coconut_match_check_1 is False:  #217 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _limited:', _coconut_match_args, _coconut_match_kwargs)  #217 (line in Coconut source)




_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #225 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def suchThat(s: Series[_coconut_typevar_A_10], pred: _coconut.typing.Callable[[_coconut_typevar_A_10], bool]) -> Series[_coconut_typevar_A_10]:  #225 (line in Coconut source)
    """
    suchThat :: Series m a -> (a -> Bool) -> Series m a
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of((bind))(asSeries(s), (lambda x: pure_(x) if pred(x) else _none))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThat)  #225 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #232 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def pure_(x: _coconut_typevar_A_11) -> Series[_coconut_typevar_A_11]:  #232 (line in Coconut source)
    return _coconut_tail_call_of(Series.__pure__)(x)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure_)  #232 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def constM(m: T.Any) -> T.Any:  #235 (line in Coconut source)
    """
    constM :: Monad m => m b -> m (a -> b)
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const, m)  #239 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(constM)  #235 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _coconut_op_U3c_U7e_U3e(funcs: T.Any, s: T.Any) -> Series:  #246 (line in Coconut source)
    """
    (<~>) :: Monad m => Series m (a -> b) -> Series m a -> Series m b
    -- a fair ap
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3e_U2d))(asSeries(funcs), (lambda func: (fmap)(func, asSeries(s))))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7e_U3e)  #246 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def _coconut_op_U3e_U3c(s: Series, t: Series) -> Series:  #254 (line in Coconut source)
    """
    (><) :: Monad m => Series m a -> Series m b -> Series m (a,b)
    -- pairs, fairly
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3e_U2d))(s, (lambda x: (fmap)(lambda y: (x, y), asSeries(t))))  #259 (line in Coconut source)


# Constructors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3c)  #254 (line in Coconut source)


def _values(types: _coconut.typing.Iterable[T.Any]) -> Series[T.Tuple[T.Any, ...]]:  #265 (line in Coconut source)
    """A value for each of the types."""  #266 (line in Coconut source)
    return reduce(  #267 (line in Coconut source)
        lambda found, tp: (_coconut_op_U3e_U3e_U2d)(found, (lambda xs: (fmap)(lambda x: (*xs, x), series(tp)))),  #268 (line in Coconut source)
        types,  #269 (line in Coconut source)
        pure_(()))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #265 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def newtypeCons(func: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any) -> Series:  #274 (line in Coconut source)
    """
    newtypeCons :: Serial m a => (a->b) -> Series m b
    -- a constructor that doesn't count towards the depth
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(func, series(tp))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newtypeCons)  #274 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def cons(func: _coconut.typing.Callable[..., T.Any], *types: T.Any) -> Series:  #282 (line in Coconut source)
    """
    cons(func, *types) is what func makes from values of the types, whose
    depth is one more than theirs: Haskell's cons1, cons2, …, which are the
    same function here, and need to be told the types.
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(decDepth)((fmap)(lambda xs: func(*xs), _values(types)))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #282 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #291 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def cons0(x: _coconut_typevar_A_12) -> Series[_coconut_typevar_A_12]:  #291 (line in Coconut source)
    """
    cons0 :: a -> Series m a
    -- one value, at depth 1
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(decDepth)(pure_(x))  #296 (line in Coconut source)


#: cons1 :: Serial m a => (a->b) -> Series m b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons0)  #291 (line in Coconut source)


cons1 = cons  #300 (line in Coconut source)
#: cons2 :: (Serial m a, Serial m b) => (a->b->c) -> Series m c
cons2 = cons  #302 (line in Coconut source)
#: cons3 :: (Serial m a, Serial m b, Serial m c) => (a->b->c->d) -> Series m d
cons3 = cons  #304 (line in Coconut source)
#: cons4 :: (Serial m a, …) => (a->b->c->d->e) -> Series m e
cons4 = cons  #306 (line in Coconut source)
#: cons5 :: (Serial m a, …) => (a->b->c->d->e->f) -> Series m f
cons5 = cons  #308 (line in Coconut source)
#: cons6 :: (Serial m a, …) => (a->b->c->d->e->f->g) -> Series m g
cons6 = cons  #310 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def newtypeAlts(rs: Series, tp: T.Any) -> Series:  #313 (line in Coconut source)
    """
    newtypeAlts :: CoSerial m a => Series m b -> Series m (a->b)
    -- alts for a constructor that doesn't count towards the depth
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(coseries)(tp, rs)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newtypeAlts)  #313 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def alts(rs: Series, *types: T.Any) -> Series:  #321 (line in Coconut source)
    """
    alts(rs, *types) is the functions of a constructor's fields, which have
    the given types, whose results are from rs. They take one argument at a
    time, and at depth 0 they're constants. It's Haskell's alts1, alts2, …
    """  #326 (line in Coconut source)
    if not types:  #327 (line in Coconut source)
        return _coconut_tail_call_of(asSeries)(rs)  #327 (line in Coconut source)
    return _coconut_tail_call_of((bind))(fixDepth(rs), (lambda fixed: decDepthChecked(  #327 (line in Coconut source)
        (fmap)(lambda x: reduce(lambda y, _: const(y), types, x), fixed),  #328 (line in Coconut source)
        _functions(types, fixed))))  #329 (line in Coconut source)


#: alts0 :: Series m a -> Series m a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(alts)  #321 (line in Coconut source)


alts0 = alts  #334 (line in Coconut source)
#: alts1 :: CoSerial m a => Series m b -> Series m (a->b)
alts1 = alts  #336 (line in Coconut source)
#: alts2 :: (CoSerial m a, CoSerial m b) => Series m c -> Series m (a->b->c)
alts2 = alts  #338 (line in Coconut source)
#: alts3 :: (CoSerial m a, …) => Series m d -> Series m (a->b->c->d)
alts3 = alts  #340 (line in Coconut source)
#: alts4 :: (CoSerial m a, …) => Series m e -> Series m (a->b->c->d->e)
alts4 = alts  #342 (line in Coconut source)
#: alts5 :: (CoSerial m a, …) => Series m f -> Series m (a->b->c->d->e->f)
alts5 = alts  #344 (line in Coconut source)
#: alts6 :: (CoSerial m a, …) => Series m g -> Series m (a->b->c->d->e->f->g)
alts6 = alts  #346 (line in Coconut source)


# Types:


class Char(str):  #352 (line in Coconut source)
    """
    type Char
    -- a str of one letter: series(Char) is "a", "b", …, while series(str)
    --  is strs of any length (the values are ordinary strs)
    """  #357 (line in Coconut source)

    @staticmethod  #359 (line in Coconut source)
    @_coconut_tco  #360 (line in Coconut source)
    def __series__() -> Series[str]:  #360 (line in Coconut source)
        return _coconut_tail_call_of(generate)(  #360 (line in Coconut source)
            lambda d: (chr(97 + i) for i in range(min(d + 1, 26))))  #361 (line in Coconut source)


    @staticmethod  #364 (line in Coconut source)
    @_coconut_tco  #365 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #365 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #365 (line in Coconut source)
            lambda func: lambda c: func(ord(c) - 97),  #366 (line in Coconut source)
            coseries(Natural, rs))  #365 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #365 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #365 (line in Coconut source)

if TYPE_CHECKING:  #370 (line in Coconut source)
    _Ratio = _coconut.TypeAliasType("_Ratio", '(_coconut.typing.Tuple[int, Positive[int]])')  # type: _coconut.typing.TypeAlias  #370 (line in Coconut source)
else:  #370 (line in Coconut source)
    _Ratio = _coconut_type_alias('_Ratio', '(_coconut.typing.Tuple[int, Positive[int]])', _coconut.globals())  #370 (line in Coconut source)

if TYPE_CHECKING:  #371 (line in Coconut source)
    _FloatParts = _coconut.TypeAliasType("_FloatParts", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #371 (line in Coconut source)
else:  #371 (line in Coconut source)
    _FloatParts = _coconut_type_alias('_FloatParts', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #371 (line in Coconut source)

if TYPE_CHECKING:  #372 (line in Coconut source)
    _ComplexParts = _coconut.TypeAliasType("_ComplexParts", '(_coconut.typing.Tuple[float, float])')  # type: _coconut.typing.TypeAlias  #372 (line in Coconut source)
else:  #372 (line in Coconut source)
    _ComplexParts = _coconut_type_alias('_ComplexParts', '(_coconut.typing.Tuple[float, float])', _coconut.globals())  #372 (line in Coconut source)



def _float_parts(x: float) -> (_coconut.typing.Tuple[int, int]):  #375 (line in Coconut source)
    """x as an odd number times a power of 2."""  #376 (line in Coconut source)
    _coconut_where_mantissa_0, _coconut_where_exp_0 = _math.frexp(x)  #378 (line in Coconut source)
    _coconut_where_n_0 = int(_coconut_where_mantissa_0 * 2**53)  #379 (line in Coconut source)
    _coconut_where_two_0 = ((_coconut_where_n_0 & -_coconut_where_n_0).bit_length() - 1)  #380 (line in Coconut source)


    return (0, 0) if x == 0 or not _math.isfinite(x) else (_coconut_where_n_0 if _coconut_where_two_0 == 0 else _coconut_where_n_0 >> _coconut_where_two_0, _coconut_where_exp_0 - 53 + _coconut_where_two_0)  #377 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_parts)  #375 (line in Coconut source)


def _shown_ascending(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #383 (line in Coconut source)
    """Whether each of xs comes after the ones before it, so that each set is found in only one order."""  #384 (line in Coconut source)
    _coconut_where_shown_0 = _builtins.list(_builtins.map(show, xs))  #386 (line in Coconut source)


    if TYPE_CHECKING:  #389 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(a < b) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #389 (line in Coconut source)
    else:  #389 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #389 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #389 (line in Coconut source)
            _coconut_match_check_2 = False  #389 (line in Coconut source)
            if TYPE_CHECKING:  #389 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #389 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #389 (line in Coconut source)
                a = _coconut_sentinel  #389 (line in Coconut source)
                b = _coconut_sentinel  #389 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #389 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #389 (line in Coconut source)
            if _coconut_match_args_len == 1:  #389 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #389 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #389 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_3[0]  #389 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_3[1]  #389 (line in Coconut source)
                    if not _coconut_match_kwargs:  #389 (line in Coconut source)
                        _coconut_match_check_2 = True  #389 (line in Coconut source)
            if _coconut_match_check_2:  #389 (line in Coconut source)
                a = _coconut_match_set_name_a  #389 (line in Coconut source)
                b = _coconut_match_set_name_b  #389 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #389 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'shown |> windowsof$(2) |> _builtins.map$(def ((a, b)) => a < b) |> all where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #389 (line in Coconut source)
            if _coconut_match_check_2 is False:  #389 (line in Coconut source)
                raise _coconut_FunctionMatchError('shown |> windowsof$(2) |> _builtins.map$(def ((a, b)) => a < b) |> all where:', _coconut_match_args, _coconut_match_kwargs)  #389 (line in Coconut source)
            return a < b  #389 (line in Coconut source)

    return (all)((_builtins.map)(((lambda _coconut_lambda_arg_0: ([(a < b) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), (windowsof)(2, _coconut_where_shown_0)))  #385 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_ascending)  #383 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #389 (line in Coconut source)

def series(tp: TypeForm[_coconut_typevar_A_13]=int) -> Series[_coconut_typevar_A_13]:  #389 (line in Coconut source)
    """
    series :: Serial m a => Series m a
    -- the values of a type: int, float, bool, str, Char, None, list[a],
    --  tuple[a, b], tuple[a, ...], dict[k, v], frozenset[a], A -> B,
    --  Optional and union types, any class with __series__, or a data type
    --  or union with annotated fields (T.Any gives ints)
    """  #396 (line in Coconut source)
# (a delay keeps a recursive type from unfolding before it has to)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #399 (line in Coconut source)


#: genericSeries :: (Monad m, Generic a, GSerial m (Rep a)) => Series m a
    return Series(lambda d: delay(lambda: runSeries(d, _series_as(_coconut_where_origin_0, _coconut_where_args_0, tp))))  #398 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(series)  #389 (line in Coconut source)


genericSeries = series  #403 (line in Coconut source)


def _either_of(all_series: _coconut.typing.Iterable[Series]) -> Series:  #406 (line in Coconut source)
    """Taking turns, as xs | (ys | (zs | …))."""  #407 (line in Coconut source)
    return reduce(lambda found, s: s | found, reversed(tuple(all_series)))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either_of)  #406 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def _constructor(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> Series:  #411 (line in Coconut source)
    return _coconut_tail_call_of(cons)(cls, *field_types(cls, args, owner).values())  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor)  #411 (line in Coconut source)


if TYPE_CHECKING:  #415 (line in Coconut source)
    @_coconut_tco  #415 (line in Coconut source)
    def _series_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Series:  #415 (line in Coconut source)
        """series, given tp's origin and args."""  #415 (line in Coconut source)

        _coconut_case_origin_0 = origin  #418 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__series__"):  #421 (line in Coconut source)
            return method(_coconut_case_origin_0, "__series__")(*args)  #422 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #423 (line in Coconut source)
        if _coconut_case_origin_1 is T.Any or _coconut_case_origin_1 is int:  #423 (line in Coconut source)
            return generate(lambda d: range(0, -d - 1, -1)) | generate(lambda d: range(1, d + 1))  #424 (line in Coconut source)
        _coconut_case_item_0 = origin  #425 (line in Coconut source)
        if _coconut.bool():  #425 (line in Coconut source)
            return cons0(True) | cons0(False)  #425 (line in Coconut source)
        _coconut_case_item_1 = origin  #426 (line in Coconut source)
        if _coconut.bool():  #428 (line in Coconut source)
            if TYPE_CHECKING:  #429 (line in Coconut source)
                _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #429 (line in Coconut source)
            else:  #429 (line in Coconut source)
                @_coconut_tco  #429 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #429 (line in Coconut source)
                def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #429 (line in Coconut source)
                    _coconut_match_check_3 = False  #429 (line in Coconut source)
                    if TYPE_CHECKING:  #429 (line in Coconut source)
                        _coconut_match_set_name_sig = _coconut_sentinel  #429 (line in Coconut source)
                        _coconut_match_set_name_exp = _coconut_sentinel  #429 (line in Coconut source)
                        sig = _coconut_sentinel  #429 (line in Coconut source)
                        exp = _coconut_sentinel  #429 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #429 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #429 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #429 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[0]  #429 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #429 (line in Coconut source)
                            _coconut_match_set_name_sig = _coconut_match_temp_4[0]  #429 (line in Coconut source)
                            _coconut_match_set_name_exp = _coconut_match_temp_4[1]  #429 (line in Coconut source)
                            if not _coconut_match_kwargs:  #429 (line in Coconut source)
                                _coconut_match_check_3 = True  #429 (line in Coconut source)
                    if _coconut_match_check_3:  #429 (line in Coconut source)
                        sig = _coconut_match_set_name_sig  #429 (line in Coconut source)
                        exp = _coconut_match_set_name_exp  #429 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #429 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \') |> fmap$(def ((sig, exp)) => _math.ldexp(sig, exp))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #429 (line in Coconut source)
                    if _coconut_match_check_3 is False:  #429 (line in Coconut source)
                        raise _coconut_FunctionMatchError(') |> fmap$(def ((sig, exp)) => _math.ldexp(sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #429 (line in Coconut source)
                    return _coconut_tail_call_of(_math.ldexp)(sig, exp)  #429 (line in Coconut source)

            if TYPE_CHECKING:  #429 (line in Coconut source)
                _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #429 (line in Coconut source)
            else:  #429 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #429 (line in Coconut source)
                def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #429 (line in Coconut source)
                    _coconut_match_check_4 = False  #429 (line in Coconut source)
                    if TYPE_CHECKING:  #429 (line in Coconut source)
                        _coconut_match_set_name_sig = _coconut_sentinel  #429 (line in Coconut source)
                        _coconut_match_set_name_exp = _coconut_sentinel  #429 (line in Coconut source)
                        sig = _coconut_sentinel  #429 (line in Coconut source)
                        exp = _coconut_sentinel  #429 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #429 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #429 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #429 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #429 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #429 (line in Coconut source)
                            _coconut_match_set_name_sig = _coconut_match_temp_5[0]  #429 (line in Coconut source)
                            _coconut_match_set_name_exp = _coconut_match_temp_5[1]  #429 (line in Coconut source)
                            if not _coconut_match_kwargs:  #429 (line in Coconut source)
                                _coconut_match_check_4 = True  #429 (line in Coconut source)
                    if _coconut_match_check_4:  #429 (line in Coconut source)
                        sig = _coconut_match_set_name_sig  #429 (line in Coconut source)
                        exp = _coconut_match_set_name_exp  #429 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #429 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'series(_FloatParts), (def ((sig, exp)) => sig % 2 == 1 or sig == exp == 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #429 (line in Coconut source)
                    if _coconut_match_check_4 is False:  #429 (line in Coconut source)
                        raise _coconut_FunctionMatchError('series(_FloatParts), (def ((sig, exp)) => sig % 2 == 1 or sig == exp == 0)', _coconut_match_args, _coconut_match_kwargs)  #429 (line in Coconut source)
                    return sig % 2 == 1 or sig == exp == 0  #429 (line in Coconut source)

            return (fmap)(((lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2),  #428 (line in Coconut source)
                suchThat(  #426 (line in Coconut source)
                series(_FloatParts), (((lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))))  #427 (line in Coconut source)
        _coconut_case_item_2 = origin  #429 (line in Coconut source)
        if _coconut.bool():  #429 (line in Coconut source)
            return (fmap)("".join, series(T.List[Char]))  #429 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #430 (line in Coconut source)
        _coconut_case_tp_0 = tp  #430 (line in Coconut source)
        if _coconut_case_origin_2 is type(None) or _coconut_case_tp_0 is None:  #430 (line in Coconut source)
            return pure_(None)  #430 (line in Coconut source)
        _coconut_case_item_3 = origin  #431 (line in Coconut source)
        if _coconut.bool():  #431 (line in Coconut source)
            return _none  #431 (line in Coconut source)
        if _coconut.bool():  #432 (line in Coconut source)
            return _either_of((series(arg) for arg in args))  #432 (line in Coconut source)
        _coconut_case_item_4 = origin  # type: ignore  #433 (line in Coconut source)
        _coconut_case_item_5 = args  # type: ignore  #433 (line in Coconut source)
        if _coconut.bool():  # type: ignore  #433 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  # type: ignore  #433 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  # type: ignore  #433 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_5[1]  # type: ignore  # pyright: ignore[reportGeneralTypeIssues]  #433 (line in Coconut source)
            elem_tp = _coconut_case_item_5[0]  # type: ignore  # pyright: ignore[reportGeneralTypeIssues]  #433 (line in Coconut source)
            return (fmap)(tuple, series(T.List[elem_tp]))  # type: ignore  #433 (line in Coconut source)
        _coconut_case_item_7 = origin  #434 (line in Coconut source)
        _coconut_case_item_8 = args  #434 (line in Coconut source)
        if _coconut.bool():  #434 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence)  #434 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 0  #434 (line in Coconut source)
            return pure_(())  #434 (line in Coconut source)
        _coconut_case_item_9 = origin  #435 (line in Coconut source)
        if _coconut.bool():  #435 (line in Coconut source)
            return cons(lambda *xs: xs, *args)  #435 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #436 (line in Coconut source)
        if _coconut_case_origin_3 in (_builtins.list, _abc.Sequence, _abc.Iterable):  #436 (line in Coconut source)
            _coconut_where_elem_tp_0 = args[0] if args else int  #438 (line in Coconut source)
            return cons0([]) | cons(lambda x, xs: [x, *xs], _coconut_where_elem_tp_0, T.List[_coconut_where_elem_tp_0])  #437 (line in Coconut source)

        _coconut_case_origin_4 = _coconut_sentinel  #439 (line in Coconut source)
        if _coconut_case_origin_4 in (frozenset, set, _abc.Set):  #439 (line in Coconut source)
            return (fmap)(_coconut_case_origin_4 if _coconut_case_origin_4 in (frozenset, set) else frozenset, suchThat(series(T.List[args[0] if args else int]), _shown_ascending))  # type: ignore  #440 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_sentinel  #443 (line in Coconut source)
        if _coconut_case_origin_5 in (dict, _abc.Mapping):  #443 (line in Coconut source)
            _coconut_where_pair_0 = T.Tuple[args if args else (int, int)]  #445 (line in Coconut source)
            return (fmap)(dict, suchThat(series(T.List[_coconut_where_pair_0]), lambda pairs: _shown_ascending((k for k, _ in pairs))))  # type: ignore  #444 (line in Coconut source)

        if _coconut.bool():  #446 (line in Coconut source)
            _coconut_where_params_0, _coconut_where_result_0 = _signature(args)  #448 (line in Coconut source)
            return (fmap)(lambda func: Fn(func, _coconut_where_params_0), _functions(_coconut_where_params_0, series(_coconut_where_result_0)))  #447 (line in Coconut source)

        _coconut_case_origin_6 = _coconut_sentinel  #449 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_6, "_fields") and issubclass(_coconut_case_origin_6, Newtype):  #449 (line in Coconut source)
            return newtypeCons(  #450 (line in Coconut source)
                _coconut_case_origin_6, ((_builtins.list)(field_types(_coconut_case_origin_6, args, _coconut_case_origin_6).values()))[0])  #451 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_sentinel  #453 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_7, type) and _union_variants(_coconut_case_origin_7):  #453 (line in Coconut source)
            return _either_of((_constructor(cls, args, _coconut_case_origin_7) for cls in _union_variants(_coconut_case_origin_7)))  #454 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_sentinel  #455 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_8, "_fields"):  #458 (line in Coconut source)
            return _constructor(_coconut_case_origin_8, args, _coconut_case_origin_8)  #459 (line in Coconut source)
        raise TypeError("no Serial instance for " + repr(tp))  #461 (line in Coconut source)


# Functions:


else:  #415 (line in Coconut source)
    @_coconut_tco  #415 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Series'})  #416 (line in Coconut source)
    def _series_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #415 (line in Coconut source)
        """series, given tp's origin and args."""  #415 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #415 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #415 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #415 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #415 (line in Coconut source)
        if not _coconut_match_check_5:  #418 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #418 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #418 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #418 (line in Coconut source)
                if not _coconut_match_kwargs:  #418 (line in Coconut source)
                    _coconut_match_check_5 = True  #418 (line in Coconut source)
            if _coconut_match_check_5:  #418 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #418 (line in Coconut source)
                args = _coconut_match_set_name_args  #418 (line in Coconut source)
                if (defines)(origin, "__series__"):  #421 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__series__"))(*args)  #422 (line in Coconut source)
                else:  #421 (line in Coconut source)
                    _coconut_match_check_5 = False  #418 (line in Coconut source)

        if not _coconut_match_check_5:  #423 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #423 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #423 (line in Coconut source)
                if not _coconut_match_kwargs:  #423 (line in Coconut source)
                    _coconut_match_check_5 = True  #423 (line in Coconut source)
            if _coconut_match_check_5:  #423 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #423 (line in Coconut source)
                if origin is T.Any or origin is int:  #423 (line in Coconut source)

                    return generate(lambda d: range(0, -d - 1, -1)) | generate(lambda d: range(1, d + 1))  #424 (line in Coconut source)
                else:  #423 (line in Coconut source)
                    _coconut_match_check_5 = False  #423 (line in Coconut source)

        if not _coconut_match_check_5:  #425 (line in Coconut source)
            if _coconut_match_args_len == 3:  #425 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #425 (line in Coconut source)
                    if not _coconut_match_kwargs:  #425 (line in Coconut source)
                        _coconut_match_check_5 = True  #425 (line in Coconut source)
            if _coconut_match_check_5:  #425 (line in Coconut source)

                return cons0(True) | cons0(False)  #425 (line in Coconut source)

        if not _coconut_match_check_5:  #426 (line in Coconut source)
            if _coconut_match_args_len == 3:  #426 (line in Coconut source)
                if _coconut_match_args[0] == float:  #426 (line in Coconut source)
                    if not _coconut_match_kwargs:  #426 (line in Coconut source)
                        _coconut_match_check_5 = True  #426 (line in Coconut source)
            if _coconut_match_check_5:  #426 (line in Coconut source)

                if TYPE_CHECKING:  #429 (line in Coconut source)
                    _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #429 (line in Coconut source)
                else:  #429 (line in Coconut source)
                    @_coconut_tco  #429 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #429 (line in Coconut source)
                    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #429 (line in Coconut source)
                        _coconut_match_check_3 = False  #429 (line in Coconut source)
                        if TYPE_CHECKING:  #429 (line in Coconut source)
                            _coconut_match_set_name_sig = _coconut_sentinel  #429 (line in Coconut source)
                            _coconut_match_set_name_exp = _coconut_sentinel  #429 (line in Coconut source)
                            sig = _coconut_sentinel  #429 (line in Coconut source)
                            exp = _coconut_sentinel  #429 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #429 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #429 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #429 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_args[0]  #429 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #429 (line in Coconut source)
                                _coconut_match_set_name_sig = _coconut_match_temp_4[0]  #429 (line in Coconut source)
                                _coconut_match_set_name_exp = _coconut_match_temp_4[1]  #429 (line in Coconut source)
                                if not _coconut_match_kwargs:  #429 (line in Coconut source)
                                    _coconut_match_check_3 = True  #429 (line in Coconut source)
                        if _coconut_match_check_3:  #429 (line in Coconut source)
                            sig = _coconut_match_set_name_sig  #429 (line in Coconut source)
                            exp = _coconut_match_set_name_exp  #429 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #429 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \') |> fmap$(def ((sig, exp)) => _math.ldexp(sig, exp))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #429 (line in Coconut source)
                        if _coconut_match_check_3 is False:  #429 (line in Coconut source)
                            raise _coconut_FunctionMatchError(') |> fmap$(def ((sig, exp)) => _math.ldexp(sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #429 (line in Coconut source)
                        return _coconut_tail_call_of(_math.ldexp)(sig, exp)  #429 (line in Coconut source)

                if TYPE_CHECKING:  #429 (line in Coconut source)
                    _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #429 (line in Coconut source)
                else:  #429 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #429 (line in Coconut source)
                    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #429 (line in Coconut source)
                        _coconut_match_check_4 = False  #429 (line in Coconut source)
                        if TYPE_CHECKING:  #429 (line in Coconut source)
                            _coconut_match_set_name_sig = _coconut_sentinel  #429 (line in Coconut source)
                            _coconut_match_set_name_exp = _coconut_sentinel  #429 (line in Coconut source)
                            sig = _coconut_sentinel  #429 (line in Coconut source)
                            exp = _coconut_sentinel  #429 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #429 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #429 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #429 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_args[0]  #429 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #429 (line in Coconut source)
                                _coconut_match_set_name_sig = _coconut_match_temp_5[0]  #429 (line in Coconut source)
                                _coconut_match_set_name_exp = _coconut_match_temp_5[1]  #429 (line in Coconut source)
                                if not _coconut_match_kwargs:  #429 (line in Coconut source)
                                    _coconut_match_check_4 = True  #429 (line in Coconut source)
                        if _coconut_match_check_4:  #429 (line in Coconut source)
                            sig = _coconut_match_set_name_sig  #429 (line in Coconut source)
                            exp = _coconut_match_set_name_exp  #429 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #429 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'series(_FloatParts), (def ((sig, exp)) => sig % 2 == 1 or sig == exp == 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #429 (line in Coconut source)
                        if _coconut_match_check_4 is False:  #429 (line in Coconut source)
                            raise _coconut_FunctionMatchError('series(_FloatParts), (def ((sig, exp)) => sig % 2 == 1 or sig == exp == 0)', _coconut_match_args, _coconut_match_kwargs)  #429 (line in Coconut source)
                        return sig % 2 == 1 or sig == exp == 0  #429 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2),  #428 (line in Coconut source)
                    suchThat(  #426 (line in Coconut source)
                    series(_FloatParts), (((lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))))  #427 (line in Coconut source)

        if not _coconut_match_check_5:  #429 (line in Coconut source)
            if _coconut_match_args_len == 3:  #429 (line in Coconut source)
                if _coconut_match_args[0] == str:  #429 (line in Coconut source)
                    if not _coconut_match_kwargs:  #429 (line in Coconut source)
                        _coconut_match_check_5 = True  #429 (line in Coconut source)
            if _coconut_match_check_5:  #429 (line in Coconut source)

                return _coconut_tail_call_of((fmap))("".join, series(T.List[Char]))  #429 (line in Coconut source)

        if not _coconut_match_check_5:  #430 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #430 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #430 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #430 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #430 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_6  #430 (line in Coconut source)
                if not _coconut_match_kwargs:  #430 (line in Coconut source)
                    _coconut_match_check_5 = True  #430 (line in Coconut source)
            if _coconut_match_check_5:  #430 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #430 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #430 (line in Coconut source)
                if origin is type(None) or tp is None:  #430 (line in Coconut source)

                    return _coconut_tail_call_of(pure_)(None)  #430 (line in Coconut source)
                else:  #430 (line in Coconut source)
                    _coconut_match_check_5 = False  #430 (line in Coconut source)

        if not _coconut_match_check_5:  #431 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #431 (line in Coconut source)
            if _coconut_match_args_len == 3:  #431 (line in Coconut source)
                if _coconut_match_args[0] == Void:  #431 (line in Coconut source)
                    if not _coconut_match_kwargs:  #431 (line in Coconut source)
                        _coconut_match_check_5 = True  #431 (line in Coconut source)
            if _coconut_match_check_5:  #431 (line in Coconut source)

                return _none  #431 (line in Coconut source)

        if not _coconut_match_check_5:  #432 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #432 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #432 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #432 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #432 (line in Coconut source)
                    if not _coconut_match_kwargs:  #432 (line in Coconut source)
                        _coconut_match_check_5 = True  #432 (line in Coconut source)
            if _coconut_match_check_5:  #432 (line in Coconut source)
                args = _coconut_match_set_name_args  #432 (line in Coconut source)

                return _coconut_tail_call_of(_either_of)((series(arg) for arg in args))  #432 (line in Coconut source)

        if not _coconut_match_check_5:  # type: ignore  #433 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #433 (line in Coconut source)
            if _coconut_match_args_len == 3:  # type: ignore  #433 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  # type: ignore  #433 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  # type: ignore  #433 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2) and (_coconut_match_temp_7[1] == Ellipsis):  # type: ignore  #433 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_7[0]  # type: ignore  #433 (line in Coconut source)
                        if not _coconut_match_kwargs:  # type: ignore  #433 (line in Coconut source)
                            _coconut_match_check_5 = True  # type: ignore  #433 (line in Coconut source)
            if _coconut_match_check_5:  # type: ignore  #433 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  # type: ignore  #433 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  # type: ignore  #433 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _series_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #433 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, series(T.List[elem_tp]))  # type: ignore  #433 (line in Coconut source)

        if not _coconut_match_check_5:  #434 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #434 (line in Coconut source)
            if _coconut_match_args_len == 3:  #434 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #434 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #434 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 0):  #434 (line in Coconut source)
                        if not _coconut_match_kwargs:  #434 (line in Coconut source)
                            _coconut_match_check_5 = True  #434 (line in Coconut source)
            if _coconut_match_check_5:  #434 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #434 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _series_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #434 (line in Coconut source)

                return _coconut_tail_call_of(pure_)(())  #434 (line in Coconut source)

        if not _coconut_match_check_5:  #435 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #435 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #435 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #435 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #435 (line in Coconut source)
                    if not _coconut_match_kwargs:  #435 (line in Coconut source)
                        _coconut_match_check_5 = True  #435 (line in Coconut source)
            if _coconut_match_check_5:  #435 (line in Coconut source)
                args = _coconut_match_set_name_args  #435 (line in Coconut source)

                return _coconut_tail_call_of(cons)(lambda *xs: xs, *args)  #435 (line in Coconut source)

        if not _coconut_match_check_5:  #436 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #436 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #436 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #436 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #436 (line in Coconut source)
                if not _coconut_match_kwargs:  #436 (line in Coconut source)
                    _coconut_match_check_5 = True  #436 (line in Coconut source)
            if _coconut_match_check_5:  #436 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #436 (line in Coconut source)
                args = _coconut_match_set_name_args  #436 (line in Coconut source)
                if origin in (_builtins.list, _abc.Sequence, _abc.Iterable):  #436 (line in Coconut source)

                    _coconut_where_elem_tp_0 = args[0] if args else int  #438 (line in Coconut source)
                    return cons0([]) | cons(lambda x, xs: [x, *xs], _coconut_where_elem_tp_0, T.List[_coconut_where_elem_tp_0])  #437 (line in Coconut source)

                else:  #436 (line in Coconut source)
                    _coconut_match_check_5 = False  #436 (line in Coconut source)

        if not _coconut_match_check_5:  #439 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #439 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #439 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #439 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #439 (line in Coconut source)
                if not _coconut_match_kwargs:  #439 (line in Coconut source)
                    _coconut_match_check_5 = True  #439 (line in Coconut source)
            if _coconut_match_check_5:  #439 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #439 (line in Coconut source)
                args = _coconut_match_set_name_args  #439 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #439 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(origin if origin in (frozenset, set) else frozenset, suchThat(series(T.List[args[0] if args else int]), _shown_ascending))  # type: ignore  #440 (line in Coconut source)
                else:  #439 (line in Coconut source)
                    _coconut_match_check_5 = False  #439 (line in Coconut source)

        if not _coconut_match_check_5:  #443 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #443 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #443 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #443 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #443 (line in Coconut source)
                if not _coconut_match_kwargs:  #443 (line in Coconut source)
                    _coconut_match_check_5 = True  #443 (line in Coconut source)
            if _coconut_match_check_5:  #443 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #443 (line in Coconut source)
                args = _coconut_match_set_name_args  #443 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #443 (line in Coconut source)

                    _coconut_where_pair_0 = T.Tuple[args if args else (int, int)]  #445 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(dict, suchThat(series(T.List[_coconut_where_pair_0]), lambda pairs: _shown_ascending((k for k, _ in pairs))))  # type: ignore  #444 (line in Coconut source)

                else:  #443 (line in Coconut source)
                    _coconut_match_check_5 = False  #443 (line in Coconut source)

        if not _coconut_match_check_5:  #446 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #446 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #446 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #446 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #446 (line in Coconut source)
                    if not _coconut_match_kwargs:  #446 (line in Coconut source)
                        _coconut_match_check_5 = True  #446 (line in Coconut source)
            if _coconut_match_check_5:  #446 (line in Coconut source)
                args = _coconut_match_set_name_args  #446 (line in Coconut source)

                _coconut_where_params_0, _coconut_where_result_0 = _signature(args)  #448 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda func: Fn(func, _coconut_where_params_0), _functions(_coconut_where_params_0, series(_coconut_where_result_0)))  #447 (line in Coconut source)


        if not _coconut_match_check_5:  #449 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #449 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #449 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #449 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #449 (line in Coconut source)
                if not _coconut_match_kwargs:  #449 (line in Coconut source)
                    _coconut_match_check_5 = True  #449 (line in Coconut source)
            if _coconut_match_check_5:  #449 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #449 (line in Coconut source)
                args = _coconut_match_set_name_args  #449 (line in Coconut source)
                if (hasattr)(origin, "_fields") and issubclass(origin, Newtype):  #449 (line in Coconut source)

                    return _coconut_tail_call_of(newtypeCons)(  #450 (line in Coconut source)
                        origin, ((_builtins.list)(field_types(origin, args, origin).values()))[0])  #451 (line in Coconut source)
                else:  #449 (line in Coconut source)
                    _coconut_match_check_5 = False  #449 (line in Coconut source)

        if not _coconut_match_check_5:  #453 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #453 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #453 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #453 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #453 (line in Coconut source)
                if not _coconut_match_kwargs:  #453 (line in Coconut source)
                    _coconut_match_check_5 = True  #453 (line in Coconut source)
            if _coconut_match_check_5:  #453 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #453 (line in Coconut source)
                args = _coconut_match_set_name_args  #453 (line in Coconut source)
                if (isinstance)(origin, type) and _union_variants(origin):  #453 (line in Coconut source)

                    return _coconut_tail_call_of(_either_of)((_constructor(cls, args, origin) for cls in _union_variants(origin)))  #454 (line in Coconut source)
                else:  #453 (line in Coconut source)
                    _coconut_match_check_5 = False  #453 (line in Coconut source)

        if not _coconut_match_check_5:  #455 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #455 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #455 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #455 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #455 (line in Coconut source)
                if not _coconut_match_kwargs:  #455 (line in Coconut source)
                    _coconut_match_check_5 = True  #455 (line in Coconut source)
            if _coconut_match_check_5:  #455 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #455 (line in Coconut source)
                args = _coconut_match_set_name_args  #455 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #458 (line in Coconut source)

                    return _coconut_tail_call_of(_constructor)(origin, args, origin)  #459 (line in Coconut source)
                else:  #458 (line in Coconut source)
                    _coconut_match_check_5 = False  #455 (line in Coconut source)

        if not _coconut_match_check_5:  #460 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #460 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #460 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #460 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #460 (line in Coconut source)
                if not _coconut_match_kwargs:  #460 (line in Coconut source)
                    _coconut_match_check_5 = True  #460 (line in Coconut source)
            if _coconut_match_check_5:  #460 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #460 (line in Coconut source)

                raise TypeError("no Serial instance for " + repr(tp))  #461 (line in Coconut source)






        if _coconut_match_check_5 is False:  #415 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _series_as:', _coconut_match_args, _coconut_match_kwargs)  #415 (line in Coconut source)




if TYPE_CHECKING:  #467 (line in Coconut source)
    def _signature(args: T.Tuple[T.Any, ...]) -> (_coconut.typing.Tuple[T.List[T.Any], T.Any]):  #467 (line in Coconut source)
        """The types of a function's parameters, and its result."""  #467 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_builtins.list, _coconut.typing.cast(_builtins.list, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #470 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and _coconut.len(args) == 2 and _coconut.bool():  #470 (line in Coconut source)
            _coconut_case_item_10 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #470 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_10, _coconut_case_instance_0)  #470 (line in Coconut source)
            params = _coconut_case_item_10  #470 (line in Coconut source)
            _coconut_case_result_0 = args[1]  # pyright: ignore[reportGeneralTypeIssues]  #470 (line in Coconut source)
            return (params, _coconut_case_result_0)  #470 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and _coconut.len(args) == 2:  #471 (line in Coconut source)
            _coconut_case_result_1 = args[1]  # pyright: ignore[reportGeneralTypeIssues]  #471 (line in Coconut source)
            return ([], _coconut_case_result_1)  #471 (line in Coconut source)
        return ([int,], int)  #472 (line in Coconut source)


else:  #467 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": 'T.Tuple[T.Any, ...]', "return": '(_coconut.typing.Tuple[T.List[T.Any], T.Any])'})  #467 (line in Coconut source)
    def _signature(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #467 (line in Coconut source)
        """The types of a function's parameters, and its result."""  #467 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #467 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #467 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #467 (line in Coconut source)
        if not _coconut_match_check_6:  #470 (line in Coconut source)
            if _coconut_match_args_len == 1:  #470 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #470 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2) and ((isinstance)(_coconut_match_temp_10[0], _builtins.list)):  #470 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_10[0]  #470 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_10[1]  #470 (line in Coconut source)
                    if not _coconut_match_kwargs:  #470 (line in Coconut source)
                        _coconut_match_check_6 = True  #470 (line in Coconut source)
            if _coconut_match_check_6:  #470 (line in Coconut source)
                params = _coconut_match_set_name_params  #470 (line in Coconut source)
                result = _coconut_match_set_name_result  #470 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #470 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _signature:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #470 (line in Coconut source)

                return (params, result)  #470 (line in Coconut source)

        if not _coconut_match_check_6:  #471 (line in Coconut source)
            if _coconut_match_args_len == 1:  #471 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #471 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #471 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_11[1]  #471 (line in Coconut source)
                    if not _coconut_match_kwargs:  #471 (line in Coconut source)
                        _coconut_match_check_6 = True  #471 (line in Coconut source)
            if _coconut_match_check_6:  #471 (line in Coconut source)
                result = _coconut_match_set_name_result  #471 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #471 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _signature:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #471 (line in Coconut source)

                return ([], result)  #471 (line in Coconut source)

        if not _coconut_match_check_6:  #472 (line in Coconut source)
            if _coconut_match_args_len == 1:  #472 (line in Coconut source)
                if not _coconut_match_kwargs:  #472 (line in Coconut source)
                    _coconut_match_check_6 = True  #472 (line in Coconut source)
            if _coconut_match_check_6:  #472 (line in Coconut source)

                return ([int,], int)  #472 (line in Coconut source)



        if _coconut_match_check_6 is False:  #467 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _signature:', _coconut_match_args, _coconut_match_kwargs)  #467 (line in Coconut source)




def _functions(params: _coconut.typing.Iterable[T.Any], results: Series) -> Series:  #475 (line in Coconut source)
    """Functions that take the params one at a time."""  #476 (line in Coconut source)
    return reduce(lambda found, tp: coseries(tp, found), reversed(tuple(params)), results)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_functions)  #475 (line in Coconut source)


def _call(func: T.Any, args: _coconut.typing.Iterable[T.Any]) -> T.Any:  #480 (line in Coconut source)
    """func's result, given its arguments one at a time."""  #481 (line in Coconut source)
    return reduce(lambda f, x: f(x), args, func)  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #480 (line in Coconut source)


class Fn():  #485 (line in Coconut source)
    """
    A function from a series: what series((A, B) -> C) gives. It's called
    like any other, and shown by what it does to the first values of its
    parameters' types: {True->False;False->True}.
    """  #490 (line in Coconut source)

    def __init__(self, func: T.Any, params: T.List[T.Any]) -> None:  #492 (line in Coconut source)
        self._func = func  # NOQA (setting a field)  #493 (line in Coconut source)
        self._params = params  # NOQA (setting a field)  #494 (line in Coconut source)


    @_coconut_tco  #496 (line in Coconut source)
    def __call__(self, *args: T.Any) -> T.Any:  #496 (line in Coconut source)
        return _coconut_tail_call_of(_call)(  #496 (line in Coconut source)
            self._func, args[:len(self._params)])  #497 (line in Coconut source)


    @_coconut_tco  #500 (line in Coconut source)
    def __show__(self) -> str:  #500 (line in Coconut source)
        return _coconut_tail_call_of(_show_function)(self._func, self._params)  #500 (line in Coconut source)


    @_coconut_tco  #502 (line in Coconut source)
    def __repr__(self) -> str:  #502 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #502 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #502 (line in Coconut source)

if TYPE_CHECKING:  #505 (line in Coconut source)
    @_coconut_tco  #505 (line in Coconut source)
    def _show_function(func: T.Any, params: T.List[T.Any]) -> str:  #505 (line in Coconut source)
        """Up to 20 of a function's results, on one line if they fit there."""  #505 (line in Coconut source)

        if _coconut.isinstance(params, _coconut.abc.Sequence) and _coconut.len(params) == 0:  #508 (line in Coconut source)
            value = func  #508 (line in Coconut source)
            return show(value)  #508 (line in Coconut source)
        if _coconut.isinstance(params, _coconut.abc.Sequence) and _coconut.len(params) >= 1:  #509 (line in Coconut source)
            param = params[0]  # pyright: ignore[reportGeneralTypeIssues]  #509 (line in Coconut source)
            rest = _coconut.list(params)[1:]  #509 (line in Coconut source)
            _coconut_where_rows_0 = [  #513 (line in Coconut source)
                (show(x), _show_function(func(x), rest))  #514 (line in Coconut source)
                for x in observeMany(20, runSeries(3, series(param)))]  #515 (line in Coconut source)
            _coconut_where_flat_0 = not any(("\n" in x + y for x, y in _coconut_where_rows_0))  #517 (line in Coconut source)
            _coconut_where_short_0 = _coconut_where_flat_0 and sum((len(x) + len(y) + 3 for x, y in _coconut_where_rows_0)) < 80  #518 (line in Coconut source)


            return ("{" + ";".join((f"{x}->{y}" for x, y in _coconut_where_rows_0)) + "}" if  #510 (line in Coconut source)
                _coconut_where_short_0 else "".join((f"{x}->\n" + "".join((f"  {line}\n" for line in y.splitlines())) for x, y in _coconut_where_rows_0)))  #511 (line in Coconut source)

        raise _coconut.NotImplementedError  #505 (line in Coconut source)
else:  #505 (line in Coconut source)
    @_coconut_tco  #505 (line in Coconut source)
    @_coconut_match_params('2 func, params', {"func": 'T.Any', "params": 'T.List[T.Any]', "return": 'str'})  #506 (line in Coconut source)
    def _show_function(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #505 (line in Coconut source)
        """Up to 20 of a function's results, on one line if they fit there."""  #505 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #505 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #505 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #505 (line in Coconut source)
        if not _coconut_match_check_7:  #508 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("value" not in _coconut_match_kwargs):  #508 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_args[0]  #508 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #508 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 0):  #508 (line in Coconut source)
                    if not _coconut_match_kwargs:  #508 (line in Coconut source)
                        _coconut_match_check_7 = True  #508 (line in Coconut source)
            if _coconut_match_check_7:  #508 (line in Coconut source)
                value = _coconut_match_set_name_value  #508 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #508 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_function:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #508 (line in Coconut source)

                return _coconut_tail_call_of(show)(value)  #508 (line in Coconut source)

        if not _coconut_match_check_7:  #509 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #509 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #509 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #509 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) >= 1):  #509 (line in Coconut source)
                    _coconut_match_set_name_param = _coconut_match_temp_13[0]  #509 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut.list(_coconut_match_temp_13)[1:]  #509 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_14  #509 (line in Coconut source)
                    if not _coconut_match_kwargs:  #509 (line in Coconut source)
                        _coconut_match_check_7 = True  #509 (line in Coconut source)
            if _coconut_match_check_7:  #509 (line in Coconut source)
                func = _coconut_match_set_name_func  #509 (line in Coconut source)
                param = _coconut_match_set_name_param  #509 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #509 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #509 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_function:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #509 (line in Coconut source)

                _coconut_where_rows_0 = [(show(x), _show_function(func(x), rest))  #514 (line in Coconut source)
                    for x in observeMany(20, runSeries(3, series(param)))]  #515 (line in Coconut source)
                _coconut_where_flat_0 = not any(("\n" in x + y for x, y in _coconut_where_rows_0))  #517 (line in Coconut source)
                _coconut_where_short_0 = _coconut_where_flat_0 and sum((len(x) + len(y) + 3 for x, y in _coconut_where_rows_0)) < 80  #518 (line in Coconut source)


                return ("{" + ";".join((f"{x}->{y}" for x, y in _coconut_where_rows_0)) + "}" if  #510 (line in Coconut source)
                    _coconut_where_short_0 else "".join((f"{x}->\n" + "".join((f"  {line}\n" for line in y.splitlines())) for x, y in _coconut_where_rows_0)))  #511 (line in Coconut source)


        if _coconut_match_check_7 is False:  #505 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_function:', _coconut_match_args, _coconut_match_kwargs)  #505 (line in Coconut source)




def coseries(tp: T.Any, rs: Series) -> Series[_coconut.typing.Callable[[T.Any], T.Any]]:  #521 (line in Coconut source)
    """
    coseries :: CoSerial m a => Series m b -> Series m (a->b)
    -- the functions from tp whose results are from rs
    """  #525 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #527 (line in Coconut source)


#: genericCoseries :: (Monad m, Generic a, GCoSerial m (Rep a)) => Series m b -> Series m (a->b)
    return Series(lambda d: delay(lambda: runSeries(d, _coseries_as(_coconut_where_origin_1, _coconut_where_args_1, tp, rs))))  #526 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(coseries)  #521 (line in Coconut source)


genericCoseries = coseries  #531 (line in Coconut source)


class _Case(_coconut.typing.NamedTuple("_Case", [("matches", '_coconut.typing.Callable[[T.Any], bool]'), ("fields", '_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]'), ("types", '_coconut.typing.Iterable[T.Any]')])):  #534 (line in Coconut source)
    """One kind of value: how to tell, and its fields and their types."""  #535 (line in Coconut source)


    __slots__ = ()  #534 (line in Coconut source)
    _coconut_is_data = True  #534 (line in Coconut source)
    __match_args__ = ('matches', 'fields', 'types')  #534 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #534 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #534 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #534 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #534 (line in Coconut source)
    def __eq__(self, other):  #534 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #534 (line in Coconut source)
    def __hash__(self):  #534 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #534 (line in Coconut source)
    if not TYPE_CHECKING:  #534 (line in Coconut source)
        matches: _coconut.typing.Callable[[T.Any], bool]  #534 (line in Coconut source)
        fields: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]  #534 (line in Coconut source)
        types: _coconut.typing.Iterable[T.Any]  #534 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #534 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #534 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #534 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #534 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #534 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matches, fields, types,) = _coconut.data_field_getters(3)  #534 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #534 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matches', 'fields', 'types'))  #534 (line in Coconut source)

@_coconut_tco  #538 (line in Coconut source)
def _by_case(rs: Series, *cases: _Case) -> Series:  #538 (line in Coconut source)
    """The functions that do a different thing for each kind of value."""  #539 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda funcs: lambda x: _choose(cases, funcs, x), reduce(  #540 (line in Coconut source)
        lambda found, kind: (_coconut_op_U3e_U3e_U2d)(found, (lambda funcs: (fmap)(lambda func: (*funcs, func), alts(rs, *kind.types)))),  #541 (line in Coconut source)
        cases,  #542 (line in Coconut source)
        pure_(())))  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_case)  #538 (line in Coconut source)


def _choose(cases: _coconut.typing.Iterable[_Case], funcs: _coconut.typing.Iterable[T.Any], x: T.Any) -> T.Any:  #547 (line in Coconut source)
    return next((_call(func, kind.fields(x)) for kind, func in zip(cases, funcs) if kind.matches(x)))  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  #547 (line in Coconut source)


@_coconut_tco  #551 (line in Coconut source)
def _via(rs: Series, tp: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Series:  #551 (line in Coconut source)
    """The functions of what func gives, whose type is tp."""  #552 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda on_result: _coconut_base_compose(func, (on_result, 0, False)), coseries(tp, rs))  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_via)  #551 (line in Coconut source)


@_coconut_tco  #556 (line in Coconut source)
def _product(rs: Series, fields: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], types: _coconut.typing.Iterable[T.Any]) -> Series:  #556 (line in Coconut source)
    return _coconut_tail_call_of(_by_case)(rs, _Case(const(True), fields, types))  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_product)  #556 (line in Coconut source)


def _constructor_case(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> _Case:  #560 (line in Coconut source)
    return _Case(_coconut_complex_partial(isinstance, {1: cls}, 2, ()), _fields_of, field_types(cls, args, owner).values())  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor_case)  #560 (line in Coconut source)


def _fields_of(x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #564 (line in Coconut source)
    return (getattr(x, name) for name in x._fields)  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields_of)  #564 (line in Coconut source)


def _list_cases(elem_tp: T.Any) -> (_coconut.typing.Tuple[_Case, _Case]):  #567 (line in Coconut source)
    return (_Case((_coconut.operator.not_), lambda _: (), ()),  #568 (line in Coconut source)
        _Case(bool, lambda xs: (xs[0], xs[1:]), (elem_tp, T.List[elem_tp])))  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_cases)  #567 (line in Coconut source)


if TYPE_CHECKING:  #573 (line in Coconut source)
    @_coconut_tco  #573 (line in Coconut source)
    def _coseries_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, rs: Series) -> Series:  #573 (line in Coconut source)
        """coseries, given tp's origin and args."""  #573 (line in Coconut source)

        _coconut_case_origin_9 = origin  #576 (line in Coconut source)
        if (defines)(_coconut_case_origin_9, "__coseries__"):  #580 (line in Coconut source)
            return method(_coconut_case_origin_9, "__coseries__")(rs, *args)  #581 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_sentinel  #582 (line in Coconut source)
        if _coconut_case_origin_10 is T.Any or _coconut_case_origin_10 is int:  #582 (line in Coconut source)
            return _by_case(  #582 (line in Coconut source)
                rs,  #583 (line in Coconut source)
                _Case((_coconut_complex_partial(_coconut.operator.eq, {1: 0}, 2, ())), lambda _: (), ()),  #584 (line in Coconut source)
                _Case((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), lambda n: (n - 1,), (Natural,)),  #585 (line in Coconut source)
                _Case((_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ())), lambda n: (-n - 1,), (Natural,)))  #586 (line in Coconut source)
        _coconut_case_item_11 = origin  #588 (line in Coconut source)
        if _coconut.bool():  #588 (line in Coconut source)
            return _by_case(  #588 (line in Coconut source)
                rs, _Case(bool, lambda _: (), ()), _Case((_coconut.operator.not_), lambda _: (), ()))  #589 (line in Coconut source)
        _coconut_case_item_12 = origin  #591 (line in Coconut source)
        if _coconut.bool():  #591 (line in Coconut source)
            return _via(rs, _FloatParts, _float_parts)  #591 (line in Coconut source)
        _coconut_case_item_13 = origin  #592 (line in Coconut source)
        if _coconut.bool():  #592 (line in Coconut source)
            return _by_case(rs, *_list_cases(Char))  #592 (line in Coconut source)
        _coconut_case_origin_11 = _coconut_sentinel  #593 (line in Coconut source)
        _coconut_case_tp_1 = tp  #593 (line in Coconut source)
        if _coconut_case_origin_11 is type(None) or _coconut_case_tp_1 is None:  #593 (line in Coconut source)
            return constM(rs)  #593 (line in Coconut source)
        _coconut_case_item_14 = origin  #594 (line in Coconut source)
        if _coconut.bool():  #594 (line in Coconut source)
            return pure_(absurd)  #594 (line in Coconut source)
        if _coconut.bool():  #595 (line in Coconut source)
            return _by_case(  #595 (line in Coconut source)
                rs, *(_Case(_coconut_partial(_matches, arg), lambda x: (x,), (arg,)) for arg in args))  #596 (line in Coconut source)
        _coconut_case_item_15 = origin  #598 (line in Coconut source)
        _coconut_case_item_16 = args  #598 (line in Coconut source)
        if _coconut.bool():  #598 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence)  #598 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 2  #598 (line in Coconut source)
            _coconut_case_item_17 = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #598 (line in Coconut source)
            elem_tp = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #598 (line in Coconut source)
            return _by_case(rs, *_list_cases(elem_tp))  #598 (line in Coconut source)
        _coconut_case_item_18 = origin  #599 (line in Coconut source)
        if _coconut.bool():  #599 (line in Coconut source)
            return _product(rs, ident, args)  #599 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_sentinel  #600 (line in Coconut source)
        if _coconut_case_origin_12 in (_builtins.list, _abc.Sequence, _abc.Iterable):  #604 (line in Coconut source)
            return _by_case(rs, *_list_cases(args[0] if args else int))  #606 (line in Coconut source)
        _coconut_case_origin_13 = _coconut_sentinel  #607 (line in Coconut source)
        if _coconut_case_origin_13 in (frozenset, set, _abc.Set):  #607 (line in Coconut source)
            return _via(rs, T.List[args[0] if args else int], _coconut_partial(sorted, key=show))  #608 (line in Coconut source)
        _coconut_case_origin_14 = _coconut_sentinel  #609 (line in Coconut source)
        if _coconut_case_origin_14 in (dict, _abc.Mapping):  #609 (line in Coconut source)
            return _via(  #610 (line in Coconut source)
                rs,  #611 (line in Coconut source)
                T.List[T.Tuple[args if args else (int, int)]],  #612 (line in Coconut source)
                _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items")), (_coconut_partial(sorted, key=show), 0, False)))  #613 (line in Coconut source)
        if _coconut.bool():  #615 (line in Coconut source)
            _coconut_where_params_1, _coconut_where_result_1 = _signature(args)  #619 (line in Coconut source)
            return (_coconut_op_U3e_U3e_U2d)(_unwound(_values(_coconut_where_params_1)), (lambda xs: (fmap)(  #616 (line in Coconut source)
                lambda func: lambda f: _call(func, [f(*x) for x in xs]),  #617 (line in Coconut source)
                _of_results(rs, _coconut_where_result_1, len(xs)))))  #616 (line in Coconut source)

        _coconut_case_origin_15 = _coconut_sentinel  #620 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_15, "_fields") and issubclass(_coconut_case_origin_15, Newtype):  #624 (line in Coconut source)
            return _via(  #626 (line in Coconut source)
                rs, _builtins.list(field_types(_coconut_case_origin_15, args, _coconut_case_origin_15).values())[0], ((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")))  #627 (line in Coconut source)
        _coconut_case_origin_16 = _coconut_sentinel  #629 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_16, type) and _union_variants(_coconut_case_origin_16):  #629 (line in Coconut source)
            return _by_case(  #630 (line in Coconut source)
                rs,  #631 (line in Coconut source)
                *(_constructor_case(cls, args, _coconut_case_origin_16) for cls in _union_variants(_coconut_case_origin_16)))  #632 (line in Coconut source)
        _coconut_case_origin_17 = _coconut_sentinel  #634 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_17, "_fields"):  #634 (line in Coconut source)
            return _by_case(  #634 (line in Coconut source)
                rs, _constructor_case(_coconut_case_origin_17, args, _coconut_case_origin_17))  #635 (line in Coconut source)
        raise TypeError("no CoSerial instance for " + repr(tp))  #638 (line in Coconut source)


else:  #573 (line in Coconut source)
    @_coconut_tco  #573 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, rs', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "rs": 'Series', "return": 'Series'})  #574 (line in Coconut source)
    def _coseries_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #573 (line in Coconut source)
        """coseries, given tp's origin and args."""  #573 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #573 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #573 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #573 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #573 (line in Coconut source)
        if not _coconut_match_check_8:  #576 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #576 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #576 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #576 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #576 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #576 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_15  #576 (line in Coconut source)
                if not _coconut_match_kwargs:  #576 (line in Coconut source)
                    _coconut_match_check_8 = True  #576 (line in Coconut source)
            if _coconut_match_check_8:  #576 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #576 (line in Coconut source)
                args = _coconut_match_set_name_args  #576 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #576 (line in Coconut source)
                if (defines)(origin, "__coseries__"):  #580 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__coseries__"))(rs, *args)  #581 (line in Coconut source)
                else:  #580 (line in Coconut source)
                    _coconut_match_check_8 = False  #576 (line in Coconut source)

        if not _coconut_match_check_8:  #582 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #582 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #582 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #582 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #582 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_16  #582 (line in Coconut source)
                if not _coconut_match_kwargs:  #582 (line in Coconut source)
                    _coconut_match_check_8 = True  #582 (line in Coconut source)
            if _coconut_match_check_8:  #582 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #582 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #582 (line in Coconut source)
                if origin is T.Any or origin is int:  #582 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(  #582 (line in Coconut source)
                        rs,  #583 (line in Coconut source)
                        _Case((_coconut_complex_partial(_coconut.operator.eq, {1: 0}, 2, ())), lambda _: (), ()),  #584 (line in Coconut source)
                        _Case((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), lambda n: (n - 1,), (Natural,)),  #585 (line in Coconut source)
                        _Case((_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ())), lambda n: (-n - 1,), (Natural,)))  #586 (line in Coconut source)
                else:  #582 (line in Coconut source)
                    _coconut_match_check_8 = False  #582 (line in Coconut source)

        if not _coconut_match_check_8:  #588 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #588 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #588 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #588 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #588 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_17  #588 (line in Coconut source)
                    if not _coconut_match_kwargs:  #588 (line in Coconut source)
                        _coconut_match_check_8 = True  #588 (line in Coconut source)
            if _coconut_match_check_8:  #588 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #588 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(  #588 (line in Coconut source)
                    rs, _Case(bool, lambda _: (), ()), _Case((_coconut.operator.not_), lambda _: (), ()))  #589 (line in Coconut source)

        if not _coconut_match_check_8:  #591 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #591 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #591 (line in Coconut source)
                if _coconut_match_args[0] == float:  #591 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #591 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_18  #591 (line in Coconut source)
                    if not _coconut_match_kwargs:  #591 (line in Coconut source)
                        _coconut_match_check_8 = True  #591 (line in Coconut source)
            if _coconut_match_check_8:  #591 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #591 (line in Coconut source)

                return _coconut_tail_call_of(_via)(rs, _FloatParts, _float_parts)  #591 (line in Coconut source)

        if not _coconut_match_check_8:  #592 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #592 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #592 (line in Coconut source)
                if _coconut_match_args[0] == str:  #592 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #592 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_19  #592 (line in Coconut source)
                    if not _coconut_match_kwargs:  #592 (line in Coconut source)
                        _coconut_match_check_8 = True  #592 (line in Coconut source)
            if _coconut_match_check_8:  #592 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #592 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(rs, *_list_cases(Char))  #592 (line in Coconut source)

        if not _coconut_match_check_8:  #593 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #593 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #593 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #593 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #593 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #593 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_20  #593 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_21  #593 (line in Coconut source)
                if not _coconut_match_kwargs:  #593 (line in Coconut source)
                    _coconut_match_check_8 = True  #593 (line in Coconut source)
            if _coconut_match_check_8:  #593 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #593 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #593 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #593 (line in Coconut source)
                if origin is type(None) or tp is None:  #593 (line in Coconut source)

                    return _coconut_tail_call_of(constM)(rs)  #593 (line in Coconut source)
                else:  #593 (line in Coconut source)
                    _coconut_match_check_8 = False  #593 (line in Coconut source)

        if not _coconut_match_check_8:  #594 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #594 (line in Coconut source)
            if _coconut_match_args_len == 4:  #594 (line in Coconut source)
                if _coconut_match_args[0] == Void:  #594 (line in Coconut source)
                    if not _coconut_match_kwargs:  #594 (line in Coconut source)
                        _coconut_match_check_8 = True  #594 (line in Coconut source)
            if _coconut_match_check_8:  #594 (line in Coconut source)

                return _coconut_tail_call_of(pure_)(absurd)  #594 (line in Coconut source)

        if not _coconut_match_check_8:  #595 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #595 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #595 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #595 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #595 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #595 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_22  #595 (line in Coconut source)
                    if not _coconut_match_kwargs:  #595 (line in Coconut source)
                        _coconut_match_check_8 = True  #595 (line in Coconut source)
            if _coconut_match_check_8:  #595 (line in Coconut source)
                args = _coconut_match_set_name_args  #595 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #595 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(  #595 (line in Coconut source)
                    rs, *(_Case(_coconut_partial(_matches, arg), lambda x: (x,), (arg,)) for arg in args))  #596 (line in Coconut source)

        if not _coconut_match_check_8:  #598 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #598 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #598 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #598 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #598 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #598 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 2) and (_coconut_match_temp_23[1] == Ellipsis):  #598 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_23[0]  #598 (line in Coconut source)
                        _coconut_match_set_name_rs = _coconut_match_temp_24  #598 (line in Coconut source)
                        if not _coconut_match_kwargs:  #598 (line in Coconut source)
                            _coconut_match_check_8 = True  #598 (line in Coconut source)
            if _coconut_match_check_8:  #598 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #598 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #598 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #598 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _coseries_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #598 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(rs, *_list_cases(elem_tp))  #598 (line in Coconut source)

        if not _coconut_match_check_8:  #599 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #599 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #599 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #599 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #599 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #599 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_25  #599 (line in Coconut source)
                    if not _coconut_match_kwargs:  #599 (line in Coconut source)
                        _coconut_match_check_8 = True  #599 (line in Coconut source)
            if _coconut_match_check_8:  #599 (line in Coconut source)
                args = _coconut_match_set_name_args  #599 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #599 (line in Coconut source)

                return _coconut_tail_call_of(_product)(rs, ident, args)  #599 (line in Coconut source)

        if not _coconut_match_check_8:  #600 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #600 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #600 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #600 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #600 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #600 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_26  #600 (line in Coconut source)
                if not _coconut_match_kwargs:  #600 (line in Coconut source)
                    _coconut_match_check_8 = True  #600 (line in Coconut source)
            if _coconut_match_check_8:  #600 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #600 (line in Coconut source)
                args = _coconut_match_set_name_args  #600 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #600 (line in Coconut source)
                if origin in (_builtins.list, _abc.Sequence, _abc.Iterable):  #604 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(rs, *_list_cases(args[0] if args else int))  #606 (line in Coconut source)
                else:  #604 (line in Coconut source)
                    _coconut_match_check_8 = False  #600 (line in Coconut source)

        if not _coconut_match_check_8:  #607 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #607 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #607 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #607 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #607 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #607 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_27  #607 (line in Coconut source)
                if not _coconut_match_kwargs:  #607 (line in Coconut source)
                    _coconut_match_check_8 = True  #607 (line in Coconut source)
            if _coconut_match_check_8:  #607 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #607 (line in Coconut source)
                args = _coconut_match_set_name_args  #607 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #607 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #607 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(rs, T.List[args[0] if args else int], _coconut_partial(sorted, key=show))  #608 (line in Coconut source)
                else:  #607 (line in Coconut source)
                    _coconut_match_check_8 = False  #607 (line in Coconut source)

        if not _coconut_match_check_8:  #609 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #609 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #609 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #609 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #609 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #609 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_28  #609 (line in Coconut source)
                if not _coconut_match_kwargs:  #609 (line in Coconut source)
                    _coconut_match_check_8 = True  #609 (line in Coconut source)
            if _coconut_match_check_8:  #609 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #609 (line in Coconut source)
                args = _coconut_match_set_name_args  #609 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #609 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #609 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(  #610 (line in Coconut source)
                        rs,  #611 (line in Coconut source)
                        T.List[T.Tuple[args if args else (int, int)]],  #612 (line in Coconut source)
                        _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items")), (_coconut_partial(sorted, key=show), 0, False)))  #613 (line in Coconut source)
                else:  #609 (line in Coconut source)
                    _coconut_match_check_8 = False  #609 (line in Coconut source)

        if not _coconut_match_check_8:  #615 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #615 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #615 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #615 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #615 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #615 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_29  #615 (line in Coconut source)
                    if not _coconut_match_kwargs:  #615 (line in Coconut source)
                        _coconut_match_check_8 = True  #615 (line in Coconut source)
            if _coconut_match_check_8:  #615 (line in Coconut source)
                args = _coconut_match_set_name_args  #615 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #615 (line in Coconut source)

                _coconut_where_params_1, _coconut_where_result_1 = _signature(args)  #619 (line in Coconut source)
                return _coconut_tail_call_of((_coconut_op_U3e_U3e_U2d))(_unwound(_values(_coconut_where_params_1)), (lambda xs: (fmap)(  #616 (line in Coconut source)
                    lambda func: lambda f: _call(func, [f(*x) for x in xs]),  #617 (line in Coconut source)
                    _of_results(rs, _coconut_where_result_1, len(xs)))))  #616 (line in Coconut source)


        if not _coconut_match_check_8:  #620 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #620 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #620 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #620 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #620 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #620 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_30  #620 (line in Coconut source)
                if not _coconut_match_kwargs:  #620 (line in Coconut source)
                    _coconut_match_check_8 = True  #620 (line in Coconut source)
            if _coconut_match_check_8:  #620 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #620 (line in Coconut source)
                args = _coconut_match_set_name_args  #620 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #620 (line in Coconut source)
                if (hasattr)(origin, "_fields") and issubclass(origin, Newtype):  #624 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(  #626 (line in Coconut source)
                        rs, _builtins.list(field_types(origin, args, origin).values())[0], ((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")))  #627 (line in Coconut source)
                else:  #624 (line in Coconut source)
                    _coconut_match_check_8 = False  #620 (line in Coconut source)

        if not _coconut_match_check_8:  #629 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #629 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #629 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #629 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #629 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #629 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_31  #629 (line in Coconut source)
                if not _coconut_match_kwargs:  #629 (line in Coconut source)
                    _coconut_match_check_8 = True  #629 (line in Coconut source)
            if _coconut_match_check_8:  #629 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #629 (line in Coconut source)
                args = _coconut_match_set_name_args  #629 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #629 (line in Coconut source)
                if (isinstance)(origin, type) and _union_variants(origin):  #629 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(  #630 (line in Coconut source)
                        rs,  #631 (line in Coconut source)
                        *(_constructor_case(cls, args, origin) for cls in _union_variants(origin)))  #632 (line in Coconut source)
                else:  #629 (line in Coconut source)
                    _coconut_match_check_8 = False  #629 (line in Coconut source)

        if not _coconut_match_check_8:  #634 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #634 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #634 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #634 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #634 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #634 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_32  #634 (line in Coconut source)
                if not _coconut_match_kwargs:  #634 (line in Coconut source)
                    _coconut_match_check_8 = True  #634 (line in Coconut source)
            if _coconut_match_check_8:  #634 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #634 (line in Coconut source)
                args = _coconut_match_set_name_args  #634 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #634 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #634 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(  #634 (line in Coconut source)
                        rs, _constructor_case(origin, args, origin))  #635 (line in Coconut source)
                else:  #634 (line in Coconut source)
                    _coconut_match_check_8 = False  #634 (line in Coconut source)

        if not _coconut_match_check_8:  #637 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #637 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #637 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #637 (line in Coconut source)
                if not _coconut_match_kwargs:  #637 (line in Coconut source)
                    _coconut_match_check_8 = True  #637 (line in Coconut source)
            if _coconut_match_check_8:  #637 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #637 (line in Coconut source)

                raise TypeError("no CoSerial instance for " + repr(tp))  #638 (line in Coconut source)



        if _coconut_match_check_8 is False:  #573 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _coseries_as:', _coconut_match_args, _coconut_match_kwargs)  #573 (line in Coconut source)




@_coconut_tco  #641 (line in Coconut source)
def _unwound(s: Series) -> Series[T.List[T.Any]]:  #641 (line in Coconut source)
    """All of a series' values at once."""  #642 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(s), _unwound_split)  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwound)  #641 (line in Coconut source)


if TYPE_CHECKING:  #646 (line in Coconut source)
    @_coconut_tco  #646 (line in Coconut source)
    def _unwound_split(split: T.Any) -> Series:  #646 (line in Coconut source)

        _coconut_case_split_1 = split  #648 (line in Coconut source)
        if _coconut_case_split_1:  #648 (line in Coconut source)
            return (fmap)(lambda xs: [_coconut_case_split_1.x[0], *xs], _unwound(_coconut_case_split_1.x[1]))  #648 (line in Coconut source)
        return pure_([])  #649 (line in Coconut source)


else:  #646 (line in Coconut source)
    @_coconut_tco  #646 (line in Coconut source)
    @_coconut_match_params('0 split', {"split": 'T.Any', "return": 'Series'})  #647 (line in Coconut source)
    def _unwound_split(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #646 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #646 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #646 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #646 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #646 (line in Coconut source)
        if not _coconut_match_check_9:  #648 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #648 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("split" in _coconut_match_kwargs)):  #648 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("split")  #648 (line in Coconut source)
                _coconut_match_set_name_split = _coconut_match_temp_33  #648 (line in Coconut source)
                if not _coconut_match_kwargs:  #648 (line in Coconut source)
                    _coconut_match_check_9 = True  #648 (line in Coconut source)
            if _coconut_match_check_9:  #648 (line in Coconut source)
                split = _coconut_match_set_name_split  #648 (line in Coconut source)
                if split:  #648 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(lambda xs: [split.x[0], *xs], _unwound(split.x[1]))  #648 (line in Coconut source)
                else:  #648 (line in Coconut source)
                    _coconut_match_check_9 = False  #648 (line in Coconut source)

        if not _coconut_match_check_9:  #649 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #649 (line in Coconut source)
            if _coconut_match_args_len == 1:  #649 (line in Coconut source)
                if not _coconut_match_kwargs:  #649 (line in Coconut source)
                    _coconut_match_check_9 = True  #649 (line in Coconut source)
            if _coconut_match_check_9:  #649 (line in Coconut source)

                return _coconut_tail_call_of(pure_)([])  #649 (line in Coconut source)



        if _coconut_match_check_9 is False:  #646 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unwound_split:', _coconut_match_args, _coconut_match_kwargs)  #646 (line in Coconut source)




@_coconut_tco  #652 (line in Coconut source)
def _of_results(rs: Series, tp: T.Any, n: int) -> Series:  #652 (line in Coconut source)
    """Functions of n results."""  #653 (line in Coconut source)
    if n == 0:  #654 (line in Coconut source)
        return rs  #654 (line in Coconut source)
    return _coconut_tail_call_of(coseries)(tp, _of_results(rs, tp, n - 1))  #654 (line in Coconut source)


# Instances for other modules' types, and the types that say which numbers
# and lists they hold (which are QuickCheck's):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_results)  #652 (line in Coconut source)


def _wrapping(  #661 (line in Coconut source)
    tp: T.Any,  #662 (line in Coconut source)
    wrap: _coconut.typing.Callable[[T.Any], T.Any],  #663 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #664 (line in Coconut source)
    get: _coconut.typing.Callable[[T.Any], T.Any]  #665 (line in Coconut source)
    ) -> None:  #666 (line in Coconut source)
    @instance(tp)  #667 (line in Coconut source)
    class _Wrapping():  #668 (line in Coconut source)
        @staticmethod  #669 (line in Coconut source)
        @_coconut_tco  #670 (line in Coconut source)
        def __series__(inner: T.Any=int) -> Series:  #670 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(wrap, suchThat(series(inner), pred))  #671 (line in Coconut source)


        @staticmethod  #674 (line in Coconut source)
        @_coconut_tco  #675 (line in Coconut source)
        def __coseries__(rs: Series, inner: T.Any=int) -> Series:  #675 (line in Coconut source)
            return _coconut_tail_call_of(_via)(rs, inner, get)  #675 (line in Coconut source)



        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T, "Series": lambda: Series})  #675 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapping)  #661 (line in Coconut source)


_wrapping(Positive, Positive, (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), ((lambda _coconut_obj: _coconut_obj.getPositive) if TYPE_CHECKING else _coconut.operator.attrgetter("getPositive")))  #678 (line in Coconut source)
_wrapping(NonNegative, NonNegative, (_coconut_complex_partial(_coconut.operator.ge, {1: 0}, 2, ())), ((lambda _coconut_obj: _coconut_obj.getNonNegative) if TYPE_CHECKING else _coconut.operator.attrgetter("getNonNegative")))  #679 (line in Coconut source)
_wrapping(NonZero, NonZero, (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ())), ((lambda _coconut_obj: _coconut_obj.getNonZero) if TYPE_CHECKING else _coconut.operator.attrgetter("getNonZero")))  #680 (line in Coconut source)


@instance(NonEmptyList)  #683 (line in Coconut source)
class _NonEmptyListSerial():  #684 (line in Coconut source)
    @staticmethod  #685 (line in Coconut source)
    @_coconut_tco  #686 (line in Coconut source)
    def __series__(inner: T.Any=int) -> Series:  #686 (line in Coconut source)
        return _coconut_tail_call_of(cons)(lambda x, xs: NonEmptyList([x, *xs]), inner, T.List[inner])  #687 (line in Coconut source)


    @staticmethod  #689 (line in Coconut source)
    @_coconut_tco  #690 (line in Coconut source)
    def __coseries__(rs: Series, inner: T.Any=int) -> Series:  #690 (line in Coconut source)
        return _coconut_tail_call_of(_via)(  #690 (line in Coconut source)
            rs, T.List[inner], ((lambda _coconut_obj: _coconut_obj.getNonEmpty) if TYPE_CHECKING else _coconut.operator.attrgetter("getNonEmpty")))  #691 (line in Coconut source)


#: newtype NonEmpty a = NonEmpty { getNonEmpty :: [a] }

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #690 (line in Coconut source)

NonEmpty = NonEmptyList  #696 (line in Coconut source)


@instance(Natural)  #699 (line in Coconut source)
class _NaturalSerial(Natural):  #700 (line in Coconut source)
    @staticmethod  #701 (line in Coconut source)
    @_coconut_tco  #702 (line in Coconut source)
    def __series__() -> Series:  #702 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Natural, generate(lambda d: range(d + 1)))  #702 (line in Coconut source)


    @staticmethod  #704 (line in Coconut source)
    @_coconut_tco  #705 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #705 (line in Coconut source)
        return _coconut_tail_call_of(_by_case)(rs, _Case((_coconut_complex_partial(_coconut.operator.le, {1: 0}, 2, ())), lambda _: (), ()), _Case((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), lambda n: (n - 1,), (Natural,)))  #706 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #706 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #706 (line in Coconut source)

@instance(FixedInt)  #709 (line in Coconut source)
class _FixedIntSerial(FixedInt):  #710 (line in Coconut source)
    @classmethod  #711 (line in Coconut source)
    @_coconut_tco  #712 (line in Coconut source)
    def __series__(cls) -> Series:  #712 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(cls, suchThat(  #713 (line in Coconut source)
            series(int if cls._signed else Natural),  #714 (line in Coconut source)
            lambda n: int(cls.__minBound__()) <= n <= int(cls.__maxBound__())))  #715 (line in Coconut source)


    @classmethod  #718 (line in Coconut source)
    @_coconut_tco  #719 (line in Coconut source)
    def __coseries__(cls, rs: Series) -> Series:  #719 (line in Coconut source)
        return _coconut_tail_call_of(_via)(  #719 (line in Coconut source)
            rs, int if cls._signed else Natural, int)  #720 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #719 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #719 (line in Coconut source)

@instance(_Fraction)  #724 (line in Coconut source)
class _FractionSerial(_Fraction):  #725 (line in Coconut source)
    @staticmethod  #726 (line in Coconut source)
    @_coconut_tco  #727 (line in Coconut source)
    def __series__() -> Series:  #727 (line in Coconut source)
        if TYPE_CHECKING:  #727 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(_Fraction(n, d.getPositive)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #727 (line in Coconut source)
        else:  #727 (line in Coconut source)
            @_coconut_tco  #727 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #727 (line in Coconut source)
            def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #727 (line in Coconut source)
                _coconut_match_check_10 = False  #727 (line in Coconut source)
                if TYPE_CHECKING:  #727 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_sentinel  #727 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_sentinel  #727 (line in Coconut source)
                    n = _coconut_sentinel  #727 (line in Coconut source)
                    d = _coconut_sentinel  #727 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #727 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #727 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #727 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #727 (line in Coconut source)
                if _coconut_match_args_len == 1:  #727 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #727 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #727 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_34[0]  #727 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_34[1]  #727 (line in Coconut source)
                        if not _coconut_match_kwargs:  #727 (line in Coconut source)
                            _coconut_match_check_10 = True  #727 (line in Coconut source)
                if _coconut_match_check_10:  #727 (line in Coconut source)
                    n = _coconut_match_set_name_n  #727 (line in Coconut source)
                    d = _coconut_match_set_name_d  #727 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #727 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __series__() -> Series = series(_Ratio) |> fmap$(def ((n, d)) => _Fraction(n, d.getPositive))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #727 (line in Coconut source)
                if _coconut_match_check_10 is False:  #727 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __series__() -> Series = series(_Ratio) |> fmap$(def ((n, d)) => _Fraction(n, d.getPositive))', _coconut_match_args, _coconut_match_kwargs)  #727 (line in Coconut source)
                return _coconut_tail_call_of(_Fraction)(n, d.getPositive)  #727 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(_Fraction(n, d.getPositive)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4), series(_Ratio))  #727 (line in Coconut source)


    @staticmethod  #729 (line in Coconut source)
    @_coconut_tco  #730 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #730 (line in Coconut source)
        return _coconut_tail_call_of(_via)(  #730 (line in Coconut source)
            rs, _Ratio, lambda q: (q.numerator, Positive(q.denominator)))  #731 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #730 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #730 (line in Coconut source)

@instance(complex)  #735 (line in Coconut source)
class _ComplexSerial(complex):  #736 (line in Coconut source)
    @staticmethod  #737 (line in Coconut source)
    @_coconut_tco  #738 (line in Coconut source)
    def __series__() -> Series:  #738 (line in Coconut source)
        if TYPE_CHECKING:  #738 (line in Coconut source)
            _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(complex(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #738 (line in Coconut source)
        else:  #738 (line in Coconut source)
            @_coconut_tco  #738 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #738 (line in Coconut source)
            def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #738 (line in Coconut source)
                _coconut_match_check_11 = False  #738 (line in Coconut source)
                if TYPE_CHECKING:  #738 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #738 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #738 (line in Coconut source)
                    x = _coconut_sentinel  #738 (line in Coconut source)
                    y = _coconut_sentinel  #738 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #738 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #738 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #738 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #738 (line in Coconut source)
                if _coconut_match_args_len == 1:  #738 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #738 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2):  #738 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35[0]  #738 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_35[1]  #738 (line in Coconut source)
                        if not _coconut_match_kwargs:  #738 (line in Coconut source)
                            _coconut_match_check_11 = True  #738 (line in Coconut source)
                if _coconut_match_check_11:  #738 (line in Coconut source)
                    x = _coconut_match_set_name_x  #738 (line in Coconut source)
                    y = _coconut_match_set_name_y  #738 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #738 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __series__() -> Series = series(_ComplexParts) |> fmap$(def ((x, y)) => complex(x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #738 (line in Coconut source)
                if _coconut_match_check_11 is False:  #738 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __series__() -> Series = series(_ComplexParts) |> fmap$(def ((x, y)) => complex(x, y))', _coconut_match_args, _coconut_match_kwargs)  #738 (line in Coconut source)
                return _coconut_tail_call_of(complex)(x, y)  #738 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(complex(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5), series(_ComplexParts))  #738 (line in Coconut source)


    @staticmethod  #740 (line in Coconut source)
    @_coconut_tco  #741 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #741 (line in Coconut source)
        return _coconut_tail_call_of(_via)(  #741 (line in Coconut source)
            rs, _ComplexParts, lambda z: (z.real, z.imag))  #742 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #741 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #741 (line in Coconut source)

__all__ = [  #746 (line in Coconut source)
    "Series",  #747 (line in Coconut source)
    "asSeries",  #748 (line in Coconut source)
    "runSeries",  #749 (line in Coconut source)
    "list",  #750 (line in Coconut source)
    "listM",  #751 (line in Coconut source)
    "listSeries",  #752 (line in Coconut source)
    "generate",  #753 (line in Coconut source)
    "getDepth",  #754 (line in Coconut source)
    "localDepth",  #755 (line in Coconut source)
    "decDepth",  #756 (line in Coconut source)
    "decDepthChecked",  #757 (line in Coconut source)
    "fixDepth",  #758 (line in Coconut source)
    "limit",  #759 (line in Coconut source)
    "suchThat",  #760 (line in Coconut source)
    "constM",  #761 (line in Coconut source)
    "newtypeCons",  #762 (line in Coconut source)
    "cons",  #763 (line in Coconut source)
    "cons0",  #764 (line in Coconut source)
    "cons1",  #765 (line in Coconut source)
    "cons2",  #766 (line in Coconut source)
    "cons3",  #767 (line in Coconut source)
    "cons4",  #768 (line in Coconut source)
    "cons5",  #769 (line in Coconut source)
    "cons6",  #770 (line in Coconut source)
    "newtypeAlts",  #771 (line in Coconut source)
    "alts",  #772 (line in Coconut source)
    "alts0",  #773 (line in Coconut source)
    "alts1",  #774 (line in Coconut source)
    "alts2",  #775 (line in Coconut source)
    "alts3",  #776 (line in Coconut source)
    "alts4",  #777 (line in Coconut source)
    "alts5",  #778 (line in Coconut source)
    "alts6",  #779 (line in Coconut source)
    "Char",  #780 (line in Coconut source)
    "series",  #781 (line in Coconut source)
    "genericSeries",  #782 (line in Coconut source)
    "Fn",  #783 (line in Coconut source)
    "coseries",  #784 (line in Coconut source)
    "genericCoseries",  #785 (line in Coconut source)
    "Positive",  #786 (line in Coconut source)
    "NonNegative",  #787 (line in Coconut source)
    "NonZero",  #788 (line in Coconut source)
    "NonEmpty", "_coconut_op_U3e_U3e_U2d", "_coconut_op_U3c_U7e_U3e", "_coconut_op_U3e_U3c",  #789 (line in Coconut source)
    "Depth"]  #793 (line in Coconut source)
