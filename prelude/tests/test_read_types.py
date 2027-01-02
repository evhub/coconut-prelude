#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb28975c9

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_read_types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of read with the type to read, including those with arguments.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from fractions import Fraction  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude import Either  #10 (line in Coconut source)
from prelude import Just  #10 (line in Coconut source)
from prelude import Left  #10 (line in Coconut source)
from prelude import Maybe  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import read  #10 (line in Coconut source)
from prelude import Right  #10 (line in Coconut source)
from prelude import show  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #11 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #11 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #12 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #12 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #12 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #15 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #15 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  #15 (line in Coconut source)
from prelude.Data.Time.LocalTime import utcToZonedTime  #15 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Canvas import TextAlign  #18 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Alignment  #19 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Centered  #19 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import LeftAligned  #19 (line in Coconut source)
from prelude.Text.Read import readEither  #20 (line in Coconut source)
from prelude.Text.Read import readMaybe  #20 (line in Coconut source)
from prelude.base.deriving import deriving  #21 (line in Coconut source)
from prelude.base.deriving import Read  #21 (line in Coconut source)
from prelude.tests.helpers import raised  #22 (line in Coconut source)
from prelude.util import type_parts  #23 (line in Coconut source)

_NOON = UTCTime(fromGregorian(2026, 3, 4), secondsToDiffTime(Fraction(86401, 2)))  #25 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    Pair = _coconut.TypeAliasType("Pair", '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    Pair = _coconut_type_alias('Pair', '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #27 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    Edges = _coconut.TypeAliasType("Edges", 'T.FrozenSet[(_coconut.typing.Tuple[int, int])]')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Edges = _coconut_type_alias('Edges', 'T.FrozenSet[(_coconut.typing.Tuple[int, int])]', _coconut.globals())  #28 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #32 (line in Coconut source)
@deriving(Read)  #31 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Shape'))  #32 (line in Coconut source)
class _coconut_union_Shape(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Shape[_coconut.typing.Any]], ...]]'  #32 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape[_coconut.typing.Any]]]'  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        _coconut_union_variants = ('Circle', 'Polygon')  #32 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_Circle(_coconut.typing.Tuple['float'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #33 (line in Coconut source)
        __match_args__ = ('radius',)  #33 (line in Coconut source)
        def __new__(cls, radius: 'float') -> 'Circle[_coconut.typing.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def radius(self) -> 'float':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_Circle(_coconut.NamedTuple("Circle", [("radius", 'float')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
class Circle(_coconut_union_Shape[_coconut_typevar_A_1], _coconut_data_fields_Circle[_coconut_typevar_A_1], _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('radius',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        radius: float  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius',))  #33 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields_Polygon(_coconut.typing.Tuple['_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]', '_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #34 (line in Coconut source)
        __match_args__ = ('points', 'label')  #34 (line in Coconut source)
        def __new__(cls, points: '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]', label: '_coconut_typevar_A_1'):  #34 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def points(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def label(self) -> '_coconut_typevar_A_1':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields_Polygon(_coconut.NamedTuple("Polygon", [("points", '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]'), ("label", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class Polygon(_coconut_union_Shape[_coconut_typevar_A_1], _coconut_data_fields_Polygon[_coconut_typevar_A_1], _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('points', 'label')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        points: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]  #34 (line in Coconut source)
        label: _coconut_typevar_A_1  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (points, label,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('points', 'label'))  #34 (line in Coconut source)


if TYPE_CHECKING:  #32 (line in Coconut source)
    Shape: _coconut.typing.TypeAlias = _coconut.typing.Union[Circle[_coconut_typevar_A_1], Polygon[_coconut_typevar_A_1]]  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Circle, Polygon)  #32 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #32 (line in Coconut source)
    Shape = _coconut_union_Shape  #32 (line in Coconut source)

def test_containers() -> None:  #37 (line in Coconut source)
    assert read("[1,2]", T.List[int]) == [1, 2]  #38 (line in Coconut source)
    assert show(read("[1,2]", T.List[float])) == "[1.0,2.0]"  #39 (line in Coconut source)
    assert read("[1,2]", T.Tuple[int, ...]) == (1, 2)  #40 (line in Coconut source)
    assert show(read("fromList [1,2]", T.Set[float])) == show({1.0, 2.0})  #41 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and T.Dict[str, _coconut.typing.Sequence[float]]  #42 (line in Coconut source)
    assert (  #42 (line in Coconut source)
        show(read('fromList [("a",[1])]', _coconut.Annotated['T.Dict[str, _coconut.typing.Sequence[float]]', _coconut_type_expr_0]))  #43 (line in Coconut source)
        == 'fromList [("a",[1.0])]')  #44 (line in Coconut source)
    assert read("fromList [(1,2)]", Edges) == frozenset({(1, 2)})  #46 (line in Coconut source)
    assert read("fromList []", frozenset) == frozenset()  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_containers)  #37 (line in Coconut source)


def test_tuples_and_aliases() -> None:  #50 (line in Coconut source)
    assert show(read("(1,2)", Pair[float])) == "(1.0,2.0)"  #51 (line in Coconut source)
    assert readMaybe("(1,2,3)", Pair[float]) == nothing  #52 (line in Coconut source)
    assert readMaybe('(1,"a")', Pair[int]) == nothing  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tuples_and_aliases)  #50 (line in Coconut source)


def test_data_types() -> None:  #56 (line in Coconut source)
    assert show(read("Just 3", Maybe[float])) == "Just 3.0"  #57 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and Maybe[_coconut.typing.Sequence[Either[int, str]]]  #58 (line in Coconut source)
    assert read("Just [Left 1]", _coconut.Annotated['Maybe[_coconut.typing.Sequence[Either[int, str]]]', _coconut_type_expr_1]) == Just([Left(1),])  #58 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and Maybe[_coconut.typing.Sequence[Either[int, str]]]  #59 (line in Coconut source)
    assert readMaybe("Just [Right 1]", _coconut.Annotated['Maybe[_coconut.typing.Sequence[Either[int, str]]]', _coconut_type_expr_2]) == nothing  #59 (line in Coconut source)
    assert read("Nothing", Maybe[int]) == nothing  #60 (line in Coconut source)
    assert show(read("Circle 1", Shape)) == "Circle 1.0"  #61 (line in Coconut source)
    assert show(read("Polygon [(0,1)] 2", Shape[float])) == "Polygon [(0.0,1.0)] 2.0"  #62 (line in Coconut source)
    assert readMaybe("Circle 1", Maybe[int]) == nothing  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_data_types)  #56 (line in Coconut source)


def test_numbers() -> None:  #66 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Fraction]  #67 (line in Coconut source)
    assert read("[1,2]", _coconut.Annotated['_coconut.typing.Sequence[Fraction]', _coconut_type_expr_3]) == [Fraction(1), Fraction(2)]  #67 (line in Coconut source)
    assert readMaybe("True", int) == nothing  #68 (line in Coconut source)
    assert readMaybe("1.5", int) == nothing  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_numbers)  #66 (line in Coconut source)


def test_unions() -> None:  #72 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #73 (line in Coconut source)
    assert type_parts(_coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_4]) == (T.Union, (int, str))  #73 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Union[int, str])]  #74 (line in Coconut source)
    assert read('[1,"a"]', _coconut.Annotated['_coconut.typing.Sequence[(_coconut.typing.Union[int, str])]', _coconut_type_expr_5]) == [1, "a"]  #74 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and _coconut.typing.Union[float, int]  #75 (line in Coconut source)
    assert show(read("1", _coconut.Annotated['_coconut.typing.Union[float, int]', _coconut_type_expr_6])) == "1"  #75 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Union[float, str]  #76 (line in Coconut source)
    assert show(read("1", _coconut.Annotated['_coconut.typing.Union[float, str]', _coconut_type_expr_7])) == "1.0"  #76 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #77 (line in Coconut source)
    assert readMaybe("[]", _coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_8]) == nothing  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unions)  #72 (line in Coconut source)


def test_errors() -> None:  #80 (line in Coconut source)
    assert readEither("[1,True]", T.List[int]) == Left(  #81 (line in Coconut source)
        "Prelude.read: no parse (expected int but got True)")  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #80 (line in Coconut source)


def test_bytes() -> None:  #86 (line in Coconut source)
    all_bytes = bytes(range(256))  #87 (line in Coconut source)
    assert read(show(all_bytes), bytes) == all_bytes  #88 (line in Coconut source)
    _coconut_type_expr_9 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #89 (line in Coconut source)
    assert read('["a","b"]', _coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_9]) == [b"a", b"b"]  #89 (line in Coconut source)
    assert read(show(bytearray(b"x")), bytearray) == bytearray(b"x")  #90 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: read('"\\256"', bytes)), ValueError)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bytes)  #86 (line in Coconut source)


def test_tuples_of_any_length() -> None:  #94 (line in Coconut source)
    """A tuple of one element is a MkSolo, as in Haskell."""  #95 (line in Coconut source)
    ways = [(), (1,), (1, 2), (1, 2, 3)]  #96 (line in Coconut source)
    assert [read(show(xs), T.Tuple[float, ...]) for xs in ways] == ways  #97 (line in Coconut source)
    assert show(read("MkSolo 1", T.Tuple[float, ...])) == "MkSolo 1.0"  #98 (line in Coconut source)
    assert read("MkSolo (MkSolo 1)", T.Tuple[T.Tuple[int], ...]) == ((1,),)  #99 (line in Coconut source)
    assert readMaybe("MkSolo 1", int) == nothing  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tuples_of_any_length)  #94 (line in Coconut source)


def test_names_of_several_types() -> None:  #103 (line in Coconut source)
    """The type decides which LeftAligned it is, in a tuple as in a list."""  #104 (line in Coconut source)
    assert read("LeftAligned", TextAlign) != read("LeftAligned", Alignment)  #105 (line in Coconut source)
    _coconut_type_expr_10 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Alignment]  #106 (line in Coconut source)
    assert [  #106 (line in Coconut source)
        read(s, _coconut.Annotated['_coconut.typing.Sequence[Alignment]', _coconut_type_expr_10])  #107 (line in Coconut source)
        for s in ("[LeftAligned]", "MkSolo LeftAligned", "(Centered,LeftAligned)")  #108 (line in Coconut source)
        ] == [[LeftAligned(),], (LeftAligned(),), (Centered(), LeftAligned())]  #109 (line in Coconut source)
    assert (_coconut.isinstance)(raised(_coconut_implicit_lambda(lambda _=None: read("[LeftAligned]", object))), ValueError)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names_of_several_types)  #103 (line in Coconut source)


@deriving(Read)  #113 (line in Coconut source)
class Visit(_coconut.NamedTuple("Visit", [("who", 'str'), ("day", 'Day')])):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('who', 'day')  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        who: str  #114 (line in Coconut source)
        day: Day  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (who, day,) = _coconut.data_field_getters(2)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('who', 'day'))  #114 (line in Coconut source)


@deriving(Read)  #117 (line in Coconut source)
class Trip(_coconut.NamedTuple("Trip", [("days", '_coconut.typing.Sequence[Day]'), ("back", 'Maybe[Day]')])):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('days', 'back')  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        days: _coconut.typing.Sequence[Day]  #118 (line in Coconut source)
        back: Maybe[Day]  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (days, back,) = _coconut.data_field_getters(2)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
    __record_syntax__ = True  #119 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('days', 'back'))  #119 (line in Coconut source)

def test_types_that_read_themselves_inside_of_others() -> None:  #122 (line in Coconut source)
    day = fromGregorian(2026, 1, 2)  #123 (line in Coconut source)
    after = fromGregorian(2026, 1, 3)  #124 (line in Coconut source)
    _coconut_type_expr_11 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, Day])  #125 (line in Coconut source)
    _coconut_type_expr_12 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Day]  #125 (line in Coconut source)
    _coconut_type_expr_13 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Day]  #125 (line in Coconut source)
    values = [  #125 (line in Coconut source)
        ((1, day), _coconut.Annotated['(_coconut.tuple[int, Day])', _coconut_type_expr_11]),  #126 (line in Coconut source)
        ([day, after], _coconut.Annotated['_coconut.typing.Sequence[Day]', _coconut_type_expr_12]), ([], _coconut.Annotated['_coconut.typing.Sequence[Day]', _coconut_type_expr_13]),  #127 (line in Coconut source)
        ((day, after), T.Tuple[Day, ...]),  #129 (line in Coconut source)
        ((day,), T.Tuple[Day, ...]),  #130 (line in Coconut source)
        ((day,), T.Tuple[Day]),  #131 (line in Coconut source)
        (Just(day), Maybe[Day]),  #132 (line in Coconut source)
        (nothing, Maybe[Day]),  #133 (line in Coconut source)
        (Left(Just((day, after))), Either[Maybe[Pair[Day]], int]),  #134 (line in Coconut source)
        (Right(3), Either[Day, int]),  #135 (line in Coconut source)
        (_coconut_frozendict({"a": day}), T.Mapping[str, Day]),  #136 (line in Coconut source)
        (_coconut.frozenset([day, after]), T.FrozenSet[Day]),  #137 (line in Coconut source)
        (Visit("Ann", day), Visit),  #138 (line in Coconut source)
        (Just(Trip([day,], Just(after))), Maybe[Trip])]  #139 (line in Coconut source)
    assert [read(show(x), tp) for x, tp in values] == [x for x, _ in values]  #141 (line in Coconut source)
    assert [read(f"( {show(x)} )", tp) for x, tp in values] == [x for x, _ in values]  #142 (line in Coconut source)
    assert readMaybe("Just 2026-13-01", Maybe[Day]) == nothing  #143 (line in Coconut source)
    _coconut_type_expr_14 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Day]  #144 (line in Coconut source)
    assert readMaybe("[2026-01-02", _coconut.Annotated['_coconut.typing.Sequence[Day]', _coconut_type_expr_14]) == nothing  #144 (line in Coconut source)
    assert readMaybe("Just Just 2026-01-02", Maybe[Maybe[Day]]) == nothing  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types_that_read_themselves_inside_of_others)  #122 (line in Coconut source)


@pytest.mark.parametrize("time", [  #148 (line in Coconut source)
    fromGregorian(2026, 3, 4),  #149 (line in Coconut source)
    fromGregorian(-44, 3, 15),  #150 (line in Coconut source)
    TimeOfDay(12, 30, Fraction(21, 4)),  #151 (line in Coconut source)
    LocalTime(fromGregorian(12026, 3, 4), TimeOfDay(0, 0, 0)),  #152 (line in Coconut source)
    _NOON,  #153 (line in Coconut source)
    utcToZonedTime(TimeZone(-90), _NOON),  #154 (line in Coconut source)
    TimeZone(90),  #155 (line in Coconut source)
    secondsToDiffTime(Fraction(-3, 2)),  #156 (line in Coconut source)
    secondsToNominalDiffTime(86400)])  #157 (line in Coconut source)
@_coconut_lazy_annotated  #159 (line in Coconut source)
def test_times(time: T.Any) -> None:  #159 (line in Coconut source)
    tp: T.Any = type(time)  #160 (line in Coconut source)
    assert readMaybe(show(time), tp) == Just(time)  #161 (line in Coconut source)
    assert readMaybe(f" ( {show(time)} ) ", tp) == Just(time)  #162 (line in Coconut source)
    assert readMaybe(show([time,]), T.cast(T.Any, list)[tp]) == Just([time,])  #163 (line in Coconut source)
    assert readMaybe(show(time) + "x", tp) == nothing  #164 (line in Coconut source)
