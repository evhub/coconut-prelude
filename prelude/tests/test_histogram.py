#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8078e786

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_histogram.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Data.Histogram, which hold bins to what their classes promise."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import math  #3 (line in Coconut source)
import random  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from fractions import Fraction  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude import fmap  #10 (line in Coconut source)
from prelude import Just  #10 (line in Coconut source)
from prelude import mapM_  #10 (line in Coconut source)
from prelude import mempty  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #10 (line in Coconut source)
from prelude import pure  #10 (line in Coconut source)
from prelude import read  #10 (line in Coconut source)
from prelude import seqM  #10 (line in Coconut source)
from prelude import show  #10 (line in Coconut source)
from prelude import unIO  #10 (line in Coconut source)
from prelude.base.deriving import Bounded  #23 (line in Coconut source)
from prelude.base.deriving import deriving  #23 (line in Coconut source)
from prelude.base.deriving import Enum  #23 (line in Coconut source)
from prelude.base.do_notation import do  #24 (line in Coconut source)
from prelude.base.io import IO  #25 (line in Coconut source)
from prelude.Data.Histogram.Bin.Bin2D import _coconut_op_U3e_U3c  #26 (line in Coconut source)
from prelude.Data.Histogram.Bin.BinVar import addCut as addedCut  #27 (line in Coconut source)
from prelude.Data.Histogram.Bin.BinVar import BinVar  #27 (line in Coconut source)
from prelude.Data.Histogram.Bin.BinVar import binVar  #27 (line in Coconut source)
from prelude.Data.Histogram.Bin.BinVar import cuts  #27 (line in Coconut source)
from prelude.Data.Histogram.Bin.BinVar import deleteCut  #27 (line in Coconut source)
from prelude.Data.Histogram.Bin.Extra import BinEnum2D  #34 (line in Coconut source)
from prelude.Data.Histogram.Bin.Extra import binEnum2D  #34 (line in Coconut source)
from prelude.Data.Histogram.Bin.Extra import BinPermute  #34 (line in Coconut source)
from prelude.Data.Histogram.Bin.Extra import permuteBin  #34 (line in Coconut source)
from prelude.Data.Histogram.Bin.Extra import permuteByTable  #34 (line in Coconut source)
from prelude.Data.Histogram.Bin.MaybeBin import fromMaybeBin  #41 (line in Coconut source)
from prelude.Data.Histogram.Bin.MaybeBin import MaybeBin  #41 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Histogram.Fill")  # NOQA (all of it is tested)  #42 (line in Coconut source)
from prelude.Data.Histogram.Fill import *  # NOQA (all of it is tested)  #42 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #42 (line in Coconut source)
from prelude.Data.Histogram.Fill import _coconut_op_U3c_U3c_U2d  #43 (line in Coconut source)
from prelude.Data.Histogram.Fill import _coconut_op_U3c_U3c_U2d_U7c  #43 (line in Coconut source)
from prelude.Data.Histogram.Fill import _coconut_op_U3c_U3c_U3f  #43 (line in Coconut source)
from prelude.Data.Histogram.Fill import _coconut_op_U3c_U3c_U2d_U24  #43 (line in Coconut source)
from prelude.Data.Histogram.Fill import _coconut_op_U2d_U3c_U3c  #43 (line in Coconut source)
from prelude.Data.Histogram.ST import fill  #50 (line in Coconut source)
from prelude.Data.Histogram.ST import freezeHist  #50 (line in Coconut source)
from prelude.Data.Histogram.ST import newMHistogram  #50 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #51 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckWithResult  #51 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #51 (line in Coconut source)
from prelude.tests.helpers import raised  #52 (line in Coconut source)
import prelude.Data.Histogram as H  #53 (line in Coconut source)
import prelude.Control.Monad.State as State  #54 (line in Coconut source)


@deriving(Enum, Bounded)  #57 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Suit'))  #58 (line in Coconut source)
class _coconut_union_Suit(_coconut.union_base):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    if TYPE_CHECKING:  #58 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Clubs], _coconut.typing.Type[Diamonds], _coconut.typing.Type[Hearts], _coconut.typing.Type[Spades]], ...]]'  #58 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Suit]]'  #58 (line in Coconut source)
    else:  #58 (line in Coconut source)
        _coconut_union_variants = ('Clubs', 'Diamonds', 'Hearts', 'Spades')  #58 (line in Coconut source)
class Clubs(_coconut_union_Suit, _coconut.collections.namedtuple("Clubs", ()), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ()  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)

class Diamonds(_coconut_union_Suit, _coconut.collections.namedtuple("Diamonds", ()), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ()  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

class Hearts(_coconut_union_Suit, _coconut.collections.namedtuple("Hearts", ()), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ()  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

class Spades(_coconut_union_Suit, _coconut.collections.namedtuple("Spades", ()), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ()  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)



if TYPE_CHECKING:  #58 (line in Coconut source)
    Suit: _coconut.typing.TypeAlias = Clubs | Diamonds | Hearts | Spades  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    _coconut_union_Suit.__union_variants__ = (Clubs, Diamonds, Hearts, Spades)  #58 (line in Coconut source)
    _coconut_union_Suit.__union__ = _coconut_union_Suit  #58 (line in Coconut source)
    Suit = _coconut_union_Suit  #58 (line in Coconut source)

PERMUTED = T.cast(T.Any, permuteBin(binI(0, 4), lambda i: (i * 2) % 5)).x  #65 (line in Coconut source)
VAR = binVar([0.0, 1.5, 2.0, 7.0])  #66 (line in Coconut source)

# types of bins, and bins of them
ONE_BY_ONE: T.List[(_coconut.typing.Tuple[T.Any, T.Any])] = [  #69 (line in Coconut source)
    (BinI, binI(-3, 4)),  #70 (line in Coconut source)
    (BinInt, binInt(-5, 3, 20)),  #71 (line in Coconut source)
    (BinD, binD(-1, 8, 3)),  #72 (line in Coconut source)
    (BinF[float], binF(0.0, 5, 2.5)),  #73 (line in Coconut source)
    (BinF[Fraction], binF(Fraction(1, 3), 5, Fraction(5))),  #74 (line in Coconut source)
    (LogBinD, logBinD(1, 4, 10000)),  #75 (line in Coconut source)
    (LogBinD, logBinD(-2, 3, -16)),  #76 (line in Coconut source)
    (BinVar[float], VAR),  #77 (line in Coconut source)
    (BinEnum[bool], binEnumFull(bool)),  #78 (line in Coconut source)
    (BinEnum[Suit], binEnumFull(Suit))]  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
BINS: T.List[(_coconut.typing.Tuple[T.Any, T.Any])] = [  #81 (line in Coconut source)
    *ONE_BY_ONE,  #82 (line in Coconut source)
    (Bin2D[BinI, BinD], (_coconut_op_U3e_U3c)(binI(0, 2), binD(0, 2, 1))),  #83 (line in Coconut source)
    (Bin2D[Bin2D[BinI, BinI], BinI], (_coconut_op_U3e_U3c)(((_coconut_op_U3e_U3c)(binI(0, 2), binI(5, 6))), binI(1, 3))),  #84 (line in Coconut source)
    (MaybeBin[BinI], MaybeBin(binI(2, 5))),  #85 (line in Coconut source)
    (BinPermute[BinI], PERMUTED),  #86 (line in Coconut source)
    (BinEnum2D[T.Tuple[int, bool]], binEnum2D((1, False), (3, True)))]  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)
NAMES = [f"{type(b).__name__}{i}" for i, (_, b) in enumerate(BINS)]  #89 (line in Coconut source)


@pytest.mark.parametrize("tp, b", BINS, ids=NAMES)  #92 (line in Coconut source)
@_coconut_lazy_annotated  #93 (line in Coconut source)
def test_bins(tp, b) -> None:  #93 (line in Coconut source)
    n = nBins(b)  #94 (line in Coconut source)
    assert [toIndex(b, x) for x in binsCenters(b)] == list(range(n))  #95 (line in Coconut source)
    assert all((inRange(b, x) for x in binsCenters(b)))  #96 (line in Coconut source)
    assert binEq(b, b) and not binEq(b, binI(100, 200))  #97 (line in Coconut source)
    found = read(show(b), tp)  #98 (line in Coconut source)
    assert binEq(found, b) and show(found) == show(b)  #99 (line in Coconut source)
    h = H.histogramUO(b, Just((7, 8)), range(n))  #100 (line in Coconut source)
    assert show(H.readHistogram(tp, int, show(h))) == show(h)  #101 (line in Coconut source)
    assert H.readHistogram(tp, int, show(H.histogram(b, range(n)))).outside == nothing  #102 (line in Coconut source)



@pytest.mark.parametrize("b", [b for _, b in ONE_BY_ONE], ids=NAMES[:10])  #105 (line in Coconut source)
@_coconut_lazy_annotated  #106 (line in Coconut source)
def test_intervals(b) -> None:  #106 (line in Coconut source)
    n, intervals = nBins(b), binsList(b)  #107 (line in Coconut source)
    assert len(intervals) == n and all(  #108 (line in Coconut source)
        (toIndex(b, lo) == i or isinstance(lo, float) and abs(toIndex(b, lo) - i) <= 1  #109 (line in Coconut source)
        for i, (lo, _) in enumerate(intervals)))  #110 (line in Coconut source)
    assert (lowerLimit(b), upperLimit(b)) == (  #112 (line in Coconut source)
        pytest.approx(intervals[0][0]) if isinstance(  #113 (line in Coconut source)
            intervals[0][0], float  #114 (line in Coconut source)
        ) else intervals[0][0],  #115 (line in Coconut source)
        pytest.approx(intervals[-1][1]) if isinstance(  #116 (line in Coconut source)
            intervals[-1][1], float  #117 (line in Coconut source)
        ) else intervals[-1][1])  #118 (line in Coconut source)
    parts = [(i, j) for j in range(n) for i in range(j + 1)]  #120 (line in Coconut source)
    assert all(  #121 (line in Coconut source)
        (binsCenters(sliceBin(i, j, b)) == pytest.approx(binsCenters(b)[i:j + 1])  #122 (line in Coconut source)
        if isinstance(intervals[0][0], float)  #123 (line in Coconut source)
        else binsCenters(sliceBin(i, j, b)) == binsCenters(b)[i:j + 1]  #124 (line in Coconut source)
        for i, j in parts))  #125 (line in Coconut source)
    assert str(raised(lambda: sliceBin(0, n, b))) == "sliceBin: bad slice"  #127 (line in Coconut source)



MERGEABLE = [b for _, b in ONE_BY_ONE if isinstance(b, MergeableBin)]  #130 (line in Coconut source)


@pytest.mark.parametrize("b", MERGEABLE)  #133 (line in Coconut source)
@pytest.mark.parametrize("k", [1, 2, 3, 5, 100])  #134 (line in Coconut source)
@_coconut_lazy_annotated  #135 (line in Coconut source)
def test_merging(b, k: int) -> None:  #135 (line in Coconut source)
    n = nBins(b)  #136 (line in Coconut source)
    size = min(n, k)  #137 (line in Coconut source)
    old = binsList(b)  #138 (line in Coconut source)
    low, high = mergeBins(CutLower(), k, b), mergeBins(CutHigher(), k, b)  #139 (line in Coconut source)
    assert nBins(low) == nBins(high) == n // size  #140 (line in Coconut source)
    def _coconut_lambda_0(off):  #142 (line in Coconut source)
        return [x  #142 (line in Coconut source)
            for i in range(n // size)  #143 (line in Coconut source)
            for x in (old[off + i * size][0], old[off + (i + 1) * size - 1][1])]  #144 (line in Coconut source)

    joined = _coconut_lambda_0  #141 (line in Coconut source)
    def _coconut_lambda_1(c):  #146 (line in Coconut source)
        return [float(x) for ends in binsList(c) for x in ends]  #146 (line in Coconut source)

    flat = _coconut_lambda_1  #146 (line in Coconut source)
    assert flat(low) == pytest.approx([float(x) for x in joined(n % size)])  #147 (line in Coconut source)
    assert flat(high) == pytest.approx([float(x) for x in joined(0)])  #148 (line in Coconut source)
    # (and values stay where they were)
    h = H.histogram(b, [10**i for i in range(n)])  #150 (line in Coconut source)
    for_low = H.rebin(CutLower(), k, (_coconut.operator.add), h)  #151 (line in Coconut source)
    for_high = H.rebinFold(CutHigher(), k, (lambda s, x: s + str(x)[0]), "", h)  #152 (line in Coconut source)
    assert (for_low.bins, H.sum(for_low)) == (  #153 (line in Coconut source)
        low,  #154 (line in Coconut source)
        sum((10**i for i in range(n % size, n))))  #155 (line in Coconut source)
    assert for_high.histData == ("1" * size,) * (n // size)  #157 (line in Coconut source)



def test_making_bins() -> None:  #160 (line in Coconut source)
    assert binI0(3) == binI(0, 2) and binInt(20, 5, 0) == BinInt(0, 5, 4)  #161 (line in Coconut source)
    assert [binsList(binIntN(0, n, 9)) for n in (1, 2, 3)] == [  #162 (line in Coconut source)
        ((0, 9),), ((0, 4), (5, 9)), ((0, 2), (3, 5), (6, 8))]  #163 (line in Coconut source)
    assert binIntN(3, 50, 5) == BinInt(3, 1, 3) == convertBin(BinInt, binI(3, 5))  #165 (line in Coconut source)
    assert binDn(0, 0.5, 2.1) == binD(0, 4, 2) == binDstep(2, -0.5, 4)  #166 (line in Coconut source)
    assert binFn(Fraction(0), Fraction(1, 2), Fraction(2)) == binFstep(  #167 (line in Coconut source)
        Fraction(0), Fraction(1, 2), 4)  #168 (line in Coconut source)
    assert scaleBinD(1, 2, binD(0, 4, 2)) == binD(1, 4, 5) == BinD(1.0, 1.0, 4)  #170 (line in Coconut source)
    assert (  #171 (line in Coconut source)
        scaleBinF(Fraction(1), Fraction(2), binF(Fraction(0), 2, Fraction(1))).base == 1)  #172 (line in Coconut source)
    assert logBinDIncrement(logBinDN(1, 2, 3)) == binSizeN(logBinDN(1, 2, 3), 0) + 1 == 2  #174 (line in Coconut source)
    assert (binSize(binD(0, 4, 2)), binSize(binI(0, 4)), binSizeN(VAR, 1)) == (  #175 (line in Coconut source)
        0.5,  #176 (line in Coconut source)
        1,  #177 (line in Coconut source)
        0.5)  #178 (line in Coconut source)
    assert [  #180 (line in Coconut source)
        str(raised(f))  #181 (line in Coconut source)
        for f in (  #182 (line in Coconut source)
            lambda: binI(1, 0),  #183 (line in Coconut source)
            lambda: binInt(0, 0, 3),  #184 (line in Coconut source)
            lambda: binD(0, 0, 1),  #185 (line in Coconut source)
            lambda: binF(1, 3, 1),  #186 (line in Coconut source)
            lambda: logBinD(-1, 3, 1),  #187 (line in Coconut source)
            lambda: binVar([1, 1]),  #188 (line in Coconut source)
            lambda: mergeBins(CutLower(), 0, binD(0, 1, 1)))  #189 (line in Coconut source)
        ] == [  #191 (line in Coconut source)
        "binI: invalid parameters",  #192 (line in Coconut source)
        "binInt: nonpositive bin size",  #193 (line in Coconut source)
        "binD: nonpositive number of bins",  #194 (line in Coconut source)
        "binF: empty range",  #195 (line in Coconut source)
        "logBinD: interval must not include zero",  #196 (line in Coconut source)
        "binVar: cuts not in ascending order",  #197 (line in Coconut source)
        "mergeBins: non-positive number of bins"]  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_making_bins)  #160 (line in Coconut source)


def test_values_in_no_bin() -> None:  #202 (line in Coconut source)
    outside = [-math.inf, -1e300, math.nan, math.inf, 1e300]  #203 (line in Coconut source)
    def _coconut_lambda_2(b):  #205 (line in Coconut source)
        return [-1 if toIndex(b, x) < 0 else 1 for x in outside if not inRange(b, x)]  #205 (line in Coconut source)

    signs = _coconut_lambda_2  #204 (line in Coconut source)
    assert signs(binD(0, 4, 2)) == signs(logBinD(1, 4, 2)) == [-1, -1, -1, 1, 1]  #207 (line in Coconut source)
    assert signs(binVar([0.0, 1.0])) == [-1, -1, 1, 1, 1]  #208 (line in Coconut source)
    assert [toIndex(logBinD(1, 4, 2), x) for x in (0, -3)] == [-1, -1]  #209 (line in Coconut source)
    # the end of the last bin isn't in it
    assert not inRange(binD(0, 4, 2), 2.0) and not inRange(VAR, 7.0)  #211 (line in Coconut source)
    two = (_coconut_op_U3e_U3c)(binI(0, 2), binI(0, 1))  #212 (line in Coconut source)
    assert [inRange(two, xy) for xy in ((2, 1), (3, 0), (-1, 1), (0, 2), (0, -1))] == [  #213 (line in Coconut source)
        True, False, False, False, False]  #214 (line in Coconut source)
    assert [toIndex(two, xy) < 0 for xy in ((3, 0), (-1, 1), (0, 2), (0, -1))] == [  #216 (line in Coconut source)
        False, False, False, True]  #217 (line in Coconut source)
    # (these are where Haskell's are wrong)
    assert (  #220 (line in Coconut source)
        toIndex(MaybeBin(binI(2, 5)), Just(1))  #221 (line in Coconut source)
        < 0  #222 (line in Coconut source)
        == toIndex(MaybeBin(binI(2, 5)), nothing))  #223 (line in Coconut source)
    assert not inRange(PERMUTED, 5) and not inRange(PERMUTED, -1)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_values_in_no_bin)  #202 (line in Coconut source)


def test_conversions() -> None:  #228 (line in Coconut source)
    tens = binInt(0, 10, 30)  #229 (line in Coconut source)
    assert binsList(convertBin(BinD, tens)) == ((-0.5, 9.5), (9.5, 19.5), (19.5, 29.5))  #230 (line in Coconut source)
    assert convertBin(BinF[Fraction], binI(1, 2)) == BinF(Fraction(1, 2), Fraction(1), 2)  #231 (line in Coconut source)
    assert binsList(convertBin(BinVar, binD(0, 4, 2))) == binsList(binD(0, 4, 2))  #232 (line in Coconut source)
    assert convertBin(Bin2D[BinD, BinI], (_coconut_op_U3e_U3c)(binI(0, 1), binI(0, 1))) == ((_coconut_op_U3e_U3c)(  #233 (line in Coconut source)
        binD(-0.5, 2, 1.5), binI(0, 1)))  #234 (line in Coconut source)
    assert isinstance(raised(lambda: convertBin(BinI, tens)), TypeError)  #236 (line in Coconut source)
    h = H.histogramUO(tens, Just((1, 2)), "abc")  #237 (line in Coconut source)
    assert H.convertBinning(BinD, h) == H.Histogram(  #238 (line in Coconut source)
        convertBin(BinD, tens), Just((1, 2)), ("a", "b", "c"))  #239 (line in Coconut source)
    assert fmapBinX(_coconut_partial(convertBin, BinD), (_coconut_op_U3e_U3c)(binI(0, 1), tens)).binX == binD(-0.5, 2, 1.5)  #241 (line in Coconut source)
    assert "different number" in str(  #242 (line in Coconut source)
        raised(lambda: fmapBinY(lambda _: tens, (_coconut_op_U3e_U3c)(tens, binI(0, 1)))))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_conversions)  #228 (line in Coconut source)


def test_cuts() -> None:  #247 (line in Coconut source)
    assert cuts(addedCut(VAR, 3.0)) == (0.0, 1.5, 2.0, 3.0, 7.0)  #248 (line in Coconut source)
    assert cuts(addedCut(VAR, -1.0))[0] == -1.0 and cuts(addedCut(VAR, 9.0))[-1] == 9.0  #249 (line in Coconut source)
    assert cuts(deleteCut(VAR, 1)) == (0.0, 2.0, 7.0)  #250 (line in Coconut source)
    assert "2 or less" in str(raised(lambda: deleteCut(binVar([1, 2]), 0)))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cuts)  #247 (line in Coconut source)


def test_permutations() -> None:  #254 (line in Coconut source)
    assert [fromIndex(PERMUTED, i) for i in range(5)] == [0, 3, 1, 4, 2]  #255 (line in Coconut source)
    assert permuteByTable(binI(0, 2), [0, 0, 1]) == nothing  #256 (line in Coconut source)
    assert (  #257 (line in Coconut source)
        permuteByTable(binI(0, 2), [0, 1]) == nothing == permuteBin(binI(0, 2), _coconut_partial((_coconut.operator.add), 1)))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_permutations)  #254 (line in Coconut source)


XS = [1, 2, 3, 5, 1, -10, 2, 3, 50, 1, 6, 7, 4, 6, 34, 45, 20, 120, -80]  #262 (line in Coconut source)


def test_the_tutorial() -> None:  #265 (line in Coconut source)
    h = fillBuilder(mkSimple(binD(min(XS), 4, max(XS))), XS)  #266 (line in Coconut source)
    assert show(h) == (  #267 (line in Coconut source)
        "# Histogram\n# Underflows = 0\n# Overflows  = 1\n"  #268 (line in Coconut source)
        + "# BinD\n# Base = -80.0\n# Step = 50.0\n# N    = 4\n"  #269 (line in Coconut source)
        + "-55.0\t1\n-5.0\t13\n45.0\t4\n95.0\t0\n")  #270 (line in Coconut source)
    assert H.asList(h) == [(-55.0, 1), (-5.0, 13), (45.0, 4), (95.0, 0)]  #272 (line in Coconut source)
    assert read(show(h), H.Histogram[BinD, int]) == h  #273 (line in Coconut source)
    assert "parse" in str(raised(lambda: H.readHistogram(BinI, int, show(h))))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_the_tutorial)  #265 (line in Coconut source)


def test_reading_a_file(tmp_path) -> None:  #277 (line in Coconut source)
    # (with spaces rather than tabs, and a comment's worth of blank lines)
    path = tmp_path / "h.txt"  #279 (line in Coconut source)
    path.write_text(  #280 (line in Coconut source)
        "# Histogram\n# Underflows = \n# Overflows  = \n# BinI\n# Low = 1\n# High = 2\n\n1 0.5\n2   1.5\n",  #281 (line in Coconut source)
        encoding="utf-8")  #282 (line in Coconut source)
    assert unIO(H.readFileHistogram(BinI, float, str(path))) == H.histogram(  #284 (line in Coconut source)
        binI(1, 2), [0.5, 1.5])  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reading_a_file)  #277 (line in Coconut source)


DICE = binI(1, 6)  #289 (line in Coconut source)


def test_filling() -> None:  #292 (line in Coconut source)
    gen = random.Random(1)  #293 (line in Coconut source)
    rolls = [(gen.randint(0, 7), gen.randint(1, 6)) for _ in range(500)]  #294 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #295 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #295 (line in Coconut source)
        if TYPE_CHECKING:  #295 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #295 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #295 (line in Coconut source)
            x = _coconut.unmatched  #302 (line in Coconut source)
            y = _coconut.unmatched  #302 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #302 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #295 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #295 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #295 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #295 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #295 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #295 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #295 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_0[1]  #295 (line in Coconut source)
        if _coconut_match_kwargs:  #295 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #295 (line in Coconut source)
        x = _coconut_match_set_name_x  #295 (line in Coconut source)
        y = _coconut_match_set_name_y  #295 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #295 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #295 (line in Coconut source)
        return (x, str(y))  #302 (line in Coconut source)

    found = T.cast(T.Any, fillBuilder(  #295 (line in Coconut source)
        joinHBuilder({  #296 (line in Coconut source)
            "first": (_coconut_op_U3c_U3c_U2d)(mkSimple(DICE), _coconut.operator.itemgetter((0))),  #297 (line in Coconut source)
            "both": mkSimple((_coconut_op_U3e_U3c)(DICE, DICE)),  #298 (line in Coconut source)
            "high": (_coconut_op_U3c_U3c_U2d)((_coconut_op_U3c_U3c_U3f)(mkSimple(DICE), (_coconut_complex_partial(_coconut.operator.gt, {1: 3}, 2, ()))), _coconut.operator.itemgetter((1))),  #299 (line in Coconut source)
            "sums": mkWeighted(DICE),  #300 (line in Coconut source)
            "lists": mkFoldBuilder(DICE, T.cast(T.Any, ()), lambda ys, y: (*ys, y)),  #301 (line in Coconut source)
            "strs": (_coconut_op_U3c_U3c_U2d)(mkMonoidal(DICE, ""), (_coconut_lambda_3)),  #302 (line in Coconut source)
            "each": (_coconut_op_U3c_U3c_U2d_U7c)(mkSimple(DICE), list),  #303 (line in Coconut source)
            "count": mkFolder(0, lambda _, n: n + 1),  #304 (line in Coconut source)
            "total": (_coconut_op_U3c_U3c_U2d)((_coconut_op_U2d_U3c_U3c)(H.sum, mkSimple(DICE)), _coconut.operator.itemgetter((1))),  #305 (line in Coconut source)
            "twice": (_coconut_op_U3c_U3c_U2d_U24)(mkSimple(DICE), _coconut_partial(modifyIn, _coconut.operator.itemgetter((0))))}),  #306 (line in Coconut source)
        rolls))  #308 (line in Coconut source)
    by = [[y for x, y in rolls if x == k] for k in range(8)]  #310 (line in Coconut source)
    assert found["first"] == found["twice"] == H.Histogram(  #311 (line in Coconut source)
        DICE, Just((len(by[0]), len(by[7]))), tuple(map(len, by[1:7])))  #312 (line in Coconut source)
    assert all(  #314 (line in Coconut source)
        (H.atV(found["both"], (x, y)) == rolls.count((x, y))  #315 (line in Coconut source)
        for x in range(1, 7)  #316 (line in Coconut source)
        for y in range(1, 7)))  #317 (line in Coconut source)
    seconds = [y for _, y in rolls]  #319 (line in Coconut source)
    assert found["high"].histData == (0, 0, 0, *(seconds.count(y) for y in (4, 5, 6)))  #320 (line in Coconut source)
    assert found["sums"].histData == tuple(map(sum, by[1:7]))  #321 (line in Coconut source)
    assert found["lists"].histData == tuple(map(tuple, by[1:7]))  #322 (line in Coconut source)
    assert found["strs"].histData == tuple(("".join(map(str, ys)) for ys in by[1:7]))  #323 (line in Coconut source)
    assert H.sum(found["each"]) == sum((1 <= z <= 6 for xy in rolls for z in xy))  #324 (line in Coconut source)
    assert found["count"] == found["total"] == 500  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filling)  #292 (line in Coconut source)


def test_builders_are_applicative() -> None:  #328 (line in Coconut source)
    evens, size = (_coconut_op_U3c_U3c_U3f)(mkSimple(DICE), (lambda x: x % 2 == 0)), mkFolder(0, lambda _, n: n + 1)  #329 (line in Coconut source)
    both = (_coconut_op_U2d_U3c_U3c)((lambda h: lambda n: (H.sum(h), n)), evens)  #330 (line in Coconut source)
    assert fillBuilder(both.__ap__(size), range(1, 7)) == (3, 6)  #331 (line in Coconut source)
    lists = mkFolder([], lambda x, xs: [*xs, x])  #332 (line in Coconut source)
    assert fillBuilder((_coconut_op_U3c_U3e)(lists, lists), [1, 2]) == [1, 2, 1, 2]  #333 (line in Coconut source)
    assert fillBuilder((_coconut_op_U3c_U3e)(mempty, lists), [1, 2]) == [1, 2]  #334 (line in Coconut source)
    assert fillBuilder(HBuilder.__pure__(3), [1, 2]) == 3  #335 (line in Coconut source)
    # a builder can be used again, and begins again
    assert [fillBuilder(size, xs) for xs in ("ab", "", Just(1))] == [2, 0, 1]  #337 (line in Coconut source)
    assert fillBuilder(joinHBuilder([size,] * 5000), "ab") == [2,] * 5000  #338 (line in Coconut source)
    assert fillBuilder(  #339 (line in Coconut source)
        treeHBuilder([ident, _coconut_partial(addCut, _coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), _coconut_partial(modifyOut, str)], size), [1, 2, 3]  #340 (line in Coconut source)
        ) == [3, 2, "3"]  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_builders_are_applicative)  #328 (line in Coconut source)


def test_builders_in_io() -> None:  #344 (line in Coconut source)
    @do  #345 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #346 (line in Coconut source)
    async def program() -> IO[T.Any]:  #346 (line in Coconut source)
        h = await toHBuilderIO(joinHBuilder([mkSimple(DICE), (_coconut_op_U3c_U3c_U3f)(mkSimple(DICE), (_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ())))]))  #347 (line in Coconut source)
        twice = (_coconut_op_U3c_U3c_U2d)(h, (_coconut_complex_partial(_coconut.operator.floordiv, {1: 2}, 2, ())))  #348 (line in Coconut source)
        await mapM_(_coconut_partial(feedOne, h), [1, 2, 3])  #349 (line in Coconut source)
        before = await freezeHBuilderM(h)  #350 (line in Coconut source)
        await mapM_(_coconut_partial(feedOne, twice), [12, 13, 2])  #351 (line in Coconut source)
        await feedOne((_coconut_op_U3c_U3c_U2d_U7c)(h, _coconut_partial(ident, )), [5, 5])  #352 (line in Coconut source)
        await feedOne((_coconut_op_U3c_U3c_U3f)(h, (_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ()))), 1)  #353 (line in Coconut source)
        return pure((before, await freezeHBuilderM(h)))  #354 (line in Coconut source)


    before, after = unIO(program())  #356 (line in Coconut source)
    assert [h.histData for h in before] == [(1, 1, 1, 0, 0, 0), (0, 0, 1, 0, 0, 0)]  #357 (line in Coconut source)
    assert [h.histData for h in after] == [(2, 1, 1, 0, 2, 2), (0, 0, 1, 0, 2, 2)]  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_builders_in_io)  #344 (line in Coconut source)


def test_builders_in_any_monad() -> None:  #361 (line in Coconut source)
    add = mkStatefulBuilder(lambda x: State.modify(_coconut_partial((_coconut.operator.add), x)), State.get)  #362 (line in Coconut source)
    both = joinHBuilderM([add, (_coconut_op_U2d_U3c_U3c)(str, add)])  #363 (line in Coconut source)
    fed = (seqM)(mapM_(_coconut_partial(feedOne, both), [1, 2, 3]), freezeHBuilderM(both))  #364 (line in Coconut source)
    assert State.runState(fed, 0) == ([12, "12"], 12)  #365 (line in Coconut source)
    tree = treeHBuilderM([ident, _coconut_partial(modifyIn, _coconut_partial((_coconut.operator.mul), 10))], add)  #366 (line in Coconut source)
    assert State.execState(feedOne(tree, 1), 0) == 11  #367 (line in Coconut source)
    assert State.evalState(freezeHBuilderM((_coconut_op_U3c_U3e)(add, mempty)), (1,)) == (1,)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_builders_in_any_monad)  #361 (line in Coconut source)


def test_filling_by_hand() -> None:  #371 (line in Coconut source)
    @do  #372 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #373 (line in Coconut source)
    async def program() -> IO[T.Any]:  #373 (line in Coconut source)
        h = await newMHistogram(0, binI(0, 2))  #374 (line in Coconut source)
        await mapM_(lambda x: fill(h, x, (_coconut.operator.add), x + 10), [0, 1, 1, 5, -1])  #375 (line in Coconut source)
        found = await freezeHist(h)  #376 (line in Coconut source)
        await fill(h, 0, max, 99)  #377 (line in Coconut source)
        return pure((found, await freezeHist(h)))  #378 (line in Coconut source)


    found, later = unIO(program())  #380 (line in Coconut source)
    assert found == H.Histogram(binI(0, 2), Just((9, 15)), (10, 22, 0))  #381 (line in Coconut source)
    assert later.histData == (99, 22, 0)  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filling_by_hand)  #371 (line in Coconut source)


def test_changing_histograms() -> None:  #385 (line in Coconut source)
    h = H.histogramUO(binD(0, 4, 4), Just((8, 9)), [3, 1, 4, 1])  #386 (line in Coconut source)
    assert (H.underflows(h), H.overflows(h)) == (Just(8), Just(9))  #387 (line in Coconut source)
    assert H.map(str, h) == fmap(str, h) == H.Histogram(  #388 (line in Coconut source)
        h.bins, Just(("8", "9")), ("3", "1", "4", "1"))  #389 (line in Coconut source)
    assert H.bmap((_coconut.operator.add), h) == H.histogram(h.bins, [3.5, 2.5, 6.5, 4.5])  #391 (line in Coconut source)
    assert H.mapData(reversed, h).histData == (1, 4, 1, 3)  #392 (line in Coconut source)
    assert H.zip((_coconut_comma_op), h, h).outside == Just(((8, 8), (9, 9)))  #393 (line in Coconut source)
    near = H.histogram(binD(1e-14, 4, 4), [1, 1, 1, 1])  #394 (line in Coconut source)
    assert H.zip((_coconut.operator.add), h, near) == H.histogram(h.bins, [4, 2, 5, 2])  #395 (line in Coconut source)
    other = H.histogram(binD(0, 4, 5), [1, 1, 1, 1])  #396 (line in Coconut source)
    assert H.zipSafe((_coconut.operator.add), h, other) == nothing  #397 (line in Coconut source)
    assert "bins are different" in str(raised(lambda: H.zip((_coconut.operator.add), h, other)))  #398 (line in Coconut source)
    assert H.foldl((_coconut_minus), 0, h) == -9 == -H.sum(h)  #399 (line in Coconut source)
    assert H.bfoldl(lambda s, x, y: s + x * y, 0, h) == 1.5 + 1.5 + 10 + 3.5  #400 (line in Coconut source)
    assert (H.minimum(h), H.minIndex(h), H.minBin(h)) == (1, 1, 1.5)  #401 (line in Coconut source)
    assert (H.maximum(h), H.maxIndex(h), H.maxBin(h)) == (4, 2, 2.5)  #402 (line in Coconut source)
    assert [H.at(h, i) for i in (H.First(), H.Last(), H.Value(2.2), H.Index(1))] == [  #403 (line in Coconut source)
        3,  #404 (line in Coconut source)
        1,  #405 (line in Coconut source)
        4,  #406 (line in Coconut source)
        1]  #407 (line in Coconut source)
    assert "out of bounds (4, 4)" in str(raised(lambda: H.atV(h, 4.0)))  #409 (line in Coconut source)
    assert H.slice(H.Value(1.2), H.Last(), h) == H.histogram(binD(1, 3, 4), [1, 4, 1])  #410 (line in Coconut source)
    assert H.slice(H.Index(-5), H.Index(0), h) == H.histogram(binD(0, 1, 1), [3,])  #411 (line in Coconut source)
    assert "doesn't match" in str(raised(lambda: H.histogram(h.bins, [1,])))  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_changing_histograms)  #385 (line in Coconut source)


def test_two_dimensions() -> None:  #415 (line in Coconut source)
    b = (_coconut_op_U3e_U3c)(binI(0, 2), binInt(0, 10, 20))  #416 (line in Coconut source)
    h = H.histogram(b, ["00", "10", "20", "01", "11", "21"])  #417 (line in Coconut source)
    assert (nBins2D(b), toIndex2D(b, 4)) == ((3, 2), (1, 1))  #418 (line in Coconut source)
    assert H.atV(h, (2, 15)) == "21"  #419 (line in Coconut source)
    assert H.sliceAlongX(h, H.Value(13)) == H.histogram(b.binX, ["01", "11", "21"])  #420 (line in Coconut source)
    assert H.sliceAlongY(h, H.Last()) == H.histogram(b.binY, ["20", "21"])  #421 (line in Coconut source)
    assert "bad index" in str(raised(lambda: H.sliceAlongY(h, H.Value(3))))  #422 (line in Coconut source)
    assert [(y, k.histData[0]) for y, k in H.listSlicesAlongX(h)] == [  #423 (line in Coconut source)
        (0, "00"),  #424 (line in Coconut source)
        (10, "01")]  #425 (line in Coconut source)
    assert [x for x, _ in H.listSlicesAlongY(h)] == [0, 1, 2]  #427 (line in Coconut source)
    def _coconut_lambda_4(k):  #428 (line in Coconut source)
        return "".join(k.histData)  #428 (line in Coconut source)

    joined = _coconut_lambda_4  #428 (line in Coconut source)
    assert H.reduceX(joined, h) == H.histogram(b.binY, ["001020", "011121"])  #429 (line in Coconut source)
    assert H.reduceY(joined, h) == H.histogram(b.binX, ["0001", "1011", "2021"])  #430 (line in Coconut source)
    assert H.breduceY(lambda x, k: x + len(k.histData), h).histData == (2, 3, 4)  #431 (line in Coconut source)
    less = _coconut_partial(H.slice, H.Index(1), H.Last())  #432 (line in Coconut source)
    assert H.liftX(less, h) == H.histogram((_coconut_op_U3e_U3c)(  #433 (line in Coconut source)
        binI(1, 2), b.binY), ["10", "20", "11", "21"])  #434 (line in Coconut source)
    assert H.liftY(less, h) == H.histogram((_coconut_op_U3e_U3c)(  #436 (line in Coconut source)
        b.binX, binInt(10, 10, 20)), ["01", "11", "21"])  #437 (line in Coconut source)
    assert H.liftX(ident, h) == h == H.liftY(ident, h)  #439 (line in Coconut source)
    @_coconut_tco  #440 (line in Coconut source)
    def _coconut_lambda_5(k):  #440 (line in Coconut source)
        return _coconut_tail_call_of(H.slice)(H.First(), H.Index(int(k.histData[0][1])), k)  #440 (line in Coconut source)

    uneven = _coconut_lambda_5  #440 (line in Coconut source)
    assert "different bins" in str(raised(lambda: H.liftX(uneven, h)))  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_two_dimensions)  #415 (line in Coconut source)


def test_maybe_bins() -> None:  #444 (line in Coconut source)
    b = MaybeBin(binI(1, 3))  #445 (line in Coconut source)
    h = fillBuilder(mkSimple(b), [nothing, Just(1), Just(3), Just(0), nothing, Just(9)])  #446 (line in Coconut source)
    assert h == H.Histogram(b, Just((1, 1)), (2, 1, 0, 1))  #447 (line in Coconut source)
    assert binsCenters(b) == (nothing, Just(1), Just(2), Just(3))  #448 (line in Coconut source)
    assert fromMaybeBin(h) == H.Histogram(binI(1, 3), Just((1, 1)), (1, 0, 1))  #449 (line in Coconut source)
    assert H.readHistogram(MaybeBin[BinI], int, show(h)) == h  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_maybe_bins)  #444 (line in Coconut source)


@pytest.mark.parametrize("name", ["bins", "logs", "histograms"])  #453 (line in Coconut source)
@_coconut_lazy_annotated  #454 (line in Coconut source)
def test_laws(name: str) -> None:  #454 (line in Coconut source)
    def bins(i: BinI, j: BinInt, d: BinD, v: BinVar[float]) -> bool:  #455 (line in Coconut source)
        return all(  #455 (line in Coconut source)
            ([toIndex(b, x) for x in binsCenters(b)] == [*range(nBins(b)),]  #456 (line in Coconut source)
            for b in T.cast(T.Any, (i, j, d)))) and len(binsList(v)) == nBins(v)  #457 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(bins, None, lambda: {"BinI": lambda: BinI, "BinInt": lambda: BinInt, "BinD": lambda: BinD, "BinVar": lambda: BinVar, "float": lambda: float, "bool": lambda: bool})  #455 (line in Coconut source)


    @_coconut_tco  #460 (line in Coconut source)
    def logs(b: LogBinD) -> bool:  #460 (line in Coconut source)
        return _coconut_tail_call_of(all)(  #460 (line in Coconut source)
            (abs(toIndex(b, x) - i) <= 1 for i, x in enumerate(binsCenters(b))))  #461 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(logs, None, lambda: {"LogBinD": lambda: LogBinD, "bool": lambda: bool})  #460 (line in Coconut source)


    def histograms(h: H.Histogram[BinI, int]) -> bool:  #464 (line in Coconut source)
        return (read(show(h), H.Histogram[BinI, int]) == h and fmap(ident, h) == h)  #465 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(histograms, None, lambda: {"H": lambda: H, "BinI": lambda: BinI, "int": lambda: int, "bool": lambda: bool})  #464 (line in Coconut source)


    law = {"bins": bins, "logs": logs, "histograms": histograms}[name]  #468 (line in Coconut source)
    assert isSuccess(  #469 (line in Coconut source)
        unIO(quickCheckWithResult(stdArgs._replace(chatty=False), law)))  #470 (line in Coconut source)
