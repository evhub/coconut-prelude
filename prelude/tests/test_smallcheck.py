#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb5272a21

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_smallcheck.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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

if TYPE_CHECKING:  #1 (line in Coconut source)
    import typing as T  #1 (line in Coconut source)
else:  #1 (line in Coconut source)
    try:  #1 (line in Coconut source)
        T = _coconut.typing  #1 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #1 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #1 (line in Coconut source)
from fractions import Fraction  #2 (line in Coconut source)

import pytest  #4 (line in Coconut source)

from prelude import Either  #6 (line in Coconut source)
from prelude import Just  #6 (line in Coconut source)
from prelude import Left  #6 (line in Coconut source)
from prelude import Maybe  #6 (line in Coconut source)
from prelude import Right  #6 (line in Coconut source)
from prelude import fmap  #6 (line in Coconut source)
from prelude import bind  #6 (line in Coconut source)
from prelude import nothing  #6 (line in Coconut source)
from prelude import seqM  #6 (line in Coconut source)
from prelude import show  #6 (line in Coconut source)
from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.io import unIO  #7 (line in Coconut source)
from prelude.Control.Monad.Logic import ifte  #8 (line in Coconut source)
from prelude.Control.Monad.Logic import interleave  #8 (line in Coconut source)
from prelude.Control.Monad.Logic import lnot  #8 (line in Coconut source)
from prelude.Control.Monad.Logic import msplit  #8 (line in Coconut source)
from prelude.Control.Monad.Logic import once  #8 (line in Coconut source)
from prelude.Data.Int import Int8  #9 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty as ListNonEmpty  #10 (line in Coconut source)
from prelude.Data.Void import Void  #11 (line in Coconut source)
from prelude.Data.Word import Word8  #12 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #13 (line in Coconut source)
from prelude.Test.SmallCheck import Property  #14 (line in Coconut source)
from prelude.Test.SmallCheck import assertProperty  #14 (line in Coconut source)
from prelude.Test.SmallCheck import changeDepth  #14 (line in Coconut source)
from prelude.Test.SmallCheck import changeDepth1  #14 (line in Coconut source)
from prelude.Test.SmallCheck import exists  #14 (line in Coconut source)
from prelude.Test.SmallCheck import existsUnique  #14 (line in Coconut source)
from prelude.Test.SmallCheck import forAll  #14 (line in Coconut source)
from prelude.Test.SmallCheck import over  #14 (line in Coconut source)
from prelude.Test.SmallCheck import smallCheck  #14 (line in Coconut source)
from prelude.Test.SmallCheck import _coconut_op_U3d_U3d_U3e  #14 (line in Coconut source)
from prelude.System.Environment import withArgs  #26 (line in Coconut source)
from prelude.Test.Hspec import describe  #27 (line in Coconut source)
from prelude.Test.Hspec import hspec  #27 (line in Coconut source)
from prelude.Test.Hspec import it  #27 (line in Coconut source)
from prelude.Test.SmallCheck.Drivers import CounterExample  #28 (line in Coconut source)
from prelude.Test.SmallCheck.Drivers import NotExist  #28 (line in Coconut source)
from prelude.Test.SmallCheck.Drivers import PropertyFalse  #28 (line in Coconut source)
from prelude.Test.SmallCheck.Drivers import ppFailure  #28 (line in Coconut source)
from prelude.Test.SmallCheck.Drivers import smallCheckM  #28 (line in Coconut source)
import prelude.Test.Tasty.SmallCheck as SC  #31 (line in Coconut source)
from prelude.tests.helpers import raised  #32 (line in Coconut source)
from prelude.tests.test_tasty import run_main  #33 (line in Coconut source)
from prelude.Test.SmallCheck.Series import Char  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import NonEmpty  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import NonNegative  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import Positive  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import Series  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import alts1  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import cons  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import cons0  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import constM  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import coseries  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import decDepth  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import generate  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import getDepth  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import limit  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import list as valuesOf  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import listM  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import listSeries  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import localDepth  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import series  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import suchThat  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import _coconut_op_U3c_U7e_U3e  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import _coconut_op_U3e_U3c  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import _coconut_op_U3e_U3e_U2d  #34 (line in Coconut source)


class _coconut_union_Shape(_coconut.union_base):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    if TYPE_CHECKING:  #53 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Dot], _coconut.typing.Type[Box], _coconut.typing.Type[Pair]], ...]]'  #53 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #53 (line in Coconut source)
    else:  #53 (line in Coconut source)
        _coconut_union_variants = ('Dot', 'Box', 'Pair')  #53 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Shape = _coconut.class_named(_coconut_py_str('Shape'))(_coconut_union_Shape)  #53 (line in Coconut source)
class Dot(_coconut_union_Shape, _coconut.collections.namedtuple("Dot", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class Box(_coconut_union_Shape, _coconut.NamedTuple("Box", [("size", 'int')]), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('size',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        size: int  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #55 (line in Coconut source)
class Pair(_coconut_union_Shape, _coconut.NamedTuple("Pair", [("left", 'Shape'), ("right", 'Shape')]), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('left', 'right')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        left: Shape  #56 (line in Coconut source)
        right: Shape  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #56 (line in Coconut source)


if TYPE_CHECKING:  #53 (line in Coconut source)
    Shape = Dot | Box | Pair  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Dot, Box, Pair)  #53 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #53 (line in Coconut source)
    Shape = _coconut_union_Shape  #53 (line in Coconut source)

class Even(_coconut.NamedTuple("Even", [("n", 'int')])):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('n',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        n: int  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)

    @staticmethod  #60 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    def __series__() -> Series[Even]:  #61 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda n: Even(2 * n), series(int))  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #61 (line in Coconut source)

if TYPE_CHECKING:  #64 (line in Coconut source)
    Bools = _coconut.TypeAliasType("Bools", 'T.List[bool]')  # type: _coconut.typing.TypeAlias  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    Bools = _coconut_type_alias('Bools', 'T.List[bool]', _coconut.globals())  #64 (line in Coconut source)



@pytest.mark.parametrize("depth, tp, expected", [  #67 (line in Coconut source)
    (0, int, [0,]),  #68 (line in Coconut source)
    (2, int, [0, 1, -1, 2, -2]),  #69 (line in Coconut source)
    (2, Natural, [0, 1, 2]),  #70 (line in Coconut source)
    (2, Word8, [0, 1, 2]),  #71 (line in Coconut source)
    (1, Int8, [0, 1, -1]),  #72 (line in Coconut source)
    (0, bool, []),  #73 (line in Coconut source)
    (1, bool, [True, False]),  #74 (line in Coconut source)
    (5, None, [None,]),  #75 (line in Coconut source)
    (2, Char, ["a", "b", "c"]),  #76 (line in Coconut source)
    (2, str, ["", "a", "b"]),  #77 (line in Coconut source)
    (2, Bools, [[], [True,], [False,]]), (  #78 (line in Coconut source)
        3,  #80 (line in Coconut source)
        Bools, [[],  #81 (line in Coconut source)
            [True,], [False,],  #84 (line in Coconut source)
            [True, True],  #86 (line in Coconut source)
            [False, True],  #87 (line in Coconut source)
            [True, False],  #88 (line in Coconut source)
            [False, False]]),  #89 (line in Coconut source)
    (2, T.Tuple[bool, ...], [(), (True,), (False,)]), (  #92 (line in Coconut source)
        2,  #94 (line in Coconut source)
        T.Tuple[int, bool],  #95 (line in Coconut source)
        [(0, True), (1, True), (0, False), (-1, True), (1, False), (-1, False)]),  #96 (line in Coconut source)
    (2, Maybe[int], [nothing, Just(0), Just(1), Just(-1)]),  #98 (line in Coconut source)
    (2, Either[bool, int], [Left(True), Right(0), Left(False), Right(1), Right(-1)]),  #99 (line in Coconut source)
    (2, T.Optional[bool], [True, None, False]), (  #100 (line in Coconut source)
        3,  #102 (line in Coconut source)
        T.FrozenSet[bool],  #103 (line in Coconut source)
        [frozenset(), frozenset([True,]), frozenset([False,]), frozenset([True, False])]), (  #104 (line in Coconut source)
        3,  #107 (line in Coconut source)
        T.Mapping[bool, int],  #108 (line in Coconut source)
        [{}, {True: 0}, {False: 0}, {True: 1}, {False: 1}, {True: -1}, {False: -1}]),  #109 (line in Coconut source)
    (3, float, [0.0, 1.0, -1.0, 2.0, 0.5, -2.0, 4.0, 0.25, -0.5, -4.0, -0.25]),  #111 (line in Coconut source)
    (2, Fraction, [0, 1, -1]),  #112 (line in Coconut source)
    (2, Positive[int], [Positive(1), Positive(2)]),  #113 (line in Coconut source)
    (1, NonNegative[int], [NonNegative(0), NonNegative(1)]),  #114 (line in Coconut source)
    (2, NonEmpty[bool], [NonEmpty([True,]), NonEmpty([False,])]),  #115 (line in Coconut source)
    (2, ListNonEmpty[bool], [ListNonEmpty(True, ()), ListNonEmpty(False, ())]),  #116 (line in Coconut source)
    (3, Void, []),  #117 (line in Coconut source)
    (1, Even, [Even(0), Even(2), Even(-2)])])  #118 (line in Coconut source)
def test_values(depth: int, tp: T.Any, expected: T.List[T.Any]) -> None:  #120 (line in Coconut source)
    found = listSeries(depth, tp)  #121 (line in Coconut source)
    assert found == expected, TYPE_CHECKING or _coconut_assert_msg('found == expected', 'found', found, 'expected', expected)  #122 (line in Coconut source)
    assert list(map(type, found)) == list(map(type, expected)) or tp in (  #123 (line in Coconut source)
        Natural, Word8, Int8, Fraction, T.Mapping[bool, int])  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_values)  #67 (line in Coconut source)


def test_recursive() -> None:  #128 (line in Coconut source)
    shapes = listSeries(3, Shape)  #129 (line in Coconut source)
    assert shapes[:3] == [Dot(), Box(0), Pair(Dot(), Dot())]  #130 (line in Coconut source)
    assert len(shapes) == len(set(shapes))  #131 (line in Coconut source)
    # Dot, Box of -2 to 2, and pairs of the shapes up to depth 2
    smaller = listSeries(2, Shape)  #133 (line in Coconut source)
    assert set(shapes) == {  #134 (line in Coconut source)
        Dot(), *map(Box, range(-2, 3)), *(Pair(a, b) for a in smaller for b in smaller)}  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recursive)  #128 (line in Coconut source)


@pytest.mark.parametrize("depth, tp, size, xs", [  #139 (line in Coconut source)
    (2, bool, 4, [True, False]),  #140 (line in Coconut source)
    (3, Maybe[bool], 8, [Just(True), Just(False), nothing]),  #141 (line in Coconut source)
    # (at depth 1, only whether the second element is there matters)
    (1, Bools, 2**5, listSeries(3, Bools)),  #143 (line in Coconut source)
    # (at depth 2, all numbers from 3 on are the same)
    (2, int, 2**7, range(-4, 5)),  #145 (line in Coconut source)
    (3, T.Tuple[bool, bool], 16, [(a, b) for a in (True, False) for b in (True, False)]),  #146 (line in Coconut source)
    (1, Shape, None, [Dot(), Box(0), Box(1), Pair(Dot(), Box(1))]),  #147 (line in Coconut source)
    (2, str, None, ["", "a", "b", "ab"]),  #148 (line in Coconut source)
    (2, float, None, [0.0, 1.0, 0.5]),  #149 (line in Coconut source)
    (2, T.Optional[int], None, [None, 0, 1]),  #150 (line in Coconut source)
    (2, T.FrozenSet[bool], None, [frozenset(), frozenset([True,])])])  #151 (line in Coconut source)
def test_functions(depth: int, tp: T.Any, size: _coconut.typing.Optional[int], xs: _coconut.typing.Iterable[T.Any]) -> None:  #153 (line in Coconut source)
    functions = valuesOf(  #154 (line in Coconut source)
        depth, limit(150, series(T.cast(T.Any, T.Callable)[[tp,], bool])))  #155 (line in Coconut source)
    tables = {tuple((func(x) for x in xs)) for func in functions}  #157 (line in Coconut source)
    # (each function is there only once)
    assert size is None or len(functions) == len(tables) == size  #159 (line in Coconut source)
    assert len(tables) > 1 and all(  #160 (line in Coconut source)
        ((isinstance)(result, bool) for table in tables for result in table))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functions)  #139 (line in Coconut source)


def test_functions_of_functions() -> None:  #165 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool, bool], bool]  #166 (line in Coconut source)
    assert (  #166 (line in Coconut source)
        len({  #167 (line in Coconut source)
                (f(True, True), f(True, False), f(False, True), f(False, False))  #169 (line in Coconut source)
                for f in listSeries(2, _coconut.Annotated['_coconut.typing.Callable[[bool, bool], bool]', _coconut_type_expr_0])})  #170 (line in Coconut source)
        == 16)  #173 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[_coconut.typing.Callable[[bool], bool]], bool]  #175 (line in Coconut source)
    assert (  #175 (line in Coconut source)
        len({  #176 (line in Coconut source)
                tuple((h(f) for f in ((_coconut.operator.not_), ident)))  #178 (line in Coconut source)
                for h in listSeries(2, _coconut.Annotated['_coconut.typing.Callable[[_coconut.typing.Callable[[bool], bool]], bool]', _coconut_type_expr_1])})  #179 (line in Coconut source)
        == 4)  #182 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[], bool]  #184 (line in Coconut source)
    assert [f() for f in listSeries(1, _coconut.Annotated['_coconut.typing.Callable[[], bool]', _coconut_type_expr_2])] == [True, False]  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functions_of_functions)  #165 (line in Coconut source)


def test_show_function() -> None:  #187 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool], bool]  #188 (line in Coconut source)
    assert (list)((map)(show, listSeries(1, _coconut.Annotated['_coconut.typing.Callable[[bool], bool]', _coconut_type_expr_3]))) == [  #188 (line in Coconut source)
        "{True->True;False->True}",  #189 (line in Coconut source)
        "{True->False;False->True}",  #190 (line in Coconut source)
        "{True->True;False->False}",  #191 (line in Coconut source)
        "{True->False;False->False}"]  #192 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool, int], int]  #194 (line in Coconut source)
    assert show(listSeries(1, _coconut.Annotated['_coconut.typing.Callable[[bool, int], int]', _coconut_type_expr_4])[0]) == (  #194 (line in Coconut source)
        "True->\n  {0->0;1->0;-1->0;2->0;-2->0;3->0;-3->0}\nFalse->\n  {0->0;1->0;-1->0;2->0;-2->0;3->0;-3->0}\n")  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show_function)  #187 (line in Coconut source)


def test_series() -> None:  #199 (line in Coconut source)
    small = generate(lambda d: range(d))  #200 (line in Coconut source)
    assert valuesOf(3, small) == [0, 1, 2]  #201 (line in Coconut source)
    assert valuesOf(3, getDepth) == [3,]  #202 (line in Coconut source)
    assert valuesOf(3, localDepth((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), small)) == [0, 1, 2, 3]  #203 (line in Coconut source)
    assert valuesOf(3, decDepth(small)) == [0, 1]  #204 (line in Coconut source)
    assert valuesOf(0, decDepth(small)) == []  #205 (line in Coconut source)
    assert valuesOf(3, limit(2, small)) == [0, 1]  #206 (line in Coconut source)
    assert valuesOf(4, suchThat(small, lambda n: n % 2 == 1)) == [1, 3]  #207 (line in Coconut source)
    assert valuesOf(2, small | generate(lambda _: "ab")) == [0, "a", 1, "b"]  #208 (line in Coconut source)
    assert valuesOf(2, (_coconut_op_U3e_U3c)(small, small)) == [(0, 0), (1, 0), (0, 1), (1, 1)]  #209 (line in Coconut source)
    assert valuesOf(2, (_coconut_op_U3c_U7e_U3e)(((fmap)(lambda x: lambda y: (x, y), small)), small)) == [  #210 (line in Coconut source)
        (0, 0), (1, 0), (0, 1), (1, 1)]  #211 (line in Coconut source)
    assert valuesOf(2, (_coconut_op_U3e_U3e_U2d)(small, (lambda x: generate(lambda _: [x, x + 10])))) == [0, 1, 10, 11]  #213 (line in Coconut source)
    assert valuesOf(2, cons0("x") | cons(Box, int)) == ["x", Box(0), Box(1), Box(-1)]  #214 (line in Coconut source)
    assert [f(5) for f in valuesOf(1, constM(small))] == [0,]  #215 (line in Coconut source)
    assert [f(True) for f in valuesOf(1, alts1(series(bool), bool))] == [  #216 (line in Coconut source)
        True, False, True, False]  #217 (line in Coconut source)
    assert [f(False) for f in valuesOf(1, coseries(bool, series(bool)))] == [  #219 (line in Coconut source)
        True, True, False, False]  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_series)  #199 (line in Coconut source)


def test_logic() -> None:  #224 (line in Coconut source)
    # (Logic's functions also work on a Series)
    small = generate(lambda d: range(d))  #226 (line in Coconut source)
    assert valuesOf(2, interleave(small, small)) == [0, 0, 1, 1]  #227 (line in Coconut source)
    assert valuesOf(2, once(small)) == [0,]  #228 (line in Coconut source)
    assert valuesOf(2, lnot(small)) == []  #229 (line in Coconut source)
    assert valuesOf(0, lnot(small)) == [(),]  #230 (line in Coconut source)
    assert [(valuesOf)(d, ifte(small, lambda _: small, series(None))) for d in (0, 2)] == [  #231 (line in Coconut source)
        [None,], [0, 1, 0, 1]]  #232 (line in Coconut source)
    assert [split.x[0] for split in valuesOf(2, msplit(small))] == [0,]  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logic)  #224 (line in Coconut source)


def test_actions() -> None:  #237 (line in Coconut source)
    ran: T.List[int] = []  #238 (line in Coconut source)
    s = (bind)(series(int), lambda n: Series.__liftIO__(IO(lambda: (n if (__coconut_none_coalesce_0__ := ran.append(n)) is None else __coconut_none_coalesce_0__))))  #239 (line in Coconut source)
    assert unIO(listM(1, s)) == [0, 1, -1] == ran  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_actions)  #237 (line in Coconut source)


def reversing(xs: T.List[bool]) -> bool:  #243 (line in Coconut source)
    return xs[::-1][::-1] == xs  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reversing)  #243 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _successor(n: int) -> Property:  #246 (line in Coconut source)
    def _coconut_lambda_0(m: int):  #246 (line in Coconut source)
        return m == n + 1  #246 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  #246 (line in Coconut source)



    return _coconut_tail_call_of(exists)(_coconut_lambda_0)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_successor)  #246 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def _division(n: int) -> Property:  #249 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3d_U3d_U3e))((n != 0), (lambda: 7 // n * n + 7 % n == 7))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_division)  #249 (line in Coconut source)


def _division_unguarded(n: int) -> bool:  #252 (line in Coconut source)
    return 7 // n * n + 7 % n == 7  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_division_unguarded)  #252 (line in Coconut source)


def _coconut_lambda_1(n: int):  #255 (line in Coconut source)
    return n < 3  #255 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1)  #255 (line in Coconut source)



def _coconut_lambda_2(a: int, b: int):  #262 (line in Coconut source)
    return a + b < 5  #262 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2)  #255 (line in Coconut source)



def _coconut_lambda_3(n: int):  #265 (line in Coconut source)
    return n == 3  #265 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3)  #255 (line in Coconut source)



def _coconut_lambda_4(n: int):  #255 (line in Coconut source)
    return n == 4  #255 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4)  #255 (line in Coconut source)



def _coconut_lambda_5(n: int):  #267 (line in Coconut source)
    return n == 2  #267 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5)  #255 (line in Coconut source)



def _coconut_lambda_6(n: int):  #269 (line in Coconut source)
    return n == 9  #269 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6)  #255 (line in Coconut source)



def _coconut_lambda_7(n: int):  #272 (line in Coconut source)
    return n * n == 4  #272 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7)  #255 (line in Coconut source)



def _coconut_lambda_8(f: _coconut.typing.Callable[[bool], bool], b: bool):  #288 (line in Coconut source)
    return f(f(b)) == f(b)  #288 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_8)  #255 (line in Coconut source)



def _coconut_lambda_9(f: _coconut.typing.Callable[[bool], bool], b: bool):  #292 (line in Coconut source)
    return f(f(f(b))) == f(b)  #292 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_9)  #255 (line in Coconut source)



@_coconut_tco  #255 (line in Coconut source)
def _coconut_lambda_10(n: int):  #296 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: n < 2)  #296 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_10)  #255 (line in Coconut source)



def _coconut_lambda_11(n: int):  #255 (line in Coconut source)
    return n < 3  #255 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_11)  #255 (line in Coconut source)



def _coconut_lambda_12(n: int, b: bool):  #308 (line in Coconut source)
    return n == 0  #308 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_12)  #255 (line in Coconut source)



if TYPE_CHECKING:  #255 (line in Coconut source)
    _coconut_lambda_13 = (lambda n: (n % 2 == 0))  #312 (line in Coconut source)
else:  #312 (line in Coconut source)
    def _coconut_lambda_13(n):  #312 (line in Coconut source)
        return n % 2 == 0  #312 (line in Coconut source)

def _coconut_lambda_14(n: int):  #315 (line in Coconut source)
    return n < 9  #315 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_14)  #255 (line in Coconut source)



@pytest.mark.parametrize("prop, expected", [  #255 (line in Coconut source)
    (reversing, "Completed 7 tests without failure.\n"), (  #256 (line in Coconut source)
        (_coconut_lambda_1),  #258 (line in Coconut source)
        "Failed test no. 6.\nthere exists 3 such that\n  condition is false\n"), ((_coconut_lambda_2),  #259 (line in Coconut source)
        "Failed test no. 27.\nthere exist 2 3 such that\n  condition is false\n"),  #263 (line in Coconut source)
    (exists(_coconut_lambda_3), "Completed 6 tests without failure.\n"),  #265 (line in Coconut source)
    (exists(_coconut_lambda_4), "Failed test no. 7.\nargument does not exist\n"),  #266 (line in Coconut source)
    (existsUnique(_coconut_lambda_5), "Completed 7 tests without failure.\n"), (  #267 (line in Coconut source)
        existsUnique(_coconut_lambda_6),  #269 (line in Coconut source)
        "Failed test no. 7.\nargument does not exist\n"),  #270 (line in Coconut source)
    (existsUnique(_coconut_lambda_7), (  #272 (line in Coconut source)
        "Failed test no. 5.\nthere are at least two arguments satisfying the property:\n" +  #273 (line in Coconut source)
        "  for 2\n    condition is true\n  for -2\n    condition is true\n")), (  #274 (line in Coconut source)
        _successor,  #277 (line in Coconut source)
        "Failed test no. 23.\nthere exists 3 such that\n  argument does not exist\n"), (  #278 (line in Coconut source)
        _division,  #281 (line in Coconut source)
        "Completed 7 tests without failure.\nBut 1 did not meet ==> condition.\n"),  #282 (line in Coconut source)
    (_division_unguarded, (  #284 (line in Coconut source)
        # (Python 3.14 changed the message)
        f"Failed test no. 1.\nthere exists 0 such that\n  ZeroDivisionError: {raised(lambda: 7 // 0)}\n")),  #286 (line in Coconut source)
    ((_coconut_lambda_8), (  #288 (line in Coconut source)
        "Failed test no. 3.\nthere exist {True->False;False->True} True such that\n  condition is false\n")), (  #289 (line in Coconut source)
        (_coconut_lambda_9),  #292 (line in Coconut source)
        "Completed 8 tests without failure.\n"), ((_coconut_lambda_10),  #293 (line in Coconut source)
        "Failed test no. 4.\nthere exists 2 such that\n  condition is false\n"),  #297 (line in Coconut source)
    (Left("no"), "Failed test no. 1.\nno\n"),  #299 (line in Coconut source)
    (Right("yes"), "Completed 1 tests without failure.\n"),  #300 (line in Coconut source)
    ((_coconut_op_U3d_U3d_U3e)(  #301 (line in Coconut source)
        Left("no"), False),  #302 (line in Coconut source)
        "Completed 1 tests without failure.\nBut 1 did not meet ==> condition.\n"), ((_coconut_op_U3d_U3d_U3e)(  #303 (line in Coconut source)
    Right("yes"), False), "Failed test no. 1.\ncondition is false\n"),  #305 (line in Coconut source)
    (changeDepth((_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ())), _coconut_lambda_11), "Completed 5 tests without failure.\n"), (  #306 (line in Coconut source)
        changeDepth1((_coconut_complex_partial(_coconut_minus, {1: 3}, 2, ())), _coconut_lambda_12),  #308 (line in Coconut source)
        "Completed 2 tests without failure.\n"), (  #309 (line in Coconut source)
        over((fmap)((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), series(int)), ((lambda n: (n % 2 == 0)) if TYPE_CHECKING else _coconut_lambda_13)),  #312 (line in Coconut source)
        "Completed 7 tests without failure.\n"),  #313 (line in Coconut source)
    (exists(forAll(_coconut_lambda_14)), "Completed 7 tests without failure.\n")])  #315 (line in Coconut source)
def test_smallCheck(  #317 (line in Coconut source)
    prop: T.Any,  #318 (line in Coconut source)
    expected: str,  #319 (line in Coconut source)
    capsys: pytest.CaptureFixture[str]  #320 (line in Coconut source)
    ) -> None:  #321 (line in Coconut source)
    unIO(smallCheck(3, prop))  #322 (line in Coconut source)
    assert capsys.readouterr().out == expected  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_smallCheck)  #255 (line in Coconut source)


def test_failures() -> None:  #326 (line in Coconut source)
    def _coconut_lambda_15(n: int):  #327 (line in Coconut source)
        return n < 3  #327 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_15, None, lambda: {"int": lambda: int})  #327 (line in Coconut source)



    failure = unIO(smallCheckM(3, _coconut_lambda_15))  #327 (line in Coconut source)
    assert failure == Just(CounterExample(["3",], PropertyFalse(nothing)))  #328 (line in Coconut source)
    assert unIO(smallCheckM(3, reversing)) == nothing  #329 (line in Coconut source)
    assert ppFailure(NotExist()) == "argument does not exist"  #330 (line in Coconut source)
    assertProperty(3, reversing)  #331 (line in Coconut source)
    with pytest.raises(AssertionError, match="there exists 3 such that"):  #332 (line in Coconut source)
        def _coconut_lambda_16(n: int):  #333 (line in Coconut source)
            return n < 3  #333 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_16, None, lambda: {"int": lambda: int})  #333 (line in Coconut source)



        assertProperty(3, _coconut_lambda_16)  #333 (line in Coconut source)
    with pytest.raises(TypeError, match="not a testable property"):  #334 (line in Coconut source)
        assertProperty(3, 5)  #335 (line in Coconut source)
    with pytest.raises(TypeError, match="no Serial instance"):  #336 (line in Coconut source)
        listSeries(1, bytes)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failures)  #326 (line in Coconut source)


def test_hspec(capsys: pytest.CaptureFixture[str]) -> None:  #340 (line in Coconut source)
    spec = describe(  #341 (line in Coconut source)
        "lists",  #342 (line in Coconut source)
        (seqM)(it("reverse", forAll(reversing)), it("are short", forAll(is_short))))  #343 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(withArgs([], hspec(spec)))), SystemExit)  #345 (line in Coconut source)
    out = capsys.readouterr().out  #346 (line in Coconut source)
    assert "2 examples, 1 failure" in out and "there exists [0,0,0] such that" in out  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hspec)  #340 (line in Coconut source)


def is_short(xs: T.List[int]) -> bool:  #350 (line in Coconut source)
    return len(xs) < 3  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_short)  #350 (line in Coconut source)


def test_tasty(capsys: pytest.CaptureFixture[str]) -> None:  #353 (line in Coconut source)
    code, out = run_main(  #354 (line in Coconut source)
        capsys, SC.testProperty("reverse", reversing), "--smallcheck-depth", "3")  #355 (line in Coconut source)
    assert (code, "7 tests completed" in out) == (0, True)  #357 (line in Coconut source)
    code2, out2 = run_main(capsys, SC.testProperty("short", is_short))  #358 (line in Coconut source)
    assert (code2, "there exists [0,0,0] such that" in out2) == (1, True)  #359 (line in Coconut source)
    code3, out3 = run_main(  #360 (line in Coconut source)
        capsys, SC.testProperty("short", is_short), "--smallcheck-max-count", "2")  #361 (line in Coconut source)
    assert (code3, "2 tests completed" in out3) == (0, True)  #363 (line in Coconut source)
    code4, out4 = run_main(  #364 (line in Coconut source)
        capsys, SC.testProperty("divides", _division), "--smallcheck-depth", "2")  #365 (line in Coconut source)
    assert (code4, "5 tests completed (but 1 did not meet the condition)" in out4) == (  #367 (line in Coconut source)
        0, True)  #368 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tasty)  #353 (line in Coconut source)
