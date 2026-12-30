#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x416b29ba

# Compiled with Coconut version 3.4.0-post_dev113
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
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)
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
    class _coconut_data_fields_Series(_coconut.NamedTuple("Series", [("unSeries", '_coconut.typing.Callable[[int], Logic[_coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #64 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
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
                # (what's left was found at this depth, whatever depth it's used at)
                d = _coconut.typing.cast(_coconut.typing.Any, None)  #113 (line in Coconut source)
            else:  #111 (line in Coconut source)
                try: d = _coconut_lambda_locals_0['d'] if 'd' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #111 (line in Coconut source)
                except _coconut.NameError: pass  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((x, Series(lambda _: rest))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #114 (line in Coconut source)
            else:  #111 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #111 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
                    if TYPE_CHECKING:  #111 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #111 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_sentinel  #111 (line in Coconut source)
                        x = _coconut_sentinel  #111 (line in Coconut source)
                        rest = _coconut_sentinel  #111 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #111 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #111 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #111 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #111 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #111 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #111 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #111 (line in Coconut source)
                    if _coconut_match_kwargs:  #111 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
                    x = _coconut_match_set_name_x  #111 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #111 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #111 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #111 (line in Coconut source)
                    return (x, Series(lambda _: rest))  #114 (line in Coconut source)

            return _coconut_lambda_0  #111 (line in Coconut source)
        return Series(  #111 (line in Coconut source)
            lambda d: (fmap)(_coconut_lambda_partial(fmap,  #113 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([((x, Series(lambda _: rest))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #114 (line in Coconut source)
            (lambda: (lambda: d, ))))), msplit(self.unSeries(d))))  #113 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSeries',))  #111 (line in Coconut source)

_none: Series[T.Any] = Series(lambda _: _mzero)  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def asSeries(s: T.Any) -> Series:  #122 (line in Coconut source)
    """
    asSeries resolves placeholders, like pure(x) and empty, to a Series.
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(s, _none)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asSeries)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def runSeries(depth: Depth, s: T.Any) -> Logic:  #129 (line in Coconut source)
    """
    runSeries :: Depth -> Series m a -> LogicT m a
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(asSeries(s).unSeries)(depth)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSeries)  #129 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def list(depth: Depth, s: Series[_coconut_typevar_A_2]) -> T.List[_coconut_typevar_A_2]:  #136 (line in Coconut source)
    """
    list :: Depth -> Series Identity a -> [a]
    -- the values of a series, up to a depth
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(observeAll)(runSeries(depth, s))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list)  #136 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def listM(depth: Depth, s: Series[T.Any]) -> T.Any:  #144 (line in Coconut source)
    """
    listM :: Applicative m => Depth -> Series m a -> m [a]
    -- list, for a series with actions in it
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(observeAllT)(runSeries(depth, s))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listM)  #144 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #152 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def listSeries(depth: Depth, tp: TypeForm[_coconut_typevar_A_3]) -> T.List[_coconut_typevar_A_3]:  #152 (line in Coconut source)
    """
    listSeries :: Serial Identity a => Depth -> [a]
    -- the values of a type, up to a depth
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(list)(depth, series(tp))  #157 (line in Coconut source)


# Making series:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listSeries)  #152 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #163 (line in Coconut source)

def generate(func: _coconut.typing.Callable[[Depth], _coconut.typing.Iterable[_coconut_typevar_A_4]]) -> Series[_coconut_typevar_A_4]:  #163 (line in Coconut source)
    """
    generate :: (Depth -> [a]) -> Series m a
    -- the values for each depth, as a list
    """  #167 (line in Coconut source)
    return Series(lambda d: choose(func(d)))  #168 (line in Coconut source)


#: getDepth :: Series m Depth
if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #163 (line in Coconut source)


getDepth: Series[int] = Series(lambda d: _done(d))  #172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #172 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #175 (line in Coconut source)

def localDepth(func: _coconut.typing.Callable[[Depth], Depth], s: Series[_coconut_typevar_A_5]) -> Series[_coconut_typevar_A_5]:  #175 (line in Coconut source)
    """
    localDepth :: (Depth -> Depth) -> Series m a -> Series m a
    -- s, at another depth
    """  #179 (line in Coconut source)
    return Series(lambda d: runSeries(func(d), s))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localDepth)  #175 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #183 (line in Coconut source)

def decDepth(s: Series[_coconut_typevar_A_6]) -> Series[_coconut_typevar_A_6]:  #183 (line in Coconut source)
    """
    decDepth :: Series m a -> Series m a
    -- s at one less than the depth, or nothing at depth 0
    """  #187 (line in Coconut source)
    return Series(lambda d: runSeries(d - 1, s) if d > 0 else _mzero)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decDepth)  #183 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #191 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #191 (line in Coconut source)

def decDepthChecked(base: Series[_coconut_typevar_A_7], s: Series[_coconut_typevar_B_7]) -> Series[_coconut.typing.Union[_coconut_typevar_A_7, _coconut_typevar_B_7]]:  #191 (line in Coconut source)
    """
    decDepthChecked :: Series m a -> Series m a -> Series m a
    -- s at one less than the depth, or base at depth 0
    """  #195 (line in Coconut source)
    return Series(lambda d: runSeries(d - 1, s) if d > 0 else runSeries(d, base))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decDepthChecked)  #191 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #199 (line in Coconut source)

def fixDepth(s: Series[_coconut_typevar_A_8]) -> Series[Series[_coconut_typevar_A_8]]:  #199 (line in Coconut source)
    """
    fixDepth :: Series m a -> Series m (Series m a)
    -- s at the current depth, whatever depth it's used at
    """  #203 (line in Coconut source)
    return Series(lambda d: _done(localDepth(const(d), s)))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixDepth)  #199 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #207 (line in Coconut source)

def limit(n: int, s: Series[_coconut_typevar_A_9]) -> Series[_coconut_typevar_A_9]:  #207 (line in Coconut source)
    """
    limit :: forall m a . Monad m => Int -> Series m a -> Series m a
    -- the first n values
    """  #211 (line in Coconut source)
    return Series(lambda d: _limit(n, runSeries(d, s)))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limit)  #207 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def _limit(n: int, m: Logic) -> Logic:  #215 (line in Coconut source)
    if n <= 0:  #216 (line in Coconut source)
        return _mzero  #216 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(m), _coconut_partial(_limited, n))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #215 (line in Coconut source)


if TYPE_CHECKING:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    def _limited(n: int, split: T.Any) -> Logic:  #219 (line in Coconut source)

        _coconut_case_split_0 = split  #221 (line in Coconut source)
        if _coconut_case_split_0:  #221 (line in Coconut source)
            return _done(_coconut_case_split_0.x[0]).__alt__(  #221 (line in Coconut source)
                delay(lambda: _limit(n - 1, _coconut_case_split_0.x[1])))  #222 (line in Coconut source)
        return _mzero  #224 (line in Coconut source)


else:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    @_coconut_match_params('0 n, split', {"n": 'int', "split": 'T.Any', "return": 'Logic'})  #219 (line in Coconut source)
    def _limited(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #219 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #219 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #219 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #219 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #219 (line in Coconut source)
        if not _coconut_match_check_0:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #221 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("split" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #221 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("split")  #221 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_1  #221 (line in Coconut source)
                _coconut_match_set_name_split = _coconut_match_temp_2  #221 (line in Coconut source)
                if not _coconut_match_kwargs:  #221 (line in Coconut source)
                    _coconut_match_check_0 = True  #221 (line in Coconut source)
            if _coconut_match_check_0:  #221 (line in Coconut source)
                n = _coconut_match_set_name_n  #221 (line in Coconut source)
                split = _coconut_match_set_name_split  #221 (line in Coconut source)
                if split:  #221 (line in Coconut source)

                    return _coconut_tail_call_of(_done(split.x[0]).__alt__)(  #221 (line in Coconut source)
                        delay(lambda: _limit(n - 1, split.x[1])))  #222 (line in Coconut source)
                else:  #221 (line in Coconut source)
                    _coconut_match_check_0 = False  #221 (line in Coconut source)

        if not _coconut_match_check_0:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #224 (line in Coconut source)
            if _coconut_match_args_len == 2:  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_0 = True  #224 (line in Coconut source)
            if _coconut_match_check_0:  #224 (line in Coconut source)

                return _mzero  #224 (line in Coconut source)



        if _coconut_match_check_0 is False:  #219 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _limited', _coconut_match_args, _coconut_match_kwargs)  #219 (line in Coconut source)




_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #227 (line in Coconut source)

@_coconut_tco  #230 (line in Coconut source)
def suchThat(s: Series[_coconut_typevar_A_10], pred: _coconut.typing.Callable[[_coconut_typevar_A_10], bool]) -> Series[_coconut_typevar_A_10]:  #227 (line in Coconut source)
    """
    suchThat :: Series m a -> (a -> Bool) -> Series m a
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of((bind))(asSeries(s), (lambda x: pure_(x) if pred(x) else _none))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThat)  #227 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #234 (line in Coconut source)

@_coconut_tco  #234 (line in Coconut source)
def pure_(x: _coconut_typevar_A_11) -> Series[_coconut_typevar_A_11]:  #234 (line in Coconut source)
    return _coconut_tail_call_of(Series.__pure__)(x)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure_)  #234 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def constM(m: T.Any) -> T.Any:  #237 (line in Coconut source)
    """
    constM :: Monad m => m b -> m (a -> b)
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const, m)  #241 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(constM)  #237 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def _coconut_op_U3c_U7e_U3e(funcs: T.Any, s: T.Any) -> Series:  #248 (line in Coconut source)
    """
    (<~>) :: Monad m => Series m (a -> b) -> Series m a -> Series m b
    -- a fair ap
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3e_U2d))(asSeries(funcs), (lambda func: (fmap)(func, asSeries(s))))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7e_U3e)  #248 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _coconut_op_U3e_U3c(s: Series, t: Series) -> Series:  #256 (line in Coconut source)
    """
    (><) :: Monad m => Series m a -> Series m b -> Series m (a,b)
    -- pairs, fairly
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3e_U2d))(s, (lambda x: (fmap)(lambda y: (x, y), asSeries(t))))  #261 (line in Coconut source)


# Constructors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3c)  #256 (line in Coconut source)


def _values(types: _coconut.typing.Iterable[T.Any]) -> Series[T.Tuple[T.Any, ...]]:  #267 (line in Coconut source)
    """A value for each of the types."""  #268 (line in Coconut source)
    return reduce(  #269 (line in Coconut source)
        lambda found, tp: (_coconut_op_U3e_U3e_U2d)(found, (lambda xs: (fmap)(lambda x: (*xs, x), series(tp)))),  #270 (line in Coconut source)
        types,  #271 (line in Coconut source)
        pure_(()))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #267 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def newtypeCons(func: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any) -> Series:  #276 (line in Coconut source)
    """
    newtypeCons :: Serial m a => (a->b) -> Series m b
    -- a constructor that doesn't count towards the depth
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(func, series(tp))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newtypeCons)  #276 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def cons(func: _coconut.typing.Callable[..., T.Any], *types: T.Any) -> Series:  #284 (line in Coconut source)
    """
    cons(func, *types) is what func makes from values of the types, whose
    depth is one more than theirs: Haskell's cons1, cons2, …, which are the
    same function here, and need to be told the types.
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(decDepth)((fmap)(lambda xs: func(*xs), _values(types)))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #284 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #293 (line in Coconut source)

@_coconut_tco  #297 (line in Coconut source)
def cons0(x: _coconut_typevar_A_12) -> Series[_coconut_typevar_A_12]:  #293 (line in Coconut source)
    """
    cons0 :: a -> Series m a
    -- one value, at depth 1
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(decDepth)(pure_(x))  #298 (line in Coconut source)


#: cons1 :: Serial m a => (a->b) -> Series m b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons0)  #293 (line in Coconut source)


cons1 = cons  #302 (line in Coconut source)
#: cons2 :: (Serial m a, Serial m b) => (a->b->c) -> Series m c
cons2 = cons  #304 (line in Coconut source)
#: cons3 :: (Serial m a, Serial m b, Serial m c) => (a->b->c->d) -> Series m d
cons3 = cons  #306 (line in Coconut source)
#: cons4 :: (Serial m a, …) => (a->b->c->d->e) -> Series m e
cons4 = cons  #308 (line in Coconut source)
#: cons5 :: (Serial m a, …) => (a->b->c->d->e->f) -> Series m f
cons5 = cons  #310 (line in Coconut source)
#: cons6 :: (Serial m a, …) => (a->b->c->d->e->f->g) -> Series m g
cons6 = cons  #312 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def newtypeAlts(rs: Series, tp: T.Any) -> Series:  #315 (line in Coconut source)
    """
    newtypeAlts :: CoSerial m a => Series m b -> Series m (a->b)
    -- alts for a constructor that doesn't count towards the depth
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(coseries)(tp, rs)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newtypeAlts)  #315 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def alts(rs: Series, *types: T.Any) -> Series:  #323 (line in Coconut source)
    """
    alts(rs, *types) is the functions of a constructor's fields, which have
    the given types, whose results are from rs. They take one argument at a
    time, and at depth 0 they're constants. It's Haskell's alts1, alts2, …
    """  #328 (line in Coconut source)
    if not types:  #329 (line in Coconut source)
        return _coconut_tail_call_of(asSeries)(rs)  #329 (line in Coconut source)
    return _coconut_tail_call_of((bind))(fixDepth(rs), (lambda fixed: decDepthChecked(  #329 (line in Coconut source)
        (fmap)(lambda x: reduce(lambda y, _: const(y), types, x), fixed),  #330 (line in Coconut source)
        _functions(types, fixed))))  #331 (line in Coconut source)


#: alts0 :: Series m a -> Series m a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(alts)  #323 (line in Coconut source)


alts0 = alts  #336 (line in Coconut source)
#: alts1 :: CoSerial m a => Series m b -> Series m (a->b)
alts1 = alts  #338 (line in Coconut source)
#: alts2 :: (CoSerial m a, CoSerial m b) => Series m c -> Series m (a->b->c)
alts2 = alts  #340 (line in Coconut source)
#: alts3 :: (CoSerial m a, …) => Series m d -> Series m (a->b->c->d)
alts3 = alts  #342 (line in Coconut source)
#: alts4 :: (CoSerial m a, …) => Series m e -> Series m (a->b->c->d->e)
alts4 = alts  #344 (line in Coconut source)
#: alts5 :: (CoSerial m a, …) => Series m f -> Series m (a->b->c->d->e->f)
alts5 = alts  #346 (line in Coconut source)
#: alts6 :: (CoSerial m a, …) => Series m g -> Series m (a->b->c->d->e->f->g)
alts6 = alts  #348 (line in Coconut source)


# Types:


class Char(str):  #354 (line in Coconut source)
    """
    type Char
    -- a str of one letter: series(Char) is "a", "b", …, while series(str)
    --  is strs of any length (the values are ordinary strs)
    """  #359 (line in Coconut source)

    @staticmethod  #361 (line in Coconut source)
    @_coconut_tco  #362 (line in Coconut source)
    def __series__() -> Series[str]:  #362 (line in Coconut source)
        return _coconut_tail_call_of(generate)(  #362 (line in Coconut source)
            lambda d: (chr(97 + i) for i in range(min(d + 1, 26))))  #363 (line in Coconut source)


    @staticmethod  #366 (line in Coconut source)
    @_coconut_tco  #367 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #367 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #367 (line in Coconut source)
            lambda func: lambda c: func(ord(c) - 97),  #368 (line in Coconut source)
            coseries(Natural, rs))  #367 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #367 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #367 (line in Coconut source)

if TYPE_CHECKING:  #372 (line in Coconut source)
    _Ratio = _coconut.TypeAliasType("_Ratio", '(_coconut.typing.Tuple[int, Positive[int]])')  # type: _coconut.typing.TypeAlias  #372 (line in Coconut source)
else:  #372 (line in Coconut source)
    _Ratio = _coconut_type_alias('_Ratio', '(_coconut.typing.Tuple[int, Positive[int]])', _coconut.globals())  #372 (line in Coconut source)

if TYPE_CHECKING:  #373 (line in Coconut source)
    _FloatParts = _coconut.TypeAliasType("_FloatParts", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #373 (line in Coconut source)
else:  #373 (line in Coconut source)
    _FloatParts = _coconut_type_alias('_FloatParts', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #373 (line in Coconut source)

if TYPE_CHECKING:  #374 (line in Coconut source)
    _ComplexParts = _coconut.TypeAliasType("_ComplexParts", '(_coconut.typing.Tuple[float, float])')  # type: _coconut.typing.TypeAlias  #374 (line in Coconut source)
else:  #374 (line in Coconut source)
    _ComplexParts = _coconut_type_alias('_ComplexParts', '(_coconut.typing.Tuple[float, float])', _coconut.globals())  #374 (line in Coconut source)



def _float_parts(x: float) -> (_coconut.typing.Tuple[int, int]):  #377 (line in Coconut source)
    """x as an odd number times a power of 2."""  #378 (line in Coconut source)
    _coconut_where_mantissa_0, _coconut_where_exp_0 = _math.frexp(x)  #384 (line in Coconut source)
    _coconut_where_n_0 = int(_coconut_where_mantissa_0 * 2**53)  #385 (line in Coconut source)
    _coconut_where_two_0 = ((_coconut_where_n_0 & -_coconut_where_n_0).bit_length() - 1)  #386 (line in Coconut source)


    return (  #379 (line in Coconut source)
        (0, 0)  #380 (line in Coconut source)
        if x == 0 or not _math.isfinite(x)  #381 (line in Coconut source)
        else (_coconut_where_n_0 if _coconut_where_two_0 == 0 else _coconut_where_n_0 >> _coconut_where_two_0, _coconut_where_exp_0 - 53 + _coconut_where_two_0))  #382 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_parts)  #377 (line in Coconut source)


def _shown_ascending(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #389 (line in Coconut source)
    """Whether each of xs comes after the ones before it, so that each set is found in only one order."""  #390 (line in Coconut source)
    _coconut_where_shown_0 = _builtins.list(_builtins.map(show, xs))  #397 (line in Coconut source)


    if TYPE_CHECKING:  #391 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(a < b) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #394 (line in Coconut source)
    else:  #391 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #391 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #391 (line in Coconut source)
            if TYPE_CHECKING:  #391 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #391 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #391 (line in Coconut source)
                a = _coconut_sentinel  #391 (line in Coconut source)
                b = _coconut_sentinel  #391 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #394 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #391 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #391 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #391 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #391 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #391 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #391 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_3[0]  #391 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_3[1]  #391 (line in Coconut source)
            if _coconut_match_kwargs:  #391 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #391 (line in Coconut source)
            a = _coconut_match_set_name_a  #391 (line in Coconut source)
            b = _coconut_match_set_name_b  #391 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #391 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #391 (line in Coconut source)
            return a < b  #394 (line in Coconut source)

    return ((all)(  #395 (line in Coconut source)
        (_builtins.map)(((lambda _coconut_lambda_arg_0: ([(a < b) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1),  #394 (line in Coconut source)
        (windowsof)(2, _coconut_where_shown_0))))  #393 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_ascending)  #389 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #400 (line in Coconut source)

def series(tp: TypeForm[_coconut_typevar_A_13]=int) -> Series[_coconut_typevar_A_13]:  #400 (line in Coconut source)
    """
    series :: Serial m a => Series m a
    -- the values of a type: int, float, bool, str, Char, None, list[a],
    --  tuple[a, b], tuple[a, ...], dict[k, v], frozenset[a], A -> B,
    --  Optional and union types, any class with __series__, or a data type
    --  or union with annotated fields (T.Any gives ints)
    """  #407 (line in Coconut source)
    # (a delay keeps a recursive type from unfolding before it has to)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #410 (line in Coconut source)


    #: genericSeries :: (Monad m, Generic a, GSerial m (Rep a)) => Series m a
    return Series(lambda d: delay(lambda: runSeries(d, _series_as(_coconut_where_origin_0, _coconut_where_args_0, tp))))  #409 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(series)  #400 (line in Coconut source)


genericSeries = series  #414 (line in Coconut source)


def _either_of(all_series: _coconut.typing.Iterable[Series]) -> Series:  #417 (line in Coconut source)
    """Taking turns, as xs | (ys | (zs | …))."""  #418 (line in Coconut source)
    return (  #419 (line in Coconut source)
        (reduce)(lambda found, s: s | found,  #423 (line in Coconut source)
        (reversed)(  #422 (line in Coconut source)
        (tuple)(all_series))))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either_of)  #417 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def _constructor(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> Series:  #427 (line in Coconut source)
    return _coconut_tail_call_of(cons)(cls, *field_types(cls, args, owner).values())  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor)  #427 (line in Coconut source)


if TYPE_CHECKING:  #431 (line in Coconut source)
    @_coconut_tco  #431 (line in Coconut source)
    def _series_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Series:  #431 (line in Coconut source)
        """series, given tp's origin and args."""  #431 (line in Coconut source)

        _coconut_case_origin_0 = origin  #434 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__series__"):  #437 (line in Coconut source)
            return method(_coconut_case_origin_0, "__series__")(*args)  #438 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #439 (line in Coconut source)
        if _coconut_case_origin_1 is T.Any or _coconut_case_origin_1 is int:  #439 (line in Coconut source)
            return generate(lambda d: range(0, -d - 1, -1)) | generate(lambda d: range(1, d + 1))  #440 (line in Coconut source)
        _coconut_case_item_0 = origin  #441 (line in Coconut source)
        if _coconut.bool():  #441 (line in Coconut source)
            return cons0(True) | cons0(False)  #441 (line in Coconut source)
        _coconut_case_item_1 = origin  #442 (line in Coconut source)
        if _coconut.bool():  #442 (line in Coconut source)
            if TYPE_CHECKING:  #442 (line in Coconut source)
                _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #444 (line in Coconut source)
            else:  #442 (line in Coconut source)
                @_coconut_tco  #442 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #442 (line in Coconut source)
                def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #442 (line in Coconut source)
                    if TYPE_CHECKING:  #442 (line in Coconut source)
                        _coconut_match_set_name_sig = _coconut_sentinel  #442 (line in Coconut source)
                        _coconut_match_set_name_exp = _coconut_sentinel  #442 (line in Coconut source)
                        sig = _coconut_sentinel  #442 (line in Coconut source)
                        exp = _coconut_sentinel  #442 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #444 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #442 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #442 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #442 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #442 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #442 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #442 (line in Coconut source)
                    _coconut_match_set_name_sig = _coconut_match_temp_4[0]  #442 (line in Coconut source)
                    _coconut_match_set_name_exp = _coconut_match_temp_4[1]  #442 (line in Coconut source)
                    if _coconut_match_kwargs:  #442 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #442 (line in Coconut source)
                    sig = _coconut_match_set_name_sig  #442 (line in Coconut source)
                    exp = _coconut_match_set_name_exp  #442 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #442 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((sig, exp))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #442 (line in Coconut source)
                    return _coconut_tail_call_of(_math.ldexp)(sig, exp)  #444 (line in Coconut source)

            if TYPE_CHECKING:  #442 (line in Coconut source)
                _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for  #443 (line in Coconut source)
                    [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #444 (line in Coconut source)
            else:  #442 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #442 (line in Coconut source)
                def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #442 (line in Coconut source)
                    if TYPE_CHECKING:  #442 (line in Coconut source)
                        _coconut_match_set_name_sig = _coconut_sentinel  #442 (line in Coconut source)
                        _coconut_match_set_name_exp = _coconut_sentinel  #442 (line in Coconut source)
                        sig = _coconut_sentinel  #442 (line in Coconut source)
                        exp = _coconut_sentinel  #442 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #443 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #442 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #442 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #442 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #442 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #442 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #442 (line in Coconut source)
                    _coconut_match_set_name_sig = _coconut_match_temp_5[0]  #442 (line in Coconut source)
                    _coconut_match_set_name_exp = _coconut_match_temp_5[1]  #442 (line in Coconut source)
                    if _coconut_match_kwargs:  #442 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #442 (line in Coconut source)
                    sig = _coconut_match_set_name_sig  #442 (line in Coconut source)
                    exp = _coconut_match_set_name_exp  #442 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #442 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((sig, exp))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #442 (line in Coconut source)
                    return sig % 2 == 1 or sig == exp == 0  #443 (line in Coconut source)

            return (fmap)(((lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2),  #444 (line in Coconut source)
                suchThat(  #442 (line in Coconut source)
                series(_FloatParts), (((lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))))  #443 (line in Coconut source)
        _coconut_case_item_2 = origin  #445 (line in Coconut source)
        if _coconut.bool():  #445 (line in Coconut source)
            return (fmap)("".join, series(T.List[Char]))  #445 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #446 (line in Coconut source)
        _coconut_case_tp_0 = tp  #446 (line in Coconut source)
        if _coconut_case_origin_2 is type(None) or _coconut_case_tp_0 is None:  #446 (line in Coconut source)
            return pure_(None)  #446 (line in Coconut source)
        _coconut_case_item_3 = origin  #447 (line in Coconut source)
        if _coconut.bool():  #447 (line in Coconut source)
            return _none  #447 (line in Coconut source)
        if _coconut.bool():  #448 (line in Coconut source)
            return _either_of((series(arg) for arg in args))  #448 (line in Coconut source)
        _coconut_case_item_4 = origin  # type: ignore  #449 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  # type: ignore  #449 (line in Coconut source)
        _coconut_case_item_5 = args  # type: ignore  #449 (line in Coconut source)
        if _coconut.bool():  # type: ignore  #449 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  # type: ignore  #449 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  # type: ignore  #449 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_5[1]  # type: ignore  # pyright: ignore[reportGeneralTypeIssues]  #449 (line in Coconut source)
            elem_tp = _coconut_case_item_5[0]  # type: ignore  # pyright: ignore[reportGeneralTypeIssues]  #449 (line in Coconut source)
            return (fmap)(tuple, series(T.List[elem_tp]))  # type: ignore  #449 (line in Coconut source)
        _coconut_case_item_7 = origin  #450 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #450 (line in Coconut source)
        _coconut_case_item_8 = args  #450 (line in Coconut source)
        if _coconut.bool():  #450 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence)  #450 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 0  #450 (line in Coconut source)
            return pure_(())  #450 (line in Coconut source)
        _coconut_case_item_9 = origin  #451 (line in Coconut source)
        if _coconut.bool():  #451 (line in Coconut source)
            _coconut_case_args_0 = _coconut_sentinel  #451 (line in Coconut source)
            return cons(lambda *xs: xs, *_coconut_case_args_0)  #451 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_case_args_1 = _coconut_sentinel  #452 (line in Coconut source)
        if _coconut_case_origin_3 in (_builtins.list, _abc.Sequence, _abc.Iterable):  #452 (line in Coconut source)
            _coconut_where_elem_tp_0 = _coconut_case_args_1[0] if _coconut_case_args_1 else int  #454 (line in Coconut source)
            return cons0([]) | cons(lambda x, xs: [x, *xs], _coconut_where_elem_tp_0, T.List[_coconut_where_elem_tp_0])  #453 (line in Coconut source)

        _coconut_case_origin_4 = _coconut_case_args_2 = _coconut_sentinel  #455 (line in Coconut source)
        if _coconut_case_origin_4 in (frozenset, set, _abc.Set):  #455 (line in Coconut source)
            return (fmap)(_coconut_case_origin_4 if _coconut_case_origin_4 in (frozenset, set) else frozenset, suchThat(series(T.List[_coconut_case_args_2[0] if _coconut_case_args_2 else int]), _shown_ascending))  # type: ignore  #456 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_args_3 = _coconut_sentinel  #459 (line in Coconut source)
        if _coconut_case_origin_5 in (dict, _abc.Mapping):  #459 (line in Coconut source)
            _coconut_where_pair_0 = T.Tuple[_coconut_case_args_3 if _coconut_case_args_3 else (int, int)]  #461 (line in Coconut source)
            return (fmap)(dict, suchThat(series(T.List[_coconut_where_pair_0]), lambda pairs: _shown_ascending((k for k, _ in pairs))))  # type: ignore  #460 (line in Coconut source)

        if _coconut.bool():  #462 (line in Coconut source)
            _coconut_case_args_4 = _coconut_sentinel  #462 (line in Coconut source)
            _coconut_where_params_0, _coconut_where_result_0 = _signature(_coconut_case_args_4)  #464 (line in Coconut source)
            return (fmap)(lambda func: Fn(func, _coconut_where_params_0), _functions(_coconut_where_params_0, series(_coconut_where_result_0)))  #463 (line in Coconut source)

        _coconut_case_origin_6 = _coconut_case_args_5 = _coconut_sentinel  #465 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_6, "_fields") and issubclass(_coconut_case_origin_6, Newtype):  #465 (line in Coconut source)
            return newtypeCons(  #466 (line in Coconut source)
                _coconut_case_origin_6, ((_builtins.list)(field_types(_coconut_case_origin_6, _coconut_case_args_5, _coconut_case_origin_6).values()))[0])  #467 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_case_args_6 = _coconut_sentinel  #469 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_7, type) and _union_variants(_coconut_case_origin_7):  #469 (line in Coconut source)
            return _either_of((_constructor(cls, _coconut_case_args_6, _coconut_case_origin_7) for cls in _union_variants(_coconut_case_origin_7)))  #470 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_case_args_7 = _coconut_sentinel  #471 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_8, "_fields"):  #474 (line in Coconut source)
            return _constructor(_coconut_case_origin_8, _coconut_case_args_7, _coconut_case_origin_8)  #475 (line in Coconut source)
        raise TypeError("no Serial instance for " + repr(tp))  #477 (line in Coconut source)


# Functions:


else:  #431 (line in Coconut source)
    @_coconut_tco  #431 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Series'})  #431 (line in Coconut source)
    def _series_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #431 (line in Coconut source)
        """series, given tp's origin and args."""  #431 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #431 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #431 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #431 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #431 (line in Coconut source)
        if not _coconut_match_check_1:  #434 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #434 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #434 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #434 (line in Coconut source)
                if not _coconut_match_kwargs:  #434 (line in Coconut source)
                    _coconut_match_check_1 = True  #434 (line in Coconut source)
            if _coconut_match_check_1:  #434 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #434 (line in Coconut source)
                args = _coconut_match_set_name_args  #434 (line in Coconut source)
                if (defines)(origin, "__series__"):  #437 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__series__"))(*args)  #438 (line in Coconut source)
                else:  #437 (line in Coconut source)
                    _coconut_match_check_1 = False  #434 (line in Coconut source)

        if not _coconut_match_check_1:  #439 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #439 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #439 (line in Coconut source)
                if not _coconut_match_kwargs:  #439 (line in Coconut source)
                    _coconut_match_check_1 = True  #439 (line in Coconut source)
            if _coconut_match_check_1:  #439 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #439 (line in Coconut source)
                if origin is T.Any or origin is int:  #439 (line in Coconut source)

                    return generate(lambda d: range(0, -d - 1, -1)) | generate(lambda d: range(1, d + 1))  #440 (line in Coconut source)
                else:  #439 (line in Coconut source)
                    _coconut_match_check_1 = False  #439 (line in Coconut source)

        if not _coconut_match_check_1:  #441 (line in Coconut source)
            if _coconut_match_args_len == 3:  #441 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #441 (line in Coconut source)
                    if not _coconut_match_kwargs:  #441 (line in Coconut source)
                        _coconut_match_check_1 = True  #441 (line in Coconut source)
            if _coconut_match_check_1:  #441 (line in Coconut source)

                return cons0(True) | cons0(False)  #441 (line in Coconut source)

        if not _coconut_match_check_1:  #442 (line in Coconut source)
            if _coconut_match_args_len == 3:  #442 (line in Coconut source)
                if _coconut_match_args[0] == float:  #442 (line in Coconut source)
                    if not _coconut_match_kwargs:  #442 (line in Coconut source)
                        _coconut_match_check_1 = True  #442 (line in Coconut source)
            if _coconut_match_check_1:  #442 (line in Coconut source)

                if TYPE_CHECKING:  #442 (line in Coconut source)
                    _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #444 (line in Coconut source)
                else:  #442 (line in Coconut source)
                    @_coconut_tco  #442 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #442 (line in Coconut source)
                    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #442 (line in Coconut source)
                        if TYPE_CHECKING:  #442 (line in Coconut source)
                            _coconut_match_set_name_sig = _coconut_sentinel  #442 (line in Coconut source)
                            _coconut_match_set_name_exp = _coconut_sentinel  #442 (line in Coconut source)
                            sig = _coconut_sentinel  #442 (line in Coconut source)
                            exp = _coconut_sentinel  #442 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #444 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #442 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #442 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #442 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[0]  #442 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #442 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #442 (line in Coconut source)
                        _coconut_match_set_name_sig = _coconut_match_temp_4[0]  #442 (line in Coconut source)
                        _coconut_match_set_name_exp = _coconut_match_temp_4[1]  #442 (line in Coconut source)
                        if _coconut_match_kwargs:  #442 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #442 (line in Coconut source)
                        sig = _coconut_match_set_name_sig  #442 (line in Coconut source)
                        exp = _coconut_match_set_name_exp  #442 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #442 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((sig, exp))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #442 (line in Coconut source)
                        return _coconut_tail_call_of(_math.ldexp)(sig, exp)  #444 (line in Coconut source)

                if TYPE_CHECKING:  #442 (line in Coconut source)
                    _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for  #443 (line in Coconut source)
                        [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #444 (line in Coconut source)
                else:  #442 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #442 (line in Coconut source)
                    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #442 (line in Coconut source)
                        if TYPE_CHECKING:  #442 (line in Coconut source)
                            _coconut_match_set_name_sig = _coconut_sentinel  #442 (line in Coconut source)
                            _coconut_match_set_name_exp = _coconut_sentinel  #442 (line in Coconut source)
                            sig = _coconut_sentinel  #442 (line in Coconut source)
                            exp = _coconut_sentinel  #442 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #443 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #442 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #442 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #442 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #442 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #442 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #442 (line in Coconut source)
                        _coconut_match_set_name_sig = _coconut_match_temp_5[0]  #442 (line in Coconut source)
                        _coconut_match_set_name_exp = _coconut_match_temp_5[1]  #442 (line in Coconut source)
                        if _coconut_match_kwargs:  #442 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #442 (line in Coconut source)
                        sig = _coconut_match_set_name_sig  #442 (line in Coconut source)
                        exp = _coconut_match_set_name_exp  #442 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #442 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((sig, exp))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #442 (line in Coconut source)
                        return sig % 2 == 1 or sig == exp == 0  #443 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2),  #444 (line in Coconut source)
                    suchThat(  #442 (line in Coconut source)
                    series(_FloatParts), (((lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))))  #443 (line in Coconut source)

        if not _coconut_match_check_1:  #445 (line in Coconut source)
            if _coconut_match_args_len == 3:  #445 (line in Coconut source)
                if _coconut_match_args[0] == str:  #445 (line in Coconut source)
                    if not _coconut_match_kwargs:  #445 (line in Coconut source)
                        _coconut_match_check_1 = True  #445 (line in Coconut source)
            if _coconut_match_check_1:  #445 (line in Coconut source)

                return _coconut_tail_call_of((fmap))("".join, series(T.List[Char]))  #445 (line in Coconut source)

        if not _coconut_match_check_1:  #446 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #446 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #446 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #446 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #446 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_6  #446 (line in Coconut source)
                if not _coconut_match_kwargs:  #446 (line in Coconut source)
                    _coconut_match_check_1 = True  #446 (line in Coconut source)
            if _coconut_match_check_1:  #446 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #446 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #446 (line in Coconut source)
                if origin is type(None) or tp is None:  #446 (line in Coconut source)

                    return _coconut_tail_call_of(pure_)(None)  #446 (line in Coconut source)
                else:  #446 (line in Coconut source)
                    _coconut_match_check_1 = False  #446 (line in Coconut source)

        if not _coconut_match_check_1:  #447 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #447 (line in Coconut source)
            if _coconut_match_args_len == 3:  #447 (line in Coconut source)
                if _coconut_match_args[0] == Void:  #447 (line in Coconut source)
                    if not _coconut_match_kwargs:  #447 (line in Coconut source)
                        _coconut_match_check_1 = True  #447 (line in Coconut source)
            if _coconut_match_check_1:  #447 (line in Coconut source)

                return _none  #447 (line in Coconut source)

        if not _coconut_match_check_1:  #448 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #448 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #448 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #448 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #448 (line in Coconut source)
                    if not _coconut_match_kwargs:  #448 (line in Coconut source)
                        _coconut_match_check_1 = True  #448 (line in Coconut source)
            if _coconut_match_check_1:  #448 (line in Coconut source)
                args = _coconut_match_set_name_args  #448 (line in Coconut source)

                return _coconut_tail_call_of(_either_of)((series(arg) for arg in args))  #448 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #449 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #449 (line in Coconut source)
            if _coconut_match_args_len == 3:  # type: ignore  #449 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  # type: ignore  #449 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  # type: ignore  #449 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2) and (_coconut_match_temp_7[1] == Ellipsis):  # type: ignore  #449 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_7[0]  # type: ignore  #449 (line in Coconut source)
                        if not _coconut_match_kwargs:  # type: ignore  #449 (line in Coconut source)
                            _coconut_match_check_1 = True  # type: ignore  #449 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #449 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  # type: ignore  #449 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  # type: ignore  #449 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (elem_tp, ==Ellipsis), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #449 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, series(T.List[elem_tp]))  # type: ignore  #449 (line in Coconut source)

        if not _coconut_match_check_1:  #450 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #450 (line in Coconut source)
            if _coconut_match_args_len == 3:  #450 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #450 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #450 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 0):  #450 (line in Coconut source)
                        if not _coconut_match_kwargs:  #450 (line in Coconut source)
                            _coconut_match_check_1 = True  #450 (line in Coconut source)
            if _coconut_match_check_1:  #450 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #450 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #450 (line in Coconut source)

                return _coconut_tail_call_of(pure_)(())  #450 (line in Coconut source)

        if not _coconut_match_check_1:  #451 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #451 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #451 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #451 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #451 (line in Coconut source)
                    if not _coconut_match_kwargs:  #451 (line in Coconut source)
                        _coconut_match_check_1 = True  #451 (line in Coconut source)
            if _coconut_match_check_1:  #451 (line in Coconut source)
                args = _coconut_match_set_name_args  #451 (line in Coconut source)

                return _coconut_tail_call_of(cons)(lambda *xs: xs, *args)  #451 (line in Coconut source)

        if not _coconut_match_check_1:  #452 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #452 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #452 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #452 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #452 (line in Coconut source)
                if not _coconut_match_kwargs:  #452 (line in Coconut source)
                    _coconut_match_check_1 = True  #452 (line in Coconut source)
            if _coconut_match_check_1:  #452 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #452 (line in Coconut source)
                args = _coconut_match_set_name_args  #452 (line in Coconut source)
                if origin in (_builtins.list, _abc.Sequence, _abc.Iterable):  #452 (line in Coconut source)

                    _coconut_where_elem_tp_0 = args[0] if args else int  #454 (line in Coconut source)
                    return cons0([]) | cons(lambda x, xs: [x, *xs], _coconut_where_elem_tp_0, T.List[_coconut_where_elem_tp_0])  #453 (line in Coconut source)

                else:  #452 (line in Coconut source)
                    _coconut_match_check_1 = False  #452 (line in Coconut source)

        if not _coconut_match_check_1:  #455 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #455 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #455 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #455 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #455 (line in Coconut source)
                if not _coconut_match_kwargs:  #455 (line in Coconut source)
                    _coconut_match_check_1 = True  #455 (line in Coconut source)
            if _coconut_match_check_1:  #455 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #455 (line in Coconut source)
                args = _coconut_match_set_name_args  #455 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #455 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(origin if origin in (frozenset, set) else frozenset, suchThat(series(T.List[args[0] if args else int]), _shown_ascending))  # type: ignore  #456 (line in Coconut source)
                else:  #455 (line in Coconut source)
                    _coconut_match_check_1 = False  #455 (line in Coconut source)

        if not _coconut_match_check_1:  #459 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #459 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #459 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #459 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #459 (line in Coconut source)
                if not _coconut_match_kwargs:  #459 (line in Coconut source)
                    _coconut_match_check_1 = True  #459 (line in Coconut source)
            if _coconut_match_check_1:  #459 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #459 (line in Coconut source)
                args = _coconut_match_set_name_args  #459 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #459 (line in Coconut source)

                    _coconut_where_pair_0 = T.Tuple[args if args else (int, int)]  #461 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(dict, suchThat(series(T.List[_coconut_where_pair_0]), lambda pairs: _shown_ascending((k for k, _ in pairs))))  # type: ignore  #460 (line in Coconut source)

                else:  #459 (line in Coconut source)
                    _coconut_match_check_1 = False  #459 (line in Coconut source)

        if not _coconut_match_check_1:  #462 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #462 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #462 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #462 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #462 (line in Coconut source)
                    if not _coconut_match_kwargs:  #462 (line in Coconut source)
                        _coconut_match_check_1 = True  #462 (line in Coconut source)
            if _coconut_match_check_1:  #462 (line in Coconut source)
                args = _coconut_match_set_name_args  #462 (line in Coconut source)

                _coconut_where_params_0, _coconut_where_result_0 = _signature(args)  #464 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda func: Fn(func, _coconut_where_params_0), _functions(_coconut_where_params_0, series(_coconut_where_result_0)))  #463 (line in Coconut source)


        if not _coconut_match_check_1:  #465 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #465 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #465 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #465 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #465 (line in Coconut source)
                if not _coconut_match_kwargs:  #465 (line in Coconut source)
                    _coconut_match_check_1 = True  #465 (line in Coconut source)
            if _coconut_match_check_1:  #465 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #465 (line in Coconut source)
                args = _coconut_match_set_name_args  #465 (line in Coconut source)
                if (hasattr)(origin, "_fields") and issubclass(origin, Newtype):  #465 (line in Coconut source)

                    return _coconut_tail_call_of(newtypeCons)(  #466 (line in Coconut source)
                        origin, ((_builtins.list)(field_types(origin, args, origin).values()))[0])  #467 (line in Coconut source)
                else:  #465 (line in Coconut source)
                    _coconut_match_check_1 = False  #465 (line in Coconut source)

        if not _coconut_match_check_1:  #469 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #469 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #469 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #469 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #469 (line in Coconut source)
                if not _coconut_match_kwargs:  #469 (line in Coconut source)
                    _coconut_match_check_1 = True  #469 (line in Coconut source)
            if _coconut_match_check_1:  #469 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #469 (line in Coconut source)
                args = _coconut_match_set_name_args  #469 (line in Coconut source)
                if (isinstance)(origin, type) and _union_variants(origin):  #469 (line in Coconut source)

                    return _coconut_tail_call_of(_either_of)((_constructor(cls, args, origin) for cls in _union_variants(origin)))  #470 (line in Coconut source)
                else:  #469 (line in Coconut source)
                    _coconut_match_check_1 = False  #469 (line in Coconut source)

        if not _coconut_match_check_1:  #471 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #471 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #471 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #471 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #471 (line in Coconut source)
                if not _coconut_match_kwargs:  #471 (line in Coconut source)
                    _coconut_match_check_1 = True  #471 (line in Coconut source)
            if _coconut_match_check_1:  #471 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #471 (line in Coconut source)
                args = _coconut_match_set_name_args  #471 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #474 (line in Coconut source)

                    return _coconut_tail_call_of(_constructor)(origin, args, origin)  #475 (line in Coconut source)
                else:  #474 (line in Coconut source)
                    _coconut_match_check_1 = False  #471 (line in Coconut source)

        if not _coconut_match_check_1:  #476 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #476 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #476 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #476 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #476 (line in Coconut source)
                if not _coconut_match_kwargs:  #476 (line in Coconut source)
                    _coconut_match_check_1 = True  #476 (line in Coconut source)
            if _coconut_match_check_1:  #476 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #476 (line in Coconut source)

                raise TypeError("no Serial instance for " + repr(tp))  #477 (line in Coconut source)






        if _coconut_match_check_1 is False:  #431 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _series_as', _coconut_match_args, _coconut_match_kwargs)  #431 (line in Coconut source)




if TYPE_CHECKING:  #483 (line in Coconut source)
    def _signature(args: T.Tuple[T.Any, ...]) -> (_coconut.typing.Tuple[T.List[T.Any], T.Any]):  #483 (line in Coconut source)
        """The types of a function's parameters, and its result."""  #483 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #486 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_builtins.list, _coconut.typing.cast(_builtins.list, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and _coconut.len(args) == 2 and _coconut.bool():  #486 (line in Coconut source)
            _coconut_case_item_10 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #486 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_10, _coconut_case_instance_0)  #486 (line in Coconut source)
            params = _coconut_case_item_10  #486 (line in Coconut source)
            _coconut_case_result_0 = args[1]  # pyright: ignore[reportGeneralTypeIssues]  #486 (line in Coconut source)
            return (params, _coconut_case_result_0)  #486 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #487 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and _coconut.len(args) == 2:  #487 (line in Coconut source)
            _coconut_case_result_1 = args[1]  # pyright: ignore[reportGeneralTypeIssues]  #487 (line in Coconut source)
            return ([], _coconut_case_result_1)  #487 (line in Coconut source)
        return ([int,], int)  #488 (line in Coconut source)


else:  #483 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": 'T.Tuple[T.Any, ...]', "return": '(_coconut.typing.Tuple[T.List[T.Any], T.Any])'})  #483 (line in Coconut source)
    def _signature(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #483 (line in Coconut source)
        """The types of a function's parameters, and its result."""  #483 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #483 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #483 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #483 (line in Coconut source)
        if not _coconut_match_check_2:  #486 (line in Coconut source)
            if _coconut_match_args_len == 1:  #486 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #486 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2) and ((isinstance)(_coconut_match_temp_10[0], _builtins.list)):  #486 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_10[0]  #486 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_10[1]  #486 (line in Coconut source)
                    if not _coconut_match_kwargs:  #486 (line in Coconut source)
                        _coconut_match_check_2 = True  #486 (line in Coconut source)
            if _coconut_match_check_2:  #486 (line in Coconut source)
                params = _coconut_match_set_name_params  #486 (line in Coconut source)
                result = _coconut_match_set_name_result  #486 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #486 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((params `isinstance` _builtins.list, result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #486 (line in Coconut source)

                return (params, result)  #486 (line in Coconut source)

        if not _coconut_match_check_2:  #487 (line in Coconut source)
            if _coconut_match_args_len == 1:  #487 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #487 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #487 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_11[1]  #487 (line in Coconut source)
                    if not _coconut_match_kwargs:  #487 (line in Coconut source)
                        _coconut_match_check_2 = True  #487 (line in Coconut source)
            if _coconut_match_check_2:  #487 (line in Coconut source)
                result = _coconut_match_set_name_result  #487 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #487 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #487 (line in Coconut source)

                return ([], result)  #487 (line in Coconut source)

        if not _coconut_match_check_2:  #488 (line in Coconut source)
            if _coconut_match_args_len == 1:  #488 (line in Coconut source)
                if not _coconut_match_kwargs:  #488 (line in Coconut source)
                    _coconut_match_check_2 = True  #488 (line in Coconut source)
            if _coconut_match_check_2:  #488 (line in Coconut source)

                return ([int,], int)  #488 (line in Coconut source)



        if _coconut_match_check_2 is False:  #483 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _signature', _coconut_match_args, _coconut_match_kwargs)  #483 (line in Coconut source)




def _functions(params: _coconut.typing.Iterable[T.Any], results: Series) -> Series:  #491 (line in Coconut source)
    """Functions that take the params one at a time."""  #492 (line in Coconut source)
    return reduce(lambda found, tp: coseries(tp, found), reversed(tuple(params)), results)  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_functions)  #491 (line in Coconut source)


def _call(func: T.Any, args: _coconut.typing.Iterable[T.Any]) -> T.Any:  #496 (line in Coconut source)
    """func's result, given its arguments one at a time."""  #497 (line in Coconut source)
    return reduce(lambda f, x: f(x), args, func)  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #496 (line in Coconut source)


class Fn():  #501 (line in Coconut source)
    """
    A function from a series: what series((A, B) -> C) gives. It's called
    like any other, and shown by what it does to the first values of its
    parameters' types: {True->False;False->True}.
    """  #506 (line in Coconut source)

    def __init__(self, func: T.Any, params: T.List[T.Any]) -> None:  #508 (line in Coconut source)
        self._func = func  # NOQA (setting a field)  #509 (line in Coconut source)
        self._params = params  # NOQA (setting a field)  #510 (line in Coconut source)


    @_coconut_tco  #512 (line in Coconut source)
    def __call__(self, *args: T.Any) -> T.Any:  #512 (line in Coconut source)
        return _coconut_tail_call_of(_call)(  #512 (line in Coconut source)
            self._func, args[:len(self._params)])  #513 (line in Coconut source)


    @_coconut_tco  #516 (line in Coconut source)
    def __show__(self) -> str:  #516 (line in Coconut source)
        return _coconut_tail_call_of(_show_function)(self._func, self._params)  #516 (line in Coconut source)


    @_coconut_tco  #518 (line in Coconut source)
    def __repr__(self) -> str:  #518 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #518 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #518 (line in Coconut source)

if TYPE_CHECKING:  #521 (line in Coconut source)
    @_coconut_tco  #521 (line in Coconut source)
    def _show_function(func: T.Any, params: T.List[T.Any]) -> str:  #521 (line in Coconut source)
        """Up to 20 of a function's results, on one line if they fit there."""  #521 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((params,)))  #524 (line in Coconut source)
        if _coconut.isinstance(params, _coconut.abc.Sequence) and _coconut.len(params) == 0:  #524 (line in Coconut source)
            value = func  #524 (line in Coconut source)
            return show(value)  #524 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((params,)))  #525 (line in Coconut source)
        if _coconut.isinstance(params, _coconut.abc.Sequence) and _coconut.len(params) >= 1:  #525 (line in Coconut source)
            param = params[0]  # pyright: ignore[reportGeneralTypeIssues]  #525 (line in Coconut source)
            rest = _coconut.list(params)[1:]  #525 (line in Coconut source)
            _coconut_where_rows_0 = [  #532 (line in Coconut source)
                (show(x), _show_function(func(x), rest))  #533 (line in Coconut source)
                for x in observeMany(20, runSeries(3, series(param)))]  #534 (line in Coconut source)
            _coconut_where_flat_0 = not any(("\n" in x + y for x, y in _coconut_where_rows_0))  #536 (line in Coconut source)
            _coconut_where_short_0 = _coconut_where_flat_0 and sum((len(x) + len(y) + 3 for x, y in _coconut_where_rows_0)) < 80  #537 (line in Coconut source)


            return ("{" + ";".join((f"{x}->{y}" for x, y in _coconut_where_rows_0)) + "}" if  #526 (line in Coconut source)
                _coconut_where_short_0 else "".join(  #527 (line in Coconut source)
                    (f"{x}->\n" + "".join((f"  {line}\n" for line in y.splitlines()))  #528 (line in Coconut source)
                    for x, y in _coconut_where_rows_0)))  #529 (line in Coconut source)

        raise _coconut.NotImplementedError  #521 (line in Coconut source)
else:  #521 (line in Coconut source)
    @_coconut_tco  #521 (line in Coconut source)
    @_coconut_match_params('2 func, params', {"func": 'T.Any', "params": 'T.List[T.Any]', "return": 'str'})  #521 (line in Coconut source)
    def _show_function(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #521 (line in Coconut source)
        """Up to 20 of a function's results, on one line if they fit there."""  #521 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #521 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #521 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #521 (line in Coconut source)
        if not _coconut_match_check_3:  #524 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("value" not in _coconut_match_kwargs):  #524 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_args[0]  #524 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #524 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 0):  #524 (line in Coconut source)
                    if not _coconut_match_kwargs:  #524 (line in Coconut source)
                        _coconut_match_check_3 = True  #524 (line in Coconut source)
            if _coconut_match_check_3:  #524 (line in Coconut source)
                value = _coconut_match_set_name_value  #524 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #524 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(value, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #524 (line in Coconut source)

                return _coconut_tail_call_of(show)(value)  #524 (line in Coconut source)

        if not _coconut_match_check_3:  #525 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #525 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #525 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #525 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) >= 1):  #525 (line in Coconut source)
                    _coconut_match_set_name_param = _coconut_match_temp_13[0]  #525 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut.list(_coconut_match_temp_13)[1:]  #525 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_14  #525 (line in Coconut source)
                    if not _coconut_match_kwargs:  #525 (line in Coconut source)
                        _coconut_match_check_3 = True  #525 (line in Coconut source)
            if _coconut_match_check_3:  #525 (line in Coconut source)
                func = _coconut_match_set_name_func  #525 (line in Coconut source)
                param = _coconut_match_set_name_param  #525 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #525 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #525 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, [param] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #525 (line in Coconut source)

                _coconut_where_rows_0 = [(show(x), _show_function(func(x), rest))  #533 (line in Coconut source)
                    for x in observeMany(20, runSeries(3, series(param)))]  #534 (line in Coconut source)
                _coconut_where_flat_0 = not any(("\n" in x + y for x, y in _coconut_where_rows_0))  #536 (line in Coconut source)
                _coconut_where_short_0 = _coconut_where_flat_0 and sum((len(x) + len(y) + 3 for x, y in _coconut_where_rows_0)) < 80  #537 (line in Coconut source)


                return ("{" + ";".join((f"{x}->{y}" for x, y in _coconut_where_rows_0)) + "}" if  #526 (line in Coconut source)
                    _coconut_where_short_0 else "".join(  #527 (line in Coconut source)
                        (f"{x}->\n" + "".join((f"  {line}\n" for line in y.splitlines()))  #528 (line in Coconut source)
                        for x, y in _coconut_where_rows_0)))  #529 (line in Coconut source)


        if _coconut_match_check_3 is False:  #521 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_function', _coconut_match_args, _coconut_match_kwargs)  #521 (line in Coconut source)




def coseries(tp: T.Any, rs: Series) -> Series[_coconut.typing.Callable[[T.Any], T.Any]]:  #540 (line in Coconut source)
    """
    coseries :: CoSerial m a => Series m b -> Series m (a->b)
    -- the functions from tp whose results are from rs
    """  #544 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #546 (line in Coconut source)


    #: genericCoseries :: (Monad m, Generic a, GCoSerial m (Rep a)) => Series m b -> Series m (a->b)
    return Series(lambda d: delay(lambda: runSeries(d, _coseries_as(_coconut_where_origin_1, _coconut_where_args_1, tp, rs))))  #545 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(coseries)  #540 (line in Coconut source)


genericCoseries = coseries  #550 (line in Coconut source)


class _Case(_coconut.NamedTuple("_Case", [("matches", '_coconut.typing.Callable[[T.Any], bool]'), ("fields", '_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]'), ("types", '_coconut.typing.Iterable[T.Any]')])):  #553 (line in Coconut source)
    """One kind of value: how to tell, and its fields and their types."""  #554 (line in Coconut source)


    __slots__ = ()  #553 (line in Coconut source)
    _coconut_is_data = True  #553 (line in Coconut source)
    __match_args__ = ('matches', 'fields', 'types')  #553 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #553 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #553 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #553 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #553 (line in Coconut source)
    def __eq__(self, other):  #553 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #553 (line in Coconut source)
    def __hash__(self):  #553 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #553 (line in Coconut source)
    if not TYPE_CHECKING:  #553 (line in Coconut source)
        matches: _coconut.typing.Callable[[T.Any], bool]  #553 (line in Coconut source)
        fields: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]  #553 (line in Coconut source)
        types: _coconut.typing.Iterable[T.Any]  #553 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #553 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #553 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #553 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #553 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #553 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matches, fields, types,) = _coconut.data_field_getters(3)  #553 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #553 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matches', 'fields', 'types'))  #553 (line in Coconut source)

@_coconut_tco  #557 (line in Coconut source)
def _by_case(rs: Series, *cases: _Case) -> Series:  #557 (line in Coconut source)
    """The functions that do a different thing for each kind of value."""  #558 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda funcs: lambda x: _choose(cases, funcs, x), reduce(  #559 (line in Coconut source)
        lambda found, kind: (_coconut_op_U3e_U3e_U2d)(found,  #560 (line in Coconut source)
            (lambda funcs: (fmap)(lambda func: (*funcs, func), alts(rs, *kind.types)))),  #561 (line in Coconut source)
        cases,  #563 (line in Coconut source)
        pure_(())))  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_case)  #557 (line in Coconut source)


def _choose(cases: _coconut.typing.Iterable[_Case], funcs: _coconut.typing.Iterable[T.Any], x: T.Any) -> T.Any:  #568 (line in Coconut source)
    return next(  #569 (line in Coconut source)
        (_call(func, kind.fields(x))  #570 (line in Coconut source)
        for kind, func in zip(cases, funcs)  #571 (line in Coconut source)
        if kind.matches(x)))  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  #568 (line in Coconut source)


@_coconut_tco  #576 (line in Coconut source)
def _via(rs: Series, tp: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Series:  #576 (line in Coconut source)
    """The functions of what func gives, whose type is tp."""  #577 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda on_result: _coconut_base_compose(func, (on_result, 0, False)), coseries(tp, rs))  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_via)  #576 (line in Coconut source)


@_coconut_tco  #581 (line in Coconut source)
def _product(rs: Series, fields: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], types: _coconut.typing.Iterable[T.Any]) -> Series:  #581 (line in Coconut source)
    return _coconut_tail_call_of(_by_case)(rs, _Case(const(True), fields, types))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_product)  #581 (line in Coconut source)


def _constructor_case(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> _Case:  #585 (line in Coconut source)
    return _Case(_coconut_complex_partial(isinstance, {1: cls}, 2, ()), _fields_of, field_types(cls, args, owner).values())  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor_case)  #585 (line in Coconut source)


def _fields_of(x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #589 (line in Coconut source)
    return (getattr(x, name) for name in x._fields)  #589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields_of)  #589 (line in Coconut source)


def _list_cases(elem_tp: T.Any) -> (_coconut.typing.Tuple[_Case, _Case]):  #592 (line in Coconut source)
    return (_Case((_coconut.operator.not_), lambda _: (), ()),  #593 (line in Coconut source)
        _Case(bool, lambda xs: (xs[0], xs[1:]), (elem_tp, T.List[elem_tp])))  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_cases)  #592 (line in Coconut source)


if TYPE_CHECKING:  #598 (line in Coconut source)
    @_coconut_tco  #598 (line in Coconut source)
    def _coseries_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, rs: Series) -> Series:  #598 (line in Coconut source)
        """coseries, given tp's origin and args."""  #598 (line in Coconut source)

        _coconut_case_origin_9 = origin  #601 (line in Coconut source)
        if (defines)(_coconut_case_origin_9, "__coseries__"):  #605 (line in Coconut source)
            return method(_coconut_case_origin_9, "__coseries__")(rs, *args)  #606 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_sentinel  #607 (line in Coconut source)
        if _coconut_case_origin_10 is T.Any or _coconut_case_origin_10 is int:  #607 (line in Coconut source)
            return _by_case(  #607 (line in Coconut source)
                rs,  #608 (line in Coconut source)
                _Case((_coconut_complex_partial(_coconut.operator.eq, {1: 0}, 2, ())), lambda _: (), ()),  #609 (line in Coconut source)
                _Case((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), lambda n: (n - 1,), (Natural,)),  #610 (line in Coconut source)
                _Case((_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ())), lambda n: (-n - 1,), (Natural,)))  #611 (line in Coconut source)
        _coconut_case_item_11 = origin  #613 (line in Coconut source)
        if _coconut.bool():  #613 (line in Coconut source)
            return _by_case(  #613 (line in Coconut source)
                rs, _Case(bool, lambda _: (), ()), _Case((_coconut.operator.not_), lambda _: (), ()))  #614 (line in Coconut source)
        _coconut_case_item_12 = origin  #616 (line in Coconut source)
        if _coconut.bool():  #616 (line in Coconut source)
            return _via(rs, _FloatParts, _float_parts)  #616 (line in Coconut source)
        _coconut_case_item_13 = origin  #617 (line in Coconut source)
        if _coconut.bool():  #617 (line in Coconut source)
            return _by_case(rs, *_list_cases(Char))  #617 (line in Coconut source)
        _coconut_case_origin_11 = _coconut_sentinel  #618 (line in Coconut source)
        _coconut_case_tp_1 = tp  #618 (line in Coconut source)
        if _coconut_case_origin_11 is type(None) or _coconut_case_tp_1 is None:  #618 (line in Coconut source)
            return constM(rs)  #618 (line in Coconut source)
        _coconut_case_item_14 = origin  #619 (line in Coconut source)
        if _coconut.bool():  #619 (line in Coconut source)
            return pure_(absurd)  #619 (line in Coconut source)
        if _coconut.bool():  #620 (line in Coconut source)
            return _by_case(  #620 (line in Coconut source)
                rs, *(_Case(_coconut_partial(_matches, arg), lambda x: (x,), (arg,)) for arg in args))  #621 (line in Coconut source)
        _coconut_case_item_15 = origin  #623 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #623 (line in Coconut source)
        _coconut_case_item_16 = args  #623 (line in Coconut source)
        if _coconut.bool():  #623 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence)  #623 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 2  #623 (line in Coconut source)
            _coconut_case_item_17 = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #623 (line in Coconut source)
            elem_tp = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #623 (line in Coconut source)
            return _by_case(rs, *_list_cases(elem_tp))  #623 (line in Coconut source)
        _coconut_case_item_18 = origin  #624 (line in Coconut source)
        if _coconut.bool():  #624 (line in Coconut source)
            _coconut_case_args_8 = _coconut_sentinel  #624 (line in Coconut source)
            return _product(rs, ident, _coconut_case_args_8)  #624 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_case_args_9 = _coconut_sentinel  #625 (line in Coconut source)
        if _coconut_case_origin_12 in (_builtins.list, _abc.Sequence, _abc.Iterable):  #629 (line in Coconut source)
            return _by_case(rs, *_list_cases(_coconut_case_args_9[0] if _coconut_case_args_9 else int))  #631 (line in Coconut source)
        _coconut_case_origin_13 = _coconut_case_args_10 = _coconut_sentinel  #632 (line in Coconut source)
        if _coconut_case_origin_13 in (frozenset, set, _abc.Set):  #632 (line in Coconut source)
            return _via(rs, T.List[_coconut_case_args_10[0] if _coconut_case_args_10 else int], _coconut_partial(sorted, key=show))  #633 (line in Coconut source)
        _coconut_case_origin_14 = _coconut_case_args_11 = _coconut_sentinel  #634 (line in Coconut source)
        if _coconut_case_origin_14 in (dict, _abc.Mapping):  #634 (line in Coconut source)
            return _via(  #635 (line in Coconut source)
                rs,  #636 (line in Coconut source)
                T.List[T.Tuple[_coconut_case_args_11 if _coconut_case_args_11 else (int, int)]],  #637 (line in Coconut source)
                _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items")), (_coconut_partial(sorted, key=show), 0, False)))  #638 (line in Coconut source)
        if _coconut.bool():  #640 (line in Coconut source)
            _coconut_case_args_12 = _coconut_sentinel  #640 (line in Coconut source)
            _coconut_where_params_1, _coconut_where_result_1 = _signature(_coconut_case_args_12)  #644 (line in Coconut source)
            return (_coconut_op_U3e_U3e_U2d)(_unwound(_values(_coconut_where_params_1)), (lambda xs: (fmap)(  #641 (line in Coconut source)
                lambda func: lambda f: _call(func, [f(*x) for x in xs]),  #642 (line in Coconut source)
                _of_results(rs, _coconut_where_result_1, len(xs)))))  #641 (line in Coconut source)

        _coconut_case_origin_15 = _coconut_case_args_13 = _coconut_sentinel  #645 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_15, "_fields") and issubclass(_coconut_case_origin_15, Newtype):  #649 (line in Coconut source)
            return _via(  #651 (line in Coconut source)
                rs, _builtins.list(field_types(_coconut_case_origin_15, _coconut_case_args_13, _coconut_case_origin_15).values())[0], ((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")))  #652 (line in Coconut source)
        _coconut_case_origin_16 = _coconut_case_args_14 = _coconut_sentinel  #654 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_16, type) and _union_variants(_coconut_case_origin_16):  #654 (line in Coconut source)
            return _by_case(  #655 (line in Coconut source)
                rs,  #656 (line in Coconut source)
                *(_constructor_case(cls, _coconut_case_args_14, _coconut_case_origin_16) for cls in _union_variants(_coconut_case_origin_16)))  #657 (line in Coconut source)
        _coconut_case_origin_17 = _coconut_case_args_15 = _coconut_sentinel  #659 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_17, "_fields"):  #659 (line in Coconut source)
            return _by_case(  #659 (line in Coconut source)
                rs, _constructor_case(_coconut_case_origin_17, _coconut_case_args_15, _coconut_case_origin_17))  #660 (line in Coconut source)
        raise TypeError("no CoSerial instance for " + repr(tp))  #663 (line in Coconut source)


else:  #598 (line in Coconut source)
    @_coconut_tco  #598 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, rs', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "rs": 'Series', "return": 'Series'})  #598 (line in Coconut source)
    def _coseries_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #598 (line in Coconut source)
        """coseries, given tp's origin and args."""  #598 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #598 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #598 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #598 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #598 (line in Coconut source)
        if not _coconut_match_check_4:  #601 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #601 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #601 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #601 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #601 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #601 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_15  #601 (line in Coconut source)
                if not _coconut_match_kwargs:  #601 (line in Coconut source)
                    _coconut_match_check_4 = True  #601 (line in Coconut source)
            if _coconut_match_check_4:  #601 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #601 (line in Coconut source)
                args = _coconut_match_set_name_args  #601 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #601 (line in Coconut source)
                if (defines)(origin, "__coseries__"):  #605 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__coseries__"))(rs, *args)  #606 (line in Coconut source)
                else:  #605 (line in Coconut source)
                    _coconut_match_check_4 = False  #601 (line in Coconut source)

        if not _coconut_match_check_4:  #607 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #607 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #607 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #607 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #607 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_16  #607 (line in Coconut source)
                if not _coconut_match_kwargs:  #607 (line in Coconut source)
                    _coconut_match_check_4 = True  #607 (line in Coconut source)
            if _coconut_match_check_4:  #607 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #607 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #607 (line in Coconut source)
                if origin is T.Any or origin is int:  #607 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(  #607 (line in Coconut source)
                        rs,  #608 (line in Coconut source)
                        _Case((_coconut_complex_partial(_coconut.operator.eq, {1: 0}, 2, ())), lambda _: (), ()),  #609 (line in Coconut source)
                        _Case((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), lambda n: (n - 1,), (Natural,)),  #610 (line in Coconut source)
                        _Case((_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ())), lambda n: (-n - 1,), (Natural,)))  #611 (line in Coconut source)
                else:  #607 (line in Coconut source)
                    _coconut_match_check_4 = False  #607 (line in Coconut source)

        if not _coconut_match_check_4:  #613 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #613 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #613 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #613 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #613 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_17  #613 (line in Coconut source)
                    if not _coconut_match_kwargs:  #613 (line in Coconut source)
                        _coconut_match_check_4 = True  #613 (line in Coconut source)
            if _coconut_match_check_4:  #613 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #613 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(  #613 (line in Coconut source)
                    rs, _Case(bool, lambda _: (), ()), _Case((_coconut.operator.not_), lambda _: (), ()))  #614 (line in Coconut source)

        if not _coconut_match_check_4:  #616 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #616 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #616 (line in Coconut source)
                if _coconut_match_args[0] == float:  #616 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #616 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_18  #616 (line in Coconut source)
                    if not _coconut_match_kwargs:  #616 (line in Coconut source)
                        _coconut_match_check_4 = True  #616 (line in Coconut source)
            if _coconut_match_check_4:  #616 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #616 (line in Coconut source)

                return _coconut_tail_call_of(_via)(rs, _FloatParts, _float_parts)  #616 (line in Coconut source)

        if not _coconut_match_check_4:  #617 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #617 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #617 (line in Coconut source)
                if _coconut_match_args[0] == str:  #617 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #617 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_19  #617 (line in Coconut source)
                    if not _coconut_match_kwargs:  #617 (line in Coconut source)
                        _coconut_match_check_4 = True  #617 (line in Coconut source)
            if _coconut_match_check_4:  #617 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #617 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(rs, *_list_cases(Char))  #617 (line in Coconut source)

        if not _coconut_match_check_4:  #618 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #618 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #618 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #618 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #618 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #618 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_20  #618 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_21  #618 (line in Coconut source)
                if not _coconut_match_kwargs:  #618 (line in Coconut source)
                    _coconut_match_check_4 = True  #618 (line in Coconut source)
            if _coconut_match_check_4:  #618 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #618 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #618 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #618 (line in Coconut source)
                if origin is type(None) or tp is None:  #618 (line in Coconut source)

                    return _coconut_tail_call_of(constM)(rs)  #618 (line in Coconut source)
                else:  #618 (line in Coconut source)
                    _coconut_match_check_4 = False  #618 (line in Coconut source)

        if not _coconut_match_check_4:  #619 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #619 (line in Coconut source)
            if _coconut_match_args_len == 4:  #619 (line in Coconut source)
                if _coconut_match_args[0] == Void:  #619 (line in Coconut source)
                    if not _coconut_match_kwargs:  #619 (line in Coconut source)
                        _coconut_match_check_4 = True  #619 (line in Coconut source)
            if _coconut_match_check_4:  #619 (line in Coconut source)

                return _coconut_tail_call_of(pure_)(absurd)  #619 (line in Coconut source)

        if not _coconut_match_check_4:  #620 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #620 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #620 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #620 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #620 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #620 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_22  #620 (line in Coconut source)
                    if not _coconut_match_kwargs:  #620 (line in Coconut source)
                        _coconut_match_check_4 = True  #620 (line in Coconut source)
            if _coconut_match_check_4:  #620 (line in Coconut source)
                args = _coconut_match_set_name_args  #620 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #620 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(  #620 (line in Coconut source)
                    rs, *(_Case(_coconut_partial(_matches, arg), lambda x: (x,), (arg,)) for arg in args))  #621 (line in Coconut source)

        if not _coconut_match_check_4:  #623 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #623 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #623 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #623 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #623 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #623 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 2) and (_coconut_match_temp_23[1] == Ellipsis):  #623 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_23[0]  #623 (line in Coconut source)
                        _coconut_match_set_name_rs = _coconut_match_temp_24  #623 (line in Coconut source)
                        if not _coconut_match_kwargs:  #623 (line in Coconut source)
                            _coconut_match_check_4 = True  #623 (line in Coconut source)
            if _coconut_match_check_4:  #623 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #623 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #623 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #623 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (elem_tp, ==Ellipsis), _, rs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #623 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(rs, *_list_cases(elem_tp))  #623 (line in Coconut source)

        if not _coconut_match_check_4:  #624 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #624 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #624 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #624 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #624 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #624 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_25  #624 (line in Coconut source)
                    if not _coconut_match_kwargs:  #624 (line in Coconut source)
                        _coconut_match_check_4 = True  #624 (line in Coconut source)
            if _coconut_match_check_4:  #624 (line in Coconut source)
                args = _coconut_match_set_name_args  #624 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #624 (line in Coconut source)

                return _coconut_tail_call_of(_product)(rs, ident, args)  #624 (line in Coconut source)

        if not _coconut_match_check_4:  #625 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #625 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #625 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #625 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #625 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #625 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_26  #625 (line in Coconut source)
                if not _coconut_match_kwargs:  #625 (line in Coconut source)
                    _coconut_match_check_4 = True  #625 (line in Coconut source)
            if _coconut_match_check_4:  #625 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #625 (line in Coconut source)
                args = _coconut_match_set_name_args  #625 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #625 (line in Coconut source)
                if origin in (_builtins.list, _abc.Sequence, _abc.Iterable):  #629 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(rs, *_list_cases(args[0] if args else int))  #631 (line in Coconut source)
                else:  #629 (line in Coconut source)
                    _coconut_match_check_4 = False  #625 (line in Coconut source)

        if not _coconut_match_check_4:  #632 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #632 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #632 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #632 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #632 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #632 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_27  #632 (line in Coconut source)
                if not _coconut_match_kwargs:  #632 (line in Coconut source)
                    _coconut_match_check_4 = True  #632 (line in Coconut source)
            if _coconut_match_check_4:  #632 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #632 (line in Coconut source)
                args = _coconut_match_set_name_args  #632 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #632 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #632 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(rs, T.List[args[0] if args else int], _coconut_partial(sorted, key=show))  #633 (line in Coconut source)
                else:  #632 (line in Coconut source)
                    _coconut_match_check_4 = False  #632 (line in Coconut source)

        if not _coconut_match_check_4:  #634 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #634 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #634 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #634 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #634 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #634 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_28  #634 (line in Coconut source)
                if not _coconut_match_kwargs:  #634 (line in Coconut source)
                    _coconut_match_check_4 = True  #634 (line in Coconut source)
            if _coconut_match_check_4:  #634 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #634 (line in Coconut source)
                args = _coconut_match_set_name_args  #634 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #634 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #634 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(  #635 (line in Coconut source)
                        rs,  #636 (line in Coconut source)
                        T.List[T.Tuple[args if args else (int, int)]],  #637 (line in Coconut source)
                        _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items")), (_coconut_partial(sorted, key=show), 0, False)))  #638 (line in Coconut source)
                else:  #634 (line in Coconut source)
                    _coconut_match_check_4 = False  #634 (line in Coconut source)

        if not _coconut_match_check_4:  #640 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #640 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #640 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #640 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #640 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #640 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_29  #640 (line in Coconut source)
                    if not _coconut_match_kwargs:  #640 (line in Coconut source)
                        _coconut_match_check_4 = True  #640 (line in Coconut source)
            if _coconut_match_check_4:  #640 (line in Coconut source)
                args = _coconut_match_set_name_args  #640 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #640 (line in Coconut source)

                _coconut_where_params_1, _coconut_where_result_1 = _signature(args)  #644 (line in Coconut source)
                return _coconut_tail_call_of((_coconut_op_U3e_U3e_U2d))(_unwound(_values(_coconut_where_params_1)), (lambda xs: (fmap)(  #641 (line in Coconut source)
                    lambda func: lambda f: _call(func, [f(*x) for x in xs]),  #642 (line in Coconut source)
                    _of_results(rs, _coconut_where_result_1, len(xs)))))  #641 (line in Coconut source)


        if not _coconut_match_check_4:  #645 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #645 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #645 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #645 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #645 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #645 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_30  #645 (line in Coconut source)
                if not _coconut_match_kwargs:  #645 (line in Coconut source)
                    _coconut_match_check_4 = True  #645 (line in Coconut source)
            if _coconut_match_check_4:  #645 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #645 (line in Coconut source)
                args = _coconut_match_set_name_args  #645 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #645 (line in Coconut source)
                if (hasattr)(origin, "_fields") and issubclass(origin, Newtype):  #649 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(  #651 (line in Coconut source)
                        rs, _builtins.list(field_types(origin, args, origin).values())[0], ((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")))  #652 (line in Coconut source)
                else:  #649 (line in Coconut source)
                    _coconut_match_check_4 = False  #645 (line in Coconut source)

        if not _coconut_match_check_4:  #654 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #654 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #654 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #654 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #654 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #654 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_31  #654 (line in Coconut source)
                if not _coconut_match_kwargs:  #654 (line in Coconut source)
                    _coconut_match_check_4 = True  #654 (line in Coconut source)
            if _coconut_match_check_4:  #654 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #654 (line in Coconut source)
                args = _coconut_match_set_name_args  #654 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #654 (line in Coconut source)
                if (isinstance)(origin, type) and _union_variants(origin):  #654 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(  #655 (line in Coconut source)
                        rs,  #656 (line in Coconut source)
                        *(_constructor_case(cls, args, origin) for cls in _union_variants(origin)))  #657 (line in Coconut source)
                else:  #654 (line in Coconut source)
                    _coconut_match_check_4 = False  #654 (line in Coconut source)

        if not _coconut_match_check_4:  #659 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #659 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #659 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #659 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #659 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #659 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_32  #659 (line in Coconut source)
                if not _coconut_match_kwargs:  #659 (line in Coconut source)
                    _coconut_match_check_4 = True  #659 (line in Coconut source)
            if _coconut_match_check_4:  #659 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #659 (line in Coconut source)
                args = _coconut_match_set_name_args  #659 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #659 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #659 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(  #659 (line in Coconut source)
                        rs, _constructor_case(origin, args, origin))  #660 (line in Coconut source)
                else:  #659 (line in Coconut source)
                    _coconut_match_check_4 = False  #659 (line in Coconut source)

        if not _coconut_match_check_4:  #662 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #662 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #662 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #662 (line in Coconut source)
                if not _coconut_match_kwargs:  #662 (line in Coconut source)
                    _coconut_match_check_4 = True  #662 (line in Coconut source)
            if _coconut_match_check_4:  #662 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #662 (line in Coconut source)

                raise TypeError("no CoSerial instance for " + repr(tp))  #663 (line in Coconut source)



        if _coconut_match_check_4 is False:  #598 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _coseries_as', _coconut_match_args, _coconut_match_kwargs)  #598 (line in Coconut source)




@_coconut_tco  #666 (line in Coconut source)
def _unwound(s: Series) -> Series[T.List[T.Any]]:  #666 (line in Coconut source)
    """All of a series' values at once."""  #667 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(s), _unwound_split)  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwound)  #666 (line in Coconut source)


if TYPE_CHECKING:  #671 (line in Coconut source)
    @_coconut_tco  #671 (line in Coconut source)
    def _unwound_split(split: T.Any) -> Series:  #671 (line in Coconut source)

        _coconut_case_split_1 = split  #673 (line in Coconut source)
        if _coconut_case_split_1:  #673 (line in Coconut source)
            return (fmap)(lambda xs: [_coconut_case_split_1.x[0], *xs], _unwound(_coconut_case_split_1.x[1]))  #673 (line in Coconut source)
        return pure_([])  #674 (line in Coconut source)


else:  #671 (line in Coconut source)
    @_coconut_tco  #671 (line in Coconut source)
    @_coconut_match_params('0 split', {"split": 'T.Any', "return": 'Series'})  #671 (line in Coconut source)
    def _unwound_split(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #671 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #671 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #671 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #671 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #671 (line in Coconut source)
        if not _coconut_match_check_5:  #673 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #673 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("split" in _coconut_match_kwargs)):  #673 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("split")  #673 (line in Coconut source)
                _coconut_match_set_name_split = _coconut_match_temp_33  #673 (line in Coconut source)
                if not _coconut_match_kwargs:  #673 (line in Coconut source)
                    _coconut_match_check_5 = True  #673 (line in Coconut source)
            if _coconut_match_check_5:  #673 (line in Coconut source)
                split = _coconut_match_set_name_split  #673 (line in Coconut source)
                if split:  #673 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(lambda xs: [split.x[0], *xs], _unwound(split.x[1]))  #673 (line in Coconut source)
                else:  #673 (line in Coconut source)
                    _coconut_match_check_5 = False  #673 (line in Coconut source)

        if not _coconut_match_check_5:  #674 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #674 (line in Coconut source)
            if _coconut_match_args_len == 1:  #674 (line in Coconut source)
                if not _coconut_match_kwargs:  #674 (line in Coconut source)
                    _coconut_match_check_5 = True  #674 (line in Coconut source)
            if _coconut_match_check_5:  #674 (line in Coconut source)

                return _coconut_tail_call_of(pure_)([])  #674 (line in Coconut source)



        if _coconut_match_check_5 is False:  #671 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unwound_split', _coconut_match_args, _coconut_match_kwargs)  #671 (line in Coconut source)




@_coconut_tco  #677 (line in Coconut source)
def _of_results(rs: Series, tp: T.Any, n: int) -> Series:  #677 (line in Coconut source)
    """Functions of n results."""  #678 (line in Coconut source)
    if n == 0:  #679 (line in Coconut source)
        return rs  #679 (line in Coconut source)
    return _coconut_tail_call_of(coseries)(tp, _of_results(rs, tp, n - 1))  #679 (line in Coconut source)


# Instances for other modules' types, and the types that say which numbers
# and lists they hold (which are QuickCheck's):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_results)  #677 (line in Coconut source)


def _wrapping(  #686 (line in Coconut source)
    tp: T.Any,  #687 (line in Coconut source)
    wrap: _coconut.typing.Callable[[T.Any], T.Any],  #688 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #689 (line in Coconut source)
    get: _coconut.typing.Callable[[T.Any], T.Any]  #690 (line in Coconut source)
    ) -> None:  #691 (line in Coconut source)
    @instance(tp)  #692 (line in Coconut source)
    class _Wrapping():  #693 (line in Coconut source)
        @staticmethod  #694 (line in Coconut source)
        @_coconut_tco  #695 (line in Coconut source)
        def __series__(inner: T.Any=int) -> Series:  #695 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(wrap, suchThat(series(inner), pred))  #696 (line in Coconut source)


        @staticmethod  #699 (line in Coconut source)
        @_coconut_tco  #700 (line in Coconut source)
        def __coseries__(rs: Series, inner: T.Any=int) -> Series:  #700 (line in Coconut source)
            return _coconut_tail_call_of(_via)(rs, inner, get)  #700 (line in Coconut source)



        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T, "Series": lambda: Series})  #700 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapping)  #686 (line in Coconut source)


_wrapping(Positive, Positive, (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), ((lambda _coconut_obj: _coconut_obj.getPositive) if TYPE_CHECKING else _coconut.operator.attrgetter("getPositive")))  #703 (line in Coconut source)
_wrapping(NonNegative, NonNegative, (_coconut_complex_partial(_coconut.operator.ge, {1: 0}, 2, ())), ((lambda _coconut_obj: _coconut_obj.getNonNegative) if TYPE_CHECKING else _coconut.operator.attrgetter("getNonNegative")))  #704 (line in Coconut source)
_wrapping(NonZero, NonZero, (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ())), ((lambda _coconut_obj: _coconut_obj.getNonZero) if TYPE_CHECKING else _coconut.operator.attrgetter("getNonZero")))  #705 (line in Coconut source)


@instance(NonEmptyList)  #708 (line in Coconut source)
class _NonEmptyListSerial():  #709 (line in Coconut source)
    @staticmethod  #710 (line in Coconut source)
    @_coconut_tco  #711 (line in Coconut source)
    def __series__(inner: T.Any=int) -> Series:  #711 (line in Coconut source)
        return _coconut_tail_call_of(cons)(lambda x, xs: NonEmptyList([x, *xs]), inner, T.List[inner])  #712 (line in Coconut source)


    @staticmethod  #714 (line in Coconut source)
    @_coconut_tco  #715 (line in Coconut source)
    def __coseries__(rs: Series, inner: T.Any=int) -> Series:  #715 (line in Coconut source)
        return _coconut_tail_call_of(_via)(  #715 (line in Coconut source)
            rs, T.List[inner], ((lambda _coconut_obj: _coconut_obj.getNonEmpty) if TYPE_CHECKING else _coconut.operator.attrgetter("getNonEmpty")))  #716 (line in Coconut source)


    #: newtype NonEmpty a = NonEmpty { getNonEmpty :: [a] }

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #715 (line in Coconut source)

NonEmpty = NonEmptyList  #721 (line in Coconut source)


@instance(Natural)  #724 (line in Coconut source)
class _NaturalSerial(Natural):  #725 (line in Coconut source)
    @staticmethod  #726 (line in Coconut source)
    @_coconut_tco  #727 (line in Coconut source)
    def __series__() -> Series:  #727 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Natural, generate(lambda d: range(d + 1)))  #727 (line in Coconut source)


    @staticmethod  #729 (line in Coconut source)
    @_coconut_tco  #730 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #730 (line in Coconut source)
        return _coconut_tail_call_of(_by_case)(rs, _Case((_coconut_complex_partial(_coconut.operator.le, {1: 0}, 2, ())), lambda _: (), ()), _Case((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), lambda n: (n - 1,), (Natural,)))  #731 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #731 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #731 (line in Coconut source)

@instance(FixedInt)  #734 (line in Coconut source)
class _FixedIntSerial(FixedInt):  #735 (line in Coconut source)
    @classmethod  #736 (line in Coconut source)
    @_coconut_tco  #737 (line in Coconut source)
    def __series__(cls) -> Series:  #737 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(cls, suchThat(  #738 (line in Coconut source)
            series(int if cls._signed else Natural),  #739 (line in Coconut source)
            lambda n: int(cls.__minBound__()) <= n <= int(cls.__maxBound__())))  #740 (line in Coconut source)


    @classmethod  #743 (line in Coconut source)
    @_coconut_tco  #744 (line in Coconut source)
    def __coseries__(cls, rs: Series) -> Series:  #744 (line in Coconut source)
        return _coconut_tail_call_of(_via)(  #744 (line in Coconut source)
            rs, int if cls._signed else Natural, int)  #745 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #744 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #744 (line in Coconut source)

@instance(_Fraction)  #749 (line in Coconut source)
class _FractionSerial(_Fraction):  #750 (line in Coconut source)
    @staticmethod  #751 (line in Coconut source)
    @_coconut_tco  #752 (line in Coconut source)
    def __series__() -> Series:  #752 (line in Coconut source)
        if TYPE_CHECKING:  #752 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(_Fraction(n, d.getPositive)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #753 (line in Coconut source)
        else:  #752 (line in Coconut source)
            @_coconut_tco  #752 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #752 (line in Coconut source)
            def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #752 (line in Coconut source)
                if TYPE_CHECKING:  #752 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_sentinel  #752 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_sentinel  #752 (line in Coconut source)
                    n = _coconut_sentinel  #752 (line in Coconut source)
                    d = _coconut_sentinel  #752 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #752 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #752 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #752 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #752 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #752 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #752 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #752 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2)):  #752 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #752 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_34[0]  #752 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_34[1]  #752 (line in Coconut source)
                if _coconut_match_kwargs:  #752 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #752 (line in Coconut source)
                n = _coconut_match_set_name_n  #752 (line in Coconut source)
                d = _coconut_match_set_name_d  #752 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #752 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((n, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #752 (line in Coconut source)
                return _coconut_tail_call_of(_Fraction)(n, d.getPositive)  #753 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(  #752 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(_Fraction(n, d.getPositive)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4),  #753 (line in Coconut source)
            series(_Ratio))  #752 (line in Coconut source)


    @staticmethod  #756 (line in Coconut source)
    @_coconut_tco  #757 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #757 (line in Coconut source)
        return _coconut_tail_call_of(_via)(  #757 (line in Coconut source)
            rs, _Ratio, lambda q: (q.numerator, Positive(q.denominator)))  #758 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #757 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #757 (line in Coconut source)

@instance(complex)  #762 (line in Coconut source)
class _ComplexSerial(complex):  #763 (line in Coconut source)
    @staticmethod  #764 (line in Coconut source)
    @_coconut_tco  #765 (line in Coconut source)
    def __series__() -> Series:  #765 (line in Coconut source)
        if TYPE_CHECKING:  #765 (line in Coconut source)
            _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(complex(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #766 (line in Coconut source)
        else:  #765 (line in Coconut source)
            @_coconut_tco  #765 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #765 (line in Coconut source)
            def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #765 (line in Coconut source)
                if TYPE_CHECKING:  #765 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #765 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #765 (line in Coconut source)
                    x = _coconut_sentinel  #765 (line in Coconut source)
                    y = _coconut_sentinel  #765 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #765 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #765 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #765 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #765 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #765 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #765 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #765 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2)):  #765 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #765 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_35[0]  #765 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_35[1]  #765 (line in Coconut source)
                if _coconut_match_kwargs:  #765 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #765 (line in Coconut source)
                x = _coconut_match_set_name_x  #765 (line in Coconut source)
                y = _coconut_match_set_name_y  #765 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #765 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #765 (line in Coconut source)
                return _coconut_tail_call_of(complex)(x, y)  #766 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(  #765 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(complex(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5),  #766 (line in Coconut source)
            series(_ComplexParts))  #765 (line in Coconut source)


    @staticmethod  #769 (line in Coconut source)
    @_coconut_tco  #770 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #770 (line in Coconut source)
        return _coconut_tail_call_of(_via)(  #770 (line in Coconut source)
            rs, _ComplexParts, lambda z: (z.real, z.imag))  #771 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #770 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #770 (line in Coconut source)

__all__ = [  #775 (line in Coconut source)
    "Series",  #776 (line in Coconut source)
    "asSeries",  #777 (line in Coconut source)
    "runSeries",  #778 (line in Coconut source)
    "list",  #779 (line in Coconut source)
    "listM",  #780 (line in Coconut source)
    "listSeries",  #781 (line in Coconut source)
    "generate",  #782 (line in Coconut source)
    "getDepth",  #783 (line in Coconut source)
    "localDepth",  #784 (line in Coconut source)
    "decDepth",  #785 (line in Coconut source)
    "decDepthChecked",  #786 (line in Coconut source)
    "fixDepth",  #787 (line in Coconut source)
    "limit",  #788 (line in Coconut source)
    "suchThat",  #789 (line in Coconut source)
    "constM",  #790 (line in Coconut source)
    "newtypeCons",  #791 (line in Coconut source)
    "cons",  #792 (line in Coconut source)
    "cons0",  #793 (line in Coconut source)
    "cons1",  #794 (line in Coconut source)
    "cons2",  #795 (line in Coconut source)
    "cons3",  #796 (line in Coconut source)
    "cons4",  #797 (line in Coconut source)
    "cons5",  #798 (line in Coconut source)
    "cons6",  #799 (line in Coconut source)
    "newtypeAlts",  #800 (line in Coconut source)
    "alts",  #801 (line in Coconut source)
    "alts0",  #802 (line in Coconut source)
    "alts1",  #803 (line in Coconut source)
    "alts2",  #804 (line in Coconut source)
    "alts3",  #805 (line in Coconut source)
    "alts4",  #806 (line in Coconut source)
    "alts5",  #807 (line in Coconut source)
    "alts6",  #808 (line in Coconut source)
    "Char",  #809 (line in Coconut source)
    "series",  #810 (line in Coconut source)
    "genericSeries",  #811 (line in Coconut source)
    "Fn",  #812 (line in Coconut source)
    "coseries",  #813 (line in Coconut source)
    "genericCoseries",  #814 (line in Coconut source)
    "Positive",  #815 (line in Coconut source)
    "NonNegative",  #816 (line in Coconut source)
    "NonZero",  #817 (line in Coconut source)
    "NonEmpty", "_coconut_op_U3e_U3e_U2d", "_coconut_op_U3c_U7e_U3e", "_coconut_op_U3e_U3c",  #818 (line in Coconut source)
    "Depth"]  #822 (line in Coconut source)
