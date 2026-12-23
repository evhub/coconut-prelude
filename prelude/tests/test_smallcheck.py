#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1c41a3a3

# Compiled with Coconut version 3.4.0-post_dev31
# This file was compiled from ../../prelude-source/tests/test_smallcheck.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev31', '39', True)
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

if TYPE_CHECKING:  #1 (line in Coconut source)
    import typing as T  #1 (line in Coconut source)
else:  #1 (line in Coconut source)
    try:  #1 (line in Coconut source)
        T = _coconut.typing  #1 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #1 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #1 (line in Coconut source)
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
from prelude.System.Environment import withArgs  #18 (line in Coconut source)
from prelude.Test.Hspec import describe  #19 (line in Coconut source)
from prelude.Test.Hspec import hspec  #19 (line in Coconut source)
from prelude.Test.Hspec import it  #19 (line in Coconut source)
from prelude.Test.SmallCheck.Drivers import CounterExample  #20 (line in Coconut source)
from prelude.Test.SmallCheck.Drivers import NotExist  #20 (line in Coconut source)
from prelude.Test.SmallCheck.Drivers import PropertyFalse  #20 (line in Coconut source)
from prelude.Test.SmallCheck.Drivers import ppFailure  #20 (line in Coconut source)
from prelude.Test.SmallCheck.Drivers import smallCheckM  #20 (line in Coconut source)
import prelude.Test.Tasty.SmallCheck as SC  #23 (line in Coconut source)
from prelude.tests.helpers import raised  #24 (line in Coconut source)
from prelude.tests.test_tasty import run_main  #25 (line in Coconut source)
from prelude.Test.SmallCheck.Series import Char  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import NonEmpty  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import NonNegative  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import Positive  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import Series  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import alts1  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import cons  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import cons0  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import constM  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import coseries  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import decDepth  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import generate  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import getDepth  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import limit  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import list as valuesOf  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import listM  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import listSeries  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import localDepth  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import series  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import suchThat  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import _coconut_op_U3c_U7e_U3e  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import _coconut_op_U3e_U3c  #26 (line in Coconut source)
from prelude.Test.SmallCheck.Series import _coconut_op_U3e_U3e_U2d  #26 (line in Coconut source)


class _coconut_union_Shape(_coconut.union_base):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Dot], _coconut.typing.Type[Box], _coconut.typing.Type[Pair]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('Dot', 'Box', 'Pair')  #33 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Shape'))(_coconut_union_Shape)  #33 (line in Coconut source)
class Dot(_coconut_union_Shape, _coconut.collections.namedtuple("Dot", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class Box(_coconut_union_Shape, _coconut.typing.NamedTuple("Box", [("size", 'int')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('size',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        size: int  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #35 (line in Coconut source)
class Pair(_coconut_union_Shape, _coconut.typing.NamedTuple("Pair", [("left", 'Shape'), ("right", 'Shape')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('left', 'right')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        left: Shape  #36 (line in Coconut source)
        right: Shape  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #36 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    Shape = Dot | Box | Pair  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Dot, Box, Pair)  #33 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #33 (line in Coconut source)
    Shape = _coconut_union_Shape  #33 (line in Coconut source)

class Even(_coconut.typing.NamedTuple("Even", [("n", 'int')])):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('n',)  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        n: int  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

    @staticmethod  #40 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def __series__() -> Series[Even]:  #41 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda n: Even(2 * n), series(int))  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #41 (line in Coconut source)

if TYPE_CHECKING:  #44 (line in Coconut source)
    Bools = _coconut.TypeAliasType("Bools", 'T.List[bool]')  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    Bools = _coconut_type_alias('Bools', 'T.List[bool]', _coconut.globals())  #44 (line in Coconut source)

if TYPE_CHECKING:  #45 (line in Coconut source)
    Table = _coconut.TypeAliasType("Table", 'T.Mapping[bool, int]')  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    Table = _coconut_type_alias('Table', 'T.Mapping[bool, int]', _coconut.globals())  #45 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    BoolFunction = _coconut.TypeAliasType("BoolFunction", '_coconut.typing.Callable[[bool], bool]')  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    BoolFunction = _coconut_type_alias('BoolFunction', '_coconut.typing.Callable[[bool], bool]', _coconut.globals())  #46 (line in Coconut source)

if TYPE_CHECKING:  #47 (line in Coconut source)
    BoolOperator = _coconut.TypeAliasType("BoolOperator", '_coconut.typing.Callable[[bool, bool], bool]')  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    BoolOperator = _coconut_type_alias('BoolOperator', '_coconut.typing.Callable[[bool, bool], bool]', _coconut.globals())  #47 (line in Coconut source)

if TYPE_CHECKING:  #48 (line in Coconut source)
    Curried = _coconut.TypeAliasType("Curried", '_coconut.typing.Callable[[bool, int], int]')  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    Curried = _coconut_type_alias('Curried', '_coconut.typing.Callable[[bool, int], int]', _coconut.globals())  #48 (line in Coconut source)

if TYPE_CHECKING:  #49 (line in Coconut source)
    Higher = _coconut.TypeAliasType("Higher", '_coconut.typing.Callable[[_coconut.typing.Callable[[bool], bool]], bool]')  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    Higher = _coconut_type_alias('Higher', '_coconut.typing.Callable[[_coconut.typing.Callable[[bool], bool]], bool]', _coconut.globals())  #49 (line in Coconut source)

if TYPE_CHECKING:  #50 (line in Coconut source)
    Constant = _coconut.TypeAliasType("Constant", '_coconut.typing.Callable[[], bool]')  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    Constant = _coconut_type_alias('Constant', '_coconut.typing.Callable[[], bool]', _coconut.globals())  #50 (line in Coconut source)



@pytest.mark.parametrize("depth, tp, expected", [  #53 (line in Coconut source)
    (0, int, [0,]),  #54 (line in Coconut source)
    (2, int, [0, 1, -1, 2, -2]),  #55 (line in Coconut source)
    (2, Natural, [0, 1, 2]),  #56 (line in Coconut source)
    (2, Word8, [0, 1, 2]),  #57 (line in Coconut source)
    (1, Int8, [0, 1, -1]),  #58 (line in Coconut source)
    (0, bool, []),  #59 (line in Coconut source)
    (1, bool, [True, False]),  #60 (line in Coconut source)
    (5, None, [None,]),  #61 (line in Coconut source)
    (2, Char, ["a", "b", "c"]),  #62 (line in Coconut source)
    (2, str, ["", "a", "b"]),  #63 (line in Coconut source)
    (2, Bools, [[], [True,], [False,]]),  #64 (line in Coconut source)
    (3, Bools, [[], [True,], [False,], [True, True], [False, True], [True, False], [False, False]]),  #65 (line in Coconut source)
    (2, T.Tuple[bool, ...], [(), (True,), (False,)]),  #66 (line in Coconut source)
    (2, T.Tuple[int, bool], [(0, True), (1, True), (0, False), (-1, True), (1, False), (-1, False)]),  #67 (line in Coconut source)
    (2, Maybe[int], [nothing, Just(0), Just(1), Just(-1)]),  #68 (line in Coconut source)
    (2, Either[bool, int], [Left(True), Right(0), Left(False), Right(1), Right(-1)]),  #69 (line in Coconut source)
    (2, T.Optional[bool], [True, None, False]),  #70 (line in Coconut source)
    (3, T.FrozenSet[bool], [frozenset(), frozenset([True,]), frozenset([False,]), frozenset([True, False])]),  #71 (line in Coconut source)
    (3, Table, [{}, {True: 0}, {False: 0}, {True: 1}, {False: 1}, {True: -1}, {False: -1}]),  #72 (line in Coconut source)
    (3, float, [0.0, 1.0, -1.0, 2.0, 0.5, -2.0, 4.0, 0.25, -0.5, -4.0, -0.25]),  #73 (line in Coconut source)
    (2, Fraction, [0, 1, -1]),  #74 (line in Coconut source)
    (2, Positive[int], [Positive(1), Positive(2)]),  #75 (line in Coconut source)
    (1, NonNegative[int], [NonNegative(0), NonNegative(1)]),  #76 (line in Coconut source)
    (2, NonEmpty[bool], [NonEmpty([True,]), NonEmpty([False,])]),  #77 (line in Coconut source)
    (2, ListNonEmpty[bool], [ListNonEmpty(True, ()), ListNonEmpty(False, ())]),  #78 (line in Coconut source)
    (3, Void, []),  #79 (line in Coconut source)
    (1, Even, [Even(0), Even(2), Even(-2)])])  #80 (line in Coconut source)
def test_values(depth: int, tp: T.Any, expected: T.List[T.Any]) -> None:  #82 (line in Coconut source)
    found = listSeries(depth, tp)  #83 (line in Coconut source)
    assert found == expected, _coconut_assert_msg('found == expected', 'found', found, 'expected', expected)  #84 (line in Coconut source)
    assert list(map(type, found)) == list(map(type, expected)) or tp in (Natural, Word8, Int8, Fraction, Table)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_values)  #53 (line in Coconut source)


def test_recursive() -> None:  #88 (line in Coconut source)
    shapes = listSeries(3, Shape)  #89 (line in Coconut source)
    assert shapes[:3] == [Dot(), Box(0), Pair(Dot(), Dot())]  #90 (line in Coconut source)
    assert len(shapes) == len(set(shapes))  #91 (line in Coconut source)
# Dot, Box of -2 to 2, and pairs of the shapes up to depth 2
    smaller = listSeries(2, Shape)  #93 (line in Coconut source)
    assert set(shapes) == {Dot(), *map(Box, range(-2, 3)), *(Pair(a, b) for a in smaller for b in smaller)}  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recursive)  #88 (line in Coconut source)


@pytest.mark.parametrize("depth, tp, size, xs", [  #97 (line in Coconut source)
    (2, bool, 4, [True, False]),  #98 (line in Coconut source)
    (3, Maybe[bool], 8, [Just(True), Just(False), nothing]),  #99 (line in Coconut source)
    (1, Bools, 2**5, listSeries(3, Bools)),  #101 (line in Coconut source)
    (2, int, 2**7, range(-4, 5)),  #103 (line in Coconut source)
    (3, T.Tuple[bool, bool], 16, [(a, b) for a in (True, False) for b in (True, False)]),  #104 (line in Coconut source)
    (1, Shape, None, [Dot(), Box(0), Box(1), Pair(Dot(), Box(1))]),  #105 (line in Coconut source)
    (2, str, None, ["", "a", "b", "ab"]),  #106 (line in Coconut source)
    (2, float, None, [0.0, 1.0, 0.5]),  #107 (line in Coconut source)
    (2, T.Optional[int], None, [None, 0, 1]),  #108 (line in Coconut source)
    (2, T.FrozenSet[bool], None, [frozenset(), frozenset([True,])])])  #109 (line in Coconut source)
def test_functions(depth: int, tp: T.Any, size: _coconut.typing.Optional[int], xs: _coconut.typing.Iterable[T.Any]) -> None:  #111 (line in Coconut source)
    functions = valuesOf(depth, limit(150, series(T.Callable[[tp,], bool])))  #112 (line in Coconut source)
    tables = {tuple((func(x) for x in xs)) for func in functions}  #113 (line in Coconut source)
# (each function is there only once)
    assert size is None or len(functions) == len(tables) == size  #115 (line in Coconut source)
    assert len(tables) > 1 and all(((isinstance)(result, bool) for table in tables for result in table))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functions)  #97 (line in Coconut source)


def test_functions_of_functions() -> None:  #119 (line in Coconut source)
    assert (  #120 (line in Coconut source)
        len({(f(True, True), f(True, False), f(False, True), f(False, False)) for f in listSeries(2, BoolOperator)})  #121 (line in Coconut source)
        == 16)  #122 (line in Coconut source)
    assert len({tuple((h(f) for f in ((_coconut.operator.not_), ident))) for h in listSeries(2, Higher)}) == 4  #124 (line in Coconut source)
    assert [f() for f in listSeries(1, Constant)] == [True, False]  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functions_of_functions)  #119 (line in Coconut source)


def test_show_function() -> None:  #128 (line in Coconut source)
    assert (list)((map)(show, listSeries(1, BoolFunction))) == [  #129 (line in Coconut source)
        "{True->True;False->True}",  #130 (line in Coconut source)
        "{True->False;False->True}",  #131 (line in Coconut source)
        "{True->True;False->False}",  #132 (line in Coconut source)
        "{True->False;False->False}"]  #133 (line in Coconut source)
    assert show(listSeries(1, Curried)[0]) == (  #135 (line in Coconut source)
        "True->\n  {0->0;1->0;-1->0;2->0;-2->0;3->0;-3->0}\nFalse->\n  {0->0;1->0;-1->0;2->0;-2->0;3->0;-3->0}\n")  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show_function)  #128 (line in Coconut source)


def test_series() -> None:  #140 (line in Coconut source)
    small = generate(lambda d: range(d))  #141 (line in Coconut source)
    assert valuesOf(3, small) == [0, 1, 2]  #142 (line in Coconut source)
    assert valuesOf(3, getDepth) == [3,]  #143 (line in Coconut source)
    assert valuesOf(3, localDepth((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), small)) == [0, 1, 2, 3]  #144 (line in Coconut source)
    assert valuesOf(3, decDepth(small)) == [0, 1]  #145 (line in Coconut source)
    assert valuesOf(0, decDepth(small)) == []  #146 (line in Coconut source)
    assert valuesOf(3, limit(2, small)) == [0, 1]  #147 (line in Coconut source)
    assert valuesOf(4, suchThat(small, lambda n: n % 2 == 1)) == [1, 3]  #148 (line in Coconut source)
    assert valuesOf(2, small | generate(lambda _: "ab")) == [0, "a", 1, "b"]  #149 (line in Coconut source)
    assert valuesOf(2, (_coconut_op_U3e_U3c)(small, small)) == [(0, 0), (1, 0), (0, 1), (1, 1)]  #150 (line in Coconut source)
    assert valuesOf(2, (_coconut_op_U3c_U7e_U3e)(((fmap)(lambda x: lambda y: (x, y), small)), small)) == [(0, 0), (1, 0), (0, 1), (1, 1)]  #151 (line in Coconut source)
    assert valuesOf(2, (_coconut_op_U3e_U3e_U2d)(small, (lambda x: generate(lambda _: [x, x + 10])))) == [0, 1, 10, 11]  #152 (line in Coconut source)
    assert valuesOf(2, cons0("x") | cons(Box, int)) == ["x", Box(0), Box(1), Box(-1)]  #153 (line in Coconut source)
    assert [f(5) for f in valuesOf(1, constM(small))] == [0,]  #154 (line in Coconut source)
    assert [f(True) for f in valuesOf(1, alts1(series(bool), bool))] == [True, False, True, False]  #155 (line in Coconut source)
    assert [f(False) for f in valuesOf(1, coseries(bool, series(bool)))] == [True, True, False, False]  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_series)  #140 (line in Coconut source)


def test_logic() -> None:  #159 (line in Coconut source)
# (Logic's functions also work on a Series)
    small = generate(lambda d: range(d))  #161 (line in Coconut source)
    assert valuesOf(2, interleave(small, small)) == [0, 0, 1, 1]  #162 (line in Coconut source)
    assert valuesOf(2, once(small)) == [0,]  #163 (line in Coconut source)
    assert valuesOf(2, lnot(small)) == []  #164 (line in Coconut source)
    assert valuesOf(0, lnot(small)) == [(),]  #165 (line in Coconut source)
    assert [(valuesOf)(d, ifte(small, lambda _: small, series(None))) for d in (0, 2)] == [[None,], [0, 1, 0, 1]]  #166 (line in Coconut source)
    assert [split.x[0] for split in valuesOf(2, msplit(small))] == [0,]  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logic)  #159 (line in Coconut source)


def test_actions() -> None:  #170 (line in Coconut source)
    ran: T.List[int] = []  #171 (line in Coconut source)
    s = (bind)(series(int), lambda n: Series.__liftIO__(IO(lambda: (n if (__coconut_none_coalesce_0__ := ran.append(n)) is None else __coconut_none_coalesce_0__))))  #172 (line in Coconut source)
    assert unIO(listM(1, s)) == [0, 1, -1] == ran  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_actions)  #170 (line in Coconut source)


def reversing(xs: T.List[bool]) -> bool:  #176 (line in Coconut source)
    return xs[::-1][::-1] == xs  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reversing)  #176 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def _successor(n: int) -> Property:  #179 (line in Coconut source)
    def _coconut_lambda_0(m: int):  #179 (line in Coconut source)
        return m == n + 1  #179 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  #179 (line in Coconut source)



    return _coconut_tail_call_of(exists)(_coconut_lambda_0)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_successor)  #179 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def _division(n: int) -> Property:  #182 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3d_U3d_U3e))((n != 0), (lambda: 7 // n * n + 7 % n == 7))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_division)  #182 (line in Coconut source)


def _division_unguarded(n: int) -> bool:  #185 (line in Coconut source)
    return 7 // n * n + 7 % n == 7  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_division_unguarded)  #185 (line in Coconut source)


def _coconut_lambda_1(n: int):  #188 (line in Coconut source)
    return n < 3  #188 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1)  #188 (line in Coconut source)



def _coconut_lambda_2(a: int, b: int):  #220 (line in Coconut source)
    return a + b < 5  #220 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2)  #188 (line in Coconut source)



def _coconut_lambda_3(n: int):  #220 (line in Coconut source)
    return n == 3  #220 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3)  #188 (line in Coconut source)



def _coconut_lambda_4(n: int):  #220 (line in Coconut source)
    return n == 4  #220 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4)  #188 (line in Coconut source)



def _coconut_lambda_5(n: int):  #220 (line in Coconut source)
    return n == 2  #220 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5)  #188 (line in Coconut source)



def _coconut_lambda_6(n: int):  #220 (line in Coconut source)
    return n == 9  #220 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6)  #188 (line in Coconut source)



def _coconut_lambda_7(n: int):  #220 (line in Coconut source)
    return n * n == 4  #220 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7)  #188 (line in Coconut source)



def _coconut_lambda_8(f: _coconut.typing.Callable[[bool], bool], b: bool):  #220 (line in Coconut source)
    return f(f(b)) == f(b)  #220 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_8)  #188 (line in Coconut source)



def _coconut_lambda_9(f: _coconut.typing.Callable[[bool], bool], b: bool):  #220 (line in Coconut source)
    return f(f(f(b))) == f(b)  #220 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_9)  #188 (line in Coconut source)



@_coconut_tco  #220 (line in Coconut source)
def _coconut_lambda_10(n: int):  #220 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: n < 2)  #220 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_10)  #188 (line in Coconut source)



def _coconut_lambda_11(n: int):  #220 (line in Coconut source)
    return n < 3  #220 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_11)  #188 (line in Coconut source)



def _coconut_lambda_12(n: int, b: bool):  #220 (line in Coconut source)
    return n == 0  #220 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_12)  #188 (line in Coconut source)



if TYPE_CHECKING:  #220 (line in Coconut source)
    _coconut_lambda_13 = (lambda n: (n % 2 == 0))  #220 (line in Coconut source)
else:  #220 (line in Coconut source)
    def _coconut_lambda_13(n):  #220 (line in Coconut source)
        return n % 2 == 0  #220 (line in Coconut source)

def _coconut_lambda_14(n: int):  #220 (line in Coconut source)
    return n < 9  #220 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_14)  #188 (line in Coconut source)



@pytest.mark.parametrize("prop, expected", [  #188 (line in Coconut source)
    (reversing, "Completed 7 tests without failure.\n"),  #189 (line in Coconut source)
    ((_coconut_lambda_1), "Failed test no. 6.\nthere exists 3 such that\n  condition is false\n"),  #190 (line in Coconut source)
    ((_coconut_lambda_2), "Failed test no. 27.\nthere exist 2 3 such that\n  condition is false\n"),  #191 (line in Coconut source)
    (exists(_coconut_lambda_3), "Completed 6 tests without failure.\n"),  #192 (line in Coconut source)
    (exists(_coconut_lambda_4), "Failed test no. 7.\nargument does not exist\n"),  #193 (line in Coconut source)
    (existsUnique(_coconut_lambda_5), "Completed 7 tests without failure.\n"),  #194 (line in Coconut source)
    (existsUnique(_coconut_lambda_6), "Failed test no. 7.\nargument does not exist\n"),  #195 (line in Coconut source)
    (existsUnique(_coconut_lambda_7), (  #196 (line in Coconut source)
        "Failed test no. 5.\nthere are at least two arguments satisfying the property:\n" +  #197 (line in Coconut source)
        "  for 2\n    condition is true\n  for -2\n    condition is true\n")),  #198 (line in Coconut source)
    (_successor, "Failed test no. 23.\nthere exists 3 such that\n  argument does not exist\n"),  #200 (line in Coconut source)
    (_division, "Completed 7 tests without failure.\nBut 1 did not meet ==> condition.\n"),  #201 (line in Coconut source)
    (_division_unguarded, (  #202 (line in Coconut source)
        f"Failed test no. 1.\nthere exists 0 such that\n  ZeroDivisionError: {raised(lambda: 7 // 0)}\n")),  #204 (line in Coconut source)
    ((_coconut_lambda_8), (  #206 (line in Coconut source)
        "Failed test no. 3.\nthere exist {True->False;False->True} True such that\n  condition is false\n")),  #207 (line in Coconut source)
    ((_coconut_lambda_9), "Completed 8 tests without failure.\n"),  #209 (line in Coconut source)
    ((_coconut_lambda_10), "Failed test no. 4.\nthere exists 2 such that\n  condition is false\n"),  #210 (line in Coconut source)
    (Left("no"), "Failed test no. 1.\nno\n"),  #211 (line in Coconut source)
    (Right("yes"), "Completed 1 tests without failure.\n"),  #212 (line in Coconut source)
    ((_coconut_op_U3d_U3d_U3e)(Left("no"), False), "Completed 1 tests without failure.\nBut 1 did not meet ==> condition.\n"),  #213 (line in Coconut source)
    ((_coconut_op_U3d_U3d_U3e)(Right("yes"), False), "Failed test no. 1.\ncondition is false\n"),  #214 (line in Coconut source)
    (changeDepth((_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ())), _coconut_lambda_11), "Completed 5 tests without failure.\n"),  #215 (line in Coconut source)
    (changeDepth1((_coconut_complex_partial(_coconut_minus, {1: 3}, 2, ())), _coconut_lambda_12), "Completed 2 tests without failure.\n"),  #216 (line in Coconut source)
    (over((fmap)((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), series(int)), ((lambda n: (n % 2 == 0)) if TYPE_CHECKING else _coconut_lambda_13)), "Completed 7 tests without failure.\n"),  #217 (line in Coconut source)
    (exists(forAll(_coconut_lambda_14)), "Completed 7 tests without failure.\n")])  #218 (line in Coconut source)
def test_smallCheck(prop: T.Any, expected: str, capsys: pytest.CaptureFixture[str]) -> None:  #220 (line in Coconut source)
    unIO(smallCheck(3, prop))  #221 (line in Coconut source)
    assert capsys.readouterr().out == expected  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_smallCheck)  #188 (line in Coconut source)


def test_failures() -> None:  #225 (line in Coconut source)
    def _coconut_lambda_15(n: int):  #226 (line in Coconut source)
        return n < 3  #226 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_15, None, lambda: {"int": lambda: int})  #226 (line in Coconut source)



    failure = unIO(smallCheckM(3, _coconut_lambda_15))  #226 (line in Coconut source)
    assert failure == Just(CounterExample(["3",], PropertyFalse(nothing)))  #227 (line in Coconut source)
    assert unIO(smallCheckM(3, reversing)) == nothing  #228 (line in Coconut source)
    assert ppFailure(NotExist()) == "argument does not exist"  #229 (line in Coconut source)
    assertProperty(3, reversing)  #230 (line in Coconut source)
    with pytest.raises(AssertionError, match="there exists 3 such that"):  #231 (line in Coconut source)
        def _coconut_lambda_16(n: int):  #232 (line in Coconut source)
            return n < 3  #232 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_16, None, lambda: {"int": lambda: int})  #232 (line in Coconut source)



        assertProperty(3, _coconut_lambda_16)  #232 (line in Coconut source)
    with pytest.raises(TypeError, match="not a testable property"):  #233 (line in Coconut source)
        assertProperty(3, 5)  #234 (line in Coconut source)
    with pytest.raises(TypeError, match="no Serial instance"):  #235 (line in Coconut source)
        listSeries(1, bytes)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failures)  #225 (line in Coconut source)


def test_hspec(capsys: pytest.CaptureFixture[str]) -> None:  #239 (line in Coconut source)
    spec = describe("lists", (seqM)(it("reverse", forAll(reversing)), it("are short", forAll(is_short))))  #240 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(withArgs([], hspec(spec)))), SystemExit)  #241 (line in Coconut source)
    out = capsys.readouterr().out  #242 (line in Coconut source)
    assert "2 examples, 1 failure" in out and "there exists [0,0,0] such that" in out  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hspec)  #239 (line in Coconut source)


def is_short(xs: T.List[int]) -> bool:  #246 (line in Coconut source)
    return len(xs) < 3  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_short)  #246 (line in Coconut source)


def test_tasty(capsys: pytest.CaptureFixture[str]) -> None:  #249 (line in Coconut source)
    code, out = run_main(capsys, SC.testProperty("reverse", reversing), "--smallcheck-depth", "3")  #250 (line in Coconut source)
    assert (code, "7 tests completed" in out) == (0, True)  #251 (line in Coconut source)
    code2, out2 = run_main(capsys, SC.testProperty("short", is_short))  #252 (line in Coconut source)
    assert (code2, "there exists [0,0,0] such that" in out2) == (1, True)  #253 (line in Coconut source)
    code3, out3 = run_main(capsys, SC.testProperty("short", is_short), "--smallcheck-max-count", "2")  #254 (line in Coconut source)
    assert (code3, "2 tests completed" in out3) == (0, True)  #255 (line in Coconut source)
    code4, out4 = run_main(capsys, SC.testProperty("divides", _division), "--smallcheck-depth", "2")  #256 (line in Coconut source)
    assert (code4, "5 tests completed (but 1 did not meet the condition)" in out4) == (0, True)  #257 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tasty)  #249 (line in Coconut source)
