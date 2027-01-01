#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xce32cff3

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSeries,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #64 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #64 (line in Coconut source)
        __iter_getitem__ = None  #64 (line in Coconut source)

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


    def __alt__(self, other: Series[_coconut_typevar_B_2]) -> Series[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_2]]:  #98 (line in Coconut source)
        return Series(lambda d: self.unSeries(d).__alt__(runSeries(d, other)))  #99 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __mappend__(self, other: Series[_coconut_typevar_B_3]) -> Series[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_3]]:  #101 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #101 (line in Coconut source)


    def __interleave__(self, other: Series[_coconut_typevar_B_4]) -> Series[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_4]]:  #103 (line in Coconut source)
        return Series(lambda d: interleave(self.unSeries(d), runSeries(d, other)))  #104 (line in Coconut source)


    @_coconut_tco  #106 (line in Coconut source)
    def __or__(self, other: Series[_coconut_typevar_B_5]) -> Series[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_5]]:  #106 (line in Coconut source)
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
                        _coconut_match_set_name_x = _coconut.unmatched  #111 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut.unmatched  #111 (line in Coconut source)
                        x = _coconut.unmatched  #114 (line in Coconut source)
                        rest = _coconut.unmatched  #114 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #111 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #111 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #111 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #111 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #111 (line in Coconut source)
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

def decDepthChecked(base: Series[_coconut_typevar_A_7], s: Series[_coconut_typevar_B_7]) -> Series[_coconut.Union[_coconut_typevar_A_7, _coconut_typevar_B_7]]:  #191 (line in Coconut source)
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
        lambda found, tp: (_coconut_op_U3e_U3e_U2d)(found,  #270 (line in Coconut source)
            (lambda xs: (fmap)(lambda x: (*xs, x), series(tp)))),  #271 (line in Coconut source)
        types,  #273 (line in Coconut source)
        pure_(()))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #267 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def newtypeCons(func: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any) -> Series:  #278 (line in Coconut source)
    """
    newtypeCons :: Serial m a => (a->b) -> Series m b
    -- a constructor that doesn't count towards the depth
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(func, series(tp))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newtypeCons)  #278 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def cons(func: _coconut.typing.Callable[..., T.Any], *types: T.Any) -> Series:  #286 (line in Coconut source)
    """
    cons(func, *types) is what func makes from values of the types, whose
    depth is one more than theirs: Haskell's cons1, cons2, …, which are the
    same function here, and need to be told the types.
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(decDepth)((fmap)(lambda xs: func(*xs), _values(types)))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #286 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #295 (line in Coconut source)

@_coconut_tco  #299 (line in Coconut source)
def cons0(x: _coconut_typevar_A_12) -> Series[_coconut_typevar_A_12]:  #295 (line in Coconut source)
    """
    cons0 :: a -> Series m a
    -- one value, at depth 1
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(decDepth)(pure_(x))  #300 (line in Coconut source)


#: cons1 :: Serial m a => (a->b) -> Series m b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons0)  #295 (line in Coconut source)


cons1 = cons  #304 (line in Coconut source)
#: cons2 :: (Serial m a, Serial m b) => (a->b->c) -> Series m c
cons2 = cons  #306 (line in Coconut source)
#: cons3 :: (Serial m a, Serial m b, Serial m c) => (a->b->c->d) -> Series m d
cons3 = cons  #308 (line in Coconut source)
#: cons4 :: (Serial m a, …) => (a->b->c->d->e) -> Series m e
cons4 = cons  #310 (line in Coconut source)
#: cons5 :: (Serial m a, …) => (a->b->c->d->e->f) -> Series m f
cons5 = cons  #312 (line in Coconut source)
#: cons6 :: (Serial m a, …) => (a->b->c->d->e->f->g) -> Series m g
cons6 = cons  #314 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def newtypeAlts(rs: Series, tp: T.Any) -> Series:  #317 (line in Coconut source)
    """
    newtypeAlts :: CoSerial m a => Series m b -> Series m (a->b)
    -- alts for a constructor that doesn't count towards the depth
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(coseries)(tp, rs)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newtypeAlts)  #317 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def alts(rs: Series, *types: T.Any) -> Series:  #325 (line in Coconut source)
    """
    alts(rs, *types) is the functions of a constructor's fields, which have
    the given types, whose results are from rs. They take one argument at a
    time, and at depth 0 they're constants. It's Haskell's alts1, alts2, …
    """  #330 (line in Coconut source)
    if not types:  #331 (line in Coconut source)
        return _coconut_tail_call_of(asSeries)(rs)  #331 (line in Coconut source)
    return _coconut_tail_call_of((bind))(fixDepth(rs), (lambda fixed: decDepthChecked(  #331 (line in Coconut source)
        (fmap)(lambda x: reduce(lambda y, _: const(y), types, x), fixed),  #332 (line in Coconut source)
        _functions(types, fixed))))  #333 (line in Coconut source)


#: alts0 :: Series m a -> Series m a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(alts)  #325 (line in Coconut source)


alts0 = alts  #338 (line in Coconut source)
#: alts1 :: CoSerial m a => Series m b -> Series m (a->b)
alts1 = alts  #340 (line in Coconut source)
#: alts2 :: (CoSerial m a, CoSerial m b) => Series m c -> Series m (a->b->c)
alts2 = alts  #342 (line in Coconut source)
#: alts3 :: (CoSerial m a, …) => Series m d -> Series m (a->b->c->d)
alts3 = alts  #344 (line in Coconut source)
#: alts4 :: (CoSerial m a, …) => Series m e -> Series m (a->b->c->d->e)
alts4 = alts  #346 (line in Coconut source)
#: alts5 :: (CoSerial m a, …) => Series m f -> Series m (a->b->c->d->e->f)
alts5 = alts  #348 (line in Coconut source)
#: alts6 :: (CoSerial m a, …) => Series m g -> Series m (a->b->c->d->e->f->g)
alts6 = alts  #350 (line in Coconut source)


# Types:


class Char(str):  #356 (line in Coconut source)
    """
    type Char
    -- a str of one letter: series(Char) is "a", "b", …, while series(str)
    --  is strs of any length (the values are ordinary strs)
    """  #361 (line in Coconut source)

    @staticmethod  #363 (line in Coconut source)
    @_coconut_tco  #364 (line in Coconut source)
    def __series__() -> Series[str]:  #364 (line in Coconut source)
        return _coconut_tail_call_of(generate)(  #364 (line in Coconut source)
            lambda d: (chr(97 + i) for i in range(min(d + 1, 26))))  #365 (line in Coconut source)


    @staticmethod  #368 (line in Coconut source)
    @_coconut_tco  #369 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #369 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #369 (line in Coconut source)
            lambda func: lambda c: func(ord(c) - 97),  #370 (line in Coconut source)
            coseries(Natural, rs))  #369 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #369 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #369 (line in Coconut source)

if TYPE_CHECKING:  #374 (line in Coconut source)
    _Ratio = _coconut.TypeAliasType("_Ratio", '(_coconut.typing.Tuple[int, Positive[int]])')  # type: _coconut.typing.TypeAlias  #374 (line in Coconut source)
else:  #374 (line in Coconut source)
    _Ratio = _coconut_type_alias('_Ratio', '(_coconut.typing.Tuple[int, Positive[int]])', _coconut.globals())  #374 (line in Coconut source)

if TYPE_CHECKING:  #375 (line in Coconut source)
    _FloatParts = _coconut.TypeAliasType("_FloatParts", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #375 (line in Coconut source)
else:  #375 (line in Coconut source)
    _FloatParts = _coconut_type_alias('_FloatParts', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #375 (line in Coconut source)

if TYPE_CHECKING:  #376 (line in Coconut source)
    _ComplexParts = _coconut.TypeAliasType("_ComplexParts", '(_coconut.typing.Tuple[float, float])')  # type: _coconut.typing.TypeAlias  #376 (line in Coconut source)
else:  #376 (line in Coconut source)
    _ComplexParts = _coconut_type_alias('_ComplexParts', '(_coconut.typing.Tuple[float, float])', _coconut.globals())  #376 (line in Coconut source)



def _float_parts(x: float) -> (_coconut.typing.Tuple[int, int]):  #379 (line in Coconut source)
    """x as an odd number times a power of 2."""  #380 (line in Coconut source)
    _coconut_where_mantissa_0, _coconut_where_exp_0 = _math.frexp(x)  #386 (line in Coconut source)
    _coconut_where_n_0 = int(_coconut_where_mantissa_0 * 2**53)  #387 (line in Coconut source)
    _coconut_where_two_0 = ((_coconut_where_n_0 & -_coconut_where_n_0).bit_length() - 1)  #388 (line in Coconut source)


    return (  #381 (line in Coconut source)
        (0, 0)  #382 (line in Coconut source)
        if x == 0 or not _math.isfinite(x)  #383 (line in Coconut source)
        else (_coconut_where_n_0 if _coconut_where_two_0 == 0 else _coconut_where_n_0 >> _coconut_where_two_0, _coconut_where_exp_0 - 53 + _coconut_where_two_0))  #384 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_parts)  #379 (line in Coconut source)


def _shown_ascending(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #391 (line in Coconut source)
    """Whether each of xs comes after the ones before it, so that each set is found in only one order."""  #392 (line in Coconut source)
    _coconut_where_shown_0 = _builtins.list(_builtins.map(show, xs))  #399 (line in Coconut source)


    if TYPE_CHECKING:  #393 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(a < b) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #396 (line in Coconut source)
    else:  #393 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #393 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #393 (line in Coconut source)
            if TYPE_CHECKING:  #393 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #393 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #393 (line in Coconut source)
                a = _coconut.unmatched  #396 (line in Coconut source)
                b = _coconut.unmatched  #396 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #396 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #393 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #393 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #393 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #393 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #393 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #393 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_3[0]  #393 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_3[1]  #393 (line in Coconut source)
            if _coconut_match_kwargs:  #393 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #393 (line in Coconut source)
            a = _coconut_match_set_name_a  #393 (line in Coconut source)
            b = _coconut_match_set_name_b  #393 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #393 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #393 (line in Coconut source)
            return a < b  #396 (line in Coconut source)

    return ((all)(  #397 (line in Coconut source)
        (_builtins.map)(((lambda _coconut_lambda_arg_0: ([(a < b) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1),  #396 (line in Coconut source)
        (windowsof)(2, _coconut_where_shown_0))))  #395 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_ascending)  #391 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #402 (line in Coconut source)

def series(tp: TypeForm[_coconut_typevar_A_13]=int) -> Series[_coconut_typevar_A_13]:  #402 (line in Coconut source)
    """
    series :: Serial m a => Series m a
    -- the values of a type: int, float, bool, str, Char, None, list[a],
    --  tuple[a, b], tuple[a, ...], dict[k, v], frozenset[a], A -> B,
    --  Optional and union types, any class with __series__, or a data type
    --  or union with annotated fields (T.Any gives ints)
    """  #409 (line in Coconut source)
    # (a delay keeps a recursive type from unfolding before it has to)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #412 (line in Coconut source)


    #: genericSeries :: (Monad m, Generic a, GSerial m (Rep a)) => Series m a
    return Series(lambda d: delay(lambda: runSeries(d, _series_as(_coconut_where_origin_0, _coconut_where_args_0, tp))))  #411 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(series)  #402 (line in Coconut source)


genericSeries = series  #416 (line in Coconut source)


def _either_of(all_series: _coconut.typing.Iterable[Series]) -> Series:  #419 (line in Coconut source)
    """Taking turns, as xs | (ys | (zs | …))."""  #420 (line in Coconut source)
    return (  #421 (line in Coconut source)
        (reduce)(lambda found, s: s | found,  #425 (line in Coconut source)
        (reversed)(  #424 (line in Coconut source)
        (tuple)(all_series))))  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either_of)  #419 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def _constructor(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> Series:  #429 (line in Coconut source)
    return _coconut_tail_call_of(cons)(cls, *field_types(cls, args, owner).values())  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor)  #429 (line in Coconut source)


if TYPE_CHECKING:  #433 (line in Coconut source)
    @_coconut_tco  #433 (line in Coconut source)
    def _series_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Series:  #433 (line in Coconut source)
        """series, given tp's origin and args."""  #433 (line in Coconut source)

        _coconut_case_origin_0 = origin  #436 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__series__"):  #440 (line in Coconut source)
            return method(_coconut_case_origin_0, "__series__")(*args)  #441 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #442 (line in Coconut source)
        if _coconut_case_origin_1 is T.Any or _coconut_case_origin_1 is int:  #442 (line in Coconut source)
            return generate(lambda d: range(0, -d - 1, -1)) | generate(lambda d: range(1, d + 1))  #443 (line in Coconut source)
        _coconut_case_item_0 = origin  #444 (line in Coconut source)
        if _coconut.bool():  #444 (line in Coconut source)
            return cons0(True) | cons0(False)  #444 (line in Coconut source)
        _coconut_case_item_1 = origin  #445 (line in Coconut source)
        if _coconut.bool():  #445 (line in Coconut source)
            if TYPE_CHECKING:  #445 (line in Coconut source)
                _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #447 (line in Coconut source)
            else:  #445 (line in Coconut source)
                @_coconut_tco  #445 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #445 (line in Coconut source)
                def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #445 (line in Coconut source)
                    if TYPE_CHECKING:  #445 (line in Coconut source)
                        _coconut_match_set_name_sig = _coconut.unmatched  #445 (line in Coconut source)
                        _coconut_match_set_name_exp = _coconut.unmatched  #445 (line in Coconut source)
                        sig = _coconut.unmatched  #445 (line in Coconut source)
                        exp = _coconut.unmatched  #445 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #447 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #445 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #445 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #445 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #445 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
                    _coconut_match_set_name_sig = _coconut_match_temp_4[0]  #445 (line in Coconut source)
                    _coconut_match_set_name_exp = _coconut_match_temp_4[1]  #445 (line in Coconut source)
                    if _coconut_match_kwargs:  #445 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
                    sig = _coconut_match_set_name_sig  #445 (line in Coconut source)
                    exp = _coconut_match_set_name_exp  #445 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #445 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((sig, exp))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #445 (line in Coconut source)
                    return _coconut_tail_call_of(_math.ldexp)(sig, exp)  #447 (line in Coconut source)

            if TYPE_CHECKING:  #445 (line in Coconut source)
                _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for  #446 (line in Coconut source)
                    [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #447 (line in Coconut source)
            else:  #445 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #445 (line in Coconut source)
                def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #445 (line in Coconut source)
                    if TYPE_CHECKING:  #445 (line in Coconut source)
                        _coconut_match_set_name_sig = _coconut.unmatched  #445 (line in Coconut source)
                        _coconut_match_set_name_exp = _coconut.unmatched  #445 (line in Coconut source)
                        sig = _coconut.unmatched  #445 (line in Coconut source)
                        exp = _coconut.unmatched  #445 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #446 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #445 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #445 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #445 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #445 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
                    _coconut_match_set_name_sig = _coconut_match_temp_5[0]  #445 (line in Coconut source)
                    _coconut_match_set_name_exp = _coconut_match_temp_5[1]  #445 (line in Coconut source)
                    if _coconut_match_kwargs:  #445 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
                    sig = _coconut_match_set_name_sig  #445 (line in Coconut source)
                    exp = _coconut_match_set_name_exp  #445 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #445 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((sig, exp))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #445 (line in Coconut source)
                    return sig % 2 == 1 or sig == exp == 0  #446 (line in Coconut source)

            return (fmap)(((lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2),  #447 (line in Coconut source)
                suchThat(  #445 (line in Coconut source)
                series(_FloatParts), (((lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))))  #446 (line in Coconut source)
        _coconut_case_item_2 = origin  #448 (line in Coconut source)
        if _coconut.bool():  #448 (line in Coconut source)
            return (fmap)("".join, series(T.List[Char]))  #448 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #449 (line in Coconut source)
        _coconut_case_tp_0 = tp  #449 (line in Coconut source)
        if _coconut_case_origin_2 is type(None) or _coconut_case_tp_0 is None:  #449 (line in Coconut source)
            return pure_(None)  #449 (line in Coconut source)
        _coconut_case_item_3 = origin  #450 (line in Coconut source)
        if _coconut.bool():  #450 (line in Coconut source)
            return _none  #450 (line in Coconut source)
        if _coconut.bool():  #451 (line in Coconut source)
            return _either_of((series(arg) for arg in args))  #451 (line in Coconut source)
        _coconut_case_item_4 = origin  # type: ignore  #452 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  # type: ignore  #452 (line in Coconut source)
        _coconut_case_item_5 = args  # type: ignore  #452 (line in Coconut source)
        if _coconut.bool():  # type: ignore  #452 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  # type: ignore  #452 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  # type: ignore  #452 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_5[1]  # type: ignore  # pyright: ignore[reportGeneralTypeIssues]  #452 (line in Coconut source)
            elem_tp = _coconut_case_item_5[0]  # type: ignore  # pyright: ignore[reportGeneralTypeIssues]  #452 (line in Coconut source)
            return (fmap)(tuple, series(T.List[elem_tp]))  # type: ignore  #452 (line in Coconut source)
        _coconut_case_item_7 = origin  #453 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #453 (line in Coconut source)
        _coconut_case_item_8 = args  #453 (line in Coconut source)
        if _coconut.bool():  #453 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence)  #453 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 0  #453 (line in Coconut source)
            return pure_(())  #453 (line in Coconut source)
        _coconut_case_item_9 = origin  #454 (line in Coconut source)
        if _coconut.bool():  #454 (line in Coconut source)
            _coconut_case_args_0 = _coconut_sentinel  #454 (line in Coconut source)
            return cons(lambda *xs: xs, *_coconut_case_args_0)  #454 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_case_args_1 = _coconut_sentinel  #455 (line in Coconut source)
        if _coconut_case_origin_3 in (_builtins.list, _abc.Sequence, _abc.Iterable):  #455 (line in Coconut source)
            _coconut_where_elem_tp_0 = _coconut_case_args_1[0] if _coconut_case_args_1 else int  #457 (line in Coconut source)
            return cons0([]) | cons(lambda x, xs: [x, *xs], _coconut_where_elem_tp_0, T.List[_coconut_where_elem_tp_0])  #456 (line in Coconut source)

        _coconut_case_origin_4 = _coconut_case_args_2 = _coconut_sentinel  #458 (line in Coconut source)
        if _coconut_case_origin_4 in (frozenset, set, _abc.Set):  #458 (line in Coconut source)
            return (fmap)(_coconut_case_origin_4 if _coconut_case_origin_4 in (frozenset, set) else frozenset, suchThat(series(T.List[_coconut_case_args_2[0] if _coconut_case_args_2 else int]), _shown_ascending))  # type: ignore  #459 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_args_3 = _coconut_sentinel  #462 (line in Coconut source)
        if _coconut_case_origin_5 in (dict, _abc.Mapping):  #462 (line in Coconut source)
            _coconut_where_pair_0 = T.Tuple[_coconut_case_args_3 if _coconut_case_args_3 else (int, int)]  #464 (line in Coconut source)
            return (fmap)(dict, suchThat(series(T.List[_coconut_where_pair_0]), lambda pairs: _shown_ascending((k for k, _ in pairs))))  # type: ignore  #463 (line in Coconut source)

        if _coconut.bool():  #465 (line in Coconut source)
            _coconut_case_args_4 = _coconut_sentinel  #465 (line in Coconut source)
            _coconut_where_params_0, _coconut_where_result_0 = _signature(_coconut_case_args_4)  #467 (line in Coconut source)
            return (fmap)(lambda func: Fn(func, _coconut_where_params_0), _functions(_coconut_where_params_0, series(_coconut_where_result_0)))  #466 (line in Coconut source)

        _coconut_case_origin_6 = _coconut_case_args_5 = _coconut_sentinel  #468 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_6, "_fields") and issubclass(_coconut_case_origin_6, Newtype):  #468 (line in Coconut source)
            return newtypeCons(  #469 (line in Coconut source)
                _coconut_case_origin_6, ((_builtins.list)(field_types(_coconut_case_origin_6, _coconut_case_args_5, _coconut_case_origin_6).values()))[0])  #470 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_case_args_6 = _coconut_sentinel  #472 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_origin_7, type) and _union_variants(_coconut_case_origin_7):  #472 (line in Coconut source)
            return _either_of((_constructor(cls, _coconut_case_args_6, _coconut_case_origin_7) for cls in _union_variants(_coconut_case_origin_7)))  #473 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_case_args_7 = _coconut_sentinel  #474 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_8, "_fields"):  #478 (line in Coconut source)
            return _constructor(_coconut_case_origin_8, _coconut_case_args_7, _coconut_case_origin_8)  #479 (line in Coconut source)
        raise TypeError("no Serial instance for " + repr(tp))  #481 (line in Coconut source)


# Functions:


else:  #433 (line in Coconut source)
    @_coconut_tco  #433 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Series'})  #433 (line in Coconut source)
    def _series_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #433 (line in Coconut source)
        """series, given tp's origin and args."""  #433 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #433 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #433 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #433 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #433 (line in Coconut source)
        if not _coconut_match_check_1:  #436 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #436 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #436 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #436 (line in Coconut source)
                if not _coconut_match_kwargs:  #436 (line in Coconut source)
                    _coconut_match_check_1 = True  #436 (line in Coconut source)
            if _coconut_match_check_1:  #436 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #436 (line in Coconut source)
                args = _coconut_match_set_name_args  #436 (line in Coconut source)
                if (defines)(origin, "__series__"):  #440 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__series__"))(*args)  #441 (line in Coconut source)
                else:  #440 (line in Coconut source)
                    _coconut_match_check_1 = False  #436 (line in Coconut source)

        if not _coconut_match_check_1:  #442 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #442 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #442 (line in Coconut source)
                if not _coconut_match_kwargs:  #442 (line in Coconut source)
                    _coconut_match_check_1 = True  #442 (line in Coconut source)
            if _coconut_match_check_1:  #442 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #442 (line in Coconut source)
                if origin is T.Any or origin is int:  #442 (line in Coconut source)

                    return generate(lambda d: range(0, -d - 1, -1)) | generate(lambda d: range(1, d + 1))  #443 (line in Coconut source)
                else:  #442 (line in Coconut source)
                    _coconut_match_check_1 = False  #442 (line in Coconut source)

        if not _coconut_match_check_1:  #444 (line in Coconut source)
            if _coconut_match_args_len == 3:  #444 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #444 (line in Coconut source)
                    if not _coconut_match_kwargs:  #444 (line in Coconut source)
                        _coconut_match_check_1 = True  #444 (line in Coconut source)
            if _coconut_match_check_1:  #444 (line in Coconut source)

                return cons0(True) | cons0(False)  #444 (line in Coconut source)

        if not _coconut_match_check_1:  #445 (line in Coconut source)
            if _coconut_match_args_len == 3:  #445 (line in Coconut source)
                if _coconut_match_args[0] == float:  #445 (line in Coconut source)
                    if not _coconut_match_kwargs:  #445 (line in Coconut source)
                        _coconut_match_check_1 = True  #445 (line in Coconut source)
            if _coconut_match_check_1:  #445 (line in Coconut source)

                if TYPE_CHECKING:  #445 (line in Coconut source)
                    _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #447 (line in Coconut source)
                else:  #445 (line in Coconut source)
                    @_coconut_tco  #445 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #445 (line in Coconut source)
                    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #445 (line in Coconut source)
                        if TYPE_CHECKING:  #445 (line in Coconut source)
                            _coconut_match_set_name_sig = _coconut.unmatched  #445 (line in Coconut source)
                            _coconut_match_set_name_exp = _coconut.unmatched  #445 (line in Coconut source)
                            sig = _coconut.unmatched  #445 (line in Coconut source)
                            exp = _coconut.unmatched  #445 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #447 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #445 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #445 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[0]  #445 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #445 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
                        _coconut_match_set_name_sig = _coconut_match_temp_4[0]  #445 (line in Coconut source)
                        _coconut_match_set_name_exp = _coconut_match_temp_4[1]  #445 (line in Coconut source)
                        if _coconut_match_kwargs:  #445 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
                        sig = _coconut_match_set_name_sig  #445 (line in Coconut source)
                        exp = _coconut_match_set_name_exp  #445 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #445 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((sig, exp))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #445 (line in Coconut source)
                        return _coconut_tail_call_of(_math.ldexp)(sig, exp)  #447 (line in Coconut source)

                if TYPE_CHECKING:  #445 (line in Coconut source)
                    _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for  #446 (line in Coconut source)
                        [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #447 (line in Coconut source)
                else:  #445 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #445 (line in Coconut source)
                    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #445 (line in Coconut source)
                        if TYPE_CHECKING:  #445 (line in Coconut source)
                            _coconut_match_set_name_sig = _coconut.unmatched  #445 (line in Coconut source)
                            _coconut_match_set_name_exp = _coconut.unmatched  #445 (line in Coconut source)
                            sig = _coconut.unmatched  #445 (line in Coconut source)
                            exp = _coconut.unmatched  #445 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #446 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #445 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #445 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #445 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #445 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
                        _coconut_match_set_name_sig = _coconut_match_temp_5[0]  #445 (line in Coconut source)
                        _coconut_match_set_name_exp = _coconut_match_temp_5[1]  #445 (line in Coconut source)
                        if _coconut_match_kwargs:  #445 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((sig, exp))', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
                        sig = _coconut_match_set_name_sig  #445 (line in Coconut source)
                        exp = _coconut_match_set_name_exp  #445 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #445 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((sig, exp))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #445 (line in Coconut source)
                        return sig % 2 == 1 or sig == exp == 0  #446 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(_math.ldexp(sig, exp)) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2),  #447 (line in Coconut source)
                    suchThat(  #445 (line in Coconut source)
                    series(_FloatParts), (((lambda _coconut_lambda_arg_0: ([(sig % 2 == 1 or sig == exp == 0) for [sig, exp] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))))  #446 (line in Coconut source)

        if not _coconut_match_check_1:  #448 (line in Coconut source)
            if _coconut_match_args_len == 3:  #448 (line in Coconut source)
                if _coconut_match_args[0] == str:  #448 (line in Coconut source)
                    if not _coconut_match_kwargs:  #448 (line in Coconut source)
                        _coconut_match_check_1 = True  #448 (line in Coconut source)
            if _coconut_match_check_1:  #448 (line in Coconut source)

                return _coconut_tail_call_of((fmap))("".join, series(T.List[Char]))  #448 (line in Coconut source)

        if not _coconut_match_check_1:  #449 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #449 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #449 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #449 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #449 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_6  #449 (line in Coconut source)
                if not _coconut_match_kwargs:  #449 (line in Coconut source)
                    _coconut_match_check_1 = True  #449 (line in Coconut source)
            if _coconut_match_check_1:  #449 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #449 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #449 (line in Coconut source)
                if origin is type(None) or tp is None:  #449 (line in Coconut source)

                    return _coconut_tail_call_of(pure_)(None)  #449 (line in Coconut source)
                else:  #449 (line in Coconut source)
                    _coconut_match_check_1 = False  #449 (line in Coconut source)

        if not _coconut_match_check_1:  #450 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #450 (line in Coconut source)
            if _coconut_match_args_len == 3:  #450 (line in Coconut source)
                if _coconut_match_args[0] == Void:  #450 (line in Coconut source)
                    if not _coconut_match_kwargs:  #450 (line in Coconut source)
                        _coconut_match_check_1 = True  #450 (line in Coconut source)
            if _coconut_match_check_1:  #450 (line in Coconut source)

                return _none  #450 (line in Coconut source)

        if not _coconut_match_check_1:  #451 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #451 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #451 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #451 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #451 (line in Coconut source)
                    if not _coconut_match_kwargs:  #451 (line in Coconut source)
                        _coconut_match_check_1 = True  #451 (line in Coconut source)
            if _coconut_match_check_1:  #451 (line in Coconut source)
                args = _coconut_match_set_name_args  #451 (line in Coconut source)

                return _coconut_tail_call_of(_either_of)((series(arg) for arg in args))  #451 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #452 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #452 (line in Coconut source)
            if _coconut_match_args_len == 3:  # type: ignore  #452 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  # type: ignore  #452 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  # type: ignore  #452 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2) and (_coconut_match_temp_7[1] == Ellipsis):  # type: ignore  #452 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_7[0]  # type: ignore  #452 (line in Coconut source)
                        if not _coconut_match_kwargs:  # type: ignore  #452 (line in Coconut source)
                            _coconut_match_check_1 = True  # type: ignore  #452 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #452 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  # type: ignore  #452 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  # type: ignore  #452 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (elem_tp, ==Ellipsis), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #452 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, series(T.List[elem_tp]))  # type: ignore  #452 (line in Coconut source)

        if not _coconut_match_check_1:  #453 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #453 (line in Coconut source)
            if _coconut_match_args_len == 3:  #453 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #453 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #453 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 0):  #453 (line in Coconut source)
                        if not _coconut_match_kwargs:  #453 (line in Coconut source)
                            _coconut_match_check_1 = True  #453 (line in Coconut source)
            if _coconut_match_check_1:  #453 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #453 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #453 (line in Coconut source)

                return _coconut_tail_call_of(pure_)(())  #453 (line in Coconut source)

        if not _coconut_match_check_1:  #454 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #454 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #454 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #454 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #454 (line in Coconut source)
                    if not _coconut_match_kwargs:  #454 (line in Coconut source)
                        _coconut_match_check_1 = True  #454 (line in Coconut source)
            if _coconut_match_check_1:  #454 (line in Coconut source)
                args = _coconut_match_set_name_args  #454 (line in Coconut source)

                return _coconut_tail_call_of(cons)(lambda *xs: xs, *args)  #454 (line in Coconut source)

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
                if origin in (_builtins.list, _abc.Sequence, _abc.Iterable):  #455 (line in Coconut source)

                    _coconut_where_elem_tp_0 = args[0] if args else int  #457 (line in Coconut source)
                    return cons0([]) | cons(lambda x, xs: [x, *xs], _coconut_where_elem_tp_0, T.List[_coconut_where_elem_tp_0])  #456 (line in Coconut source)

                else:  #455 (line in Coconut source)
                    _coconut_match_check_1 = False  #455 (line in Coconut source)

        if not _coconut_match_check_1:  #458 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #458 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #458 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #458 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #458 (line in Coconut source)
                if not _coconut_match_kwargs:  #458 (line in Coconut source)
                    _coconut_match_check_1 = True  #458 (line in Coconut source)
            if _coconut_match_check_1:  #458 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #458 (line in Coconut source)
                args = _coconut_match_set_name_args  #458 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #458 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(origin if origin in (frozenset, set) else frozenset, suchThat(series(T.List[args[0] if args else int]), _shown_ascending))  # type: ignore  #459 (line in Coconut source)
                else:  #458 (line in Coconut source)
                    _coconut_match_check_1 = False  #458 (line in Coconut source)

        if not _coconut_match_check_1:  #462 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #462 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #462 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #462 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #462 (line in Coconut source)
                if not _coconut_match_kwargs:  #462 (line in Coconut source)
                    _coconut_match_check_1 = True  #462 (line in Coconut source)
            if _coconut_match_check_1:  #462 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #462 (line in Coconut source)
                args = _coconut_match_set_name_args  #462 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #462 (line in Coconut source)

                    _coconut_where_pair_0 = T.Tuple[args if args else (int, int)]  #464 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(dict, suchThat(series(T.List[_coconut_where_pair_0]), lambda pairs: _shown_ascending((k for k, _ in pairs))))  # type: ignore  #463 (line in Coconut source)

                else:  #462 (line in Coconut source)
                    _coconut_match_check_1 = False  #462 (line in Coconut source)

        if not _coconut_match_check_1:  #465 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #465 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #465 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #465 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #465 (line in Coconut source)
                    if not _coconut_match_kwargs:  #465 (line in Coconut source)
                        _coconut_match_check_1 = True  #465 (line in Coconut source)
            if _coconut_match_check_1:  #465 (line in Coconut source)
                args = _coconut_match_set_name_args  #465 (line in Coconut source)

                _coconut_where_params_0, _coconut_where_result_0 = _signature(args)  #467 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda func: Fn(func, _coconut_where_params_0), _functions(_coconut_where_params_0, series(_coconut_where_result_0)))  #466 (line in Coconut source)


        if not _coconut_match_check_1:  #468 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #468 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #468 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #468 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #468 (line in Coconut source)
                if not _coconut_match_kwargs:  #468 (line in Coconut source)
                    _coconut_match_check_1 = True  #468 (line in Coconut source)
            if _coconut_match_check_1:  #468 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #468 (line in Coconut source)
                args = _coconut_match_set_name_args  #468 (line in Coconut source)
                if (hasattr)(origin, "_fields") and issubclass(origin, Newtype):  #468 (line in Coconut source)

                    return _coconut_tail_call_of(newtypeCons)(  #469 (line in Coconut source)
                        origin, ((_builtins.list)(field_types(origin, args, origin).values()))[0])  #470 (line in Coconut source)
                else:  #468 (line in Coconut source)
                    _coconut_match_check_1 = False  #468 (line in Coconut source)

        if not _coconut_match_check_1:  #472 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #472 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #472 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #472 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #472 (line in Coconut source)
                if not _coconut_match_kwargs:  #472 (line in Coconut source)
                    _coconut_match_check_1 = True  #472 (line in Coconut source)
            if _coconut_match_check_1:  #472 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #472 (line in Coconut source)
                args = _coconut_match_set_name_args  #472 (line in Coconut source)
                if (_coconut.isinstance)(origin, type) and _union_variants(origin):  #472 (line in Coconut source)

                    return _coconut_tail_call_of(_either_of)((_constructor(cls, args, origin) for cls in _union_variants(origin)))  #473 (line in Coconut source)
                else:  #472 (line in Coconut source)
                    _coconut_match_check_1 = False  #472 (line in Coconut source)

        if not _coconut_match_check_1:  #474 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #474 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #474 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #474 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #474 (line in Coconut source)
                if not _coconut_match_kwargs:  #474 (line in Coconut source)
                    _coconut_match_check_1 = True  #474 (line in Coconut source)
            if _coconut_match_check_1:  #474 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #474 (line in Coconut source)
                args = _coconut_match_set_name_args  #474 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #478 (line in Coconut source)

                    return _coconut_tail_call_of(_constructor)(origin, args, origin)  #479 (line in Coconut source)
                else:  #478 (line in Coconut source)
                    _coconut_match_check_1 = False  #474 (line in Coconut source)

        if not _coconut_match_check_1:  #480 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #480 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #480 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #480 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #480 (line in Coconut source)
                if not _coconut_match_kwargs:  #480 (line in Coconut source)
                    _coconut_match_check_1 = True  #480 (line in Coconut source)
            if _coconut_match_check_1:  #480 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #480 (line in Coconut source)

                raise TypeError("no Serial instance for " + repr(tp))  #481 (line in Coconut source)






        if _coconut_match_check_1 is False:  #433 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _series_as', _coconut_match_args, _coconut_match_kwargs)  #433 (line in Coconut source)




if TYPE_CHECKING:  #487 (line in Coconut source)
    def _signature(args: T.Tuple[T.Any, ...]) -> (_coconut.typing.Tuple[T.List[T.Any], T.Any]):  #487 (line in Coconut source)
        """The types of a function's parameters, and its result."""  #487 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #490 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_builtins.list, _coconut.typing.cast(_builtins.list, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #490 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and _coconut.len(args) == 2 and _coconut.bool():  #490 (line in Coconut source)
            _coconut_case_item_10 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #490 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_10, _coconut_case_instance_0)  #490 (line in Coconut source)
            params = _coconut_case_item_10  #490 (line in Coconut source)
            _coconut_case_result_0 = args[1]  # pyright: ignore[reportGeneralTypeIssues]  #490 (line in Coconut source)
            return (params, _coconut_case_result_0)  #490 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #491 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and _coconut.len(args) == 2:  #491 (line in Coconut source)
            _coconut_case_result_1 = args[1]  # pyright: ignore[reportGeneralTypeIssues]  #491 (line in Coconut source)
            return ([], _coconut_case_result_1)  #491 (line in Coconut source)
        return ([int,], int)  #492 (line in Coconut source)


else:  #487 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": 'T.Tuple[T.Any, ...]', "return": '(_coconut.typing.Tuple[T.List[T.Any], T.Any])'})  #487 (line in Coconut source)
    def _signature(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #487 (line in Coconut source)
        """The types of a function's parameters, and its result."""  #487 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #487 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #487 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #487 (line in Coconut source)
        if not _coconut_match_check_2:  #490 (line in Coconut source)
            if _coconut_match_args_len == 1:  #490 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #490 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2) and ((isinstance)(_coconut_match_temp_10[0], _builtins.list)):  #490 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_10[0]  #490 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_10[1]  #490 (line in Coconut source)
                    if not _coconut_match_kwargs:  #490 (line in Coconut source)
                        _coconut_match_check_2 = True  #490 (line in Coconut source)
            if _coconut_match_check_2:  #490 (line in Coconut source)
                params = _coconut_match_set_name_params  #490 (line in Coconut source)
                result = _coconut_match_set_name_result  #490 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #490 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((params `isinstance` _builtins.list, result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #490 (line in Coconut source)

                return (params, result)  #490 (line in Coconut source)

        if not _coconut_match_check_2:  #491 (line in Coconut source)
            if _coconut_match_args_len == 1:  #491 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #491 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2):  #491 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_11[1]  #491 (line in Coconut source)
                    if not _coconut_match_kwargs:  #491 (line in Coconut source)
                        _coconut_match_check_2 = True  #491 (line in Coconut source)
            if _coconut_match_check_2:  #491 (line in Coconut source)
                result = _coconut_match_set_name_result  #491 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #491 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #491 (line in Coconut source)

                return ([], result)  #491 (line in Coconut source)

        if not _coconut_match_check_2:  #492 (line in Coconut source)
            if _coconut_match_args_len == 1:  #492 (line in Coconut source)
                if not _coconut_match_kwargs:  #492 (line in Coconut source)
                    _coconut_match_check_2 = True  #492 (line in Coconut source)
            if _coconut_match_check_2:  #492 (line in Coconut source)

                return ([int,], int)  #492 (line in Coconut source)



        if _coconut_match_check_2 is False:  #487 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _signature', _coconut_match_args, _coconut_match_kwargs)  #487 (line in Coconut source)




def _functions(params: _coconut.typing.Iterable[T.Any], results: Series) -> Series:  #495 (line in Coconut source)
    """Functions that take the params one at a time."""  #496 (line in Coconut source)
    return reduce(lambda found, tp: coseries(tp, found), reversed(tuple(params)), results)  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_functions)  #495 (line in Coconut source)


def _call(func: T.Any, args: _coconut.typing.Iterable[T.Any]) -> T.Any:  #500 (line in Coconut source)
    """func's result, given its arguments one at a time."""  #501 (line in Coconut source)
    return reduce(lambda f, x: f(x), args, func)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #500 (line in Coconut source)


class Fn():  #505 (line in Coconut source)
    """
    A function from a series: what series((A, B) -> C) gives. It's called
    like any other, and shown by what it does to the first values of its
    parameters' types: {True->False;False->True}.
    """  #510 (line in Coconut source)

    def __init__(self, func: T.Any, params: T.List[T.Any]) -> None:  #512 (line in Coconut source)
        self._func = func  # NOQA (setting a field)  #513 (line in Coconut source)
        self._params = params  # NOQA (setting a field)  #514 (line in Coconut source)


    @_coconut_tco  #516 (line in Coconut source)
    def __call__(self, *args: T.Any) -> T.Any:  #516 (line in Coconut source)
        return _coconut_tail_call_of(_call)(  #516 (line in Coconut source)
            self._func, args[:len(self._params)])  #517 (line in Coconut source)


    @_coconut_tco  #520 (line in Coconut source)
    def __show__(self) -> str:  #520 (line in Coconut source)
        return _coconut_tail_call_of(_show_function)(self._func, self._params)  #520 (line in Coconut source)


    @_coconut_tco  #522 (line in Coconut source)
    def __repr__(self) -> str:  #522 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #522 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #522 (line in Coconut source)

if TYPE_CHECKING:  #525 (line in Coconut source)
    @_coconut_tco  #525 (line in Coconut source)
    def _show_function(func: T.Any, params: T.List[T.Any]) -> str:  #525 (line in Coconut source)
        """Up to 20 of a function's results, on one line if they fit there."""  #525 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((params,)))  #528 (line in Coconut source)
        if _coconut.isinstance(params, _coconut.abc.Sequence) and _coconut.len(params) == 0:  #528 (line in Coconut source)
            value = func  #528 (line in Coconut source)
            return show(value)  #528 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((params,)))  #529 (line in Coconut source)
        if _coconut.isinstance(params, _coconut.abc.Sequence) and _coconut.len(params) >= 1:  #529 (line in Coconut source)
            param = params[0]  # pyright: ignore[reportGeneralTypeIssues]  #529 (line in Coconut source)
            rest = _coconut.list(params)[1:]  #529 (line in Coconut source)
            _coconut_where_rows_0 = [  #536 (line in Coconut source)
                (show(x), _show_function(func(x), rest))  #537 (line in Coconut source)
                for x in observeMany(20, runSeries(3, series(param)))]  #538 (line in Coconut source)
            _coconut_where_flat_0 = not any(("\n" in x + y for x, y in _coconut_where_rows_0))  #540 (line in Coconut source)
            _coconut_where_short_0 = _coconut_where_flat_0 and sum((len(x) + len(y) + 3 for x, y in _coconut_where_rows_0)) < 80  #541 (line in Coconut source)


            return ("{" + ";".join([f"{_coconut_comp_x}->{_coconut_comp_y}" for _coconut_comp_x, _coconut_comp_y in _coconut_where_rows_0]) + "}" if  #530 (line in Coconut source)
                _coconut_where_short_0 else "".join(  #531 (line in Coconut source)
                    [f"{_coconut_comp_x}->\n" + "".join([f"  {line}\n" for line in _coconut_comp_y.splitlines()])  #532 (line in Coconut source)
                    for _coconut_comp_x, _coconut_comp_y in _coconut_where_rows_0]))  #533 (line in Coconut source)

        raise _coconut.NotImplementedError  #525 (line in Coconut source)
else:  #525 (line in Coconut source)
    @_coconut_tco  #525 (line in Coconut source)
    @_coconut_match_params('2 func, params', {"func": 'T.Any', "params": 'T.List[T.Any]', "return": 'str'})  #525 (line in Coconut source)
    def _show_function(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #525 (line in Coconut source)
        """Up to 20 of a function's results, on one line if they fit there."""  #525 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #525 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #525 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #525 (line in Coconut source)
        if not _coconut_match_check_3:  #528 (line in Coconut source)
            if not TYPE_CHECKING:  #528 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #528 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #528 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("value" not in _coconut_match_kwargs):  #528 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_args[0]  #528 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #528 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 0):  #528 (line in Coconut source)
                        if not _coconut_match_kwargs:  #528 (line in Coconut source)
                            _coconut_match_check_3 = True  #528 (line in Coconut source)
                if _coconut_match_check_3:  #528 (line in Coconut source)
                    value = _coconut_match_set_name_value  #528 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #528 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(value, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #528 (line in Coconut source)

                    return _coconut_tail_call_of(show)(value)  #528 (line in Coconut source)

        if not _coconut_match_check_3:  #529 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #530 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #529 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #529 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #529 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) >= 1):  #529 (line in Coconut source)
                        _coconut_match_set_name_param = _coconut_match_temp_13[0]  #529 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.list(_coconut_match_temp_13)[1:]  #529 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_14  #529 (line in Coconut source)
                        if not _coconut_match_kwargs:  #529 (line in Coconut source)
                            _coconut_match_check_3 = True  #529 (line in Coconut source)
                if _coconut_match_check_3:  #529 (line in Coconut source)
                    func = _coconut_match_set_name_func  #529 (line in Coconut source)
                    param = _coconut_match_set_name_param  #529 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #529 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #529 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, [param] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #529 (line in Coconut source)

                    _coconut_where_rows_0 = [(show(x), _show_function(func(x), rest))  #537 (line in Coconut source)
                        for x in observeMany(20, runSeries(3, series(param)))]  #538 (line in Coconut source)
                    _coconut_where_flat_0 = not any(("\n" in x + y for x, y in _coconut_where_rows_0))  #540 (line in Coconut source)
                    _coconut_where_short_0 = _coconut_where_flat_0 and sum((len(x) + len(y) + 3 for x, y in _coconut_where_rows_0)) < 80  #541 (line in Coconut source)


                    return ("{" + ";".join([f"{_coconut_comp_x}->{_coconut_comp_y}" for _coconut_comp_x, _coconut_comp_y in _coconut_where_rows_0]) + "}" if  #530 (line in Coconut source)
                        _coconut_where_short_0 else "".join(  #531 (line in Coconut source)
                            [f"{_coconut_comp_x}->\n" + "".join([f"  {line}\n" for line in _coconut_comp_y.splitlines()])  #532 (line in Coconut source)
                            for _coconut_comp_x, _coconut_comp_y in _coconut_where_rows_0]))  #533 (line in Coconut source)


        if _coconut_match_check_3 is False:  #525 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_function', _coconut_match_args, _coconut_match_kwargs)  #525 (line in Coconut source)




def coseries(tp: T.Any, rs: Series) -> Series[_coconut.typing.Callable[[T.Any], T.Any]]:  #544 (line in Coconut source)
    """
    coseries :: CoSerial m a => Series m b -> Series m (a->b)
    -- the functions from tp whose results are from rs
    """  #548 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #550 (line in Coconut source)


    #: genericCoseries :: (Monad m, Generic a, GCoSerial m (Rep a)) => Series m b -> Series m (a->b)
    return Series(lambda d: delay(lambda: runSeries(d, _coseries_as(_coconut_where_origin_1, _coconut_where_args_1, tp, rs))))  #549 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(coseries)  #544 (line in Coconut source)


genericCoseries = coseries  #554 (line in Coconut source)


class _Case(_coconut.NamedTuple("_Case", [("matches", '_coconut.typing.Callable[[T.Any], bool]'), ("fields", '_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]'), ("types", '_coconut.typing.Iterable[T.Any]')])):  #557 (line in Coconut source)
    """One kind of value: how to tell, and its fields and their types."""  #558 (line in Coconut source)


    __slots__ = ()  #557 (line in Coconut source)
    _coconut_is_data = True  #557 (line in Coconut source)
    __match_args__ = ('matches', 'fields', 'types')  #557 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #557 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #557 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #557 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #557 (line in Coconut source)
    def __eq__(self, other):  #557 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #557 (line in Coconut source)
    def __hash__(self):  #557 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #557 (line in Coconut source)
    if not TYPE_CHECKING:  #557 (line in Coconut source)
        matches: _coconut.typing.Callable[[T.Any], bool]  #557 (line in Coconut source)
        fields: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]  #557 (line in Coconut source)
        types: _coconut.typing.Iterable[T.Any]  #557 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #557 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #557 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #557 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #557 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #557 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matches, fields, types,) = _coconut.data_field_getters(3)  #557 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #557 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matches', 'fields', 'types'))  #557 (line in Coconut source)

@_coconut_tco  #561 (line in Coconut source)
def _by_case(rs: Series, *cases: _Case) -> Series:  #561 (line in Coconut source)
    """The functions that do a different thing for each kind of value."""  #562 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda funcs: lambda x: _choose(cases, funcs, x), reduce(  #563 (line in Coconut source)
        lambda found, kind: (_coconut_op_U3e_U3e_U2d)(found,  #564 (line in Coconut source)
            (lambda funcs: (fmap)(lambda func: (*funcs, func), alts(rs, *kind.types)))),  #565 (line in Coconut source)
        cases,  #567 (line in Coconut source)
        pure_(())))  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_case)  #561 (line in Coconut source)


def _choose(cases: _coconut.typing.Iterable[_Case], funcs: _coconut.typing.Iterable[T.Any], x: T.Any) -> T.Any:  #572 (line in Coconut source)
    return next(  #573 (line in Coconut source)
        (_call(func, kind.fields(x))  #574 (line in Coconut source)
        for kind, func in zip(cases, funcs)  #575 (line in Coconut source)
        if kind.matches(x)))  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  #572 (line in Coconut source)


@_coconut_tco  #580 (line in Coconut source)
def _via(rs: Series, tp: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Series:  #580 (line in Coconut source)
    """The functions of what func gives, whose type is tp."""  #581 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda on_result: _coconut_base_compose(func, (on_result, 0, False)), coseries(tp, rs))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_via)  #580 (line in Coconut source)


@_coconut_tco  #585 (line in Coconut source)
def _product(rs: Series, fields: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], types: _coconut.typing.Iterable[T.Any]) -> Series:  #585 (line in Coconut source)
    return _coconut_tail_call_of(_by_case)(rs, _Case(const(True), fields, types))  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_product)  #585 (line in Coconut source)


def _constructor_case(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> _Case:  #589 (line in Coconut source)
    return _Case(_coconut_complex_partial(isinstance, {1: cls}, 2, ()), _fields_of, field_types(cls, args, owner).values())  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor_case)  #589 (line in Coconut source)


def _fields_of(x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #593 (line in Coconut source)
    return (getattr(x, name) for name in x._fields)  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields_of)  #593 (line in Coconut source)


def _list_cases(elem_tp: T.Any) -> (_coconut.typing.Tuple[_Case, _Case]):  #596 (line in Coconut source)
    return (_Case((_coconut.operator.not_), lambda _: (), ()),  #597 (line in Coconut source)
        _Case(bool, lambda xs: (xs[0], xs[1:]), (elem_tp, T.List[elem_tp])))  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_cases)  #596 (line in Coconut source)


if TYPE_CHECKING:  #602 (line in Coconut source)
    @_coconut_tco  #602 (line in Coconut source)
    def _coseries_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, rs: Series) -> Series:  #602 (line in Coconut source)
        """coseries, given tp's origin and args."""  #602 (line in Coconut source)

        _coconut_case_origin_9 = origin  #605 (line in Coconut source)
        if (defines)(_coconut_case_origin_9, "__coseries__"):  #610 (line in Coconut source)
            return method(_coconut_case_origin_9, "__coseries__")(rs, *args)  #611 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_sentinel  #612 (line in Coconut source)
        if _coconut_case_origin_10 is T.Any or _coconut_case_origin_10 is int:  #612 (line in Coconut source)
            return _by_case(  #612 (line in Coconut source)
                rs,  #613 (line in Coconut source)
                _Case((_coconut_complex_partial(_coconut.operator.eq, {1: 0}, 2, ())), lambda _: (), ()),  #614 (line in Coconut source)
                _Case((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), lambda n: (n - 1,), (Natural,)),  #615 (line in Coconut source)
                _Case((_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ())), lambda n: (-n - 1,), (Natural,)))  #616 (line in Coconut source)
        _coconut_case_item_11 = origin  #618 (line in Coconut source)
        if _coconut.bool():  #618 (line in Coconut source)
            return _by_case(  #618 (line in Coconut source)
                rs, _Case(bool, lambda _: (), ()), _Case((_coconut.operator.not_), lambda _: (), ()))  #619 (line in Coconut source)
        _coconut_case_item_12 = origin  #621 (line in Coconut source)
        if _coconut.bool():  #621 (line in Coconut source)
            return _via(rs, _FloatParts, _float_parts)  #621 (line in Coconut source)
        _coconut_case_item_13 = origin  #622 (line in Coconut source)
        if _coconut.bool():  #622 (line in Coconut source)
            return _by_case(rs, *_list_cases(Char))  #622 (line in Coconut source)
        _coconut_case_origin_11 = _coconut_sentinel  #623 (line in Coconut source)
        _coconut_case_tp_1 = tp  #623 (line in Coconut source)
        if _coconut_case_origin_11 is type(None) or _coconut_case_tp_1 is None:  #623 (line in Coconut source)
            return constM(rs)  #623 (line in Coconut source)
        _coconut_case_item_14 = origin  #624 (line in Coconut source)
        if _coconut.bool():  #624 (line in Coconut source)
            return pure_(absurd)  #624 (line in Coconut source)
        if _coconut.bool():  #625 (line in Coconut source)
            return _by_case(  #625 (line in Coconut source)
                rs, *(_Case(_coconut_partial(_matches, arg), lambda x: (x,), (arg,)) for arg in args))  #626 (line in Coconut source)
        _coconut_case_item_15 = origin  #628 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #628 (line in Coconut source)
        _coconut_case_item_16 = args  #628 (line in Coconut source)
        if _coconut.bool():  #628 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence)  #628 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 2  #628 (line in Coconut source)
            _coconut_case_item_17 = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #628 (line in Coconut source)
            elem_tp = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #628 (line in Coconut source)
            return _by_case(rs, *_list_cases(elem_tp))  #628 (line in Coconut source)
        _coconut_case_item_18 = origin  #629 (line in Coconut source)
        if _coconut.bool():  #629 (line in Coconut source)
            _coconut_case_args_8 = _coconut_sentinel  #629 (line in Coconut source)
            return _product(rs, ident, _coconut_case_args_8)  #629 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_case_args_9 = _coconut_sentinel  #630 (line in Coconut source)
        if _coconut_case_origin_12 in (_builtins.list, _abc.Sequence, _abc.Iterable):  #635 (line in Coconut source)
            return _by_case(rs, *_list_cases(_coconut_case_args_9[0] if _coconut_case_args_9 else int))  #637 (line in Coconut source)
        _coconut_case_origin_13 = _coconut_case_args_10 = _coconut_sentinel  #638 (line in Coconut source)
        if _coconut_case_origin_13 in (frozenset, set, _abc.Set):  #638 (line in Coconut source)
            return _via(rs, T.List[_coconut_case_args_10[0] if _coconut_case_args_10 else int], _coconut_partial(sorted, key=show))  #639 (line in Coconut source)
        _coconut_case_origin_14 = _coconut_case_args_11 = _coconut_sentinel  #640 (line in Coconut source)
        if _coconut_case_origin_14 in (dict, _abc.Mapping):  #640 (line in Coconut source)
            return _via(  #641 (line in Coconut source)
                rs,  #642 (line in Coconut source)
                T.List[T.Tuple[_coconut_case_args_11 if _coconut_case_args_11 else (int, int)]],  #643 (line in Coconut source)
                _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items")), (_coconut_partial(sorted, key=show), 0, False)))  #644 (line in Coconut source)
        if _coconut.bool():  #646 (line in Coconut source)
            _coconut_case_args_12 = _coconut_sentinel  #646 (line in Coconut source)
            _coconut_where_params_1, _coconut_where_result_1 = _signature(_coconut_case_args_12)  #650 (line in Coconut source)
            return (_coconut_op_U3e_U3e_U2d)(_unwound(_values(_coconut_where_params_1)), (lambda xs: (fmap)(  #647 (line in Coconut source)
                lambda func: lambda f: _call(func, [f(*x) for x in xs]),  #648 (line in Coconut source)
                _of_results(rs, _coconut_where_result_1, len(xs)))))  #647 (line in Coconut source)

        _coconut_case_origin_15 = _coconut_case_args_13 = _coconut_sentinel  #651 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_15, "_fields") and issubclass(_coconut_case_origin_15, Newtype):  #656 (line in Coconut source)
            return _via(  #658 (line in Coconut source)
                rs, _builtins.list(field_types(_coconut_case_origin_15, _coconut_case_args_13, _coconut_case_origin_15).values())[0], ((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")))  #659 (line in Coconut source)
        _coconut_case_origin_16 = _coconut_case_args_14 = _coconut_sentinel  #661 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_origin_16, type) and _union_variants(_coconut_case_origin_16):  #661 (line in Coconut source)
            return _by_case(  #662 (line in Coconut source)
                rs,  #663 (line in Coconut source)
                *(_constructor_case(cls, _coconut_case_args_14, _coconut_case_origin_16) for cls in _union_variants(_coconut_case_origin_16)))  #664 (line in Coconut source)
        _coconut_case_origin_17 = _coconut_case_args_15 = _coconut_sentinel  #666 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_17, "_fields"):  #666 (line in Coconut source)
            return _by_case(  #666 (line in Coconut source)
                rs, _constructor_case(_coconut_case_origin_17, _coconut_case_args_15, _coconut_case_origin_17))  #667 (line in Coconut source)
        raise TypeError("no CoSerial instance for " + repr(tp))  #670 (line in Coconut source)


else:  #602 (line in Coconut source)
    @_coconut_tco  #602 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, rs', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "rs": 'Series', "return": 'Series'})  #602 (line in Coconut source)
    def _coseries_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #602 (line in Coconut source)
        """coseries, given tp's origin and args."""  #602 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #602 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #602 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #602 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #602 (line in Coconut source)
        if not _coconut_match_check_4:  #605 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #605 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #605 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #605 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #605 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #605 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_15  #605 (line in Coconut source)
                if not _coconut_match_kwargs:  #605 (line in Coconut source)
                    _coconut_match_check_4 = True  #605 (line in Coconut source)
            if _coconut_match_check_4:  #605 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #605 (line in Coconut source)
                args = _coconut_match_set_name_args  #605 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #605 (line in Coconut source)
                if (defines)(origin, "__coseries__"):  #610 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__coseries__"))(rs, *args)  #611 (line in Coconut source)
                else:  #610 (line in Coconut source)
                    _coconut_match_check_4 = False  #605 (line in Coconut source)

        if not _coconut_match_check_4:  #612 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #612 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #612 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #612 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #612 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_16  #612 (line in Coconut source)
                if not _coconut_match_kwargs:  #612 (line in Coconut source)
                    _coconut_match_check_4 = True  #612 (line in Coconut source)
            if _coconut_match_check_4:  #612 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #612 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #612 (line in Coconut source)
                if origin is T.Any or origin is int:  #612 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(  #612 (line in Coconut source)
                        rs,  #613 (line in Coconut source)
                        _Case((_coconut_complex_partial(_coconut.operator.eq, {1: 0}, 2, ())), lambda _: (), ()),  #614 (line in Coconut source)
                        _Case((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), lambda n: (n - 1,), (Natural,)),  #615 (line in Coconut source)
                        _Case((_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ())), lambda n: (-n - 1,), (Natural,)))  #616 (line in Coconut source)
                else:  #612 (line in Coconut source)
                    _coconut_match_check_4 = False  #612 (line in Coconut source)

        if not _coconut_match_check_4:  #618 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #618 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #618 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #618 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #618 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_17  #618 (line in Coconut source)
                    if not _coconut_match_kwargs:  #618 (line in Coconut source)
                        _coconut_match_check_4 = True  #618 (line in Coconut source)
            if _coconut_match_check_4:  #618 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #618 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(  #618 (line in Coconut source)
                    rs, _Case(bool, lambda _: (), ()), _Case((_coconut.operator.not_), lambda _: (), ()))  #619 (line in Coconut source)

        if not _coconut_match_check_4:  #621 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #621 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #621 (line in Coconut source)
                if _coconut_match_args[0] == float:  #621 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #621 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_18  #621 (line in Coconut source)
                    if not _coconut_match_kwargs:  #621 (line in Coconut source)
                        _coconut_match_check_4 = True  #621 (line in Coconut source)
            if _coconut_match_check_4:  #621 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #621 (line in Coconut source)

                return _coconut_tail_call_of(_via)(rs, _FloatParts, _float_parts)  #621 (line in Coconut source)

        if not _coconut_match_check_4:  #622 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #622 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #622 (line in Coconut source)
                if _coconut_match_args[0] == str:  #622 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #622 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_19  #622 (line in Coconut source)
                    if not _coconut_match_kwargs:  #622 (line in Coconut source)
                        _coconut_match_check_4 = True  #622 (line in Coconut source)
            if _coconut_match_check_4:  #622 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #622 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(rs, *_list_cases(Char))  #622 (line in Coconut source)

        if not _coconut_match_check_4:  #623 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #623 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #623 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #623 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #623 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #623 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_20  #623 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_21  #623 (line in Coconut source)
                if not _coconut_match_kwargs:  #623 (line in Coconut source)
                    _coconut_match_check_4 = True  #623 (line in Coconut source)
            if _coconut_match_check_4:  #623 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #623 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #623 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #623 (line in Coconut source)
                if origin is type(None) or tp is None:  #623 (line in Coconut source)

                    return _coconut_tail_call_of(constM)(rs)  #623 (line in Coconut source)
                else:  #623 (line in Coconut source)
                    _coconut_match_check_4 = False  #623 (line in Coconut source)

        if not _coconut_match_check_4:  #624 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #624 (line in Coconut source)
            if _coconut_match_args_len == 4:  #624 (line in Coconut source)
                if _coconut_match_args[0] == Void:  #624 (line in Coconut source)
                    if not _coconut_match_kwargs:  #624 (line in Coconut source)
                        _coconut_match_check_4 = True  #624 (line in Coconut source)
            if _coconut_match_check_4:  #624 (line in Coconut source)

                return _coconut_tail_call_of(pure_)(absurd)  #624 (line in Coconut source)

        if not _coconut_match_check_4:  #625 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #625 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #625 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #625 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #625 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #625 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_22  #625 (line in Coconut source)
                    if not _coconut_match_kwargs:  #625 (line in Coconut source)
                        _coconut_match_check_4 = True  #625 (line in Coconut source)
            if _coconut_match_check_4:  #625 (line in Coconut source)
                args = _coconut_match_set_name_args  #625 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #625 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(  #625 (line in Coconut source)
                    rs, *(_Case(_coconut_partial(_matches, arg), lambda x: (x,), (arg,)) for arg in args))  #626 (line in Coconut source)

        if not _coconut_match_check_4:  #628 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #628 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #628 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #628 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #628 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #628 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 2) and (_coconut_match_temp_23[1] == Ellipsis):  #628 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_23[0]  #628 (line in Coconut source)
                        _coconut_match_set_name_rs = _coconut_match_temp_24  #628 (line in Coconut source)
                        if not _coconut_match_kwargs:  #628 (line in Coconut source)
                            _coconut_match_check_4 = True  #628 (line in Coconut source)
            if _coconut_match_check_4:  #628 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #628 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #628 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #628 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (elem_tp, ==Ellipsis), _, rs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #628 (line in Coconut source)

                return _coconut_tail_call_of(_by_case)(rs, *_list_cases(elem_tp))  #628 (line in Coconut source)

        if not _coconut_match_check_4:  #629 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #629 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #629 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #629 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #629 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #629 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_25  #629 (line in Coconut source)
                    if not _coconut_match_kwargs:  #629 (line in Coconut source)
                        _coconut_match_check_4 = True  #629 (line in Coconut source)
            if _coconut_match_check_4:  #629 (line in Coconut source)
                args = _coconut_match_set_name_args  #629 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #629 (line in Coconut source)

                return _coconut_tail_call_of(_product)(rs, ident, args)  #629 (line in Coconut source)

        if not _coconut_match_check_4:  #630 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #630 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #630 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #630 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #630 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #630 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_26  #630 (line in Coconut source)
                if not _coconut_match_kwargs:  #630 (line in Coconut source)
                    _coconut_match_check_4 = True  #630 (line in Coconut source)
            if _coconut_match_check_4:  #630 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #630 (line in Coconut source)
                args = _coconut_match_set_name_args  #630 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #630 (line in Coconut source)
                if origin in (_builtins.list, _abc.Sequence, _abc.Iterable):  #635 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(rs, *_list_cases(args[0] if args else int))  #637 (line in Coconut source)
                else:  #635 (line in Coconut source)
                    _coconut_match_check_4 = False  #630 (line in Coconut source)

        if not _coconut_match_check_4:  #638 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #638 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #638 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #638 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #638 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #638 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_27  #638 (line in Coconut source)
                if not _coconut_match_kwargs:  #638 (line in Coconut source)
                    _coconut_match_check_4 = True  #638 (line in Coconut source)
            if _coconut_match_check_4:  #638 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #638 (line in Coconut source)
                args = _coconut_match_set_name_args  #638 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #638 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #638 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(rs, T.List[args[0] if args else int], _coconut_partial(sorted, key=show))  #639 (line in Coconut source)
                else:  #638 (line in Coconut source)
                    _coconut_match_check_4 = False  #638 (line in Coconut source)

        if not _coconut_match_check_4:  #640 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #640 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #640 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #640 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #640 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #640 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_28  #640 (line in Coconut source)
                if not _coconut_match_kwargs:  #640 (line in Coconut source)
                    _coconut_match_check_4 = True  #640 (line in Coconut source)
            if _coconut_match_check_4:  #640 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #640 (line in Coconut source)
                args = _coconut_match_set_name_args  #640 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #640 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #640 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(  #641 (line in Coconut source)
                        rs,  #642 (line in Coconut source)
                        T.List[T.Tuple[args if args else (int, int)]],  #643 (line in Coconut source)
                        _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items")), (_coconut_partial(sorted, key=show), 0, False)))  #644 (line in Coconut source)
                else:  #640 (line in Coconut source)
                    _coconut_match_check_4 = False  #640 (line in Coconut source)

        if not _coconut_match_check_4:  #646 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #646 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #646 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #646 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #646 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #646 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_29  #646 (line in Coconut source)
                    if not _coconut_match_kwargs:  #646 (line in Coconut source)
                        _coconut_match_check_4 = True  #646 (line in Coconut source)
            if _coconut_match_check_4:  #646 (line in Coconut source)
                args = _coconut_match_set_name_args  #646 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #646 (line in Coconut source)

                _coconut_where_params_1, _coconut_where_result_1 = _signature(args)  #650 (line in Coconut source)
                return _coconut_tail_call_of((_coconut_op_U3e_U3e_U2d))(_unwound(_values(_coconut_where_params_1)), (lambda xs: (fmap)(  #647 (line in Coconut source)
                    lambda func: lambda f: _call(func, [f(*x) for x in xs]),  #648 (line in Coconut source)
                    _of_results(rs, _coconut_where_result_1, len(xs)))))  #647 (line in Coconut source)


        if not _coconut_match_check_4:  #651 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #651 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #651 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #651 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #651 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #651 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_30  #651 (line in Coconut source)
                if not _coconut_match_kwargs:  #651 (line in Coconut source)
                    _coconut_match_check_4 = True  #651 (line in Coconut source)
            if _coconut_match_check_4:  #651 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #651 (line in Coconut source)
                args = _coconut_match_set_name_args  #651 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #651 (line in Coconut source)
                if (hasattr)(origin, "_fields") and issubclass(origin, Newtype):  #656 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(  #658 (line in Coconut source)
                        rs, _builtins.list(field_types(origin, args, origin).values())[0], ((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")))  #659 (line in Coconut source)
                else:  #656 (line in Coconut source)
                    _coconut_match_check_4 = False  #651 (line in Coconut source)

        if not _coconut_match_check_4:  #661 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #661 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #661 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #661 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #661 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #661 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_31  #661 (line in Coconut source)
                if not _coconut_match_kwargs:  #661 (line in Coconut source)
                    _coconut_match_check_4 = True  #661 (line in Coconut source)
            if _coconut_match_check_4:  #661 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #661 (line in Coconut source)
                args = _coconut_match_set_name_args  #661 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #661 (line in Coconut source)
                if (_coconut.isinstance)(origin, type) and _union_variants(origin):  #661 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(  #662 (line in Coconut source)
                        rs,  #663 (line in Coconut source)
                        *(_constructor_case(cls, args, origin) for cls in _union_variants(origin)))  #664 (line in Coconut source)
                else:  #661 (line in Coconut source)
                    _coconut_match_check_4 = False  #661 (line in Coconut source)

        if not _coconut_match_check_4:  #666 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #666 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("rs" in _coconut_match_kwargs)):  #666 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #666 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #666 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rs")  #666 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_match_temp_32  #666 (line in Coconut source)
                if not _coconut_match_kwargs:  #666 (line in Coconut source)
                    _coconut_match_check_4 = True  #666 (line in Coconut source)
            if _coconut_match_check_4:  #666 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #666 (line in Coconut source)
                args = _coconut_match_set_name_args  #666 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #666 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #666 (line in Coconut source)

                    return _coconut_tail_call_of(_by_case)(  #666 (line in Coconut source)
                        rs, _constructor_case(origin, args, origin))  #667 (line in Coconut source)
                else:  #666 (line in Coconut source)
                    _coconut_match_check_4 = False  #666 (line in Coconut source)

        if not _coconut_match_check_4:  #669 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #669 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #669 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #669 (line in Coconut source)
                if not _coconut_match_kwargs:  #669 (line in Coconut source)
                    _coconut_match_check_4 = True  #669 (line in Coconut source)
            if _coconut_match_check_4:  #669 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #669 (line in Coconut source)

                raise TypeError("no CoSerial instance for " + repr(tp))  #670 (line in Coconut source)



        if _coconut_match_check_4 is False:  #602 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _coseries_as', _coconut_match_args, _coconut_match_kwargs)  #602 (line in Coconut source)




@_coconut_tco  #673 (line in Coconut source)
def _unwound(s: Series) -> Series[T.List[T.Any]]:  #673 (line in Coconut source)
    """All of a series' values at once."""  #674 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(s), _unwound_split)  #675 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwound)  #673 (line in Coconut source)


if TYPE_CHECKING:  #678 (line in Coconut source)
    @_coconut_tco  #678 (line in Coconut source)
    def _unwound_split(split: T.Any) -> Series:  #678 (line in Coconut source)

        _coconut_case_split_1 = split  #680 (line in Coconut source)
        if _coconut_case_split_1:  #680 (line in Coconut source)
            return (fmap)(lambda xs: [_coconut_case_split_1.x[0], *xs], _unwound(_coconut_case_split_1.x[1]))  #680 (line in Coconut source)
        return pure_([])  #681 (line in Coconut source)


else:  #678 (line in Coconut source)
    @_coconut_tco  #678 (line in Coconut source)
    @_coconut_match_params('0 split', {"split": 'T.Any', "return": 'Series'})  #678 (line in Coconut source)
    def _unwound_split(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #678 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #678 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #678 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #678 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #678 (line in Coconut source)
        if not _coconut_match_check_5:  #680 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #680 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("split" in _coconut_match_kwargs)):  #680 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("split")  #680 (line in Coconut source)
                _coconut_match_set_name_split = _coconut_match_temp_33  #680 (line in Coconut source)
                if not _coconut_match_kwargs:  #680 (line in Coconut source)
                    _coconut_match_check_5 = True  #680 (line in Coconut source)
            if _coconut_match_check_5:  #680 (line in Coconut source)
                split = _coconut_match_set_name_split  #680 (line in Coconut source)
                if split:  #680 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(lambda xs: [split.x[0], *xs], _unwound(split.x[1]))  #680 (line in Coconut source)
                else:  #680 (line in Coconut source)
                    _coconut_match_check_5 = False  #680 (line in Coconut source)

        if not _coconut_match_check_5:  #681 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #681 (line in Coconut source)
            if _coconut_match_args_len == 1:  #681 (line in Coconut source)
                if not _coconut_match_kwargs:  #681 (line in Coconut source)
                    _coconut_match_check_5 = True  #681 (line in Coconut source)
            if _coconut_match_check_5:  #681 (line in Coconut source)

                return _coconut_tail_call_of(pure_)([])  #681 (line in Coconut source)



        if _coconut_match_check_5 is False:  #678 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unwound_split', _coconut_match_args, _coconut_match_kwargs)  #678 (line in Coconut source)




@_coconut_tco  #684 (line in Coconut source)
def _of_results(rs: Series, tp: T.Any, n: int) -> Series:  #684 (line in Coconut source)
    """Functions of n results."""  #685 (line in Coconut source)
    if n == 0:  #686 (line in Coconut source)
        return rs  #686 (line in Coconut source)
    return _coconut_tail_call_of(coseries)(tp, _of_results(rs, tp, n - 1))  #686 (line in Coconut source)


# Instances for other modules' types, and the types that say which numbers
# and lists they hold (which are QuickCheck's):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_results)  #684 (line in Coconut source)


def _wrapping(  #693 (line in Coconut source)
    tp: T.Any,  #694 (line in Coconut source)
    wrap: _coconut.typing.Callable[[T.Any], T.Any],  #695 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #696 (line in Coconut source)
    get: _coconut.typing.Callable[[T.Any], T.Any]  #697 (line in Coconut source)
    ) -> None:  #698 (line in Coconut source)
    @instance(tp)  #699 (line in Coconut source)
    class _Wrapping():  #700 (line in Coconut source)
        @staticmethod  #701 (line in Coconut source)
        @_coconut_tco  #702 (line in Coconut source)
        def __series__(inner: T.Any=int) -> Series:  #702 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(wrap, suchThat(series(inner), pred))  #703 (line in Coconut source)


        @staticmethod  #706 (line in Coconut source)
        @_coconut_tco  #707 (line in Coconut source)
        def __coseries__(rs: Series, inner: T.Any=int) -> Series:  #707 (line in Coconut source)
            return _coconut_tail_call_of(_via)(rs, inner, get)  #707 (line in Coconut source)



        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T, "Series": lambda: Series})  #707 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapping)  #693 (line in Coconut source)


_wrapping(Positive, Positive, (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), ((lambda _coconut_obj: _coconut_obj.getPositive) if TYPE_CHECKING else _coconut.operator.attrgetter("getPositive")))  #710 (line in Coconut source)
_wrapping(NonNegative, NonNegative, (_coconut_complex_partial(_coconut.operator.ge, {1: 0}, 2, ())), ((lambda _coconut_obj: _coconut_obj.getNonNegative) if TYPE_CHECKING else _coconut.operator.attrgetter("getNonNegative")))  #711 (line in Coconut source)
_wrapping(NonZero, NonZero, (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ())), ((lambda _coconut_obj: _coconut_obj.getNonZero) if TYPE_CHECKING else _coconut.operator.attrgetter("getNonZero")))  #712 (line in Coconut source)


@instance(NonEmptyList)  #715 (line in Coconut source)
class _NonEmptyListSerial():  #716 (line in Coconut source)
    @staticmethod  #717 (line in Coconut source)
    @_coconut_tco  #718 (line in Coconut source)
    def __series__(inner: T.Any=int) -> Series:  #718 (line in Coconut source)
        return _coconut_tail_call_of(cons)(lambda x, xs: NonEmptyList([x, *xs]), inner, T.List[inner])  #719 (line in Coconut source)


    @staticmethod  #721 (line in Coconut source)
    @_coconut_tco  #722 (line in Coconut source)
    def __coseries__(rs: Series, inner: T.Any=int) -> Series:  #722 (line in Coconut source)
        return _coconut_tail_call_of(_via)(  #722 (line in Coconut source)
            rs, T.List[inner], ((lambda _coconut_obj: _coconut_obj.getNonEmpty) if TYPE_CHECKING else _coconut.operator.attrgetter("getNonEmpty")))  #723 (line in Coconut source)


    #: newtype NonEmpty a = NonEmpty { getNonEmpty :: [a] }

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #722 (line in Coconut source)

NonEmpty = NonEmptyList  #728 (line in Coconut source)


@instance(Natural)  #731 (line in Coconut source)
class _NaturalSerial(Natural):  #732 (line in Coconut source)
    @staticmethod  #733 (line in Coconut source)
    @_coconut_tco  #734 (line in Coconut source)
    def __series__() -> Series:  #734 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Natural, generate(lambda d: range(d + 1)))  #734 (line in Coconut source)


    @staticmethod  #736 (line in Coconut source)
    @_coconut_tco  #737 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #737 (line in Coconut source)
        return _coconut_tail_call_of(_by_case)(rs, _Case((_coconut_complex_partial(_coconut.operator.le, {1: 0}, 2, ())), lambda _: (), ()), _Case((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), lambda n: (n - 1,), (Natural,)))  #738 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #738 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #738 (line in Coconut source)

@instance(FixedInt)  #741 (line in Coconut source)
class _FixedIntSerial(FixedInt):  #742 (line in Coconut source)
    @classmethod  #743 (line in Coconut source)
    @_coconut_tco  #744 (line in Coconut source)
    def __series__(cls) -> Series:  #744 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(cls, suchThat(  #745 (line in Coconut source)
            series(int if cls._signed else Natural),  #746 (line in Coconut source)
            lambda n: int(cls.__minBound__()) <= n <= int(cls.__maxBound__())))  #747 (line in Coconut source)


    @classmethod  #750 (line in Coconut source)
    @_coconut_tco  #751 (line in Coconut source)
    def __coseries__(cls, rs: Series) -> Series:  #751 (line in Coconut source)
        return _coconut_tail_call_of(_via)(  #751 (line in Coconut source)
            rs, int if cls._signed else Natural, int)  #752 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #751 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #751 (line in Coconut source)

@instance(_Fraction)  #756 (line in Coconut source)
class _FractionSerial(_Fraction):  #757 (line in Coconut source)
    @staticmethod  #758 (line in Coconut source)
    @_coconut_tco  #759 (line in Coconut source)
    def __series__() -> Series:  #759 (line in Coconut source)
        if TYPE_CHECKING:  #759 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(_Fraction(n, d.getPositive)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #760 (line in Coconut source)
        else:  #759 (line in Coconut source)
            @_coconut_tco  #759 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #759 (line in Coconut source)
            def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #759 (line in Coconut source)
                if TYPE_CHECKING:  #759 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut.unmatched  #759 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut.unmatched  #759 (line in Coconut source)
                    n = _coconut.unmatched  #760 (line in Coconut source)
                    d = _coconut.unmatched  #760 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #759 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #759 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #759 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #759 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #759 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #759 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #759 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) == 2)):  #759 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #759 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_34[0]  #759 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_34[1]  #759 (line in Coconut source)
                if _coconut_match_kwargs:  #759 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #759 (line in Coconut source)
                n = _coconut_match_set_name_n  #759 (line in Coconut source)
                d = _coconut_match_set_name_d  #759 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #759 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((n, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #759 (line in Coconut source)
                return _coconut_tail_call_of(_Fraction)(n, d.getPositive)  #760 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(  #759 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(_Fraction(n, d.getPositive)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4),  #760 (line in Coconut source)
            series(_Ratio))  #759 (line in Coconut source)


    @staticmethod  #763 (line in Coconut source)
    @_coconut_tco  #764 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #764 (line in Coconut source)
        return _coconut_tail_call_of(_via)(  #764 (line in Coconut source)
            rs, _Ratio, lambda q: (q.numerator, Positive(q.denominator)))  #765 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #764 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #764 (line in Coconut source)

@instance(complex)  #769 (line in Coconut source)
class _ComplexSerial(complex):  #770 (line in Coconut source)
    @staticmethod  #771 (line in Coconut source)
    @_coconut_tco  #772 (line in Coconut source)
    def __series__() -> Series:  #772 (line in Coconut source)
        if TYPE_CHECKING:  #772 (line in Coconut source)
            _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(complex(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #773 (line in Coconut source)
        else:  #772 (line in Coconut source)
            @_coconut_tco  #772 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #772 (line in Coconut source)
            def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #772 (line in Coconut source)
                if TYPE_CHECKING:  #772 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #772 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #772 (line in Coconut source)
                    x = _coconut.unmatched  #773 (line in Coconut source)
                    y = _coconut.unmatched  #773 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #772 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #772 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #772 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #772 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #772 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #772 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #772 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_35, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_35) == 2)):  #772 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #772 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_35[0]  #772 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_35[1]  #772 (line in Coconut source)
                if _coconut_match_kwargs:  #772 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #772 (line in Coconut source)
                x = _coconut_match_set_name_x  #772 (line in Coconut source)
                y = _coconut_match_set_name_y  #772 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #772 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #772 (line in Coconut source)
                return _coconut_tail_call_of(complex)(x, y)  #773 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(  #772 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(complex(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5),  #773 (line in Coconut source)
            series(_ComplexParts))  #772 (line in Coconut source)


    @staticmethod  #776 (line in Coconut source)
    @_coconut_tco  #777 (line in Coconut source)
    def __coseries__(rs: Series) -> Series:  #777 (line in Coconut source)
        return _coconut_tail_call_of(_via)(  #777 (line in Coconut source)
            rs, _ComplexParts, lambda z: (z.real, z.imag))  #778 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #777 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #777 (line in Coconut source)

__all__ = [  #782 (line in Coconut source)
    "Series",  #783 (line in Coconut source)
    "asSeries",  #784 (line in Coconut source)
    "runSeries",  #785 (line in Coconut source)
    "list",  #786 (line in Coconut source)
    "listM",  #787 (line in Coconut source)
    "listSeries",  #788 (line in Coconut source)
    "generate",  #789 (line in Coconut source)
    "getDepth",  #790 (line in Coconut source)
    "localDepth",  #791 (line in Coconut source)
    "decDepth",  #792 (line in Coconut source)
    "decDepthChecked",  #793 (line in Coconut source)
    "fixDepth",  #794 (line in Coconut source)
    "limit",  #795 (line in Coconut source)
    "suchThat",  #796 (line in Coconut source)
    "constM",  #797 (line in Coconut source)
    "newtypeCons",  #798 (line in Coconut source)
    "cons",  #799 (line in Coconut source)
    "cons0",  #800 (line in Coconut source)
    "cons1",  #801 (line in Coconut source)
    "cons2",  #802 (line in Coconut source)
    "cons3",  #803 (line in Coconut source)
    "cons4",  #804 (line in Coconut source)
    "cons5",  #805 (line in Coconut source)
    "cons6",  #806 (line in Coconut source)
    "newtypeAlts",  #807 (line in Coconut source)
    "alts",  #808 (line in Coconut source)
    "alts0",  #809 (line in Coconut source)
    "alts1",  #810 (line in Coconut source)
    "alts2",  #811 (line in Coconut source)
    "alts3",  #812 (line in Coconut source)
    "alts4",  #813 (line in Coconut source)
    "alts5",  #814 (line in Coconut source)
    "alts6",  #815 (line in Coconut source)
    "Char",  #816 (line in Coconut source)
    "series",  #817 (line in Coconut source)
    "genericSeries",  #818 (line in Coconut source)
    "Fn",  #819 (line in Coconut source)
    "coseries",  #820 (line in Coconut source)
    "genericCoseries",  #821 (line in Coconut source)
    "Positive",  #822 (line in Coconut source)
    "NonNegative",  #823 (line in Coconut source)
    "NonZero",  #824 (line in Coconut source)
    "NonEmpty", "_coconut_op_U3e_U3e_U2d", "_coconut_op_U3c_U7e_U3e", "_coconut_op_U3e_U3c",  #825 (line in Coconut source)
    "Depth"]  #829 (line in Coconut source)
