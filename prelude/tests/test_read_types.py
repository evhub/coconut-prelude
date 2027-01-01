#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd358c06f

# Compiled with Coconut version 3.4.0-post_dev137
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
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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

from prelude import Either  #8 (line in Coconut source)
from prelude import Just  #8 (line in Coconut source)
from prelude import Left  #8 (line in Coconut source)
from prelude import Maybe  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import read  #8 (line in Coconut source)
from prelude import show  #8 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Canvas import TextAlign  #9 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Alignment  #10 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Centered  #10 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import LeftAligned  #10 (line in Coconut source)
from prelude.Text.Read import readEither  #11 (line in Coconut source)
from prelude.Text.Read import readMaybe  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.deriving import Read  #12 (line in Coconut source)
from prelude.tests.helpers import raised  #13 (line in Coconut source)
from prelude.util import type_parts  #14 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #16 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    Pair = _coconut.TypeAliasType("Pair", '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    Pair = _coconut_type_alias('Pair', '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #16 (line in Coconut source)

if TYPE_CHECKING:  #17 (line in Coconut source)
    Edges = _coconut.TypeAliasType("Edges", 'T.FrozenSet[(_coconut.typing.Tuple[int, int])]')  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    Edges = _coconut_type_alias('Edges', 'T.FrozenSet[(_coconut.typing.Tuple[int, int])]', _coconut.globals())  #17 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #21 (line in Coconut source)
@deriving(Read)  #20 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Shape'))  #21 (line in Coconut source)
class _coconut_union_Shape(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Shape[_coconut.typing.Any]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape[_coconut.typing.Any]]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('Circle', 'Polygon')  #21 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_Circle(_coconut.typing.Tuple['float'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #22 (line in Coconut source)
        __match_args__ = ('radius',)  #22 (line in Coconut source)
        def __new__(cls, radius: 'float') -> 'Circle[_coconut.typing.Any]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def radius(self) -> 'float':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_Circle(_coconut.NamedTuple("Circle", [("radius", 'float')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class Circle(_coconut_union_Shape[_coconut_typevar_A_1], _coconut_data_fields_Circle[_coconut_typevar_A_1], _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('radius',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        radius: float  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius',))  #22 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_Polygon(_coconut.typing.Tuple['_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]', '_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #23 (line in Coconut source)
        __match_args__ = ('points', 'label')  #23 (line in Coconut source)
        def __new__(cls, points: '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]', label: '_coconut_typevar_A_1'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def points(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def label(self) -> '_coconut_typevar_A_1':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_Polygon(_coconut.NamedTuple("Polygon", [("points", '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]'), ("label", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class Polygon(_coconut_union_Shape[_coconut_typevar_A_1], _coconut_data_fields_Polygon[_coconut_typevar_A_1], _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('points', 'label')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        points: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]  #23 (line in Coconut source)
        label: _coconut_typevar_A_1  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (points, label,) = _coconut.data_field_getters(2)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('points', 'label'))  #23 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    Shape: _coconut.typing.TypeAlias = _coconut.typing.Union[Circle[_coconut_typevar_A_1], Polygon[_coconut_typevar_A_1]]  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Circle, Polygon)  #21 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #21 (line in Coconut source)
    Shape = _coconut_union_Shape  #21 (line in Coconut source)

def test_containers() -> None:  #26 (line in Coconut source)
    assert read("[1,2]", T.List[int]) == [1, 2]  #27 (line in Coconut source)
    assert show(read("[1,2]", T.List[float])) == "[1.0,2.0]"  #28 (line in Coconut source)
    assert read("[1,2]", T.Tuple[int, ...]) == (1, 2)  #29 (line in Coconut source)
    assert show(read("fromList [1,2]", T.Set[float])) == show({1.0, 2.0})  #30 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and T.Dict[str, _coconut.typing.Sequence[float]]  #31 (line in Coconut source)
    assert (  #31 (line in Coconut source)
        show(read('fromList [("a",[1])]', _coconut.Annotated['T.Dict[str, _coconut.typing.Sequence[float]]', _coconut_type_expr_0]))  #32 (line in Coconut source)
        == 'fromList [("a",[1.0])]')  #33 (line in Coconut source)
    assert read("fromList [(1,2)]", Edges) == frozenset({(1, 2)})  #35 (line in Coconut source)
    assert read("fromList []", frozenset) == frozenset()  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_containers)  #26 (line in Coconut source)


def test_tuples_and_aliases() -> None:  #39 (line in Coconut source)
    assert show(read("(1,2)", Pair[float])) == "(1.0,2.0)"  #40 (line in Coconut source)
    assert readMaybe("(1,2,3)", Pair[float]) == nothing  #41 (line in Coconut source)
    assert readMaybe('(1,"a")', Pair[int]) == nothing  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tuples_and_aliases)  #39 (line in Coconut source)


def test_data_types() -> None:  #45 (line in Coconut source)
    assert show(read("Just 3", Maybe[float])) == "Just 3.0"  #46 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and Maybe[_coconut.typing.Sequence[Either[int, str]]]  #47 (line in Coconut source)
    assert read("Just [Left 1]", _coconut.Annotated['Maybe[_coconut.typing.Sequence[Either[int, str]]]', _coconut_type_expr_1]) == Just([Left(1),])  #47 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and Maybe[_coconut.typing.Sequence[Either[int, str]]]  #48 (line in Coconut source)
    assert readMaybe("Just [Right 1]", _coconut.Annotated['Maybe[_coconut.typing.Sequence[Either[int, str]]]', _coconut_type_expr_2]) == nothing  #48 (line in Coconut source)
    assert read("Nothing", Maybe[int]) == nothing  #49 (line in Coconut source)
    assert show(read("Circle 1", Shape)) == "Circle 1.0"  #50 (line in Coconut source)
    assert show(read("Polygon [(0,1)] 2", Shape[float])) == "Polygon [(0.0,1.0)] 2.0"  #51 (line in Coconut source)
    assert readMaybe("Circle 1", Maybe[int]) == nothing  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_data_types)  #45 (line in Coconut source)


def test_numbers() -> None:  #55 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Fraction]  #56 (line in Coconut source)
    assert read("[1,2]", _coconut.Annotated['_coconut.typing.Sequence[Fraction]', _coconut_type_expr_3]) == [Fraction(1), Fraction(2)]  #56 (line in Coconut source)
    assert readMaybe("True", int) == nothing  #57 (line in Coconut source)
    assert readMaybe("1.5", int) == nothing  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_numbers)  #55 (line in Coconut source)


def test_unions() -> None:  #61 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #62 (line in Coconut source)
    assert type_parts(_coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_4]) == (T.Union, (int, str))  #62 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Union[int, str])]  #63 (line in Coconut source)
    assert read('[1,"a"]', _coconut.Annotated['_coconut.typing.Sequence[(_coconut.typing.Union[int, str])]', _coconut_type_expr_5]) == [1, "a"]  #63 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and _coconut.typing.Union[float, int]  #64 (line in Coconut source)
    assert show(read("1", _coconut.Annotated['_coconut.typing.Union[float, int]', _coconut_type_expr_6])) == "1"  #64 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Union[float, str]  #65 (line in Coconut source)
    assert show(read("1", _coconut.Annotated['_coconut.typing.Union[float, str]', _coconut_type_expr_7])) == "1.0"  #65 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #66 (line in Coconut source)
    assert readMaybe("[]", _coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_8]) == nothing  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unions)  #61 (line in Coconut source)


def test_errors() -> None:  #69 (line in Coconut source)
    assert readEither("[1,True]", T.List[int]) == Left(  #70 (line in Coconut source)
        "Prelude.read: no parse (expected int but got True)")  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #69 (line in Coconut source)


def test_bytes() -> None:  #75 (line in Coconut source)
    all_bytes = bytes(range(256))  #76 (line in Coconut source)
    assert read(show(all_bytes), bytes) == all_bytes  #77 (line in Coconut source)
    _coconut_type_expr_9 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #78 (line in Coconut source)
    assert read('["a","b"]', _coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_9]) == [b"a", b"b"]  #78 (line in Coconut source)
    assert read(show(bytearray(b"x")), bytearray) == bytearray(b"x")  #79 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: read('"\\256"', bytes)), ValueError)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bytes)  #75 (line in Coconut source)


def test_tuples_of_any_length() -> None:  #83 (line in Coconut source)
    """A tuple of one element is a MkSolo, as in Haskell."""  #84 (line in Coconut source)
    ways = [(), (1,), (1, 2), (1, 2, 3)]  #85 (line in Coconut source)
    assert [read(show(xs), T.Tuple[float, ...]) for xs in ways] == ways  #86 (line in Coconut source)
    assert show(read("MkSolo 1", T.Tuple[float, ...])) == "MkSolo 1.0"  #87 (line in Coconut source)
    assert read("MkSolo (MkSolo 1)", T.Tuple[T.Tuple[int], ...]) == ((1,),)  #88 (line in Coconut source)
    assert readMaybe("MkSolo 1", int) == nothing  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tuples_of_any_length)  #83 (line in Coconut source)


def test_names_of_several_types() -> None:  #92 (line in Coconut source)
    """The type decides which LeftAligned it is, in a tuple as in a list."""  #93 (line in Coconut source)
    assert read("LeftAligned", TextAlign) != read("LeftAligned", Alignment)  #94 (line in Coconut source)
    _coconut_type_expr_10 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Alignment]  #95 (line in Coconut source)
    assert [  #95 (line in Coconut source)
        read(s, _coconut.Annotated['_coconut.typing.Sequence[Alignment]', _coconut_type_expr_10])  #96 (line in Coconut source)
        for s in ("[LeftAligned]", "MkSolo LeftAligned", "(Centered,LeftAligned)")  #97 (line in Coconut source)
        ] == [[LeftAligned(),], (LeftAligned(),), (Centered(), LeftAligned())]  #98 (line in Coconut source)
    assert (_coconut.isinstance)(raised(_coconut_implicit_lambda(lambda _=None: read("[LeftAligned]", object))), ValueError)  #99 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names_of_several_types)  #92 (line in Coconut source)
