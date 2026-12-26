#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb785d62f

# Compiled with Coconut version 3.4.0-post_dev75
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from fractions import Fraction  #6 (line in Coconut source)

from prelude import Either  #8 (line in Coconut source)
from prelude import Just  #8 (line in Coconut source)
from prelude import Left  #8 (line in Coconut source)
from prelude import Maybe  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import read  #8 (line in Coconut source)
from prelude import show  #8 (line in Coconut source)
from prelude.Text.Read import readEither  #9 (line in Coconut source)
from prelude.Text.Read import readMaybe  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.deriving import Read  #10 (line in Coconut source)
from prelude.util import type_parts  #11 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #13 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    Pair = _coconut.TypeAliasType("Pair", '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    Pair = _coconut_type_alias('Pair', '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #13 (line in Coconut source)

if TYPE_CHECKING:  #14 (line in Coconut source)
    Edges = _coconut.TypeAliasType("Edges", 'T.FrozenSet[(_coconut.typing.Tuple[int, int])]')  # type: _coconut.typing.TypeAlias  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    Edges = _coconut_type_alias('Edges', 'T.FrozenSet[(_coconut.typing.Tuple[int, int])]', _coconut.globals())  #14 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #18 (line in Coconut source)
@deriving(Read)  #17 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Shape'))  #18 (line in Coconut source)
class _coconut_union_Shape(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    if TYPE_CHECKING:  #18 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Shape[_coconut.typing.Any]], ...]]'  #18 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape[_coconut.typing.Any]]]'  #18 (line in Coconut source)
    else:  #18 (line in Coconut source)
        _coconut_union_variants = ('Circle', 'Polygon')  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    class _coconut_data_fields_Circle(_coconut.typing.Tuple['float'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #19 (line in Coconut source)
        __match_args__ = ('radius',)  #19 (line in Coconut source)
        def __new__(cls, radius: 'float') -> 'Circle[_coconut.typing.Any]':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def radius(self) -> 'float':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    class _coconut_data_fields_Circle(_coconut.NamedTuple("Circle", [("radius", 'float')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #19 (line in Coconut source)
        __slots__ = ()  #19 (line in Coconut source)
class Circle(_coconut_union_Shape[_coconut_typevar_A_1], _coconut_data_fields_Circle[_coconut_typevar_A_1], _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('radius',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        radius: float  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius',))  #19 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    class _coconut_data_fields_Polygon(_coconut.typing.Tuple['_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]', '_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #20 (line in Coconut source)
        __match_args__ = ('points', 'label')  #20 (line in Coconut source)
        def __new__(cls, points: '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]', label: '_coconut_typevar_A_1'):  #20 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def points(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def label(self) -> '_coconut_typevar_A_1':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    class _coconut_data_fields_Polygon(_coconut.NamedTuple("Polygon", [("points", '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]'), ("label", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #20 (line in Coconut source)
        __slots__ = ()  #20 (line in Coconut source)
class Polygon(_coconut_union_Shape[_coconut_typevar_A_1], _coconut_data_fields_Polygon[_coconut_typevar_A_1], _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('points', 'label')  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        points: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]  #20 (line in Coconut source)
        label: _coconut_typevar_A_1  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (points, label,) = _coconut.data_field_getters(2)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('points', 'label'))  #20 (line in Coconut source)


if TYPE_CHECKING:  #18 (line in Coconut source)
    Shape = _coconut.typing.Union[Circle[_coconut_typevar_A_1], Polygon[_coconut_typevar_A_1]]  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Circle, Polygon)  #18 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #18 (line in Coconut source)
    Shape = _coconut_union_Shape  #18 (line in Coconut source)

def test_containers() -> None:  #23 (line in Coconut source)
    assert read("[1,2]", T.List[int]) == [1, 2]  #24 (line in Coconut source)
    assert show(read("[1,2]", T.List[float])) == "[1.0,2.0]"  #25 (line in Coconut source)
    assert read("[1,2]", T.Tuple[int, ...]) == (1, 2)  #26 (line in Coconut source)
    assert show(read("fromList [1,2]", T.Set[float])) == show({1.0, 2.0})  #27 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and T.Dict[str, _coconut.typing.Sequence[float]]  #28 (line in Coconut source)
    assert (  #28 (line in Coconut source)
        show(read('fromList [("a",[1])]', _coconut.Annotated['T.Dict[str, _coconut.typing.Sequence[float]]', _coconut_type_expr_0]))  #29 (line in Coconut source)
        == 'fromList [("a",[1.0])]')  #30 (line in Coconut source)
    assert read("fromList [(1,2)]", Edges) == frozenset({(1, 2)})  #32 (line in Coconut source)
    assert read("fromList []", frozenset) == frozenset()  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_containers)  #23 (line in Coconut source)


def test_tuples_and_aliases() -> None:  #36 (line in Coconut source)
    assert show(read("(1,2)", Pair[float])) == "(1.0,2.0)"  #37 (line in Coconut source)
    assert readMaybe("(1,2,3)", Pair[float]) == nothing  #38 (line in Coconut source)
    assert readMaybe('(1,"a")', Pair[int]) == nothing  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tuples_and_aliases)  #36 (line in Coconut source)


def test_data_types() -> None:  #42 (line in Coconut source)
    assert show(read("Just 3", Maybe[float])) == "Just 3.0"  #43 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and Maybe[_coconut.typing.Sequence[Either[int, str]]]  #44 (line in Coconut source)
    assert read("Just [Left 1]", _coconut.Annotated['Maybe[_coconut.typing.Sequence[Either[int, str]]]', _coconut_type_expr_1]) == Just([Left(1),])  #44 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and Maybe[_coconut.typing.Sequence[Either[int, str]]]  #45 (line in Coconut source)
    assert readMaybe("Just [Right 1]", _coconut.Annotated['Maybe[_coconut.typing.Sequence[Either[int, str]]]', _coconut_type_expr_2]) == nothing  #45 (line in Coconut source)
    assert read("Nothing", Maybe[int]) == nothing  #46 (line in Coconut source)
    assert show(read("Circle 1", Shape)) == "Circle 1.0"  #47 (line in Coconut source)
    assert show(read("Polygon [(0,1)] 2", Shape[float])) == "Polygon [(0.0,1.0)] 2.0"  #48 (line in Coconut source)
    assert readMaybe("Circle 1", Maybe[int]) == nothing  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_data_types)  #42 (line in Coconut source)


def test_numbers() -> None:  #52 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Fraction]  #53 (line in Coconut source)
    assert read("[1,2]", _coconut.Annotated['_coconut.typing.Sequence[Fraction]', _coconut_type_expr_3]) == [Fraction(1), Fraction(2)]  #53 (line in Coconut source)
    assert readMaybe("True", int) == nothing  #54 (line in Coconut source)
    assert readMaybe("1.5", int) == nothing  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_numbers)  #52 (line in Coconut source)


def test_unions() -> None:  #58 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #59 (line in Coconut source)
    assert type_parts(_coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_4]) == (T.Union, (int, str))  #59 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Union[int, str])]  #60 (line in Coconut source)
    assert read('[1,"a"]', _coconut.Annotated['_coconut.typing.Sequence[(_coconut.typing.Union[int, str])]', _coconut_type_expr_5]) == [1, "a"]  #60 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and _coconut.typing.Union[float, int]  #61 (line in Coconut source)
    assert show(read("1", _coconut.Annotated['_coconut.typing.Union[float, int]', _coconut_type_expr_6])) == "1"  #61 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Union[float, str]  #62 (line in Coconut source)
    assert show(read("1", _coconut.Annotated['_coconut.typing.Union[float, str]', _coconut_type_expr_7])) == "1.0"  #62 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #63 (line in Coconut source)
    assert readMaybe("[]", _coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_8]) == nothing  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unions)  #58 (line in Coconut source)


def test_errors() -> None:  #66 (line in Coconut source)
    assert readEither("[1,True]", T.List[int]) == Left(  #67 (line in Coconut source)
        "Prelude.read: no parse (expected int but got True)")  #68 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #66 (line in Coconut source)
