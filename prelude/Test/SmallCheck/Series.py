#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8c7c89d5

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from prelude.Data.Int import FixedInt  #37 (line in Coconut source)
from prelude.Data.Void import Void  #38 (line in Coconut source)
from prelude.Data.Void import absurd  #38 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #39 (line in Coconut source)
from prelude.Test.QuickCheck import NonEmptyList  #40 (line in Coconut source)
from prelude.Test.QuickCheck import NonNegative  #40 (line in Coconut source)
from prelude.Test.QuickCheck import NonZero  #40 (line in Coconut source)
from prelude.Test.QuickCheck import Positive  #40 (line in Coconut source)
from prelude.Test.QuickCheck import _matches  #40 (line in Coconut source)
from prelude.typevars import TypeForm  #43 (line in Coconut source)
from prelude.util import _union_variants  #44 (line in Coconut source)
from prelude.util import field_types  #44 (line in Coconut source)
from prelude.util import type_parts  #44 (line in Coconut source)


#: type Depth = Int
if TYPE_CHECKING:  #48 (line in Coconut source)
    Depth = _coconut.TypeAliasType("Depth", 'int')  # type: _coconut.typing.TypeAlias  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    Depth = _coconut_type_alias('Depth', 'int', _coconut.globals())  #48 (line in Coconut source)


_mzero: Logic[T.Any] = choose(())  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #53 (line in Coconut source)

@_coconut_tco  #53 (line in Coconut source)
def _done(x: _coconut_typevar_A_0) -> Logic[_coconut_typevar_A_0]:  #53 (line in Coconut source)
    return _coconut_tail_call_of(_mzero.__pure__)(x)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_done)  #53 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #85 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #88 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #93 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #98 (line in Coconut source)
if TYPE_CHECKING:  #56 (line in Coconut source)
    class _coconut_data_fields_Series(_coconut.typing.Tuple['_coconut.typing.Callable[[int], Logic[_coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #56 (line in Coconut source)
        __match_args__ = ('unSeries',)  #56 (line in Coconut source)
        def __new__(cls, unSeries: '_coconut.typing.Callable[[int], Logic[_coconut_typevar_A_1]]'):  #56 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def unSeries(self) -> '_coconut.typing.Callable[[int], Logic[_coconut_typevar_A_1]]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    class _coconut_data_fields_Series(_coconut.typing.NamedTuple("Series", [("unSeries", '_coconut.typing.Callable[[int], Logic[_coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #56 (line in Coconut source)
        __slots__ = ()  #56 (line in Coconut source)
class Series(_coconut_data_fields_Series[_coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #56 (line in Coconut source)
    """
    newtype Series m a
    -- the values for each depth, as a Logic computation, so that a lifted
    --  action can run while they're found
    """  #61 (line in Coconut source)

    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('unSeries',)  #56 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        unSeries: _coconut.typing.Callable[[int], Logic[_coconut_typevar_A_1]]  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSeries,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

    def __repr__(self) -> str:  #63 (line in Coconut source)
        return "<Series>"  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    def __pure__(x: T.Any) -> Series:  #66 (line in Coconut source)
        return Series(lambda _: _done(x))  #66 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    def __fail__(msg: str) -> Series:  #69 (line in Coconut source)
        return _none  #69 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    def __empty__() -> Series:  #72 (line in Coconut source)
        return _none  #72 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    def __mempty__() -> Series:  #75 (line in Coconut source)
        return _none  #75 (line in Coconut source)


    @staticmethod  #77 (line in Coconut source)
    def __lift__(m: T.Any) -> Series:  #78 (line in Coconut source)
        return Series(lambda _: _mzero.__lift__(m))  #78 (line in Coconut source)


    @staticmethod  #80 (line in Coconut source)
    def __liftIO__(io: T.Any) -> Series:  #81 (line in Coconut source)
        return Series(lambda _: _mzero.__liftIO__(io))  #81 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> Series[_coconut_typevar_B_0]:  #83 (line in Coconut source)
        return Series(lambda d: (fmap)(func, self.unSeries(d)))  #83 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], Series[_coconut_typevar_B_1]]) -> Series[_coconut_typevar_B_1]:  #85 (line in Coconut source)
        return Series(lambda d: (bind)(self.unSeries(d), (lambda x: runSeries(d, func(x)))))  #86 (line in Coconut source)


    def __alt__(self, other: Series[_coconut_typevar_B_2]) -> Series[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_2]]:  #88 (line in Coconut source)
        return Series(lambda d: self.unSeries(d).__alt__(runSeries(d, other)))  #89 (line in Coconut source)


    @_coconut_tco  #91 (line in Coconut source)
    def __mappend__(self, other: Series[_coconut_typevar_B_3]) -> Series[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_3]]:  #91 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #91 (line in Coconut source)


    def __interleave__(self, other: Series[_coconut_typevar_B_4]) -> Series[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_4]]:  #93 (line in Coconut source)
        return Series(lambda d: interleave(self.unSeries(d), runSeries(d, other)))  #94 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __or__(self, other: Series[_coconut_typevar_B_5]) -> Series[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_5]]:  #96 (line in Coconut source)
        return _coconut_tail_call_of(self.__interleave__)(other)  #96 (line in Coconut source)


    def __fairBind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], Series[_coconut_typevar_B_6]]) -> Series[_coconut_typevar_B_6]:  #98 (line in Coconut source)
        return Series(lambda d: fairBind(self.unSeries(d), lambda x: runSeries(d, func(x))))  #99 (line in Coconut source)


    def __msplit__(self) -> Series:  #101 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                d = _coconut.typing.cast(_coconut.typing.Any, None)  #103 (line in Coconut source)
            else:  #101 (line in Coconut source)
                try: d = _coconut_lambda_locals_0['d'] if 'd' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #101 (line in Coconut source)
                except _coconut.NameError: pass  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((x, Series(lambda _: rest))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #103 (line in Coconut source)
            else:  #101 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #101 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
                    _coconut_match_check_0 = False  #101 (line in Coconut source)
                    if TYPE_CHECKING:  #101 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #101 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_sentinel  #101 (line in Coconut source)
                        x = _coconut_sentinel  #101 (line in Coconut source)
                        rest = _coconut_sentinel  #101 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #101 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #101 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #101 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #101 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #101 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #101 (line in Coconut source)
                            if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                _coconut_match_check_0 = True  #101 (line in Coconut source)
                    if _coconut_match_check_0:  #101 (line in Coconut source)
                        x = _coconut_match_set_name_x  #101 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #101 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #101 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'d => msplit(self.unSeries(d)) |> fmap$(fmap$(def ((x, rest)) => (x, Series(_ => rest))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #101 (line in Coconut source)
                    if _coconut_match_check_0 is False:  #101 (line in Coconut source)
                        raise _coconut_FunctionMatchError('d => msplit(self.unSeries(d)) |> fmap$(fmap$(def ((x, rest)) => (x, Series(_ => rest))))', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)
                    return (x, Series(lambda _: rest))  #103 (line in Coconut source)

            return _coconut_lambda_0  #101 (line in Coconut source)
        return Series(  #101 (line in Coconut source)
            lambda d: (fmap)(_coconut_lambda_partial(fmap, ((lambda _coconut_lambda_arg_0: ([((x, Series(lambda _: rest))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: d, ))))), msplit(self.unSeries(d))))  #103 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSeries',))  #101 (line in Coconut source)

_none: Series[T.Any] = Series(lambda _: _mzero)  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def asSeries(s: T.Any) -> Series:  #110 (line in Coconut source)
    """
    asSeries resolves placeholders, like pure(x) and empty, to a Series.
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(s, _none)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asSeries)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def runSeries(depth: Depth, s: T.Any) -> Logic:  #117 (line in Coconut source)
    """
    runSeries :: Depth -> Series m a -> LogicT m a
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(asSeries(s).unSeries)(depth)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSeries)  #117 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def list(depth: Depth, s: Series[_coconut_typevar_A_2]) -> T.List[_coconut_typevar_A_2]:  #124 (line in Coconut source)
    """
    list :: Depth -> Series Identity a -> [a]
    -- the values of a series, up to a depth
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(observeAll)(runSeries(depth, s))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list)  #124 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def listM(depth: Depth, s: Series[T.Any]) -> T.Any:  #132 (line in Coconut source)
    """
    listM :: Applicative m => Depth -> Series m a -> m [a]
    -- list, for a series with actions in it
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(observeAllT)(runSeries(depth, s))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listM)  #132 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def listSeries(depth: Depth, tp: TypeForm[_coconut_typevar_A_3]) -> T.List[_coconut_typevar_A_3]:  #140 (line in Coconut source)
    """
    listSeries :: Serial Identity a => Depth -> [a]
    -- the values of a type, up to a depth
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(list)(depth, series(tp))  #145 (line in Coconut source)


# Making series:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listSeries)  #140 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #151 (line in Coconut source)

def generate(func: _coconut.typing.Callable[[Depth], _coconut.typing.Iterable[_coconut_typevar_A_4]]) -> Series[_coconut_typevar_A_4]:  #151 (line in Coconut source)
    """
    generate :: (Depth -> [a]) -> Series m a
    -- the values for each depth, as a list
    """  #155 (line in Coconut source)
    return Series(lambda d: choose(func(d)))  #156 (line in Coconut source)


#: getDepth :: Series m Depth
if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #151 (line in Coconut source)


getDepth: Series[int] = Series(lambda d: _done(d))  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #163 (line in Coconut source)

def localDepth(func: _coconut.typing.Callable[[Depth], Depth], s: Series[_coconut_typevar_A_5]) -> Series[_coconut_typevar_A_5]:  #163 (line in Coconut source)
    """
    localDepth :: (Depth -> Depth) -> Series m a -> Series m a
    -- s, at another depth
    """  #167 (line in Coconut source)
    return Series(lambda d: runSeries(func(d), s))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localDepth)  #163 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #171 (line in Coconut source)

def decDepth(s: Series[_coconut_typevar_A_6]) -> Series[_coconut_typevar_A_6]:  #171 (line in Coconut source)
    """
    decDepth :: Series m a -> Series m a
    -- s at one less than the depth, or nothing at depth 0
    """  #175 (line in Coconut source)
    return Series(lambda d: runSeries(d - 1, s) if d > 0 else _mzero)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decDepth)  #171 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #179 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #179 (line in Coconut source)

def decDepthChecked(base: Series[_coconut_typevar_A_7], s: Series[_coconut_typevar_B_7]) -> Series[_coconut.typing.Union[_coconut_typevar_A_7, _coconut_typevar_B_7]]:  #179 (line in Coconut source)
    """
    decDepthChecked :: Series m a -> Series m a -> Series m a
    -- s at one less than the depth, or base at depth 0
    """  #183 (line in Coconut source)
    return Series(lambda d: runSeries(d - 1, s) if d > 0 else runSeries(d, base))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decDepthChecked)  #179 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #187 (line in Coconut source)

def fixDepth(s: Series[_coconut_typevar_A_8]) -> Series[Series[_coconut_typevar_A_8]]:  #187 (line in Coconut source)
    """
    fixDepth :: Series m a -> Series m (Series m a)
    -- s at the current depth, whatever depth it's used at
    """  #191 (line in Coconut source)
    return Series(lambda d: _done(localDepth(const(d), s)))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixDepth)  #187 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #195 (line in Coconut source)

def limit(n: int, s: Series[_coconut_typevar_A_9]) -> Series[_coconut_typevar_A_9]:  #195 (line in Coconut source)
    """
    limit :: forall m a . Monad m => Int -> Series m a -> Series m a
    -- the first n values
    """  #199 (line in Coconut source)
    return Series(lambda d: _limit(n, runSeries(d, s)))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limit)  #195 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _limit(n: int, m: Logic) -> Logic:  #203 (line in Coconut source)
    if n <= 0:  #204 (line in Coconut source)
        return _mzero  #204 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(m), _coconut_partial(_limited, n))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #203 (line in Coconut source)


if TYPE_CHECKING:  #207 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    def _limited(n: int, split: T.Any) -> Logic:  #207 (line in Coconut source)

        _coconut_case_split_0 = split  #209 (line in Coconut source)
        if _coconut_case_split_0:  #209 (line in Coconut source)
            return _done(_coconut_case_split_0.x[0]).__alt__(delay(lambda: _limit(n - 1, _coconut_case_split_0.x[1])))  #209 (line in Coconut source)
        return _mzero  #210 (line in Coconut source)


else:  #207 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    @_coconut_match_params('0 n, split', {"n": 'int', "split": 'T.Any', "return": 'Logic'})  #208 (line in Coconut source)
    def _limited(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #207 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #207 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #207 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #207 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #207 (line in Coconut source)
        if not _coconut_match_check_1:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("split" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #209 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("split")  #209 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_1  #209 (line in Coconut source)
                _coconut_match_set_name_split = _coconut_match_temp_2  #209 (line in Coconut source)
                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                    _coconut_match_check_1 = True  #209 (line in Coconut source)
            if _coconut_match_check_1:  #209 (line in Coconut source)
                n = _coconut_match_set_name_n  #209 (line in Coconut source)
                split = _coconut_match_set_name_split  #209 (line in Coconut source)
                if split:  #209 (line in Coconut source)

                    return _coconut_tail_call_of(_done(split.x[0]).__alt__)(delay(lambda: _limit(n - 1, split.x[1])))  #209 (line in Coconut source)
                else:  #209 (line in Coconut source)
                    _coconut_match_check_1 = False  #209 (line in Coconut source)

        if not _coconut_match_check_1:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #210 (line in Coconut source)
            if _coconut_match_args_len == 2:  #210 (line in Coconut source)
                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                    _coconut_match_check_1 = True  #210 (line in Coconut source)
            if _coconut_match_check_1:  #210 (line in Coconut source)

                return _mzero  #210 (line in Coconut source)



        if _coconut_match_check_1 is False:  #207 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _limited:', _coconut_match_args, _coconut_match_kwargs)  #207 (line in Coconut source)




_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def suchThat(s: Series[_coconut_typevar_A_10], pred: _coconut.typing.Callable[[_coconut_typevar_A_10], bool]) -> Series[_coconut_typevar_A_10]:  #213 (line in Coconut source)
    """
    suchThat :: Series m a -> (a -> Bool) -> Series m a
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of((bind))(asSeries(s), (lambda x: pure_(x) if pred(x) else _none))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThat)  #213 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #220 (line in Coconut source)

@_coconut_tco  #220 (line in Coconut source)
def pure_(x: _coconut_typevar_A_11) -> Series[_coconut_typevar_A_11]:  #220 (line in Coconut source)
    return _coconut_tail_call_of(Series.__pure__)(x)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure_)  #220 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def constM(m: T.Any) -> T.Any:  #223 (line in Coconut source)
    """
    constM :: Monad m => m b -> m (a -> b)
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const, m)  #227 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(constM)  #223 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def _coconut_op_U3c_U7e_U3e(funcs: T.Any, s: T.Any) -> Series:  #234 (line in Coconut source)
    """
    (<~>) :: Monad m => Series m (a -> b) -> Series m a -> Series m b
    -- a fair ap
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3e_U2d))(asSeries(funcs), (lambda func: (fmap)(func, asSeries(s))))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7e_U3e)  #234 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _coconut_op_U3e_U3c(s: Series, t: Series) -> Series:  #242 (line in Coconut source)
    """
    (><) :: Monad m => Series m a -> Series m b -> Series m (a,b)
    -- pairs, fairly
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3e_U2d))(s, (lambda x: (fmap)(lambda y: (x, y), asSeries(t))))  #247 (line in Coconut source)


# Constructors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3c)  #242 (line in Coconut source)


def _values(types: _coconut.typing.Iterable[T.Any]) -> Series[T.Tuple[T.Any, ...]]:  #253 (line in Coconut source)
    """A value for each of the types."""  #254 (line in Coconut source)
    return reduce(  #255 (line in Coconut source)
        lambda found, tp: (_coconut_op_U3e_U3e_U2d)(found, (lambda xs: (fmap)(lambda x: (*xs, x), series(tp)))),  #256 (line in Coconut source)
        types,  #257 (line in Coconut source)
        pure_(()))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #253 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def newtypeCons(func: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any) -> Series:  #262 (line in Coconut source)
    """
    newtypeCons :: Serial m a => (a->b) -> Series m b
    -- a constructor that doesn't count towards the depth
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(func, series(tp))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newtypeCons)  #262 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def cons(func: _coconut.typing.Callable[..., T.Any], *types: T.Any) -> Series:  #270 (line in Coconut source)
    """
    cons(func, *types) is what func makes from values of the types, whose
    depth is one more than theirs: Haskell's cons1, cons2, …, which are the
    same function here, and need to be told the types.
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(decDepth)((fmap)(lambda xs: func(*xs), _values(types)))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #270 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #279 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def cons0(x: _coconut_typevar_A_12) -> Series[_coconut_typevar_A_12]:  #279 (line in Coconut source)
    """
    cons0 :: a -> Series m a
    -- one value, at depth 1
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(decDepth)(pure_(x))  #284 (line in Coconut source)


#: cons1 :: Serial m a => (a->b) -> Series m b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons0)  #279 (line in Coconut source)


cons1 = cons  #288 (line in Coconut source)
#: cons2 :: (Serial m a, Serial m b) => (a->b->c) -> Series m c
cons2 = cons  #290 (line in Coconut source)
#: cons3 :: (Serial m a, Serial m b, Serial m c) => (a->b->c->d) -> Series m d
cons3 = cons  #292 (line in Coconut source)
#: cons4 :: (Serial m a, …) => (a->b->c->d->e) -> Series m e
cons4 = cons  #294 (line in Coconut source)
#: cons5 :: (Serial m a, …) => (a->b->c->d->e->f) -> Series m f
cons5 = cons  #296 (line in Coconut source)
#: cons6 :: (Serial m a, …) => (a->b->c->d->e->f->g) -> Series m g
cons6 = cons  #298 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def newtypeAlts(rs: Series, tp: T.Any) -> Series:  #301 (line in Coconut source)
    """
    newtypeAlts :: CoSerial m a => Series m b -> Series m (a->b)
    -- alts for a constructor that doesn't count towards the depth
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(coseries)(tp, rs)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newtypeAlts)  #301 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def alts(rs: Series, *types: T.Any) -> Series:  #309 (line in Coconut source)
    """
    alts(rs, *types) is the functions of a constructor's fields, which have
    the given types, whose results are from rs. They take one argument at a
    time, and at depth 0 they're constants. It's Haskell's alts1, alts2, …
    """  #314 (line in Coconut source)
    if not types:  #315 (line in Coconut source)
        return _coconut_tail_call_of(asSeries)(rs)  #315 (line in Coconut source)
    return _coconut_tail_call_of((bind))(fixDepth(rs), (lambda fixed: decDepthChecked(  #315 (line in Coconut source)
        (fmap)(lambda x: reduce(lambda y, _: const(y), types, x), fixed),  #316 (line in Coconut source)
        _functions(types, fixed))))  #317 (line in Coconut source)


#: alts0 :: Series m a -> Series m a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(alts)  #309 (line in Coconut source)


alts0 = alts  #322 (line in Coconut source)
#: alts1 :: CoSerial m a => Series m b -> Series m (a->b)
alts1 = alts  #324 (line in Coconut source)
#: alts2 :: (CoSerial m a, CoSerial m b) => Series m c -> Series m (a->b->c)
alts2 = alts  #326 (line in Coconut source)
#: alts3 :: (CoSerial m a, …) => Series m d -> Series m (a->b->c->d)
alts3 = alts  #328 (line in Coconut source)
#: alts4 :: (CoSerial m a, …) => Series m e -> Series m (a->b->c->d->e)
alts4 = alts  #330 (line in Coconut source)
#: alts5 :: (CoSerial m a, …) => Series m f -> Series m (a->b->c->d->e->f)
alts5 = alts  #332 (line in Coconut source)
#: alts6 :: (CoSerial m a, …) => Series m g -> Series m (a->b->c->d->e->f->g)
alts6 = alts  #334 (line in Coconut source)


# Types:


class Char(str):  #340 (line in Coconut source)
    """
    type Char
    -- a str of one letter: series(Char) is "a", "b", …, while series(str)
    --  is strs of any length (the values are ordinary strs)
    """  #345 (line in Coconut source)

    @staticmethod  #347 (line in Coconut source)
    @_coconut_tco  #348 (line in Coconut source)
    def __series__() -> Series[str]:  #348 (line in Coconut source)
        return _coconut_tail_call_of(generate)(lambda d: (chr(97 + i) for i in range(min(d + 1, 26))))  #348 (line in Coconut source)


    @staticmethod  #350 (line in Coconut source)
    @_coconut_tco  #351 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #351 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda func: lambda c: func(ord(c) - 97), coseries(Natural, rs))  #351 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #351 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #351 (line in Coconut source)

if TYPE_CHECKING:  #354 (line in Coconut source)
    _Ratio = _coconut.TypeAliasType("_Ratio", '(_coconut.typing.Tuple[int, Positive[int]])')  # type: _coconut.typing.TypeAlias  #354 (line in Coconut source)
else:  #354 (line in Coconut source)
    _Ratio = _coconut_type_alias('_Ratio', '(_coconut.typing.Tuple[int, Positive[int]])', _coconut.globals())  #354 (line in Coconut source)

if TYPE_CHECKING:  #355 (line in Coconut source)
    _FloatParts = _coconut.TypeAliasType("_FloatParts", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #355 (line in Coconut source)
else:  #355 (line in Coconut source)
    _FloatParts = _coconut_type_alias('_FloatParts', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #355 (line in Coconut source)

if TYPE_CHECKING:  #356 (line in Coconut source)
    _ComplexParts = _coconut.TypeAliasType("_ComplexParts", '(_coconut.typing.Tuple[float, float])')  # type: _coconut.typing.TypeAlias  #356 (line in Coconut source)
else:  #356 (line in Coconut source)
    _ComplexParts = _coconut_type_alias('_ComplexParts', '(_coconut.typing.Tuple[float, float])', _coconut.globals())  #356 (line in Coconut source)



def _float_parts(x: float) -> (_coconut.typing.Tuple[int, int]):  #359 (line in Coconut source)
    """x as an odd number times a power of 2."""  #360 (line in Coconut source)
    _coconut_where_mantissa_0, _coconut_where_exp_0 = _math.frexp(x)  #362 (line in Coconut source)
    _coconut_where_n_0 = int(_coconut_where_mantissa_0 * 2**53)  #363 (line in Coconut source)
    _coconut_where_two_0 = ((_coconut_where_n_0 & -_coconut_where_n_0).bit_length() - 1)  #364 (line in Coconut source)


    return (0, 0) if x == 0 or not _math.isfinite(x) else (_coconut_where_n_0 if _coconut_where_two_0 == 0 else _coconut_where_n_0 >> _coconut_where_two_0, _coconut_where_exp_0 - 53 + _coconut_where_two_0)  #361 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_parts)  #359 (line in Coconut source)


def _shown_ascending(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #367 (line in Coconut source)
    """Whether each of xs comes after the ones before it, so that each set is found in only one order."""  #368 (line in Coconut source)
    _coconut_where_shown_0 = _builtins.list(_builtins.map(show, xs))  #370 (line in Coconut source)


    if TYPE_CHECKING:  #373 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(a < b) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #373 (line in Coconut source)
    else:  #373 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #373 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #373 (line in Coconut source)
            _coconut_match_check_2 = False  #373 (line in Coconut source)
            if TYPE_CHECKING:  #373 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #373 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #373 (line in Coconut source)
                a = _coconut_sentinel  #373 (line in Coconut source)
                b = _coconut_sentinel  #373 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #373 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #373 (line in Coconut source)
            if _coconut_match_args_len == 1:  #373 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #373 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #373 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_3[0]  #373 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_3[1]  #373 (line in Coconut source)
                    if not _coconut_match_kwargs:  #373 (line in Coconut source)
                        _coconut_match_check_2 = True  #373 (line in Coconut source)
            if _coconut_match_check_2:  #373 (line in Coconut source)
                a = _coconut_match_set_name_a  #373 (line in Coconut source)
                b = _coconut_match_set_name_b  #373 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #373 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'shown |> windowsof$(2) |> _builtins.map$(def ((a, b)) => a < b) |> all where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #373 (line in Coconut source)
            if _coconut_match_check_2 is False:  #373 (line in Coconut source)
                raise _coconut_FunctionMatchError('shown |> windowsof$(2) |> _builtins.map$(def ((a, b)) => a < b) |> all where:', _coconut_match_args, _coconut_match_kwargs)  #373 (line in Coconut source)
            return a < b  #373 (line in Coconut source)

    return (all)((_builtins.map)(((lambda _coconut_lambda_arg_0: ([(a < b) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), (windowsof)(2, _coconut_where_shown_0)))  #369 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_ascending)  #367 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #373 (line in Coconut source)

def series(tp: TypeForm[_coconut_typevar_A_13]=int) -> Series[_coconut_typevar_A_13]:  #373 (line in Coconut source)
    """
    series :: Serial m a => Series m a
    -- the values of a type: int, float, bool, str, Char, None, list[a],
    --  tuple[a, b], tuple[a, ...], dict[k, v], frozenset[a], A -> B,
    --  Optional and union types, any class with __series__, or a data type
    --  or union with annotated fields (T.Any gives ints)
    """  #380 (line in Coconut source)
# (a delay keeps a recursive type from unfolding before it has to)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #383 (line in Coconut source)


#: genericSeries :: (Monad m, Generic a, GSerial m (Rep a)) => Series m a
    return Series(lambda d: delay(lambda: runSeries(d, _series_as(_coconut_where_origin_0, _coconut_where_args_0, tp))))  #382 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(series)  #373 (line in Coconut source)


genericSeries = series  #387 (line in Coconut source)


def _either_of(all_series: _coconut.typing.Iterable[Series]) -> Series:  #390 (line in Coconut source)
    """Taking turns, as xs | (ys | (zs | …))."""  #391 (line in Coconut source)
    return reduce(lambda found, s: s | found, reversed(tuple(all_series)))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either_of)  #390 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def _constructor(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> Series:  #395 (line in Coconut source)
    return _coconut_tail_call_of(cons)(cls, *field_types(cls, args, owner).values())  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor)  #395 (line in Coconut source)


if TYPE_CHECKING:  #399 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    def _series_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Series:  #399 (line in Coconut source)
        """series, given tp's origin and args."""  #399 (line in Coconut source)

        _coconut_case_origin_0 = origin  #402 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__series__"):  #402 (line in Coconut source)
            return method(_coconut_case_origin_0, "__series__")(*args)  #402 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #403 (line in Coconut source)
        if _coconut_case_origin_1 is T.Any or _coconut_case_origin_1 is int:  #403 (line in Coconut source)
            return generate(lambda d: range(0, -d - 1, -1)) | generate(lambda d: range(1, d + 1))  #404 (line in Coconut source)
        _coconut_case_item_0 = origin  #405 (line in Coconut source)
        if _coconut.bool():  #405 (line in Coconut source)
            return cons0(True) | cons0(False)  #405 (line in Coconut source)
        _coconut_case_item_1 = origin  #406 (line in Coconut source)
        if _coconut.bool():  #408 (line in Coconut source)
            if TYPE_CHECKING:  #409 (line in Coconut source)
                _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #409 (line in Coconut source)
            else:  #409 (line in Coconut source)
                @_coconut_tco  #409 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #409 (line in Coconut source)
                def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #409 (line in Coconut source)
                    _coconut_match_check_3 = False  #409 (line in Coconut source)
                    if TYPE_CHECKING:  #409 (line in Coconut source)
                        _coconut_match_set_name_sig = _coconut_sentinel  #409 (line in Coconut source)
                        _coconut_match_set_name_exp = _coconut_sentinel  #409 (line in Coconut source)
                        sig = _coconut_sentinel  #409 (line in Coconut source)
                        exp = _coconut_sentinel  #409 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #409 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #409 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #409 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[0]  #409 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #409 (line in Coconut source)
                            _coconut_match_set_name_sig = _coconut_match_temp_4[0]  #409 (line in Coconut source)
                            _coconut_match_set_name_exp = _coconut_match_temp_4[1]  #409 (line in Coconut source)
                            if not _coconut_match_kwargs:  #409 (line in Coconut source)
                                _coconut_match_check_3 = True  #409 (line in Coconut source)
                    if _coconut_match_check_3:  #409 (line in Coconut source)
                        sig = _coconut_match_set_name_sig  #409 (line in Coconut source)
                        exp = _coconut_match_set_name_exp  #409 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #409 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \') |> fmap$(def ((sig, exp)) => _math.ldexp(sig, exp))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #409 (line in Coconut source)
                    if _coconut_match_check_3 is False:  #409 (line in Coconut source)
                        raise _coconut_FunctionMatchError(') |> fmap$(def ((sig, exp)) => _math.ldexp(sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #409 (line in Coconut source)
                    return _coconut_tail_call_of(_math.ldexp)(sig, exp)  #409 (line in Coconut source)

            if TYPE_CHECKING:  #409 (line in Coconut source)
                _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #409 (line in Coconut source)
            else:  #409 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #409 (line in Coconut source)
                def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #409 (line in Coconut source)
                    _coconut_match_check_4 = False  #409 (line in Coconut source)
                    if TYPE_CHECKING:  #409 (line in Coconut source)
                        _coconut_match_set_name_sig = _coconut_sentinel  #409 (line in Coconut source)
                        _coconut_match_set_name_exp = _coconut_sentinel  #409 (line in Coconut source)
                        sig = _coconut_sentinel  #409 (line in Coconut source)
                        exp = _coconut_sentinel  #409 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #409 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #409 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #409 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #409 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #409 (line in Coconut source)
                            _coconut_match_set_name_sig = _coconut_match_temp_5[0]  #409 (line in Coconut source)
                            _coconut_match_set_name_exp = _coconut_match_temp_5[1]  #409 (line in Coconut source)
                            if not _coconut_match_kwargs:  #409 (line in Coconut source)
                                _coconut_match_check_4 = True  #409 (line in Coconut source)
                    if _coconut_match_check_4:  #409 (line in Coconut source)
                        sig = _coconut_match_set_name_sig  #409 (line in Coconut source)
                        exp = _coconut_match_set_name_exp  #409 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #409 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'series(_FloatParts), (def ((sig, exp)) => sig % 2 == 1 or sig == exp == 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #409 (line in Coconut source)
                    if _coconut_match_check_4 is False:  #409 (line in Coconut source)
                        raise _coconut_FunctionMatchError('series(_FloatParts), (def ((sig, exp)) => sig % 2 == 1 or sig == exp == 0)', _coconut_match_args, _coconut_match_kwargs)  #409 (line in Coconut source)
                    return sig % 2 == 1 or sig == exp == 0  #409 (line in Coconut source)

            return (fmap)(((lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2),  #408 (line in Coconut source)
                suchThat(  #406 (line in Coconut source)
                series(_FloatParts), (((lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))))  #407 (line in Coconut source)
        _coconut_case_item_2 = origin  #409 (line in Coconut source)
        if _coconut.bool():  #409 (line in Coconut source)
            return (fmap)("".join, series(T.List[Char]))  #409 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #410 (line in Coconut source)
        _coconut_case_tp_0 = tp  #410 (line in Coconut source)
        if _coconut_case_origin_2 is type(None) or _coconut_case_tp_0 is None:  #410 (line in Coconut source)
            return pure_(None)  #410 (line in Coconut source)
        _coconut_case_item_3 = origin  #411 (line in Coconut source)
        if _coconut.bool():  #411 (line in Coconut source)
            return _none  #411 (line in Coconut source)
        if _coconut.bool():  #412 (line in Coconut source)
            return _either_of((series(arg) for arg in args))  #412 (line in Coconut source)
        _coconut_case_item_4 = origin  # type: ignore  #413 (line in Coconut source)
        _coconut_case_item_5 = args  # type: ignore  #413 (line in Coconut source)
        if _coconut.bool():  # type: ignore  #413 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  # type: ignore  #413 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  # type: ignore  #413 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_5[1]  # type: ignore  # pyright: ignore[reportGeneralTypeIssues]  #413 (line in Coconut source)
            elem_tp = _coconut_case_item_5[0]  # type: ignore  # pyright: ignore[reportGeneralTypeIssues]  #413 (line in Coconut source)
            return (fmap)(tuple, series(T.List[elem_tp]))  # type: ignore  #413 (line in Coconut source)
        _coconut_case_item_7 = origin  #414 (line in Coconut source)
        _coconut_case_item_8 = args  #414 (line in Coconut source)
        if _coconut.bool():  #414 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence)  #414 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 0  #414 (line in Coconut source)
            return pure_(())  #414 (line in Coconut source)
        _coconut_case_item_9 = origin  #415 (line in Coconut source)
        if _coconut.bool():  #415 (line in Coconut source)
            return cons(lambda *xs: xs, *args)  #415 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #416 (line in Coconut source)
        if _coconut_case_origin_3 in (_builtins.list, _abc.Sequence, _abc.Iterable):  #416 (line in Coconut source)
            _coconut_where_elem_tp_0 = args[0] if args else int  #418 (line in Coconut source)
            return cons0([]) | cons(lambda x, xs: [x, *xs], _coconut_where_elem_tp_0, T.List[_coconut_where_elem_tp_0])  #417 (line in Coconut source)

        _coconut_case_origin_4 = _coconut_sentinel  #419 (line in Coconut source)
        if _coconut_case_origin_4 in (frozenset, set, _abc.Set):  #419 (line in Coconut source)
            return (fmap)(_coconut_case_origin_4 if _coconut_case_origin_4 in (frozenset, set) else frozenset, suchThat(series(T.List[args[0] if args else int]), _shown_ascending))  # type: ignore  #420 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_sentinel  #423 (line in Coconut source)
        if _coconut_case_origin_5 in (dict, _abc.Mapping):  #423 (line in Coconut source)
            _coconut_where_pair_0 = T.Tuple[args if args else (int, int)]  #425 (line in Coconut source)
            return (fmap)(dict, suchThat(series(T.List[_coconut_where_pair_0]), lambda pairs: _shown_ascending((k for k, _ in pairs))))  # type: ignore  #424 (line in Coconut source)

        if _coconut.bool():  #426 (line in Coconut source)
            _coconut_where_params_0, _coconut_where_result_0 = _signature(args)  #428 (line in Coconut source)
            return (fmap)(lambda func: Fn(func, _coconut_where_params_0), _functions(_coconut_where_params_0, series(_coconut_where_result_0)))  #427 (line in Coconut source)

        _coconut_case_origin_6 = _coconut_sentinel  #429 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_6, "_fields") and issubclass(_coconut_case_origin_6, Newtype):  #429 (line in Coconut source)
            return newtypeCons(_coconut_case_origin_6, ((_builtins.list)(field_types(_coconut_case_origin_6, args, _coconut_case_origin_6).values()))[0])  #430 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_sentinel  #431 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_7, type) and _union_variants(_coconut_case_origin_7):  #431 (line in Coconut source)
            return _either_of((_constructor(cls, args, _coconut_case_origin_7) for cls in _union_variants(_coconut_case_origin_7)))  #432 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_sentinel  #433 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_8, "_fields"):  #433 (line in Coconut source)
            return _constructor(_coconut_case_origin_8, args, _coconut_case_origin_8)  #433 (line in Coconut source)
        raise TypeError("no Serial instance for " + repr(tp))  #435 (line in Coconut source)


# Functions:


else:  #399 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Series'})  #400 (line in Coconut source)
    def _series_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #399 (line in Coconut source)
        """series, given tp's origin and args."""  #399 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #399 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #399 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #399 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #399 (line in Coconut source)
        if not _coconut_match_check_5:  #402 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #402 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #402 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #402 (line in Coconut source)
                if not _coconut_match_kwargs:  #402 (line in Coconut source)
                    _coconut_match_check_5 = True  #402 (line in Coconut source)
            if _coconut_match_check_5:  #402 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #402 (line in Coconut source)
                args = _coconut_match_set_name_args  #402 (line in Coconut source)
                if (defines)(origin, "__series__"):  #402 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__series__"))(*args)  #402 (line in Coconut source)
                else:  #402 (line in Coconut source)
                    _coconut_match_check_5 = False  #402 (line in Coconut source)

        if not _coconut_match_check_5:  #403 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #403 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #403 (line in Coconut source)
                if not _coconut_match_kwargs:  #403 (line in Coconut source)
                    _coconut_match_check_5 = True  #403 (line in Coconut source)
            if _coconut_match_check_5:  #403 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #403 (line in Coconut source)
                if origin is T.Any or origin is int:  #403 (line in Coconut source)

                    return generate(lambda d: range(0, -d - 1, -1)) | generate(lambda d: range(1, d + 1))  #404 (line in Coconut source)
                else:  #403 (line in Coconut source)
                    _coconut_match_check_5 = False  #403 (line in Coconut source)

        if not _coconut_match_check_5:  #405 (line in Coconut source)
            if _coconut_match_args_len == 3:  #405 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #405 (line in Coconut source)
                    if not _coconut_match_kwargs:  #405 (line in Coconut source)
                        _coconut_match_check_5 = True  #405 (line in Coconut source)
            if _coconut_match_check_5:  #405 (line in Coconut source)

                return cons0(True) | cons0(False)  #405 (line in Coconut source)

        if not _coconut_match_check_5:  #406 (line in Coconut source)
            if _coconut_match_args_len == 3:  #406 (line in Coconut source)
                if _coconut_match_args[0] == float:  #406 (line in Coconut source)
                    if not _coconut_match_kwargs:  #406 (line in Coconut source)
                        _coconut_match_check_5 = True  #406 (line in Coconut source)
            if _coconut_match_check_5:  #406 (line in Coconut source)

                if TYPE_CHECKING:  #409 (line in Coconut source)
                    _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #409 (line in Coconut source)
                else:  #409 (line in Coconut source)
                    @_coconut_tco  #409 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #409 (line in Coconut source)
                    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #409 (line in Coconut source)
                        _coconut_match_check_3 = False  #409 (line in Coconut source)
                        if TYPE_CHECKING:  #409 (line in Coconut source)
                            _coconut_match_set_name_sig = _coconut_sentinel  #409 (line in Coconut source)
                            _coconut_match_set_name_exp = _coconut_sentinel  #409 (line in Coconut source)
                            sig = _coconut_sentinel  #409 (line in Coconut source)
                            exp = _coconut_sentinel  #409 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #409 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #409 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #409 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_args[0]  #409 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #409 (line in Coconut source)
                                _coconut_match_set_name_sig = _coconut_match_temp_4[0]  #409 (line in Coconut source)
                                _coconut_match_set_name_exp = _coconut_match_temp_4[1]  #409 (line in Coconut source)
                                if not _coconut_match_kwargs:  #409 (line in Coconut source)
                                    _coconut_match_check_3 = True  #409 (line in Coconut source)
                        if _coconut_match_check_3:  #409 (line in Coconut source)
                            sig = _coconut_match_set_name_sig  #409 (line in Coconut source)
                            exp = _coconut_match_set_name_exp  #409 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #409 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \') |> fmap$(def ((sig, exp)) => _math.ldexp(sig, exp))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #409 (line in Coconut source)
                        if _coconut_match_check_3 is False:  #409 (line in Coconut source)
                            raise _coconut_FunctionMatchError(') |> fmap$(def ((sig, exp)) => _math.ldexp(sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #409 (line in Coconut source)
                        return _coconut_tail_call_of(_math.ldexp)(sig, exp)  #409 (line in Coconut source)

                if TYPE_CHECKING:  #409 (line in Coconut source)
                    _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #409 (line in Coconut source)
                else:  #409 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #409 (line in Coconut source)
                    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #409 (line in Coconut source)
                        _coconut_match_check_4 = False  #409 (line in Coconut source)
                        if TYPE_CHECKING:  #409 (line in Coconut source)
                            _coconut_match_set_name_sig = _coconut_sentinel  #409 (line in Coconut source)
                            _coconut_match_set_name_exp = _coconut_sentinel  #409 (line in Coconut source)
                            sig = _coconut_sentinel  #409 (line in Coconut source)
                            exp = _coconut_sentinel  #409 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #409 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #409 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #409 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_args[0]  #409 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #409 (line in Coconut source)
                                _coconut_match_set_name_sig = _coconut_match_temp_5[0]  #409 (line in Coconut source)
                                _coconut_match_set_name_exp = _coconut_match_temp_5[1]  #409 (line in Coconut source)
                                if not _coconut_match_kwargs:  #409 (line in Coconut source)
                                    _coconut_match_check_4 = True  #409 (line in Coconut source)
                        if _coconut_match_check_4:  #409 (line in Coconut source)
                            sig = _coconut_match_set_name_sig  #409 (line in Coconut source)
                            exp = _coconut_match_set_name_exp  #409 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #409 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'series(_FloatParts), (def ((sig, exp)) => sig % 2 == 1 or sig == exp == 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #409 (line in Coconut source)
                        if _coconut_match_check_4 is False:  #409 (line in Coconut source)
                            raise _coconut_FunctionMatchError('series(_FloatParts), (def ((sig, exp)) => sig % 2 == 1 or sig == exp == 0)', _coconut_match_args, _coconut_match_kwargs)  #409 (line in Coconut source)
                        return sig % 2 == 1 or sig == exp == 0  #409 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2),  #408 (line in Coconut source)
                    suchThat(  #406 (line in Coconut source)
                    series(_FloatParts), (((lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))))  #407 (line in Coconut source)

        if not _coconut_match_check_5:  #409 (line in Coconut source)
            if _coconut_match_args_len == 3:  #409 (line in Coconut source)
                if _coconut_match_args[0] == str:  #409 (line in Coconut source)
                    if not _coconut_match_kwargs:  #409 (line in Coconut source)
                        _coconut_match_check_5 = True  #409 (line in Coconut source)
            if _coconut_match_check_5:  #409 (line in Coconut source)

                return _coconut_tail_call_of((fmap))("".join, series(T.List[Char]))  #409 (line in Coconut source)

        if not _coconut_match_check_5:  #410 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #410 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #410 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #410 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #410 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_6  #410 (line in Coconut source)
                if not _coconut_match_kwargs:  #410 (line in Coconut source)
                    _coconut_match_check_5 = True  #410 (line in Coconut source)
            if _coconut_match_check_5:  #410 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #410 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #410 (line in Coconut source)
                if origin is type(None) or tp is None:  #410 (line in Coconut source)

                    return _coconut_tail_call_of(pure_)(None)  #410 (line in Coconut source)
                else:  #410 (line in Coconut source)
                    _coconut_match_check_5 = False  #410 (line in Coconut source)

        if not _coconut_match_check_5:  #411 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #411 (line in Coconut source)
            if _coconut_match_args_len == 3:  #411 (line in Coconut source)
                if _coconut_match_args[0] == Void:  #411 (line in Coconut source)
                    if not _coconut_match_kwargs:  #411 (line in Coconut source)
                        _coconut_match_check_5 = True  #411 (line in Coconut source)
            if _coconut_match_check_5:  #411 (line in Coconut source)

                return _none  #411 (line in Coconut source)

        if not _coconut_match_check_5:  #412 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #412 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #412 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #412 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #412 (line in Coconut source)
                    if not _coconut_match_kwargs:  #412 (line in Coconut source)
                        _coconut_match_check_5 = True  #412 (line in Coconut source)
            if _coconut_match_check_5:  #412 (line in Coconut source)
                args = _coconut_match_set_name_args  #412 (line in Coconut source)

                return _coconut_tail_call_of(_either_of)((series(arg) for arg in args))  #412 (line in Coconut source)

        if not _coconut_match_check_5:  # type: ignore  #413 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #413 (line in Coconut source)
            if _coconut_match_args_len == 3:  # type: ignore  #413 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  # type: ignore  #413 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  # type: ignore  #413 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2) and (_coconut_match_temp_7[1] == Ellipsis):  # type: ignore  #413 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_7[0]  # type: ignore  #413 (line in Coconut source)
                        if not _coconut_match_kwargs:  # type: ignore  #413 (line in Coconut source)
                            _coconut_match_check_5 = True  # type: ignore  #413 (line in Coconut source)
            if _coconut_match_check_5:  # type: ignore  #413 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  # type: ignore  #413 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  # type: ignore  #413 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _series_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #413 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, series(T.List[elem_tp]))  # type: ignore  #413 (line in Coconut source)

        if not _coconut_match_check_5:  #414 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #414 (line in Coconut source)
            if _coconut_match_args_len == 3:  #414 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #414 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #414 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 0):  #414 (line in Coconut source)
                        if not _coconut_match_kwargs:  #414 (line in Coconut source)
                            _coconut_match_check_5 = True  #414 (line in Coconut source)
            if _coconut_match_check_5:  #414 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #414 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _series_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #414 (line in Coconut source)

                return _coconut_tail_call_of(pure_)(())  #414 (line in Coconut source)

        if not _coconut_match_check_5:  #415 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #415 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #415 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #415 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #415 (line in Coconut source)
                    if not _coconut_match_kwargs:  #415 (line in Coconut source)
                        _coconut_match_check_5 = True  #415 (line in Coconut source)
            if _coconut_match_check_5:  #415 (line in Coconut source)
                args = _coconut_match_set_name_args  #415 (line in Coconut source)

                return _coconut_tail_call_of(cons)(lambda *xs: xs, *args)  #415 (line in Coconut source)

        if not _coconut_match_check_5:  #416 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #416 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #416 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #416 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #416 (line in Coconut source)
                if not _coconut_match_kwargs:  #416 (line in Coconut source)
                    _coconut_match_check_5 = True  #416 (line in Coconut source)
            if _coconut_match_check_5:  #416 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #416 (line in Coconut source)
                args = _coconut_match_set_name_args  #416 (line in Coconut source)
                if origin in (_builtins.list, _abc.Sequence, _abc.Iterable):  #416 (line in Coconut source)

                    _coconut_where_elem_tp_0 = args[0] if args else int  #418 (line in Coconut source)
                    return cons0([]) | cons(lambda x, xs: [x, *xs], _coconut_where_elem_tp_0, T.List[_coconut_where_elem_tp_0])  #417 (line in Coconut source)

                else:  #416 (line in Coconut source)
                    _coconut_match_check_5 = False  #416 (line in Coconut source)

        if not _coconut_match_check_5:  #419 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #419 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #419 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #419 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #419 (line in Coconut source)
                if not _coconut_match_kwargs:  #419 (line in Coconut source)
                    _coconut_match_check_5 = True  #419 (line in Coconut source)
            if _coconut_match_check_5:  #419 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #419 (line in Coconut source)
                args = _coconut_match_set_name_args  #419 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #419 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(origin if origin in (frozenset, set) else frozenset, suchThat(series(T.List[args[0] if args else int]), _shown_ascending))  # type: ignore  #420 (line in Coconut source)
                else:  #419 (line in Coconut source)
                    _coconut_match_check_5 = False  #419 (line in Coconut source)

        if not _coconut_match_check_5:  #423 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #423 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #423 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #423 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #423 (line in Coconut source)
                if not _coconut_match_kwargs:  #423 (line in Coconut source)
                    _coconut_match_check_5 = True  #423 (line in Coconut source)
            if _coconut_match_check_5:  #423 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #423 (line in Coconut source)
                args = _coconut_match_set_name_args  #423 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #423 (line in Coconut source)

                    _coconut_where_pair_0 = T.Tuple[args if args else (int, int)]  #425 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(dict, suchThat(series(T.List[_coconut_where_pair_0]), lambda pairs: _shown_ascending((k for k, _ in pairs))))  # type: ignore  #424 (line in Coconut source)

                else:  #423 (line in Coconut source)
                    _coconut_match_check_5 = False  #423 (line in Coconut source)

        if not _coconut_match_check_5:  #426 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #426 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #426 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #426 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #426 (line in Coconut source)
                    if not _coconut_match_kwargs:  #426 (line in Coconut source)
                        _coconut_match_check_5 = True  #426 (line in Coconut source)
            if _coconut_match_check_5:  #426 (line in Coconut source)
                args = _coconut_match_set_name_args  #426 (line in Coconut source)

                _coconut_where_params_0, _coconut_where_result_0 = _signature(args)  #428 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda func: Fn(func, _coconut_where_params_0), _functions(_coconut_where_params_0, series(_coconut_where_result_0)))  #427 (line in Coconut source)


        if not _coconut_match_check_5:  #429 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #429 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #429 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #429 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #429 (line in Coconut source)
                if not _coconut_match_kwargs:  #429 (line in Coconut source)
                    _coconut_match_check_5 = True  #429 (line in Coconut source)
            if _coconut_match_check_5:  #429 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #429 (line in Coconut source)
                args = _coconut_match_set_name_args  #429 (line in Coconut source)
                if (hasattr)(origin, "_fields") and issubclass(origin, Newtype):  #429 (line in Coconut source)

                    return _coconut_tail_call_of(newtypeCons)(origin, ((_builtins.list)(field_types(origin, args, origin).values()))[0])  #430 (line in Coconut source)
                else:  #429 (line in Coconut source)
                    _coconut_match_check_5 = False  #429 (line in Coconut source)

        if not _coconut_match_check_5:  #431 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #431 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #431 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #431 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #431 (line in Coconut source)
                if not _coconut_match_kwargs:  #431 (line in Coconut source)
                    _coconut_match_check_5 = True  #431 (line in Coconut source)
            if _coconut_match_check_5:  #431 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #431 (line in Coconut source)
                args = _coconut_match_set_name_args  #431 (line in Coconut source)
                if (isinstance)(origin, type) and _union_variants(origin):  #431 (line in Coconut source)

                    return _coconut_tail_call_of(_either_of)((_constructor(cls, args, origin) for cls in _union_variants(origin)))  #432 (line in Coconut source)
                else:  #431 (line in Coconut source)
                    _coconut_match_check_5 = False  #431 (line in Coconut source)

        if not _coconut_match_check_5:  #433 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #433 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #433 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #433 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #433 (line in Coconut source)
                if not _coconut_match_kwargs:  #433 (line in Coconut source)
                    _coconut_match_check_5 = True  #433 (line in Coconut source)
            if _coconut_match_check_5:  #433 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #433 (line in Coconut source)
                args = _coconut_match_set_name_args  #433 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #433 (line in Coconut source)

                    return _coconut_tail_call_of(_constructor)(origin, args, origin)  #433 (line in Coconut source)
                else:  #433 (line in Coconut source)
                    _coconut_match_check_5 = False  #433 (line in Coconut source)

        if not _coconut_match_check_5:  #434 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #434 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #434 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #434 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #434 (line in Coconut source)
                if not _coconut_match_kwargs:  #434 (line in Coconut source)
                    _coconut_match_check_5 = True  #434 (line in Coconut source)
            if _coconut_match_check_5:  #434 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #434 (line in Coconut source)

                raise TypeError("no Serial instance for " + repr(tp))  #435 (line in Coconut source)






        if _coconut_match_check_5 is False:  #399 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _series_as:', _coconut_match_args, _coconut_match_kwargs)  #399 (line in Coconut source)




if TYPE_CHECKING:  #441 (line in Coconut source)
    def _signature(args: T.Tuple[T.Any, ...]) -> (_coconut.typing.Tuple[T.List[T.Any], T.Any]):  #441 (line in Coconut source)
        """The types of a function's parameters, and its result."""  #441 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_builtins.list, _coconut.typing.cast(_builtins.list, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #444 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and _coconut.len(args) == 2 and _coconut.bool():  #444 (line in Coconut source)
            _coconut_case_item_10 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #444 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_10, _coconut_case_instance_0)  #444 (line in Coconut source)
            params = _coconut_case_item_10  #444 (line in Coconut source)
            _coconut_case_result_0 = args[1]  # pyright: ignore[reportGeneralTypeIssues]  #444 (line in Coconut source)
            return (params, _coconut_case_result_0)  #444 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and _coconut.len(args) == 2:  #445 (line in Coconut source)
            _coconut_case_result_1 = args[1]  # pyright: ignore[reportGeneralTypeIssues]  #445 (line in Coconut source)
            return ([], _coconut_case_result_1)  #445 (line in Coconut source)
        return ([int,], int)  #446 (line in Coconut source)


else:  #441 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": 'T.Tuple[T.Any, ...]', "return": '(_coconut.typing.Tuple[T.List[T.Any], T.Any])'})  #441 (line in Coconut source)
    def _signature(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #441 (line in Coconut source)
        """The types of a function's parameters, and its result."""  #441 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #441 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #441 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #441 (line in Coconut source)
        if not _coconut_match_check_6:  #444 (line in Coconut source)
            if _coconut_match_args_len == 1:  #444 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #444 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2) and ((isinstance)(_coconut_match_temp_10[0], _builtins.list)):  #444 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_10[0]  #444 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_10[1]  #444 (line in Coconut source)
                    if not _coconut_match_kwargs:  #444 (line in Coconut source)
                        _coconut_match_check_6 = True  #444 (line in Coconut source)
            if _coconut_match_check_6:  #444 (line in Coconut source)
                params = _coconut_match_set_name_params  #444 (line in Coconut source)
                result = _coconut_match_set_name_result  #444 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #444 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _signature:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #444 (line in Coconut source)

                return (params, result)  #444 (line in Coconut source)

        if not _coconut_match_check_6:  #445 (line in Coconut source)
            if _coconut_match_args_len == 1:  #445 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #445 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #445 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_11[1]  #445 (line in Coconut source)
                    if not _coconut_match_kwargs:  #445 (line in Coconut source)
                        _coconut_match_check_6 = True  #445 (line in Coconut source)
            if _coconut_match_check_6:  #445 (line in Coconut source)
                result = _coconut_match_set_name_result  #445 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #445 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _signature:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #445 (line in Coconut source)

                return ([], result)  #445 (line in Coconut source)

        if not _coconut_match_check_6:  #446 (line in Coconut source)
            if _coconut_match_args_len == 1:  #446 (line in Coconut source)
                if not _coconut_match_kwargs:  #446 (line in Coconut source)
                    _coconut_match_check_6 = True  #446 (line in Coconut source)
            if _coconut_match_check_6:  #446 (line in Coconut source)

                return ([int,], int)  #446 (line in Coconut source)



        if _coconut_match_check_6 is False:  #441 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _signature:', _coconut_match_args, _coconut_match_kwargs)  #441 (line in Coconut source)




def _functions(params: _coconut.typing.Iterable[T.Any], results: Series) -> Series:  #449 (line in Coconut source)
    """Functions that take the params one at a time."""  #450 (line in Coconut source)
    return reduce(lambda found, tp: coseries(tp, found), reversed(tuple(params)), results)  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_functions)  #449 (line in Coconut source)


def _call(func: T.Any, args: _coconut.typing.Iterable[T.Any]) -> T.Any:  #454 (line in Coconut source)
    """func's result, given its arguments one at a time."""  #455 (line in Coconut source)
    return reduce(lambda f, x: f(x), args, func)  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #454 (line in Coconut source)


class Fn():  #459 (line in Coconut source)
    """
    A function from a series: what series((A, B) -> C) gives. It's called
    like any other, and shown by what it does to the first values of its
    parameters' types: {True->False;False->True}.
    """  #464 (line in Coconut source)

    def __init__(self, func: T.Any, params: T.List[T.Any]) -> None:  #466 (line in Coconut source)
        self._func = func  # NOQA (setting a field)  #467 (line in Coconut source)
        self._params = params  # NOQA (setting a field)  #468 (line in Coconut source)


    @_coconut_tco  #470 (line in Coconut source)
    def __call__(self, *args: T.Any) -> T.Any:  #470 (line in Coconut source)
        return _coconut_tail_call_of(_call)(self._func, args[:len(self._params)])  #470 (line in Coconut source)


    @_coconut_tco  #472 (line in Coconut source)
    def __show__(self) -> str:  #472 (line in Coconut source)
        return _coconut_tail_call_of(_show_function)(self._func, self._params)  #472 (line in Coconut source)


    @_coconut_tco  #474 (line in Coconut source)
    def __repr__(self) -> str:  #474 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #474 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #474 (line in Coconut source)

if TYPE_CHECKING:  #477 (line in Coconut source)
    @_coconut_tco  #477 (line in Coconut source)
    def _show_function(func: T.Any, params: T.List[T.Any]) -> str:  #477 (line in Coconut source)
        """Up to 20 of a function's results, on one line if they fit there."""  #477 (line in Coconut source)

        if _coconut.isinstance(params, _coconut.abc.Sequence) and _coconut.len(params) == 0:  #480 (line in Coconut source)
            value = func  #480 (line in Coconut source)
            return show(value)  #480 (line in Coconut source)
        if _coconut.isinstance(params, _coconut.abc.Sequence) and _coconut.len(params) >= 1:  #481 (line in Coconut source)
            param = params[0]  # pyright: ignore[reportGeneralTypeIssues]  #481 (line in Coconut source)
            rest = _coconut.list(params)[1:]  #481 (line in Coconut source)
            _coconut_where_rows_0 = [  #485 (line in Coconut source)
                (show(x), _show_function(func(x), rest)) for x in observeMany(20, runSeries(3, series(param)))]  #486 (line in Coconut source)
            _coconut_where_flat_0 = not any(("\n" in x + y for x, y in _coconut_where_rows_0))  #488 (line in Coconut source)
            _coconut_where_short_0 = _coconut_where_flat_0 and sum((len(x) + len(y) + 3 for x, y in _coconut_where_rows_0)) < 80  #489 (line in Coconut source)


            return ("{" + ";".join((f"{x}->{y}" for x, y in _coconut_where_rows_0)) + "}" if  #482 (line in Coconut source)
                _coconut_where_short_0 else "".join((f"{x}->\n" + "".join((f"  {line}\n" for line in y.splitlines())) for x, y in _coconut_where_rows_0)))  #483 (line in Coconut source)

        raise _coconut.NotImplementedError  #477 (line in Coconut source)
else:  #477 (line in Coconut source)
    @_coconut_tco  #477 (line in Coconut source)
    @_coconut_match_params('2 func, params', {"func": 'T.Any', "params": 'T.List[T.Any]', "return": 'str'})  #478 (line in Coconut source)
    def _show_function(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #477 (line in Coconut source)
        """Up to 20 of a function's results, on one line if they fit there."""  #477 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #477 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #477 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #477 (line in Coconut source)
        if not _coconut_match_check_7:  #480 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("value" not in _coconut_match_kwargs):  #480 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_args[0]  #480 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #480 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 0):  #480 (line in Coconut source)
                    if not _coconut_match_kwargs:  #480 (line in Coconut source)
                        _coconut_match_check_7 = True  #480 (line in Coconut source)
            if _coconut_match_check_7:  #480 (line in Coconut source)
                value = _coconut_match_set_name_value  #480 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #480 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_function:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #480 (line in Coconut source)

                return _coconut_tail_call_of(show)(value)  #480 (line in Coconut source)

        if not _coconut_match_check_7:  #481 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #481 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #481 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #481 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) >= 1):  #481 (line in Coconut source)
                    _coconut_match_set_name_param = _coconut_match_temp_13[0]  #481 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut.list(_coconut_match_temp_13)[1:]  #481 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_14  #481 (line in Coconut source)
                    if not _coconut_match_kwargs:  #481 (line in Coconut source)
                        _coconut_match_check_7 = True  #481 (line in Coconut source)
            if _coconut_match_check_7:  #481 (line in Coconut source)
                func = _coconut_match_set_name_func  #481 (line in Coconut source)
                param = _coconut_match_set_name_param  #481 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #481 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #481 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_function:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #481 (line in Coconut source)

                _coconut_where_rows_0 = [(show(x), _show_function(func(x), rest)) for x in observeMany(20, runSeries(3, series(param)))]  #486 (line in Coconut source)
                _coconut_where_flat_0 = not any(("\n" in x + y for x, y in _coconut_where_rows_0))  #488 (line in Coconut source)
                _coconut_where_short_0 = _coconut_where_flat_0 and sum((len(x) + len(y) + 3 for x, y in _coconut_where_rows_0)) < 80  #489 (line in Coconut source)


                return ("{" + ";".join((f"{x}->{y}" for x, y in _coconut_where_rows_0)) + "}" if  #482 (line in Coconut source)
                    _coconut_where_short_0 else "".join((f"{x}->\n" + "".join((f"  {line}\n" for line in y.splitlines())) for x, y in _coconut_where_rows_0)))  #483 (line in Coconut source)


        if _coconut_match_check_7 is False:  #477 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_function:', _coconut_match_args, _coconut_match_kwargs)  #477 (line in Coconut source)




def coseries(tp: T.Any, rs: Series) -> Series[_coconut.typing.Callable[[T.Any], T.Any]]:  #492 (line in Coconut source)
    """
    coseries :: CoSerial m a => Series m b -> Series m (a->b)
    -- the functions from tp whose results are from rs
    """  #496 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #498 (line in Coconut source)


#: genericCoseries :: (Monad m, Generic a, GCoSerial m (Rep a)) => Series m b -> Series m (a->b)
    return Series(lambda d: delay(lambda: runSeries(d, _coseries_as(_coconut_where_origin_1, _coconut_where_args_1, tp, rs))))  #497 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(coseries)  #492 (line in Coconut source)


genericCoseries = coseries  #502 (line in Coconut source)


class _Case(_coconut.typing.NamedTuple("_Case", [("matches", '_coconut.typing.Callable[[T.Any], bool]'), ("fields", '_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]'), ("types", '_coconut.typing.Iterable[T.Any]')])):  #505 (line in Coconut source)
    """One kind of value: how to tell, and its fields and their types."""  #506 (line in Coconut source)


    __slots__ = ()  #505 (line in Coconut source)
    _coconut_is_data = True  #505 (line in Coconut source)
    __match_args__ = ('matches', 'fields', 'types')  #505 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #505 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #505 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #505 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #505 (line in Coconut source)
    def __eq__(self, other):  #505 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #505 (line in Coconut source)
    def __hash__(self):  #505 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #505 (line in Coconut source)
    if not TYPE_CHECKING:  #505 (line in Coconut source)
        matches: _coconut.typing.Callable[[T.Any], bool]  #505 (line in Coconut source)
        fields: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]  #505 (line in Coconut source)
        types: _coconut.typing.Iterable[T.Any]  #505 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #505 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #505 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #505 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #505 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #505 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matches, fields, types,) = _coconut.data_field_getters(3)  #505 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #505 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matches', 'fields', 'types'))  #505 (line in Coconut source)

@_coconut_tco  #509 (line in Coconut source)
def _by_case(rs: Series, *cases: _Case) -> Series:  #509 (line in Coconut source)
    """The functions that do a different thing for each kind of value."""  #510 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda funcs: lambda x: _choose(cases, funcs, x), reduce(  #511 (line in Coconut source)
        lambda found, kind: (_coconut_op_U3e_U3e_U2d)(found, (lambda funcs: (fmap)(lambda func: (*funcs, func), alts(rs, *kind.types)))),  #512 (line in Coconut source)
        cases,  #513 (line in Coconut source)
        pure_(())))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_case)  #509 (line in Coconut source)


def _choose(cases: _coconut.typing.Iterable[_Case], funcs: _coconut.typing.Iterable[T.Any], x: T.Any) -> T.Any:  #518 (line in Coconut source)
    return next((_call(func, kind.fields(x)) for kind, func in zip(cases, funcs) if kind.matches(x)))  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  #518 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def _via(rs: Series, tp: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Series:  #522 (line in Coconut source)
    """The functions of what func gives, whose type is tp."""  #523 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda on_result: _coconut_base_compose(func, (on_result, 0, False)), coseries(tp, rs))  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_via)  #522 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def _product(rs: Series, fields: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], types: _coconut.typing.Iterable[T.Any]) -> Series:  #527 (line in Coconut source)
    return _coconut_tail_call_of(_by_case)(rs, _Case(const(True), fields, types))  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_product)  #527 (line in Coconut source)


def _constructor_case(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> _Case:  #531 (line in Coconut source)
    return _Case(_coconut_complex_partial(isinstance, {1: cls}, 2, ()), _fields_of, field_types(cls, args, owner).values())  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor_case)  #531 (line in Coconut source)


def _fields_of(x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #535 (line in Coconut source)
    return (getattr(x, name) for name in x._fields)  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields_of)  #535 (line in Coconut source)


def _list_cases(elem_tp: T.Any) -> (_coconut.typing.Tuple[_Case, _Case]):  #538 (line in Coconut source)
    return (_Case((_coconut.operator.not_), lambda _: (), ()),  #539 (line in Coconut source)
        _Case(bool, lambda xs: (xs[0], xs[1:]), (elem_tp, T.List[elem_tp])))  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_cases)  #538 (line in Coconut source)


if TYPE_CHECKING:  #544 (line in Coconut source)
    @_coconut_tco  #544 (line in Coconut source)
    def _coseries_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, rs: Series) -> Series:  #544 (line in Coconut source)
        """coseries, given tp's origin and args."""  #544 (line in Coconut source)

        _coconut_case_origin_9 = origin  #547 (line in Coconut source)
        if (defines)(_coconut_case_origin_9, "__coseries__"):  #547 (line in Coconut source)
            return method(_coconut_case_origin_9, "__coseries__")(rs, *args)  #547 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_sentinel  #548 (line in Coconut source)
        if _coconut_case_origin_10 is T.Any or _coconut_case_origin_10 is int:  #548 (line in Coconut source)
            return _by_case(  #548 (line in Coconut source)
                rs,  #549 (line in Coconut source)
                _Case((_coconut_complex_partial(_coconut.operator.eq, {1: 0}, 2, ())), lambda _: (), ()),  #550 (line in Coconut source)
                _Case((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), lambda n: (n - 1,), (Natural,)),  #551 (line in Coconut source)
                _Case((_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ())), lambda n: (-n - 1,), (Natural,)))  #552 (line in Coconut source)
        _coconut_case_item_11 = origin  #554 (line in Coconut source)
        if _coconut.bool():  #554 (line in Coconut source)
            return _by_case(rs, _Case(bool, lambda _: (), ()), _Case((_coconut.operator.not_), lambda _: (), ()))  #554 (line in Coconut source)
        _coconut_case_item_12 = origin  #555 (line in Coconut source)
        if _coconut.bool():  #555 (line in Coconut source)
            return _via(rs, _FloatParts, _float_parts)  #555 (line in Coconut source)
        _coconut_case_item_13 = origin  #556 (line in Coconut source)
        if _coconut.bool():  #556 (line in Coconut source)
            return _by_case(rs, *_list_cases(Char))  #556 (line in Coconut source)
        _coconut_case_origin_11 = _coconut_sentinel  #557 (line in Coconut source)
        _coconut_case_tp_1 = tp  #557 (line in Coconut source)
        if _coconut_case_origin_11 is type(None) or _coconut_case_tp_1 is None:  #557 (line in Coconut source)
            return constM(rs)  #557 (line in Coconut source)
        _coconut_case_item_14 = origin  #558 (line in Coconut source)
        if _coconut.bool():  #558 (line in Coconut source)
            return pure_(absurd)  #558 (line in Coconut source)
        if _coconut.bool():  #559 (line in Coconut source)
            return _by_case(rs, *(_Case(_coconut_partial(_matches, arg), lambda x: (x,), (arg,)) for arg in args))  #559 (line in Coconut source)
        _coconut_case_item_15 = origin  #560 (line in Coconut source)
        _coconut_case_item_16 = args  #560 (line in Coconut source)
        if _coconut.bool():  #560 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence)  #560 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 2  #560 (line in Coconut source)
            _coconut_case_item_17 = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #560 (line in Coconut source)
            elem_tp = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #560 (line in Coconut source)
            return _by_case(rs, *_list_cases(elem_tp))  #560 (line in Coconut source)
        _coconut_case_item_18 = origin  #561 (line in Coconut source)
        if _coconut.bool():  #561 (line in Coconut source)
            return _product(rs, ident, args)  #561 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_sentinel  #562 (line in Coconut source)
        if _coconut_case_origin_12 in (_builtins.list, _abc.Sequence, _abc.Iterable):  #562 (line in Coconut source)
            return _by_case(rs, *_list_cases(args[0] if args else int))  #563 (line in Coconut source)
        _coconut_case_origin_13 = _coconut_sentinel  #564 (line in Coconut source)
        if _coconut_case_origin_13 in (frozenset, set, _abc.Set):  #564 (line in Coconut source)
            return _via(rs, T.List[args[0] if args else int], _coconut_partial(sorted, key=show))  #565 (line in Coconut source)
        _coconut_case_origin_14 = _coconut_sentinel  #566 (line in Coconut source)
        if _coconut_case_origin_14 in (dict, _abc.Mapping):  #566 (line in Coconut source)
            return _via(rs, T.List[T.Tuple[args if args else (int, int)]], _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items")), (_coconut_partial(sorted, key=show), 0, False)))  #567 (line in Coconut source)
        if _coconut.bool():  #568 (line in Coconut source)
            _coconut_where_params_1, _coconut_where_result_1 = _signature(args)  #572 (line in Coconut source)
            return (_coconut_op_U3e_U3e_U2d)(_unwound(_values(_coconut_where_params_1)), (lambda xs: (fmap)(  #569 (line in Coconut source)
                lambda func: lambda f: _call(func, [f(*x) for x in xs]),  #570 (line in Coconut source)
                _of_results(rs, _coconut_where_result_1, len(xs)))))  #569 (line in Coconut source)

        _coconut_case_origin_15 = _coconut_sentinel  #573 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_15, "_fields") and issubclass(_coconut_case_origin_15, Newtype):  #573 (line in Coconut source)
            return _via(rs, _builtins.list(field_types(_coconut_case_origin_15, args, _coconut_case_origin_15).values())[0], ((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")))  #574 (line in Coconut source)
        _coconut_case_origin_16 = _coconut_sentinel  #575 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_16, type) and _union_variants(_coconut_case_origin_16):  #575 (line in Coconut source)
            return _by_case(rs, *(_constructor_case(cls, args, _coconut_case_origin_16) for cls in _union_variants(_coconut_case_origin_16)))  #576 (line in Coconut source)
        _coconut_case_origin_17 = _coconut_sentinel  #577 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_17, "_fields"):  #577 (line in Coconut source)
            return _by_case(rs, _constructor_case(_coconut_case_origin_17, args, _coconut_case_origin_17))  #577 (line in Coconut source)
        raise TypeError("no CoSerial instance for " + repr(tp))  #579 (line in Coconut source)


else:  #544 (line in Coconut source)
    @_coconut_tco  #544 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, rs', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "rs": 'Series', "return": 'Series'})  #545 (line in Coconut source)
    def _coseries_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #544 (line in Coconut source)
        """coseries, given tp's origin and args."""  #544 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #544 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #544 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #544 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #544 (line in Coconut source)
        if not _coconut_match_check_8:  #547 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #547 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #547 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #547 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #547 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #547 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_15  #547 (line in Coconut source)
                if not _coconut_match_kwargs:  #547 (line in Coconut source)
                    _coconut_match_check_8 = True  #547 (line in Coconut source)
            if _coconut_match_check_8:  #547 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #547 (line in Coconut source)
                args = _coconut_match_set_name_args  #547 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #547 (line in Coconut source)
                if (defines)(origin, "__coseries__"):  #547 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__coseries__"))(rs, *args)  #547 (line in Coconut source)
                else:  #547 (line in Coconut source)
                    _coconut_match_check_8 = False  #547 (line in Coconut source)

        if not _coconut_match_check_8:  #548 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #548 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #548 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #548 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #548 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_16  #548 (line in Coconut source)
                if not _coconut_match_kwargs:  #548 (line in Coconut source)
                    _coconut_match_check_8 = True  #548 (line in Coconut source)
            if _coconut_match_check_8:  #548 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #548 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #548 (line in Coconut source)
                if origin is T.Any or origin is int:  #548 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(  #548 (line in Coconut source)
                        rs,  #549 (line in Coconut source)
                        _Case((_coconut_complex_partial(_coconut.operator.eq, {1: 0}, 2, ())), lambda _: (), ()),  #550 (line in Coconut source)
                        _Case((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), lambda n: (n - 1,), (Natural,)),  #551 (line in Coconut source)
                        _Case((_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ())), lambda n: (-n - 1,), (Natural,)))  #552 (line in Coconut source)
                else:  #548 (line in Coconut source)
                    _coconut_match_check_8 = False  #548 (line in Coconut source)

        if not _coconut_match_check_8:  #554 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #554 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #554 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #554 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #554 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_17  #554 (line in Coconut source)
                    if not _coconut_match_kwargs:  #554 (line in Coconut source)
                        _coconut_match_check_8 = True  #554 (line in Coconut source)
            if _coconut_match_check_8:  #554 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #554 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(rs, _Case(bool, lambda _: (), ()), _Case((_coconut.operator.not_), lambda _: (), ()))  #554 (line in Coconut source)

        if not _coconut_match_check_8:  #555 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #555 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #555 (line in Coconut source)
                if _coconut_match_args[0] == float:  #555 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #555 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_18  #555 (line in Coconut source)
                    if not _coconut_match_kwargs:  #555 (line in Coconut source)
                        _coconut_match_check_8 = True  #555 (line in Coconut source)
            if _coconut_match_check_8:  #555 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #555 (line in Coconut source)

                return _coconut_tail_call_of(_via)(rs, _FloatParts, _float_parts)  #555 (line in Coconut source)

        if not _coconut_match_check_8:  #556 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #556 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #556 (line in Coconut source)
                if _coconut_match_args[0] == str:  #556 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #556 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_19  #556 (line in Coconut source)
                    if not _coconut_match_kwargs:  #556 (line in Coconut source)
                        _coconut_match_check_8 = True  #556 (line in Coconut source)
            if _coconut_match_check_8:  #556 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #556 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(rs, *_list_cases(Char))  #556 (line in Coconut source)

        if not _coconut_match_check_8:  #557 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #557 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #557 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #557 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #557 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #557 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_20  #557 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_21  #557 (line in Coconut source)
                if not _coconut_match_kwargs:  #557 (line in Coconut source)
                    _coconut_match_check_8 = True  #557 (line in Coconut source)
            if _coconut_match_check_8:  #557 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #557 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #557 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #557 (line in Coconut source)
                if origin is type(None) or tp is None:  #557 (line in Coconut source)

                    return _coconut_tail_call_of(constM)(rs)  #557 (line in Coconut source)
                else:  #557 (line in Coconut source)
                    _coconut_match_check_8 = False  #557 (line in Coconut source)

        if not _coconut_match_check_8:  #558 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #558 (line in Coconut source)
            if _coconut_match_args_len == 4:  #558 (line in Coconut source)
                if _coconut_match_args[0] == Void:  #558 (line in Coconut source)
                    if not _coconut_match_kwargs:  #558 (line in Coconut source)
                        _coconut_match_check_8 = True  #558 (line in Coconut source)
            if _coconut_match_check_8:  #558 (line in Coconut source)

                return _coconut_tail_call_of(pure_)(absurd)  #558 (line in Coconut source)

        if not _coconut_match_check_8:  #559 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #559 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #559 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #559 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #559 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #559 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_22  #559 (line in Coconut source)
                    if not _coconut_match_kwargs:  #559 (line in Coconut source)
                        _coconut_match_check_8 = True  #559 (line in Coconut source)
            if _coconut_match_check_8:  #559 (line in Coconut source)
                args = _coconut_match_set_name_args  #559 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #559 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(rs, *(_Case(_coconut_partial(_matches, arg), lambda x: (x,), (arg,)) for arg in args))  #559 (line in Coconut source)

        if not _coconut_match_check_8:  #560 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #560 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #560 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #560 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #560 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #560 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 2) and (_coconut_match_temp_23[1] == Ellipsis):  #560 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_23[0]  #560 (line in Coconut source)
                        _coconut_match_set_name_rs = _coconut_match_temp_24  #560 (line in Coconut source)
                        if not _coconut_match_kwargs:  #560 (line in Coconut source)
                            _coconut_match_check_8 = True  #560 (line in Coconut source)
            if _coconut_match_check_8:  #560 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #560 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #560 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #560 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _coseries_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #560 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(rs, *_list_cases(elem_tp))  #560 (line in Coconut source)

        if not _coconut_match_check_8:  #561 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #561 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #561 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #561 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #561 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #561 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_25  #561 (line in Coconut source)
                    if not _coconut_match_kwargs:  #561 (line in Coconut source)
                        _coconut_match_check_8 = True  #561 (line in Coconut source)
            if _coconut_match_check_8:  #561 (line in Coconut source)
                args = _coconut_match_set_name_args  #561 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #561 (line in Coconut source)

                return _coconut_tail_call_of(_product)(rs, ident, args)  #561 (line in Coconut source)

        if not _coconut_match_check_8:  #562 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #562 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #562 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #562 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #562 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #562 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_26  #562 (line in Coconut source)
                if not _coconut_match_kwargs:  #562 (line in Coconut source)
                    _coconut_match_check_8 = True  #562 (line in Coconut source)
            if _coconut_match_check_8:  #562 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #562 (line in Coconut source)
                args = _coconut_match_set_name_args  #562 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #562 (line in Coconut source)
                if origin in (_builtins.list, _abc.Sequence, _abc.Iterable):  #562 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(rs, *_list_cases(args[0] if args else int))  #563 (line in Coconut source)
                else:  #562 (line in Coconut source)
                    _coconut_match_check_8 = False  #562 (line in Coconut source)

        if not _coconut_match_check_8:  #564 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #564 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #564 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #564 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #564 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #564 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_27  #564 (line in Coconut source)
                if not _coconut_match_kwargs:  #564 (line in Coconut source)
                    _coconut_match_check_8 = True  #564 (line in Coconut source)
            if _coconut_match_check_8:  #564 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #564 (line in Coconut source)
                args = _coconut_match_set_name_args  #564 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #564 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #564 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(rs, T.List[args[0] if args else int], _coconut_partial(sorted, key=show))  #565 (line in Coconut source)
                else:  #564 (line in Coconut source)
                    _coconut_match_check_8 = False  #564 (line in Coconut source)

        if not _coconut_match_check_8:  #566 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #566 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #566 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #566 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #566 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #566 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_28  #566 (line in Coconut source)
                if not _coconut_match_kwargs:  #566 (line in Coconut source)
                    _coconut_match_check_8 = True  #566 (line in Coconut source)
            if _coconut_match_check_8:  #566 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #566 (line in Coconut source)
                args = _coconut_match_set_name_args  #566 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #566 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #566 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(rs, T.List[T.Tuple[args if args else (int, int)]], _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items")), (_coconut_partial(sorted, key=show), 0, False)))  #567 (line in Coconut source)
                else:  #566 (line in Coconut source)
                    _coconut_match_check_8 = False  #566 (line in Coconut source)

        if not _coconut_match_check_8:  #568 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #568 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #568 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #568 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #568 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #568 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_29  #568 (line in Coconut source)
                    if not _coconut_match_kwargs:  #568 (line in Coconut source)
                        _coconut_match_check_8 = True  #568 (line in Coconut source)
            if _coconut_match_check_8:  #568 (line in Coconut source)
                args = _coconut_match_set_name_args  #568 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #568 (line in Coconut source)

                _coconut_where_params_1, _coconut_where_result_1 = _signature(args)  #572 (line in Coconut source)
                return _coconut_tail_call_of((_coconut_op_U3e_U3e_U2d))(_unwound(_values(_coconut_where_params_1)), (lambda xs: (fmap)(  #569 (line in Coconut source)
                    lambda func: lambda f: _call(func, [f(*x) for x in xs]),  #570 (line in Coconut source)
                    _of_results(rs, _coconut_where_result_1, len(xs)))))  #569 (line in Coconut source)


        if not _coconut_match_check_8:  #573 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #573 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #573 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #573 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #573 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #573 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_30  #573 (line in Coconut source)
                if not _coconut_match_kwargs:  #573 (line in Coconut source)
                    _coconut_match_check_8 = True  #573 (line in Coconut source)
            if _coconut_match_check_8:  #573 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #573 (line in Coconut source)
                args = _coconut_match_set_name_args  #573 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #573 (line in Coconut source)
                if (hasattr)(origin, "_fields") and issubclass(origin, Newtype):  #573 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(rs, _builtins.list(field_types(origin, args, origin).values())[0], ((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")))  #574 (line in Coconut source)
                else:  #573 (line in Coconut source)
                    _coconut_match_check_8 = False  #573 (line in Coconut source)

        if not _coconut_match_check_8:  #575 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #575 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #575 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #575 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #575 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #575 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_31  #575 (line in Coconut source)
                if not _coconut_match_kwargs:  #575 (line in Coconut source)
                    _coconut_match_check_8 = True  #575 (line in Coconut source)
            if _coconut_match_check_8:  #575 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #575 (line in Coconut source)
                args = _coconut_match_set_name_args  #575 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #575 (line in Coconut source)
                if (isinstance)(origin, type) and _union_variants(origin):  #575 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(rs, *(_constructor_case(cls, args, origin) for cls in _union_variants(origin)))  #576 (line in Coconut source)
                else:  #575 (line in Coconut source)
                    _coconut_match_check_8 = False  #575 (line in Coconut source)

        if not _coconut_match_check_8:  #577 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #577 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #577 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #577 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #577 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #577 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_32  #577 (line in Coconut source)
                if not _coconut_match_kwargs:  #577 (line in Coconut source)
                    _coconut_match_check_8 = True  #577 (line in Coconut source)
            if _coconut_match_check_8:  #577 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #577 (line in Coconut source)
                args = _coconut_match_set_name_args  #577 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #577 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #577 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(rs, _constructor_case(origin, args, origin))  #577 (line in Coconut source)
                else:  #577 (line in Coconut source)
                    _coconut_match_check_8 = False  #577 (line in Coconut source)

        if not _coconut_match_check_8:  #578 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #578 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #578 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #578 (line in Coconut source)
                if not _coconut_match_kwargs:  #578 (line in Coconut source)
                    _coconut_match_check_8 = True  #578 (line in Coconut source)
            if _coconut_match_check_8:  #578 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #578 (line in Coconut source)

                raise TypeError("no CoSerial instance for " + repr(tp))  #579 (line in Coconut source)



        if _coconut_match_check_8 is False:  #544 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _coseries_as:', _coconut_match_args, _coconut_match_kwargs)  #544 (line in Coconut source)




@_coconut_tco  #582 (line in Coconut source)
def _unwound(s: Series) -> Series[T.List[T.Any]]:  #582 (line in Coconut source)
    """All of a series' values at once."""  #583 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(s), _unwound_split)  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwound)  #582 (line in Coconut source)


if TYPE_CHECKING:  #587 (line in Coconut source)
    @_coconut_tco  #587 (line in Coconut source)
    def _unwound_split(split: T.Any) -> Series:  #587 (line in Coconut source)

        _coconut_case_split_1 = split  #589 (line in Coconut source)
        if _coconut_case_split_1:  #589 (line in Coconut source)
            return (fmap)(lambda xs: [_coconut_case_split_1.x[0], *xs], _unwound(_coconut_case_split_1.x[1]))  #589 (line in Coconut source)
        return pure_([])  #590 (line in Coconut source)


else:  #587 (line in Coconut source)
    @_coconut_tco  #587 (line in Coconut source)
    @_coconut_match_params('0 split', {"split": 'T.Any', "return": 'Series'})  #588 (line in Coconut source)
    def _unwound_split(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #587 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #587 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #587 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #587 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #587 (line in Coconut source)
        if not _coconut_match_check_9:  #589 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #589 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("split" in _coconut_match_kwargs)):  #589 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("split")  #589 (line in Coconut source)
                _coconut_match_set_name_split = _coconut_match_temp_33  #589 (line in Coconut source)
                if not _coconut_match_kwargs:  #589 (line in Coconut source)
                    _coconut_match_check_9 = True  #589 (line in Coconut source)
            if _coconut_match_check_9:  #589 (line in Coconut source)
                split = _coconut_match_set_name_split  #589 (line in Coconut source)
                if split:  #589 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(lambda xs: [split.x[0], *xs], _unwound(split.x[1]))  #589 (line in Coconut source)
                else:  #589 (line in Coconut source)
                    _coconut_match_check_9 = False  #589 (line in Coconut source)

        if not _coconut_match_check_9:  #590 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #590 (line in Coconut source)
            if _coconut_match_args_len == 1:  #590 (line in Coconut source)
                if not _coconut_match_kwargs:  #590 (line in Coconut source)
                    _coconut_match_check_9 = True  #590 (line in Coconut source)
            if _coconut_match_check_9:  #590 (line in Coconut source)

                return _coconut_tail_call_of(pure_)([])  #590 (line in Coconut source)



        if _coconut_match_check_9 is False:  #587 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unwound_split:', _coconut_match_args, _coconut_match_kwargs)  #587 (line in Coconut source)




@_coconut_tco  #593 (line in Coconut source)
def _of_results(rs: Series, tp: T.Any, n: int) -> Series:  #593 (line in Coconut source)
    """Functions of n results."""  #594 (line in Coconut source)
    if n == 0:  #595 (line in Coconut source)
        return rs  #595 (line in Coconut source)
    return _coconut_tail_call_of(coseries)(tp, _of_results(rs, tp, n - 1))  #595 (line in Coconut source)


# Instances for other modules' types, and the types that say which numbers
# and lists they hold (which are QuickCheck's):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_results)  #593 (line in Coconut source)


def _wrapping(tp: T.Any, wrap: _coconut.typing.Callable[[T.Any], T.Any], pred: _coconut.typing.Callable[[T.Any], bool], get: _coconut.typing.Callable[[T.Any], T.Any]) -> None:  #602 (line in Coconut source)
    @instance(tp)  #603 (line in Coconut source)
    class _Wrapping():  #604 (line in Coconut source)
        @staticmethod  #605 (line in Coconut source)
        @_coconut_tco  #606 (line in Coconut source)
        def __series__(inner: T.Any=int) -> Series:  #606 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(wrap, suchThat(series(inner), pred))  #606 (line in Coconut source)


        @staticmethod  #608 (line in Coconut source)
        @_coconut_tco  #609 (line in Coconut source)
        def __coseries__(rs: Series, inner: T.Any=int) -> Series:  #609 (line in Coconut source)
            return _coconut_tail_call_of(_via)(rs, inner, get)  #609 (line in Coconut source)



        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T, "Series": lambda: Series})  #609 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapping)  #602 (line in Coconut source)


_wrapping(Positive, Positive, (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), ((lambda _coconut_obj: _coconut_obj.getPositive) if TYPE_CHECKING else _coconut.operator.attrgetter("getPositive")))  #612 (line in Coconut source)
_wrapping(NonNegative, NonNegative, (_coconut_complex_partial(_coconut.operator.ge, {1: 0}, 2, ())), ((lambda _coconut_obj: _coconut_obj.getNonNegative) if TYPE_CHECKING else _coconut.operator.attrgetter("getNonNegative")))  #613 (line in Coconut source)
_wrapping(NonZero, NonZero, (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ())), ((lambda _coconut_obj: _coconut_obj.getNonZero) if TYPE_CHECKING else _coconut.operator.attrgetter("getNonZero")))  #614 (line in Coconut source)


@instance(NonEmptyList)  #617 (line in Coconut source)
class _NonEmptyListSerial():  #618 (line in Coconut source)
    @staticmethod  #619 (line in Coconut source)
    @_coconut_tco  #620 (line in Coconut source)
    def __series__(inner: T.Any=int) -> Series:  #620 (line in Coconut source)
        return _coconut_tail_call_of(cons)(lambda x, xs: NonEmptyList([x, *xs]), inner, T.List[inner])  #621 (line in Coconut source)


    @staticmethod  #623 (line in Coconut source)
    @_coconut_tco  #624 (line in Coconut source)
    def __coseries__(rs: Series, inner: T.Any=int) -> Series:  #624 (line in Coconut source)
        return _coconut_tail_call_of(_via)(rs, T.List[inner], ((lambda _coconut_obj: _coconut_obj.getNonEmpty) if TYPE_CHECKING else _coconut.operator.attrgetter("getNonEmpty")))  #624 (line in Coconut source)


#: newtype NonEmpty a = NonEmpty { getNonEmpty :: [a] }

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #624 (line in Coconut source)

NonEmpty = NonEmptyList  #628 (line in Coconut source)


@instance(Natural)  #631 (line in Coconut source)
class _NaturalSerial(Natural):  #632 (line in Coconut source)
    @staticmethod  #633 (line in Coconut source)
    @_coconut_tco  #634 (line in Coconut source)
    def __series__() -> Series:  #634 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Natural, generate(lambda d: range(d + 1)))  #634 (line in Coconut source)


    @staticmethod  #636 (line in Coconut source)
    @_coconut_tco  #637 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #637 (line in Coconut source)
        return _coconut_tail_call_of(_by_case)(rs, _Case((_coconut_complex_partial(_coconut.operator.le, {1: 0}, 2, ())), lambda _: (), ()), _Case((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), lambda n: (n - 1,), (Natural,)))  #638 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #638 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #638 (line in Coconut source)

@instance(FixedInt)  #641 (line in Coconut source)
class _FixedIntSerial(FixedInt):  #642 (line in Coconut source)
    @classmethod  #643 (line in Coconut source)
    @_coconut_tco  #644 (line in Coconut source)
    def __series__(cls) -> Series:  #644 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(cls, suchThat(  #645 (line in Coconut source)
            series(int if cls._signed else Natural), lambda n: int(cls.__minBound__()) <= n <= int(cls.__maxBound__())))  #646 (line in Coconut source)


    @classmethod  #649 (line in Coconut source)
    @_coconut_tco  #650 (line in Coconut source)
    def __coseries__(cls, rs: Series) -> Series:  #650 (line in Coconut source)
        return _coconut_tail_call_of(_via)(rs, int if cls._signed else Natural, int)  #650 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #650 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #650 (line in Coconut source)

@instance(_Fraction)  #653 (line in Coconut source)
class _FractionSerial(_Fraction):  #654 (line in Coconut source)
    @staticmethod  #655 (line in Coconut source)
    @_coconut_tco  #656 (line in Coconut source)
    def __series__() -> Series:  #656 (line in Coconut source)
        if TYPE_CHECKING:  #656 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(_Fraction(n, d.getPositive)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #656 (line in Coconut source)
        else:  #656 (line in Coconut source)
            @_coconut_tco  #656 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #656 (line in Coconut source)
            def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #656 (line in Coconut source)
                _coconut_match_check_10 = False  #656 (line in Coconut source)
                if TYPE_CHECKING:  #656 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_sentinel  #656 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_sentinel  #656 (line in Coconut source)
                    n = _coconut_sentinel  #656 (line in Coconut source)
                    d = _coconut_sentinel  #656 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #656 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #656 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #656 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #656 (line in Coconut source)
                if _coconut_match_args_len == 1:  #656 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #656 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #656 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_34[0]  #656 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_34[1]  #656 (line in Coconut source)
                        if not _coconut_match_kwargs:  #656 (line in Coconut source)
                            _coconut_match_check_10 = True  #656 (line in Coconut source)
                if _coconut_match_check_10:  #656 (line in Coconut source)
                    n = _coconut_match_set_name_n  #656 (line in Coconut source)
                    d = _coconut_match_set_name_d  #656 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #656 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __series__() -> Series = series(_Ratio) |> fmap$(def ((n, d)) => _Fraction(n, d.getPositive))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #656 (line in Coconut source)
                if _coconut_match_check_10 is False:  #656 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __series__() -> Series = series(_Ratio) |> fmap$(def ((n, d)) => _Fraction(n, d.getPositive))', _coconut_match_args, _coconut_match_kwargs)  #656 (line in Coconut source)
                return _coconut_tail_call_of(_Fraction)(n, d.getPositive)  #656 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(_Fraction(n, d.getPositive)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4), series(_Ratio))  #656 (line in Coconut source)


    @staticmethod  #658 (line in Coconut source)
    @_coconut_tco  #659 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #659 (line in Coconut source)
        return _coconut_tail_call_of(_via)(rs, _Ratio, lambda q: (q.numerator, Positive(q.denominator)))  #659 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #659 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #659 (line in Coconut source)

@instance(complex)  #662 (line in Coconut source)
class _ComplexSerial(complex):  #663 (line in Coconut source)
    @staticmethod  #664 (line in Coconut source)
    @_coconut_tco  #665 (line in Coconut source)
    def __series__() -> Series:  #665 (line in Coconut source)
        if TYPE_CHECKING:  #665 (line in Coconut source)
            _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(complex(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #665 (line in Coconut source)
        else:  #665 (line in Coconut source)
            @_coconut_tco  #665 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #665 (line in Coconut source)
            def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #665 (line in Coconut source)
                _coconut_match_check_11 = False  #665 (line in Coconut source)
                if TYPE_CHECKING:  #665 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #665 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #665 (line in Coconut source)
                    x = _coconut_sentinel  #665 (line in Coconut source)
                    y = _coconut_sentinel  #665 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #665 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #665 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #665 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #665 (line in Coconut source)
                if _coconut_match_args_len == 1:  #665 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #665 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2):  #665 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35[0]  #665 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_35[1]  #665 (line in Coconut source)
                        if not _coconut_match_kwargs:  #665 (line in Coconut source)
                            _coconut_match_check_11 = True  #665 (line in Coconut source)
                if _coconut_match_check_11:  #665 (line in Coconut source)
                    x = _coconut_match_set_name_x  #665 (line in Coconut source)
                    y = _coconut_match_set_name_y  #665 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #665 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __series__() -> Series = series(_ComplexParts) |> fmap$(def ((x, y)) => complex(x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #665 (line in Coconut source)
                if _coconut_match_check_11 is False:  #665 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __series__() -> Series = series(_ComplexParts) |> fmap$(def ((x, y)) => complex(x, y))', _coconut_match_args, _coconut_match_kwargs)  #665 (line in Coconut source)
                return _coconut_tail_call_of(complex)(x, y)  #665 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(complex(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5), series(_ComplexParts))  #665 (line in Coconut source)


    @staticmethod  #667 (line in Coconut source)
    @_coconut_tco  #668 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #668 (line in Coconut source)
        return _coconut_tail_call_of(_via)(rs, _ComplexParts, lambda z: (z.real, z.imag))  #668 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #668 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #668 (line in Coconut source)

__all__ = [  #671 (line in Coconut source)
    "Series",  #672 (line in Coconut source)
    "asSeries",  #673 (line in Coconut source)
    "runSeries",  #674 (line in Coconut source)
    "list",  #675 (line in Coconut source)
    "listM",  #676 (line in Coconut source)
    "listSeries",  #677 (line in Coconut source)
    "generate",  #678 (line in Coconut source)
    "getDepth",  #679 (line in Coconut source)
    "localDepth",  #680 (line in Coconut source)
    "decDepth",  #681 (line in Coconut source)
    "decDepthChecked",  #682 (line in Coconut source)
    "fixDepth",  #683 (line in Coconut source)
    "limit",  #684 (line in Coconut source)
    "suchThat",  #685 (line in Coconut source)
    "constM",  #686 (line in Coconut source)
    "newtypeCons",  #687 (line in Coconut source)
    "cons",  #688 (line in Coconut source)
    "cons0",  #689 (line in Coconut source)
    "cons1",  #690 (line in Coconut source)
    "cons2",  #691 (line in Coconut source)
    "cons3",  #692 (line in Coconut source)
    "cons4",  #693 (line in Coconut source)
    "cons5",  #694 (line in Coconut source)
    "cons6",  #695 (line in Coconut source)
    "newtypeAlts",  #696 (line in Coconut source)
    "alts",  #697 (line in Coconut source)
    "alts0",  #698 (line in Coconut source)
    "alts1",  #699 (line in Coconut source)
    "alts2",  #700 (line in Coconut source)
    "alts3",  #701 (line in Coconut source)
    "alts4",  #702 (line in Coconut source)
    "alts5",  #703 (line in Coconut source)
    "alts6",  #704 (line in Coconut source)
    "Char",  #705 (line in Coconut source)
    "series",  #706 (line in Coconut source)
    "genericSeries",  #707 (line in Coconut source)
    "Fn",  #708 (line in Coconut source)
    "coseries",  #709 (line in Coconut source)
    "genericCoseries",  #710 (line in Coconut source)
    "Positive",  #711 (line in Coconut source)
    "NonNegative",  #712 (line in Coconut source)
    "NonZero",  #713 (line in Coconut source)
    "NonEmpty", "_coconut_op_U3e_U3e_U2d", "_coconut_op_U3c_U7e_U3e", "_coconut_op_U3e_U3c",  #714 (line in Coconut source)
    "Depth"]  #718 (line in Coconut source)
